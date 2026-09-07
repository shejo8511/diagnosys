import { describe, expect, it, vi } from "vitest";

import { jsonResponse, syntheticPatient } from "../../test/fixtures";
import { createPatient } from "./api";
import type { PatientCreateInput } from "./types";

const input: PatientCreateInput = {
  identification: "P8C000001",
  full_name: "Paciente Sintético de Escritura",
  birthday: "2000-03-04",
};

describe("Patient create API adapter", () => {
  it("bootstraps CSRF and sends the exact authorized JSON payload", async () => {
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
      .mockResolvedValueOnce(jsonResponse(syntheticPatient, 201));
    vi.stubGlobal("fetch", fetchMock);

    await expect(createPatient(input)).resolves.toEqual(syntheticPatient);

    expect(fetchMock).toHaveBeenCalledTimes(2);
    expect(fetchMock.mock.calls[0]?.[0]).toBe("/api/v1/auth/csrf/");
    const [url, request] = fetchMock.mock.calls[1]!;
    const headers = new Headers(request?.headers);
    expect(url).toBe("/api/v1/patients/");
    expect(request?.method).toBe("POST");
    expect(request?.credentials).toBe("same-origin");
    expect(headers.get("Content-Type")).toBe("application/json");
    expect(headers.get("X-CSRFToken")).toBe("synthetic-csrf");
    expect(typeof request?.body).toBe("string");
    if (typeof request?.body !== "string") throw new TypeError("Expected JSON body.");
    expect(JSON.parse(request.body)).toEqual(input);
    expect(request.body).not.toMatch(/company|company_id|user|age|enabled/);
  });

  it("returns the server-resolved Patient for get-or-create status 200", async () => {
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
        .mockResolvedValueOnce(jsonResponse(syntheticPatient, 200)),
    );

    await expect(createPatient(input)).resolves.toEqual(syntheticPatient);
  });

  it("does not initiate the write when CSRF bootstrap fails", async () => {
    const fetchMock = vi.fn<typeof fetch>().mockRejectedValue(
      new TypeError("synthetic CSRF transport failure"),
    );
    vi.stubGlobal("fetch", fetchMock);

    await expect(createPatient(input)).rejects.toMatchObject({
      status: 0,
      code: "network_error",
    });
    expect(fetchMock).toHaveBeenCalledOnce();
  });
});
