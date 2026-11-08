import { useEffect, useRef, useState, type FormEvent } from "react";
import { Link, useNavigate, useParams } from "react-router";

import { isApiError, isAuthenticationError, userFacingError } from "../../api/client";
import { usePatientEditBootstrap, useUpdatePatient } from "./hooks";
import { PatientConflict, type PatientConflictState } from "./PatientConflict";
import { PatientFields } from "./PatientFields";
import { PatientUnsavedChanges } from "./PatientUnsavedChanges";
import {
  PATIENT_FIELDS, dirtyPatientFields, normalizePatientPresentation, patientChanges,
  patientFormValues, patientIdFromRoute, patientServerFieldErrors, validatePatientPresentation,
  type PatientField, type PatientFieldErrors,
} from "./formModel";
import { reconcilePatientDraft } from "./reconciliation";
import type { VersionedPatientResource } from "./types";

function UnavailablePatient() {
  return <section className="page state-card" role="alert">
    <h1>Paciente no disponible</h1>
    <p>El registro solicitado no existe o no está disponible.</p>
    <Link to="/patients">Volver a pacientes</Link>
  </section>;
}

function PatientUpdateForm({ initial, loadFresh }: {
  initial: VersionedPatientResource;
  loadFresh: () => Promise<VersionedPatientResource>;
}) {
  const navigate = useNavigate();
  const update = useUpdatePatient(initial.patient.id);
  const [baseResource, setBaseResource] = useState(initial);
  const [draft, setDraft] = useState(() => patientFormValues(initial.patient));
  const [serverErrors, setServerErrors] = useState<PatientFieldErrors>({});
  const [generalError, setGeneralError] = useState<string | null>(null);
  const [conflict, setConflict] = useState<PatientConflictState | null>(null);
  const [unavailable, setUnavailable] = useState(false);
  const [focus, setFocus] = useState<{ id: string } | null>(null);
  const submitting = useRef(false);
  const comparing = useRef(false);
  const mounted = useRef(true);
  const bypassNavigation = useRef(false);
  const dirtyFields = dirtyPatientFields(baseResource.patient, draft);
  const presentationErrors = validatePatientPresentation(normalizePatientPresentation(draft), dirtyFields, false);
  const errors = { ...presentationErrors, ...serverErrors };
  const valid = !PATIENT_FIELDS.some(field => errors[field]);

  useEffect(() => {
    mounted.current = true;
    return () => { mounted.current = false; };
  }, []);
  useEffect(() => {
    if (focus) document.getElementById(focus.id)?.focus();
  }, [focus]);

  function focusErrors(nextErrors: PatientFieldErrors) {
    const first = PATIENT_FIELDS.find(field => nextErrors[field]);
    setFocus({ id: first ? `patient-${first.replace("_", "-")}` : "patient-update-error" });
  }

  function editField(field: PatientField, value: string) {
    setDraft(current => ({ ...current, [field]: value }));
    setServerErrors(current => {
      const next = { ...current };
      delete next[field];
      return next;
    });
    setGeneralError(null);
  }

  function requireComparison(reason: PatientConflictState["reason"]) {
    setConflict({ reason, choices: {}, loading: false });
    setFocus({ id: "patient-conflict-title" });
  }

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (submitting.current || update.isPending || conflict || unavailable || !dirtyFields.length) return;
    if (!valid) { focusErrors(errors); return; }
    submitting.current = true;
    setGeneralError(null);
    setServerErrors({});
    try {
      const resource = await update.mutateAsync({
        values: patientChanges(baseResource.patient, draft), etag: baseResource.etag,
      });
      if (!mounted.current) return;
      bypassNavigation.current = true;
      void navigate(`/patients/${resource.patient.id}`, { replace: true, state: { patientUpdated: true } });
    } catch (error) {
      if (!mounted.current) return;
      if (isAuthenticationError(error)) {
        // The existing global query client and SessionGate own cache clearing and login.
        setGeneralError("La sesión terminó. Inicie sesión nuevamente antes de guardar.");
      } else if (isApiError(error) && error.status === 404) {
        setUnavailable(true);
      } else if (isApiError(error) && error.status === 412) {
        requireComparison("stale");
      } else if (isApiError(error) && (error.status === 428 || error.code === "invalid_etag")) {
        requireComparison("contract");
      } else if (!isApiError(error) || error.status === 0 || error.status >= 500 || error.code === "invalid_response") {
        requireComparison("ambiguous");
      } else {
        const nextErrors = patientServerFieldErrors(error);
        if (error.status === 409) nextErrors.identification = "La identificación no está disponible para este cambio.";
        setServerErrors(nextErrors);
        setGeneralError(error.status === 429
          ? error.retryAfterSeconds === undefined
            ? "Se alcanzó el límite de solicitudes. Espere antes de volver a intentarlo."
            : `Se alcanzó el límite de solicitudes. Espere ${error.retryAfterSeconds} segundos antes de volver a intentarlo.`
          : error.status === 400 || error.status === 409
            ? "Revise los campos señalados. Sus cambios no se han guardado."
            : "No se pudo validar la solicitud segura. Recargue antes de volver a guardar.");
        focusErrors(nextErrors);
      }
    } finally {
      submitting.current = false;
    }
  }

  async function compare() {
    if (!conflict || comparing.current) return;
    comparing.current = true;
    setConflict(current => current && { ...current, loading: true, message: undefined });
    try {
      const latest = await loadFresh();
      if (mounted.current) {
        setConflict(current => current && { ...current, latest, choices: {}, loading: false });
        setFocus({ id: "patient-conflict-title" });
      }
    } catch (error) {
      if (!mounted.current) return;
      if (isApiError(error) && error.status === 404) setUnavailable(true);
      else setConflict(current => current && { ...current, loading: false,
        message: "No se pudo obtener una versión válida. Su borrador sigue conservado; puede volver a comparar." });
    } finally {
      comparing.current = false;
    }
  }

  function reconcile() {
    if (!conflict?.latest) return;
    const next = reconcilePatientDraft(baseResource.patient, draft, conflict.latest.patient, conflict.choices);
    if (!next) return;
    setBaseResource(conflict.latest);
    setDraft(next);
    setConflict(null);
    setServerErrors({});
    setGeneralError(null);
    setFocus({ id: "patient-identification" });
  }

  return <>
    <PatientUnsavedChanges protect={dirtyFields.length > 0 || update.isPending}
      pending={update.isPending} bypass={bypassNavigation} />
    {unavailable ? <UnavailablePatient /> : <section className="page" aria-labelledby="patient-update-title">
      <Link className="back-link" to={`/patients/${initial.patient.id}`}>← Volver al paciente</Link>
      <header className="page-header">
        <div><h1 id="patient-update-title">Editar paciente</h1>
          <p>Modifique únicamente los datos demográficos. Los cambios se guardan al confirmar.</p></div>
        <p className="write-badge">Escritura clínica</p>
      </header>
      <form className="patient-form" noValidate onSubmit={event => void submit(event)}>
        {generalError && <div id="patient-update-error" className="form-error-summary" role="alert" tabIndex={-1}>
          <h2>No se pudo guardar el cambio</h2><p>{generalError}</p>
        </div>}
        <PatientFields values={draft} errors={errors} onChange={editField}
          disabled={update.isPending || conflict !== null}
          birthdayRequired={baseResource.patient.birthday !== null || dirtyFields.includes("birthday")} />
        {conflict && <PatientConflict base={baseResource.patient} draft={draft} state={conflict}
          onCompare={() => void compare()} onReconcile={reconcile}
          onChoice={(field, choice) => setConflict(current => current && {
            ...current, choices: { ...current.choices, [field]: choice },
          })} />}
        {update.isPending && <p className="write-status" role="status">Guardando cambios…</p>}
        {!conflict && !update.isPending && <p className="patient-form-help">
          {dirtyFields.length ? "Tiene cambios sin guardar." : "No hay cambios pendientes."}
        </p>}
        <div className="form-actions">
          <button type="submit" disabled={update.isPending || !valid || !dirtyFields.length || conflict !== null}>
            {update.isPending ? "Guardando…" : "Guardar cambios"}
          </button>
          <Link to={`/patients/${initial.patient.id}`}>Cancelar</Link>
        </div>
      </form>
    </section>}
  </>;
}

function PatientUpdateBootstrap({ patientId, onRetry }: { patientId: number; onRetry: () => void }) {
  const { state, loadFresh } = usePatientEditBootstrap(patientId);
  if (state.phase === "loading") return <section className="page state-card" role="status">
    Cargando la versión actual del paciente…
  </section>;
  if (state.phase === "error") {
    if (isApiError(state.error) && state.error.status === 404) return <UnavailablePatient />;
    return <section className="page state-card" role="alert">
      <h1>No se pudo preparar la edición</h1>
      <p>{isApiError(state.error) && state.error.code === "invalid_etag"
        ? "El servicio no entregó una revisión válida. No se puede guardar hasta cargar una versión válida."
        : userFacingError(state.error)}</p>
      <button type="button" onClick={onRetry}>Recargar versión actual</button>
      <Link to="/patients">Volver a pacientes</Link>
    </section>;
  }
  return <PatientUpdateForm initial={state.resource} loadFresh={loadFresh} />;
}

export function PatientUpdatePage() {
  const { patientId: routeId } = useParams();
  const patientId = patientIdFromRoute(routeId);
  const [attempt, setAttempt] = useState(0);
  if (patientId === null) return <UnavailablePatient />;
  return <PatientUpdateBootstrap key={`${patientId}-${attempt}`} patientId={patientId}
    onRetry={() => setAttempt(current => current + 1)} />;
}
