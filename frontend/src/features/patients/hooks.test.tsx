import { QueryClientProvider } from "@tanstack/react-query";
import { act, renderHook, waitFor } from "@testing-library/react";
import type { PropsWithChildren } from "react";
import { describe, expect, it, vi } from "vitest";

import {
  jsonResponse,
  syntheticPatient,
  syntheticPatientPage,
} from "../../test/fixtures";
import { createTestQueryClient } from "../../test/render";
import { patientQueryKeys, useCreatePatient } from "./hooks";
import type { PatientCreateInput } from "./types";

const input: PatientCreateInput = {
  identification: "P8C000001",
  full_name: "Paciente Sintético de Escritura",
  birthday: "2000-03-04",
};

describe("useCreatePatient", () => {
  it("does not retry an ambiguous failed write", async () => {
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
      .mockRejectedValueOnce(new TypeError("synthetic post timeout"));
    vi.stubGlobal("fetch", fetchMock);
    const client = createTestQueryClient();
    const wrapper = ({ children }: PropsWithChildren) => (
      <QueryClientProvider client={client}>{children}</QueryClientProvider>
    );
    const { result } = renderHook(() => useCreatePatient(), { wrapper });

    await act(async () => {
      await expect(result.current.mutateAsync(input)).rejects.toMatchObject({
        status: 0,
        code: "network_error",
      });
    });

    await waitFor(() => expect(fetchMock).toHaveBeenCalledTimes(2));
  });

  it("invalidates only Patient lists and seeds confirmed detail data", async () => {
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
        .mockResolvedValueOnce(jsonResponse(syntheticPatient, 201)),
    );
    const client = createTestQueryClient();
    const listKey = patientQueryKeys.list({ page: 1 });
    const examKey = ["exams", "detail", 73] as const;
    client.setQueryData(listKey, syntheticPatientPage());
    client.setQueryData(examKey, { id: 73 });
    const clear = vi.spyOn(client, "clear");
    const wrapper = ({ children }: PropsWithChildren) => (
      <QueryClientProvider client={client}>{children}</QueryClientProvider>
    );
    const { result } = renderHook(() => useCreatePatient(), { wrapper });

    await act(async () => {
      await result.current.mutateAsync(input);
    });

    expect(client.getQueryState(listKey)?.isInvalidated).toBe(true);
    expect(client.getQueryData(patientQueryKeys.detail(syntheticPatient.id))).toEqual(
      syntheticPatient,
    );
    expect(client.getQueryData(examKey)).toEqual({ id: 73 });
    expect(client.getQueryState(examKey)?.isInvalidated).toBe(false);
    expect(clear).not.toHaveBeenCalled();
  });
});
