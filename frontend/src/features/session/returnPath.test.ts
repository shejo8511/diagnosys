import { describe, expect, it, vi } from "vitest";

vi.hoisted(() => { vi.stubEnv("BASE_URL", "/app/"); });

import { getSafeReturnPath, reactLoginRoute, routerReturnPath } from "../../shared/config/routes";

describe("React return paths", () => {
  it.each(["/app/patients", "/app/exams/123", "/app/patients/new"])("keeps local route %s", (path) => {
    expect(getSafeReturnPath(path)).toBe(path);
  });

  it.each([
    "https://evil.example", "//evil.example", "javascript:alert(1)", "data:text/html,evil",
    "%68%74%74%70%73%3A%2F%2Fevil.example", "/app/%2e%2e/evil", "/app/../evil",
    "/app/\\evil.example", "\\\\evil.example", "/app/login", "/app/login/",
    "/app/LOGIN", "/application/exams", "/user/home/", "/app/exams\n", undefined,
  ])("rejects an unsafe or looping destination %s", (path) => {
    expect(getSafeReturnPath(path)).toBe("/app/");
  });

  it("drops search/fragment state, normalizes home and yields router destinations", () => {
    expect(getSafeReturnPath("/app/exams/123?search=clinical#private")).toBe("/app/exams/123");
    expect(getSafeReturnPath("/app")).toBe("/app/");
    expect(routerReturnPath("/app/exams/123")).toBe("/exams/123");
    expect(reactLoginRoute("/app/patients?search=clinical")).toBe("/login?returnTo=%2Fapp%2Fpatients");
    expect(reactLoginRoute()).toBe("/login");
  });
});
