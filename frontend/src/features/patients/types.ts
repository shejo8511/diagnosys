export const PATIENT_PAGE_SIZE = 20;

export type Patient = {
  id: number;
  full_name: string;
  identification: string;
  birthday: string | null;
  age: number | null;
  date_creation: string | null;
  date_updated: string | null;
  enabled: boolean;
};

export type PatientCreateInput = {
  identification: string;
  full_name: string;
  birthday: string;
};

export type VersionedPatientResource = {
  patient: Patient;
  etag: string;
};

export type PatientUpdateInput = Partial<PatientCreateInput>;

export type PatientFilters = {
  page: number;
  ordering?: PatientOrdering;
};

export const PATIENT_ORDERINGS = ["-date_updated", "date_updated", "full_name", "-full_name"] as const;
export type PatientOrdering = typeof PATIENT_ORDERINGS[number];
export type PatientSearchInput = { query: string; ordering: PatientOrdering; page: number };
export type PatientSearchPage = {
  count: number;
  page: number;
  page_size: number;
  total_pages: number;
  results: Patient[];
};

export type PatientPage = {
  count: number;
  next: string | null;
  previous: string | null;
  results: Patient[];
};
