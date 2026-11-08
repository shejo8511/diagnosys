import type { CurrentCompany } from "../features/company/types";
import type {
  ExamDetail,
  ExamPage,
  ExamSampleMetadata,
  ExamSummary,
} from "../features/exams/types";
import type { Patient, PatientPage } from "../features/patients/types";
import type { CurrentUser } from "../features/session/types";

export const syntheticUser: CurrentUser = {
  id: 7,
  username: "phase8.user",
  email: "phase8.user@example.invalid",
  first_name: "Prueba",
  last_name: "Sintética",
  is_superuser: false,
};

export const syntheticCompany: CurrentCompany = {
  id: 11,
  company_name: "Clínica Sintética",
  name: "Cuenta",
  last_name: "De Prueba",
  identification: "0000000000000",
  identification_type: "RUC",
  phone: "0000000000",
  address: "Dirección de prueba",
  country: { id: 1, name: "País Sintético" },
  province: { id: 2, name: "Provincia Sintética" },
  city: { id: 3, name: "Ciudad Sintética" },
  membership: { id: 4, name: "Plan de prueba" },
  enable_custom_signature: false,
  custom_signature_text: null,
  registration_date: "2026-01-01T00:00:00Z",
  date_updated: "2026-01-02T00:00:00Z",
  enabled: true,
};

export const syntheticPatient: Patient = {
  id: 41,
  full_name: "Paciente Sintético Uno",
  identification: "0000000041",
  birthday: "1990-04-12",
  age: 36,
  date_creation: "2026-01-03T00:00:00Z",
  date_updated: "2026-01-04T00:00:00Z",
  enabled: true,
};

export function syntheticPatientPage(
  overrides: Partial<PatientPage> = {},
): PatientPage {
  return {
    count: 1,
    next: null,
    previous: null,
    results: [syntheticPatient],
    ...overrides,
  };
}

export const syntheticExamSummary: ExamSummary = {
  id: 73,
  patient: {
    id: syntheticPatient.id,
    full_name: syntheticPatient.full_name,
    identification: syntheticPatient.identification,
  },
  type_exam: {
    name: "Estudio Sintético",
  },
  date_exam: "2026-02-10",
  enabled: true,
};

export const syntheticExamSample: ExamSampleMetadata = {
  id: 91,
  name: "Muestra sintética A",
  save_date: "2026-02-10",
  select: true,
  diagnostic: "Hallazgo ficticio de prueba.",
};

export const syntheticExamDetail: ExamDetail = {
  ...syntheticExamSummary,
  diagnostic_general: "Diagnóstico general ficticio.",
  exam_reason: "Motivo ficticio de prueba.",
  results: "Resultados ficticios de prueba.",
  additional_procedures: "Procedimiento ficticio de prueba.",
  samples: [syntheticExamSample],
};

export function syntheticExamPage(
  overrides: Partial<ExamPage> = {},
): ExamPage {
  return {
    count: 1,
    next: null,
    previous: null,
    results: [syntheticExamSummary],
    ...overrides,
  };
}

export function jsonResponse(body: unknown, status = 200, headers: HeadersInit = {}): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json", ...Object.fromEntries(new Headers(headers)) },
  });
}

export function patientResponse(patient: Patient = syntheticPatient, etag = '"synthetic-opaque-revision"'): Response {
  return jsonResponse(patient, 200, { ETag: etag });
}
