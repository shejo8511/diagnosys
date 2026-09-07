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

type PatientCreateField = keyof PatientCreateInput;
type FieldErrors = Partial<Record<PatientCreateField, string>>;

const EMPTY_PATIENT: PatientCreateInput = {
  identification: "",
  full_name: "",
  birthday: "",
};

function localToday(): string {
  const today = new Date();
  const month = String(today.getMonth() + 1).padStart(2, "0");
  const day = String(today.getDate()).padStart(2, "0");
  return `${today.getFullYear()}-${month}-${day}`;
}

function validatePatient(input: PatientCreateInput): FieldErrors {
  const errors: FieldErrors = {};
  if (!input.identification) {
    errors.identification = "Ingrese la identificación.";
  } else if (input.identification.length > 10) {
    errors.identification = "Use como máximo 10 caracteres.";
  }
  if (!input.full_name) {
    errors.full_name = "Ingrese el nombre completo.";
  } else if (input.full_name.length > 1000) {
    errors.full_name = "Use como máximo 1000 caracteres.";
  }
  if (!input.birthday) {
    errors.birthday = "Ingrese la fecha de nacimiento.";
  } else if (input.birthday > localToday()) {
    errors.birthday = "La fecha de nacimiento no puede estar en el futuro.";
  }
  return errors;
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null;
}

function serverFieldErrors(error: unknown): FieldErrors {
  if (!isApiError(error) || error.code !== "validation_error" || !isRecord(error.details)) {
    return {};
  }

  const errors: FieldErrors = {};
  for (const field of ["identification", "full_name", "birthday"] as const) {
    const messages = error.details[field];
    if (Array.isArray(messages)) {
      const safeMessages = messages.filter(
        (message): message is string => typeof message === "string",
      );
      if (safeMessages.length > 0) errors[field] = safeMessages.join(" ");
    }
  }
  return errors;
}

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

    const input: PatientCreateInput = {
      identification: values.identification.trim(),
      full_name: values.full_name.trim(),
      birthday: values.birthday,
    };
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

        <div className="form-field">
          <label htmlFor="patient-identification">Identificación</label>
          <input
            id="patient-identification"
            name="identification"
            type="text"
            maxLength={10}
            required
            disabled={createPatient.isPending}
            value={values.identification}
            aria-invalid={fieldErrors.identification ? "true" : undefined}
            aria-describedby={fieldErrors.identification ? "patient-identification-error" : undefined}
            onChange={(event) => updateField("identification", event.currentTarget.value)}
          />
          {fieldErrors.identification && (
            <p className="field-error" id="patient-identification-error">
              {fieldErrors.identification}
            </p>
          )}
        </div>

        <div className="form-field">
          <label htmlFor="patient-full-name">Nombre completo</label>
          <input
            id="patient-full-name"
            name="full_name"
            type="text"
            maxLength={1000}
            required
            disabled={createPatient.isPending}
            value={values.full_name}
            aria-invalid={fieldErrors.full_name ? "true" : undefined}
            aria-describedby={fieldErrors.full_name ? "patient-full-name-error" : undefined}
            onChange={(event) => updateField("full_name", event.currentTarget.value)}
          />
          {fieldErrors.full_name && (
            <p className="field-error" id="patient-full-name-error">
              {fieldErrors.full_name}
            </p>
          )}
        </div>

        <div className="form-field">
          <label htmlFor="patient-birthday">Fecha de nacimiento</label>
          <input
            id="patient-birthday"
            name="birthday"
            type="date"
            max={localToday()}
            required
            disabled={createPatient.isPending}
            value={values.birthday}
            aria-invalid={fieldErrors.birthday ? "true" : undefined}
            aria-describedby={fieldErrors.birthday ? "patient-birthday-error" : undefined}
            onChange={(event) => updateField("birthday", event.currentTarget.value)}
          />
          {fieldErrors.birthday && (
            <p className="field-error" id="patient-birthday-error">
              {fieldErrors.birthday}
            </p>
          )}
        </div>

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
