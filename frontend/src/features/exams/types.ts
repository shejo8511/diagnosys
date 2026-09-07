export const EXAM_PAGE_SIZE = 20;
export const DEFAULT_EXAM_ORDERING = "-date_exam";

export const EXAM_ORDERINGS = [
  "date_exam",
  "-date_exam",
  "date_updated",
  "-date_updated",
] as const;

export type ExamOrdering = (typeof EXAM_ORDERINGS)[number];

export type ExamPatientSummary = {
  id: number;
  full_name: string;
  identification: string;
};

export type ExamTypeSummary = {
  name: string;
};

export type ExamSummary = {
  id: number;
  patient: ExamPatientSummary;
  type_exam: ExamTypeSummary;
  date_exam: string | null;
  enabled: boolean;
};

export type ExamSampleMetadata = {
  id: number;
  name: string;
  save_date: string | null;
  select: boolean;
  diagnostic: string | null;
};

export type ExamDetail = ExamSummary & {
  diagnostic_general: string | null;
  exam_reason: string | null;
  results: string | null;
  additional_procedures: string | null;
  samples: ExamSampleMetadata[];
};

export type ExamFilters = {
  page: number;
  search: string;
  ordering: ExamOrdering;
};

export type ExamPage = {
  count: number;
  next: string | null;
  previous: string | null;
  results: ExamSummary[];
};
