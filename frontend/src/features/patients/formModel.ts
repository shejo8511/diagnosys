import { isApiError } from "../../api/client";
import type { Patient, PatientCreateInput, PatientUpdateInput } from "./types";

export const PATIENT_FIELDS = ["identification", "full_name", "birthday"] as const;
export type PatientField = typeof PATIENT_FIELDS[number];
export type PatientFieldErrors = Partial<Record<PatientField, string>>;
export const PATIENT_LABELS: Record<PatientField, string> = {
  identification: "Identificación",
  full_name: "Nombre completo",
  birthday: "Fecha de nacimiento",
};

export function patientFormValues(patient: Patient): PatientCreateInput {
  return { identification: patient.identification, full_name: patient.full_name, birthday: patient.birthday ?? "" };
}

export function normalizePatientPresentation(input: PatientCreateInput): PatientCreateInput {
  return { identification: input.identification.trim(), full_name: input.full_name.trim(), birthday: input.birthday };
}

export function localToday(): string {
  const today = new Date();
  return `${today.getFullYear()}-${String(today.getMonth() + 1).padStart(2, "0")}-${String(today.getDate()).padStart(2, "0")}`;
}

export function validatePatientPresentation(
  input: PatientCreateInput,
  fields: readonly PatientField[] = PATIENT_FIELDS,
  rejectFutureBirthday = true,
): PatientFieldErrors {
  const errors: PatientFieldErrors = {};
  if (fields.includes("identification")) {
    if (!input.identification) errors.identification = "Ingrese la identificación.";
    else if (input.identification.length > 10) errors.identification = "Use como máximo 10 caracteres.";
  }
  if (fields.includes("full_name")) {
    if (!input.full_name) errors.full_name = "Ingrese el nombre completo.";
    else if (input.full_name.length > 1000) errors.full_name = "Use como máximo 1000 caracteres.";
  }
  if (fields.includes("birthday")) {
    if (!input.birthday) errors.birthday = "Ingrese la fecha de nacimiento.";
    else if (rejectFutureBirthday && input.birthday > localToday()) {
      errors.birthday = "La fecha de nacimiento no puede estar en el futuro.";
    }
  }
  return errors;
}

export function patientServerFieldErrors(error: unknown): PatientFieldErrors {
  if (!isApiError(error) || error.code !== "validation_error" ||
      typeof error.details !== "object" || error.details === null) return {};
  const details = error.details as Record<string, unknown>;
  const errors: PatientFieldErrors = {};
  for (const field of PATIENT_FIELDS) {
    const messages = details[field];
    if (Array.isArray(messages)) {
      const safe = messages.filter((message): message is string => typeof message === "string");
      if (safe.length) errors[field] = safe.join(" ");
    }
  }
  return errors;
}

export function dirtyPatientFields(base: Patient, draft: PatientCreateInput): PatientField[] {
  const initial = patientFormValues(base);
  return PATIENT_FIELDS.filter(field => draft[field] !== initial[field]);
}

export function patientChanges(base: Patient, draft: PatientCreateInput): PatientUpdateInput {
  const normalized = normalizePatientPresentation(draft);
  return Object.fromEntries(dirtyPatientFields(base, draft).map(field => [field, normalized[field]]));
}

export function patientIdFromRoute(value: string | undefined): number | null {
  if (!value || !/^\d+$/.test(value)) return null;
  const id = Number(value);
  return Number.isSafeInteger(id) && id > 0 ? id : null;
}
