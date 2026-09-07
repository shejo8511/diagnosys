import { keepPreviousData, useQuery } from "@tanstack/react-query";

import { getExam, getExamReportFile, getExams, getSampleImage } from "./api";
import type { ExamFilters } from "./types";

export const examQueryKeys = {
  all: ["exams"] as const,
  list: (filters: ExamFilters) => ["exams", "list", filters] as const,
  detail: (examId: number | null) => ["exams", "detail", examId] as const,
  sampleImage: (examId: number, sampleId: number) =>
    ["exams", "sample-image", examId, sampleId] as const,
  reportFile: (examId: number) => ["exams", "report-file", examId] as const,
};

export function useExams(filters: ExamFilters) {
  return useQuery({
    queryKey: examQueryKeys.list(filters),
    queryFn: () => getExams(filters),
    placeholderData: keepPreviousData,
  });
}

export function useExam(examId: number | null) {
  return useQuery({
    queryKey: examQueryKeys.detail(examId),
    queryFn: () => {
      if (examId === null) throw new Error("An Exam id is required.");
      return getExam(examId);
    },
    enabled: examId !== null,
  });
}

export function useSampleImage(examId: number, sampleId: number) {
  return useQuery({
    queryKey: examQueryKeys.sampleImage(examId, sampleId),
    queryFn: ({ signal }) => getSampleImage(examId, sampleId, signal),
    retry: false,
    staleTime: 0,
    gcTime: 0,
    refetchOnWindowFocus: false,
  });
}

export function useExamReportFile(examId: number) {
  return useQuery({
    queryKey: examQueryKeys.reportFile(examId),
    queryFn: ({ signal }) => getExamReportFile(examId, signal),
    retry: false,
    staleTime: 0,
    gcTime: 0,
    refetchOnWindowFocus: false,
  });
}
