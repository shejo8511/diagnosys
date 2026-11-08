import { describe, expect, it, vi } from "vitest";

import {
  ApiError,
  apiBlobRequest,
  apiRequest,
  apiRequestWithMetadata,
  requireStrongEtag,
  apiUrl,
  userFacingError,
} from "./client";
import { jsonResponse } from "../test/fixtures";

describe("API client", () => {
  it("returns typed JSON with case-insensitive allowlisted metadata only", async () => {
    vi.stubGlobal("fetch", vi.fn<typeof fetch>().mockResolvedValue(jsonResponse({ ok: true }, 200, {
      etag: '"opaque,/token"', "retry-after": "12", "x-request-id": "synthetic-request-id",
      "set-cookie": "not-exposed", "x-internal-debug": "not-exposed",
    })));
    const result = await apiRequestWithMetadata<{ ok: boolean }>("/patients/41/");
    expect(result.data).toEqual({ ok: true });
    expect(requireStrongEtag(result.headers)).toBe('"opaque,/token"');
    expect(result.headers.get("ETAG")).toBe('"opaque,/token"');
    expect(result.headers.get("Retry-After")).toBe("12");
    expect(result.headers.get("Set-Cookie")).toBeNull();
    expect(result.headers.get("X-Internal-Debug")).toBeNull();
  });

  it.each([null, "", '""', 'W/"opaque"', "unquoted", '"one", "two"', '*', '"a"b"'])(
    "rejects missing or malformed strong ETag case %s", value => {
      const headers = new Headers();
      if (value !== null) headers.set("ETag", value);
      expect(() => requireStrongEtag(headers)).toThrow(ApiError);
    });

  it.each([[409, "patient_identification_conflict"], [412, "precondition_failed"], [428, "precondition_required"], [429, "rate_limited"]] as const)(
    "preserves safe error metadata for status %s", async (status, code) => {
      vi.stubGlobal("fetch", vi.fn<typeof fetch>().mockResolvedValue(jsonResponse(
        { error: { code, message: "Approved envelope." } }, status,
        { "Retry-After": "17", "X-Request-ID": "synthetic-request", "Set-Cookie": "not-exposed" },
      )));
      let captured: unknown;
      try { await apiRequest("/patients/41/"); } catch (error) { captured = error; }
      expect(captured).toBeInstanceOf(ApiError);
      const error = captured as ApiError;
      expect(error.status).toBe(status);
      expect(error.code).toBe(code);
      expect(error.headers.get("retry-after")).toBe("17");
      expect(error.headers.get("set-cookie")).toBeNull();
      expect(error.requestId).toBe("synthetic-request");
      expect(error.retryAfterSeconds).toBe(status === 429 ? 17 : undefined);
    });

  it("builds only versioned local API URLs", () => {
    expect(apiUrl("/patients/")).toBe("/api/v1/patients/");
    expect(() => apiUrl("https://example.invalid/patients")).toThrow(TypeError);
    expect(() => apiUrl("//example.invalid/patients")).toThrow(TypeError);
  });

  it("uses same-origin credentials and JSON accept headers", async () => {
    const fetchMock = vi.fn<typeof fetch>();
    fetchMock.mockResolvedValue(jsonResponse({ ok: true }));
    vi.stubGlobal("fetch", fetchMock);

    await apiRequest<{ ok: boolean }>("/users/current/");

    expect(fetchMock).toHaveBeenCalledOnce();
    const call = fetchMock.mock.calls[0];
    expect(call?.[0]).toBe("/api/v1/users/current/");
    expect(call?.[1]?.credentials).toBe("same-origin");
    expect(new Headers(call?.[1]?.headers).get("Accept")).toBe("application/json");
  });

  it("maps the standard API error envelope", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(
        jsonResponse(
          {
            error: {
              code: "validation_error",
              message: "Invalid request.",
              details: { page: ["Invalid page."] },
            },
          },
          400,
        ),
      ),
    );

    await expect(apiRequest("/patients/")).rejects.toMatchObject({
      status: 400,
      code: "validation_error",
      message: "Invalid request.",
    });
  });

  it("does not copy malformed response bodies into errors", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(
        new Response("internal-path=/private/clinical.txt", { status: 500 }),
      ),
    );

    let captured: unknown;
    try {
      await apiRequest("/patients/");
    } catch (error) {
      captured = error;
    }
    expect(captured).toBeInstanceOf(ApiError);
    expect(String(captured)).not.toContain("/private/clinical.txt");
    expect(userFacingError(captured)).toBe(
      "El servicio no está disponible temporalmente.",
    );
  });

  it("maps transport failures without exposing the cause", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockRejectedValue(new TypeError("synthetic offline")),
    );

    await expect(apiRequest("/patients/")).rejects.toMatchObject({
      status: 0,
      code: "network_error",
    });
  });

  it("rejects a successful non-JSON response", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(new Response("not-json")),
    );
    await expect(apiRequest("/patients/")).rejects.toMatchObject({
      code: "invalid_response",
    });
  });

  it("loads an allowlisted binary response through the same-origin client", async () => {
    const fetchMock = vi.fn<typeof fetch>().mockResolvedValue(
      new Response(new Blob(["synthetic-jpeg"], { type: "image/jpeg" }), {
        headers: { "Content-Type": "image/jpeg" },
      }),
    );
    vi.stubGlobal("fetch", fetchMock);

    const blob = await apiBlobRequest("/exams/73/samples/91/image/", {
      acceptedContentTypes: ["image/jpeg"],
    });

    expect(blob.type).toBe("image/jpeg");
    expect(fetchMock.mock.calls[0]?.[1]?.credentials).toBe("same-origin");
    expect(new Headers(fetchMock.mock.calls[0]?.[1]?.headers).get("Accept")).toBe(
      "image/jpeg",
    );
  });

  it("rejects an unexpected successful binary Content-Type", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(
        new Response("<html>not an image</html>", {
          headers: { "Content-Type": "text/html; charset=utf-8" },
        }),
      ),
    );

    await expect(
      apiBlobRequest("/exams/73/samples/91/image/", {
        acceptedContentTypes: ["image/jpeg"],
      }),
    ).rejects.toMatchObject({ status: 200, code: "unexpected_content_type" });
  });
});
