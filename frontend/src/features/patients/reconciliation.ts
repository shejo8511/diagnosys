import { PATIENT_FIELDS, patientFormValues, type PatientField } from "./formModel";
import type { Patient, PatientCreateInput } from "./types";

export type FieldComparison = "UNCHANGED" | "LOCAL_ONLY" | "SERVER_ONLY" | "SAME_RESULT" | "OVERLAPPING_CONFLICT";
export type ConflictChoice = "server" | "local";
export type ConflictChoices = Partial<Record<PatientField, ConflictChoice>>;
export type PatientComparison = Record<PatientField, FieldComparison>;

export function comparePatientFields(base: Patient, local: PatientCreateInput, latest: Patient): PatientComparison {
  const before = patientFormValues(base);
  const after = patientFormValues(latest);
  const comparison = {} as PatientComparison;
  for (const field of PATIENT_FIELDS) {
    const localChanged = local[field] !== before[field];
    const serverChanged = after[field] !== before[field];
    comparison[field] = !localChanged && !serverChanged ? "UNCHANGED"
      : localChanged && !serverChanged ? "LOCAL_ONLY"
      : !localChanged ? "SERVER_ONLY"
      : local[field] === after[field] ? "SAME_RESULT" : "OVERLAPPING_CONFLICT";
  }
  return comparison;
}

export function reconcilePatientDraft(
  base: Patient,
  local: PatientCreateInput,
  latest: Patient,
  choices: ConflictChoices,
): PatientCreateInput | null {
  const comparison = comparePatientFields(base, local, latest);
  const draft = patientFormValues(latest);
  for (const field of PATIENT_FIELDS) {
    if (comparison[field] === "OVERLAPPING_CONFLICT") {
      if (choices[field] !== "server" && choices[field] !== "local") return null;
      if (choices[field] === "local") draft[field] = local[field];
    } else if (comparison[field] === "LOCAL_ONLY" || comparison[field] === "SAME_RESULT") {
      draft[field] = local[field];
    }
  }
  return draft;
}
