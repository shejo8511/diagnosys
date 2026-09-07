import { describe, expect, it, vi } from "vitest";

import { jsonResponse, syntheticUser } from "../../test/fixtures";
import { loginSession, logoutSession } from "./api";

describe("Session API adapters", () => {
  it("sends credentials only in a CSRF-protected same-origin POST", async () => {
    const fetchMock = vi.fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse({ csrf_token: "phase10-csrf" }))
      .mockResolvedValueOnce(jsonResponse(syntheticUser));
    vi.stubGlobal("fetch", fetchMock);
    await loginSession({ username: "synthetic-user", password: "  synthetic-password  " });
    const [path, request] = fetchMock.mock.calls[1]!;
    expect(fetchMock.mock.calls[0]?.[0]).toBe("/api/v1/auth/csrf/");
    expect(path).toBe("/api/v1/auth/session/");
    expect(request?.method).toBe("POST");
    expect(request?.credentials).toBe("same-origin");
    expect(new Headers(request?.headers).get("X-CSRFToken")).toBe("phase10-csrf");
    expect(request?.body).toBe(JSON.stringify({ username: "synthetic-user", password: "  synthetic-password  " }));
  });

  it("uses DELETE and a fresh CSRF bootstrap for logout", async () => {
    const fetchMock = vi.fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse({ csrf_token: "rotated-csrf" }))
      .mockResolvedValueOnce(new Response(null, { status: 204 }));
    vi.stubGlobal("fetch", fetchMock);
    await logoutSession();
    expect(fetchMock.mock.calls[1]?.[0]).toBe("/api/v1/auth/session/");
    expect(fetchMock.mock.calls[1]?.[1]?.method).toBe("DELETE");
    expect(new Headers(fetchMock.mock.calls[1]?.[1]?.headers).get("X-CSRFToken")).toBe("rotated-csrf");
    expect(fetchMock.mock.calls[1]?.[1]?.body).toBeUndefined();
  });

  it("does not send credentials if CSRF bootstrap fails and never replays a login", async () => {
    const fetchMock = vi.fn<typeof fetch>().mockRejectedValue(new TypeError("synthetic offline"));
    vi.stubGlobal("fetch", fetchMock);
    await expect(loginSession({ username: "synthetic", password: "private" })).rejects.toMatchObject({ status: 0 });
    expect(fetchMock).toHaveBeenCalledOnce();
  });
});
