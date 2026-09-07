import {
  keepPreviousData,
  useMutation,
  useQuery,
  useQueryClient,
} from "@tanstack/react-query";

import { createPatient, getPatient, getPatients } from "./api";
import type { PatientCreateInput, PatientFilters } from "./types";

export const patientQueryKeys = {
  all: ["patients"] as const,
  lists: ["patients", "list"] as const,
  list: (filters: PatientFilters) => ["patients", "list", filters] as const,
  detail: (patientId: number | null) =>
    ["patients", "detail", patientId] as const,
};

export function usePatients(filters: PatientFilters) {
  return useQuery({
    queryKey: patientQueryKeys.list(filters),
    queryFn: () => getPatients(filters),
    placeholderData: keepPreviousData,
  });
}

export function usePatient(patientId: number | null) {
  return useQuery({
    queryKey: patientQueryKeys.detail(patientId),
    queryFn: () => {
      if (patientId === null) throw new Error("A Patient id is required.");
      return getPatient(patientId);
    },
    enabled: patientId !== null,
  });
}

export function useCreatePatient() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (input: PatientCreateInput) => createPatient(input),
    retry: false,
    onSuccess: async (patient) => {
      queryClient.setQueryData(patientQueryKeys.detail(patient.id), patient);
      await queryClient.invalidateQueries({ queryKey: patientQueryKeys.lists });
    },
  });
}
