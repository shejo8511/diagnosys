import { apiRequest } from "../../api/client";
import { csrfRequestHeaders } from "../../api/csrf";
import type {
  Patient,
  PatientCreateInput,
  PatientFilters,
  PatientPage,
} from "./types";

export function getPatients(filters: PatientFilters): Promise<PatientPage> {
  const parameters = new URLSearchParams({ page: String(filters.page) });
  return apiRequest<PatientPage>(`/patients/?${parameters.toString()}`);
}

export function getPatient(patientId: number): Promise<Patient> {
  return apiRequest<Patient>(`/patients/${patientId}/`);
}

export async function createPatient(input: PatientCreateInput): Promise<Patient> {
  return apiRequest<Patient>("/patients/", {
    method: "POST",
    headers: await csrfRequestHeaders(),
    body: JSON.stringify(input),
  });
}
