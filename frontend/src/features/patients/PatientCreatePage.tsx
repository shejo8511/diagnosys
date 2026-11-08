import { useEffect, useRef, useState, type FormEvent } from "react";
import { Link, useNavigate } from "react-router";

import {
  isApiError,
  isAuthenticationError,
  userFacingError,
} from "../../api/client";
import { useCompanyContext } from "../company/context";
import { useCreatePatient } from "./hooks";
import type { PatientCreateInput } from "./types";
import { PatientFields } from "./PatientFields";
import { localToday, normalizePatientPresentation, patientServerFieldErrors as serverFieldErrors,
  validatePatientPresentation as validatePatient } from "./formModel";

type PatientCreateField = keyof PatientCreateInput;
type FieldErrors = Partial<Record<PatientCreateField, string>>;

const EMPTY_PATIENT: PatientCreateInput = {
  identification: "",
  full_name: "",
  birthday: "",
};

function submissionError(error: unknown): string {
  if (!isApiError(error)) return "Ocurrió un error inesperado al guardar.";
  if (error.status === 0) {
    return "No se pudo confirmar si el paciente fue guardado. Revise la lista antes de intentarlo nuevamente.";
  }
  if (isAuthenticationError(error)) {
    return "La sesión terminó. Inicie sesión nuevamente antes de volver a guardar.";
  }
  if (error.code === "validation_error") {
    return "Revise los campos señalados y vuelva a intentarlo.";
  }
  if (error.status === 403) {
    return "No se pudo validar la solicitud segura. Actualice la página antes de volver a guardar.";
  }
  if (error.status === 409) {
    return "No se pudo registrar el paciente en la empresa actual.";
  }
  return userFacingError(error);
}

export function PatientCreatePage() {
  const company = useCompanyContext();
  const createPatient = useCreatePatient();
  const navigate = useNavigate();
  const submissionInFlight = useRef(false);
  const errorSummary = useRef<HTMLDivElement>(null);
  const [values, setValues] = useState(EMPTY_PATIENT);
  const [fieldErrors, setFieldErrors] = useState<FieldErrors>({});
  const [clientError, setClientError] = useState<string | null>(null);

  const visibleError = clientError
    ?? (createPatient.isError ? submissionError(createPatient.error) : null);

  useEffect(() => {
    if (visibleError) errorSummary.current?.focus();
  }, [visibleError]);

  function updateField(field: PatientCreateField, value: string): void {
    setValues((current) => ({ ...current, [field]: value }));
    setFieldErrors((current) => ({ ...current, [field]: undefined }));
    setClientError(null);
    if (createPatient.isError) createPatient.reset();
  }

  async function submit(event: FormEvent<HTMLFormElement>): Promise<void> {
    event.preventDefault();
    if (submissionInFlight.current || createPatient.isPending) return;

    const input = normalizePatientPresentation(values);
    const errors = validatePatient(input);
    setValues(input);
    setFieldErrors(errors);
    setClientError(null);
    if (Object.keys(errors).length > 0) {
      setClientError("Complete los campos requeridos antes de guardar.");
      return;
    }

    submissionInFlight.current = true;
    try {
      const patient = await createPatient.mutateAsync(input);
      void navigate(`/patients/${patient.id}`);
    } catch (error) {
      setFieldErrors(serverFieldErrors(error));
    } finally {
      submissionInFlight.current = false;
    }
  }

  return (
    <section className="page" aria-labelledby="patient-create-title">
      <Link className="back-link" to="/patients">← Volver a pacientes</Link>
      <header className="page-header">
        <div>
          <p className="eyebrow">Registro clínico</p>
          <h1 id="patient-create-title">Nuevo paciente</h1>
          <p>Ingrese únicamente los datos demográficos aprobados.</p>
        </div>
        <p className="write-badge">Escritura clínica</p>
      </header>

      <aside className="company-context" aria-label="Empresa de registro">
        <span>El paciente será registrado en</span>
        <strong>{company.company_name}</strong>
        <small>La empresa se asigna desde su sesión y no puede editarse aquí.</small>
      </aside>

      <form className="patient-form" noValidate onSubmit={(event) => void submit(event)}>
        {visibleError && (
          <div
            className="form-error-summary"
            ref={errorSummary}
            role="alert"
            tabIndex={-1}
          >
            <h2>No se pudo guardar el paciente</h2>
            <p>{visibleError}</p>
          </div>
        )}

        <PatientFields values={values} errors={fieldErrors} disabled={createPatient.isPending}
          onChange={updateField} birthdayMax={localToday()} />

        {createPatient.isPending && (
          <p className="write-status" role="status" aria-live="polite">
            Guardando paciente…
          </p>
        )}

        <div className="form-actions">
          <button type="submit" disabled={createPatient.isPending}>
            {createPatient.isPending ? "Guardando…" : "Guardar paciente"}
          </button>
          <Link
            to="/patients"
            aria-disabled={createPatient.isPending ? "true" : undefined}
            onClick={(event) => {
              if (createPatient.isPending) event.preventDefault();
            }}
          >
            Cancelar
          </Link>
        </div>
      </form>
    </section>
  );
}
