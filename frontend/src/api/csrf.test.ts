import { describe, expect, it, vi } from "vitest";

import { csrfRequestHeaders, fetchCsrfToken } from "./csrf";
import { jsonResponse } from "../test/fixtures";

describe("CSRF bootstrap", () => {
  it("gets the masked token from the versioned endpoint", async () => {
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValue(jsonResponse({ csrf_token: "synthetic-csrf-token" }));
    vi.stubGlobal("fetch", fetchMock);

    await expect(fetchCsrfToken()).resolves.toBe("synthetic-csrf-token");
    expect(fetchMock.mock.calls[0]?.[0]).toBe("/api/v1/auth/csrf/");
  });

  it("creates an ephemeral mutation header without web storage", async () => {
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValue(jsonResponse({ csrf_token: "synthetic-csrf-token" })),
    );
    await expect(csrfRequestHeaders()).resolves.toEqual({
      "X-CSRFToken": "synthetic-csrf-token",
    });
    expect(localStorage.length).toBe(0);
    expect(sessionStorage.length).toBe(0);
  });
});
