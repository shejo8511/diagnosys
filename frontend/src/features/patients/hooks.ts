import {
  keepPreviousData,
  useMutation,
  useQuery,
  useQueryClient,
} from "@tanstack/react-query";
import { useCallback, useEffect, useState } from "react";

import { createPatient, getPatient, getPatients, updatePatient } from "./api";
import type { PatientCreateInput, PatientFilters, PatientUpdateInput, VersionedPatientResource } from "./types";

export const patientQueryKeys = {
  all: ["patients"] as const,
  lists: ["patients", "list"] as const,
  list: (filters: PatientFilters) => ["patients", "list", filters] as const,
  detail: (patientId: number | null) =>
    ["patients", "detail", patientId] as const,
};

export function usePatients(filters: PatientFilters, enabled = true) {
  return useQuery({
    queryKey: patientQueryKeys.list(filters),
    queryFn: () => getPatients(filters),
    placeholderData: keepPreviousData,
    enabled,
  });
}

export function usePatient(patientId: number | null) {
  return useQuery({
    queryKey: patientQueryKeys.detail(patientId),
    queryFn: ({ signal }) => {
      if (patientId === null) throw new Error("A Patient id is required.");
      return getPatient(patientId, signal);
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
      // POST does not issue an ETag. Never seed an incompatible/unversioned detail.
      await queryClient.invalidateQueries({ queryKey: patientQueryKeys.detail(patient.id), exact: true });
      await queryClient.invalidateQueries({ queryKey: patientQueryKeys.lists });
    },
  });
}

type BootstrapState =
  | { phase: "loading" }
  | { phase: "error"; error: unknown }
  | { phase: "ready"; resource: VersionedPatientResource };

/** One fresh entry request; subsequent comparisons are explicit user actions. */
export function usePatientEditBootstrap(patientId: number) {
  const client = useQueryClient();
  const [state, setState] = useState<BootstrapState>({ phase: "loading" });
  const loadFresh = useCallback(() => client.fetchQuery({
    queryKey: patientQueryKeys.detail(patientId),
    queryFn: ({ signal }) => getPatient(patientId, signal),
    staleTime: 0,
    retry: false,
  }), [client, patientId]);

  useEffect(() => {
    let active = true;
    void loadFresh().then(
      resource => { if (active) setState({ phase: "ready", resource }); },
      (error: unknown) => { if (active) setState({ phase: "error", error }); },
    );
    return () => { active = false; };
  }, [loadFresh]);

  return { state, loadFresh };
}

export function useUpdatePatient(patientId: number) {
  const client = useQueryClient();
  return useMutation({
    mutationFn: ({ values, etag }: { values: PatientUpdateInput; etag: string }) =>
      updatePatient(patientId, values, etag),
    retry: false,
    onSuccess: async resource => {
      client.setQueryData(patientQueryKeys.detail(patientId), resource);
      await client.invalidateQueries({ queryKey: patientQueryKeys.lists });
    },
  });
}
