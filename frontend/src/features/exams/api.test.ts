import { describe, expect, it, vi } from "vitest";

import { jsonResponse, syntheticExamDetail, syntheticExamPage } from "../../test/fixtures";
import { getExam, getExamReportFile, getExams, getSampleImage } from "./api";

function requestUrl(input: RequestInfo | URL): string {
  if (typeof input === "string") return input;
  if (input instanceof URL) return input.href;
  return input.url;
}

describe("exam API adapter", () => {
  it("sends only the supported list parameters", async () => {
    const fetchMock = vi.fn<typeof fetch>().mockResolvedValue(
      jsonResponse(syntheticExamPage()),
    );
    vi.stubGlobal("fetch", fetchMock);

    const result = await getExams({
      page: 3,
      search: "Paciente Sintético",
      ordering: "date_updated",
    });

    const url = new URL(requestUrl(fetchMock.mock.calls[0]![0]), "https://example.invalid");
    expect(url.pathname).toBe("/api/v1/exams/");
    expect(Object.fromEntries(url.searchParams)).toEqual({
      page: "3",
      ordering: "date_updated",
      search: "Paciente Sintético",
    });
    expect(result).toEqual(syntheticExamPage());
  });

  it("omits a blank search parameter", async () => {
    const fetchMock = vi.fn<typeof fetch>().mockResolvedValue(
      jsonResponse(syntheticExamPage()),
    );
    vi.stubGlobal("fetch", fetchMock);

    await getExams({ page: 1, search: "", ordering: "-date_exam" });

    const url = new URL(requestUrl(fetchMock.mock.calls[0]![0]), "https://example.invalid");
    expect(url.searchParams.has("search")).toBe(false);
  });

  it("requests an exam detail from its tenant-scoped endpoint", async () => {
    const fetchMock = vi.fn<typeof fetch>().mockResolvedValue(
      jsonResponse(syntheticExamDetail),
    );
    vi.stubGlobal("fetch", fetchMock);

    const result = await getExam(73);

    expect(requestUrl(fetchMock.mock.calls[0]![0])).toBe("/api/v1/exams/73/");
    expect(result).toEqual(syntheticExamDetail);
  });

  it("requests Sample bytes using only the nested domain identifiers", async () => {
    const fetchMock = vi.fn<typeof fetch>().mockResolvedValue(
      new Response(new Blob(["synthetic"], { type: "image/jpeg" }), {
        headers: { "Content-Type": "image/jpeg" },
      }),
    );
    vi.stubGlobal("fetch", fetchMock);

    await getSampleImage(73, 91);

    expect(requestUrl(fetchMock.mock.calls[0]![0])).toBe(
      "/api/v1/exams/73/samples/91/image/",
    );
    expect(requestUrl(fetchMock.mock.calls[0]![0])).not.toContain("/media/");
  });

  it("rejects invalid resource identifiers before constructing a request", () => {
    const fetchMock = vi.fn<typeof fetch>();
    vi.stubGlobal("fetch", fetchMock);

    expect(() => getSampleImage(73, -1)).toThrow(TypeError);
    expect(fetchMock).not.toHaveBeenCalled();
  });

  it("requests an existing report with GET and the PDF allowlist", async () => {
    const fetchMock = vi.fn<typeof fetch>().mockResolvedValue(
      new Response(new Blob(["synthetic-pdf"], { type: "application/pdf" }), {
        headers: { "Content-Type": "application/pdf" },
      }),
    );
    vi.stubGlobal("fetch", fetchMock);

    const result = await getExamReportFile(73);

    expect(result.type).toBe("application/pdf");
    expect(requestUrl(fetchMock.mock.calls[0]![0])).toBe(
      "/api/v1/exams/73/report/file/",
    );
    expect(fetchMock.mock.calls[0]![1]?.method ?? "GET").toBe("GET");
    expect(fetchMock.mock.calls[0]![1]?.credentials).toBe("same-origin");
    expect(new Headers(fetchMock.mock.calls[0]![1]?.headers).get("Accept")).toBe(
      "application/pdf",
    );
  });

  it("rejects an invalid report Exam id before constructing a request", () => {
    const fetchMock = vi.fn<typeof fetch>();
    vi.stubGlobal("fetch", fetchMock);

    expect(() => getExamReportFile(0)).toThrow(TypeError);
    expect(fetchMock).not.toHaveBeenCalled();
  });
});
