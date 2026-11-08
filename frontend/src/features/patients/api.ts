import { ApiError, apiRequest, apiRequestWithMetadata, requireStrongEtag } from "../../api/client";
import { csrfRequestHeaders } from "../../api/csrf";
import type {
  Patient,
  PatientCreateInput,
  PatientFilters,
  PatientPage,
  PatientUpdateInput,
  VersionedPatientResource,
  PatientSearchInput,
  PatientSearchPage,
} from "./types";

export function getPatients(filters: PatientFilters): Promise<PatientPage> {
  const parameters = new URLSearchParams({ page: String(filters.page) });
  if (filters.ordering) parameters.set("ordering", filters.ordering);
  return apiRequest<PatientPage>(`/patients/?${parameters.toString()}`);
}

export async function searchPatients(input: PatientSearchInput, signal: AbortSignal): Promise<PatientSearchPage> {
  signal.throwIfAborted();
  const headers = await csrfRequestHeaders(signal);
  // CSRF bootstrap may finish after Clear, logout or unmount. Never submit then.
  signal.throwIfAborted();
  const data = await apiRequest<PatientSearchPage>("/patients/search/", {
    method: "POST", cache: "no-store", signal, headers,
    body: JSON.stringify({ query: input.query, ordering: input.ordering, page: input.page }),
  });
  if (!data || !Number.isSafeInteger(data.count) || data.count < 0
    || data.page !== input.page || data.page_size !== 20
    || data.total_pages !== Math.max(1, Math.ceil(data.count / 20))
    || !Array.isArray(data.results) || data.results.length > 20
    || Object.keys(data).some(key => !["count", "page", "page_size", "total_pages", "results"].includes(key))) {
    throw new ApiError(200, "invalid_response", "The search response is invalid.");
  }
  return data;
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
