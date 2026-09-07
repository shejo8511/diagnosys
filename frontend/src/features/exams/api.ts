import { apiBlobRequest, apiRequest } from "../../api/client";
import type { ExamDetail, ExamFilters, ExamPage } from "./types";

export const SAMPLE_IMAGE_CONTENT_TYPES = ["image/jpeg"] as const;
export const REPORT_PDF_CONTENT_TYPES = ["application/pdf"] as const;

function assertResourceId(value: number, label: string): void {
  if (!Number.isInteger(value) || value <= 0) {
    throw new TypeError(`${label} must be a positive integer.`);
  }
}

export function getExams(filters: ExamFilters): Promise<ExamPage> {
  const parameters = new URLSearchParams({
    page: String(filters.page),
    ordering: filters.ordering,
  });
  if (filters.search) parameters.set("search", filters.search);

  return apiRequest<ExamPage>(`/exams/?${parameters.toString()}`);
}

export function getExam(examId: number): Promise<ExamDetail> {
  return apiRequest<ExamDetail>(`/exams/${examId}/`);
}

export function getSampleImage(
  examId: number,
  sampleId: number,
  signal?: AbortSignal,
): Promise<Blob> {
  assertResourceId(examId, "Exam id");
  assertResourceId(sampleId, "Sample id");
  return apiBlobRequest(`/exams/${examId}/samples/${sampleId}/image/`, {
    acceptedContentTypes: SAMPLE_IMAGE_CONTENT_TYPES,
    signal,
  });
}

export function getExamReportFile(
  examId: number,
  signal?: AbortSignal,
): Promise<Blob> {
  assertResourceId(examId, "Exam id");
  return apiBlobRequest(`/exams/${examId}/report/file/`, {
    acceptedContentTypes: REPORT_PDF_CONTENT_TYPES,
    signal,
  });
}
