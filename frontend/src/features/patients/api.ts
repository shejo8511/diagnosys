import { ApiError, apiRequest, apiRequestWithMetadata, requireStrongEtag } from "../../api/client";
import { csrfRequestHeaders } from "../../api/csrf";
import type {
  Patient,
  PatientCreateInput,
  PatientFilters,
  PatientPage,
  PatientUpdateInput,
  VersionedPatientResource,
} from "./types";

export function getPatients(filters: PatientFilters): Promise<PatientPage> {
  const parameters = new URLSearchParams({ page: String(filters.page) });
  return apiRequest<PatientPage>(`/patients/?${parameters.toString()}`);
}

async function versionedPatient(
  patientId: number,
  init: RequestInit = {},
): Promise<VersionedPatientResource> {
  const response = await apiRequestWithMetadata<Patient>(`/patients/${patientId}/`, init);
  if (response.data?.id !== patientId) {
    throw new ApiError(200, "invalid_response", "The resource response is invalid.");
  }
  return { patient: response.data, etag: requireStrongEtag(response.headers) };
}

export function getPatient(patientId: number, signal?: AbortSignal): Promise<VersionedPatientResource> {
  return versionedPatient(patientId, { signal, cache: "no-store" });
}

export async function updatePatient(
  patientId: number,
  input: PatientUpdateInput,
  etag: string,
): Promise<VersionedPatientResource> {
  requireStrongEtag(new Headers({ ETag: etag }));
  // Select the transport allowlist at runtime as well as in the TypeScript type.
  const body: PatientUpdateInput = {};
  for (const field of ["identification", "full_name", "birthday"] as const) {
    if (Object.hasOwn(input, field)) body[field] = input[field];
  }
  return versionedPatient(patientId, {
    method: "PATCH",
    headers: { ...await csrfRequestHeaders(), "If-Match": etag },
    body: JSON.stringify(body),
  });
}

export async function createPatient(input: PatientCreateInput): Promise<Patient> {
  return apiRequest<Patient>("/patients/", {
    method: "POST",
    headers: await csrfRequestHeaders(),
    body: JSON.stringify(input),
  });
}
