import { readFileSync, readdirSync } from "node:fs";
import { join, relative, resolve } from "node:path";
import { describe, expect, it } from "vitest";

const sourceRoot = resolve(import.meta.dirname, "..");

function sourceFiles(directory: string): string[] {
  return readdirSync(directory, { withFileTypes: true }).flatMap((entry) => {
    const path = join(directory, entry.name);
    if (entry.isDirectory()) return sourceFiles(path);
    if (!/\.(ts|tsx)$/.test(entry.name) || entry.name.endsWith(".test.ts") || entry.name.endsWith(".test.tsx")) {
      return [];
    }
    return [path];
  });
}

function contents(path: string): string {
  return readFileSync(path, "utf8");
}

describe("frontend architecture boundaries", () => {
  const files = sourceFiles(sourceRoot);

  it("centralizes raw fetch in the API client", () => {
    const rawFetchUsers = files
      .filter((path) => /\bfetch\s*\(/.test(contents(path)))
      .map((path) => relative(sourceRoot, path));
    expect(rawFetchUsers).toEqual(["api/client.ts"]);
  });

  it("keeps feature components behind feature hooks", () => {
    for (const [feature, names] of [
      ["patients", ["PatientListPage.tsx", "PatientDetailPage.tsx", "PatientCreatePage.tsx", "PatientUpdatePage.tsx"]],
      ["exams", ["ExamListPage.tsx", "ExamDetailPage.tsx"]],
      ["session", ["LoginPage.tsx", "LogoutButton.tsx"]],
    ] as const) {
      for (const name of names) {
        const path = join(sourceRoot, "features", feature, name);
        expect(contents(path)).toContain('from "./hooks"');
        expect(contents(path)).not.toContain('from "./api"');
      }
    }
  });

  it("keeps API modules independent of React components", () => {
    const apiModules = files.filter((path) => path.endsWith("/api.ts") || path.endsWith("/api/client.ts"));
    for (const path of apiModules) {
      expect(contents(path)).not.toMatch(/from ["']react/);
      expect(contents(path)).not.toMatch(/\.tsx["']/);
    }
  });

  it("contains no unsafe HTML, credential storage, sensitive logging, or backend host", () => {
    const productionSource = files.map(contents).join("\n");
    expect(productionSource).not.toContain("dangerouslySetInnerHTML");
    expect(productionSource).not.toContain("localStorage");
    expect(productionSource).not.toContain("sessionStorage");
    expect(productionSource).not.toContain("indexedDB");
    expect(productionSource).not.toContain("CacheStorage");
    expect(productionSource).not.toMatch(/console\.(log|debug)/);
    expect(productionSource).not.toContain("127.0.0.1:8000");
    expect(productionSource).not.toContain("/media/");
    expect(productionSource).not.toContain("image_url");
    expect(productionSource).not.toContain("report_url");
    expect(productionSource).not.toContain("navigator.mediaDevices");
    expect(productionSource).not.toContain("getUserMedia");
    expect(productionSource).not.toContain("/report-state/");
    expect(productionSource).not.toContain("/capture/");
    expect(productionSource).not.toMatch(/\/exams\/\$\{[^}]+\}\/report\/["`]/);
    expect(productionSource).not.toContain("data:application/pdf");
    expect(productionSource).not.toMatch(/<object(?:\s|>|\/)/i);
    expect(productionSource).not.toMatch(/<embed(?:\s|>|\/)/i);
    expect(productionSource).not.toMatch(/from ["'](?:jquery|bootstrap)/);
    expect(contents(join(sourceRoot, "features", "patients", "api.ts"))).not.toContain(
      "company_id",
    );
  });

  it("keeps version tokens opaque and update writes inside the approved adapter", () => {
    const api = contents(join(sourceRoot, "features/patients/api.ts"));
    expect(api).toContain('"If-Match": etag');
    expect(api).toContain('method: "PATCH"');
    expect(api).not.toMatch(/lock_version|If-Match[^\n]*(?:split|parseInt|Number)/);
    expect(api).not.toMatch(/method: ["'](?:PUT|DELETE)["']/);
    expect(files.filter(path => /method: ["']PATCH["']/.test(contents(path)))
      .map(path => relative(sourceRoot, path))).toEqual(["features/patients/api.ts"]);
  });

  it("uses stable router blocking, no optimistic writes or draft persistence", () => {
    const hooks = contents(join(sourceRoot, "features/patients/hooks.ts"));
    const guard = contents(join(sourceRoot, "features/patients/PatientUnsavedChanges.tsx"));
    expect(hooks).not.toContain("onMutate");
    expect(hooks.match(/retry: false/g)?.length).toBe(3);
    expect(guard).toContain("useBlocker");
    expect(guard).not.toMatch(/unstable_|history\.(pushState|replaceState)|window\.confirm/);
    expect(contents(join(sourceRoot, "features/patients/PatientUpdatePage.tsx")))
      .not.toMatch(/URLSearchParams|JSON\.stringify|console\.|sendBeacon/);
  });

  it("introduces no runtime dependency or backend import for Patient Update", () => {
    const manifest = JSON.parse(contents(join(sourceRoot, "../package.json"))) as { dependencies: Record<string, string> };
    expect(Object.keys(manifest.dependencies).sort()).toEqual(["@tanstack/react-query", "react", "react-dom", "react-router"]);
    const patientSource = files.filter(path => path.includes("features/patients/")).map(contents).join("\n");
    expect(patientSource).not.toMatch(/from ["'][^"']*(?:exam_core|diagnosys_api|\.py)["']/);
    expect(patientSource).not.toMatch(/(?:ghp_|github_pat_|AKIA)[A-Za-z0-9_]{16,}/);
  });
});
