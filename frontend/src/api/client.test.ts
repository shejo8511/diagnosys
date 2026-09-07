import { describe, expect, it, vi } from "vitest";

import {
  ApiError,
  apiBlobRequest,
  apiRequest,
  apiUrl,
  userFacingError,
} from "./client";
import { jsonResponse } from "../test/fixtures";

describe("API client", () => {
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
