import { describe, expect, it, vi } from "vitest";

import { apiRequest, parseRetryAfter } from "./client";

describe("Retry-After", () => {
  it("accepts bounded delta seconds and future HTTP dates", () => {
    expect(parseRetryAfter("30")).toBe(30);
    expect(parseRetryAfter("0")).toBe(0);
    expect(parseRetryAfter("Sat, 05 Sep 2026 12:00:30 GMT", Date.parse("2026-09-05T12:00:00Z"))).toBe(30);
  });

  it.each([null, "-1", "NaN", "Infinity", "1.5", "86401", "999999999999999", "javascript:evil", "Sat, invalid"])("ignores unsafe value %s", (value) => {
    expect(parseRetryAfter(value)).toBeUndefined();
  });

  it("exposes only the parsed header on a typed 429 error", async () => {
    vi.stubGlobal("fetch", vi.fn<typeof fetch>().mockResolvedValue(new Response(
      JSON.stringify({ error: { code: "rate_limited", message: "safe", details: {} } }),
      { status: 429, headers: { "Retry-After": "17", "Content-Type": "application/json" } },
    )));
    await expect(apiRequest("/auth/session/")).rejects.toMatchObject({ status: 429, code: "rate_limited", retryAfterSeconds: 17 });
  });
});
