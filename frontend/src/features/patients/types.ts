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
};

export type PatientPage = {
  count: number;
  next: string | null;
  previous: string | null;
  results: Patient[];
};
