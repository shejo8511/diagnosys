import { screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import type { QueryClient } from "@tanstack/react-query";
import { Route, Routes } from "react-router";
import { describe, expect, it, vi } from "vitest";

import { jsonResponse, syntheticExamDetail } from "../../test/fixtures";
import { createTestQueryClient, renderWithClient } from "../../test/render";
import { ExamDetailPage } from "./ExamDetailPage";

function renderDetail(client?: QueryClient) {
  return renderWithClient(
    <Routes>
      <Route path="/exams/:examId" element={<ExamDetailPage />} />
    </Routes>,
    { initialEntries: ["/exams/73"], client },
  );
}

function pdfResponse(): Response {
  return new Response(new Blob(["phase8e-synthetic-pdf"], { type: "application/pdf" }), {
    headers: { "Content-Type": "application/pdf" },
  });
}

function jpegResponse(): Response {
  return new Response(new Blob(["phase8d-synthetic-jpeg"], { type: "image/jpeg" }), {
    headers: { "Content-Type": "image/jpeg" },
  });
}

function requestUrl(input: RequestInfo | URL): string {
  if (typeof input === "string") return input;
  if (input instanceof URL) return input.href;
  return input.url;
}

describe("Exam Detail report integration", () => {
  it("fetches and displays only an existing report after explicit interaction", async () => {
    const user = userEvent.setup();
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
      .mockResolvedValueOnce(pdfResponse());
    vi.stubGlobal("fetch", fetchMock);
    const createObjectUrl = vi
      .spyOn(URL, "createObjectURL")
      .mockReturnValue("blob:phase8e-report");
    const revokeObjectUrl = vi.spyOn(URL, "revokeObjectURL");
    const rendered = renderDetail();

    const viewReport = await screen.findByRole("button", { name: "Ver informe" });
    expect(fetchMock).toHaveBeenCalledOnce();
    expect(screen.queryByTitle("Informe clínico del examen")).toBeNull();
    await user.click(viewReport);

    const dialog = await screen.findByRole("dialog", { name: "Informe clínico" });
    const frame = await screen.findByTitle("Informe clínico del examen");
    await waitFor(() => expect(frame.getAttribute("src")).toBe("blob:phase8e-report"));
    expect(dialog.getAttribute("aria-modal")).toBe("false");
    expect(createObjectUrl).toHaveBeenCalledOnce();
    expect(requestUrl(fetchMock.mock.calls[1]![0])).toBe(
      "/api/v1/exams/73/report/file/",
    );
    expect(fetchMock.mock.calls[1]![1]?.method ?? "GET").toBe("GET");
    expect(requestUrl(fetchMock.mock.calls[1]![0])).not.toContain("0000000041");
    expect(requestUrl(fetchMock.mock.calls[1]![0])).not.toContain("Paciente");
    const requestedUrls = fetchMock.mock.calls.map((call) => requestUrl(call[0]));
    expect(requestedUrls).not.toContain("/api/v1/exams/73/report/");
    expect(requestedUrls).not.toContain("/api/v1/exams/73/report-state/");
    expect(requestedUrls).not.toContain("/api/v1/exams/73/capture/");

    const close = screen.getByRole("button", { name: "Cerrar informe" });
    expect(document.activeElement).toBe(close);
    await user.click(close);
    expect(screen.queryByRole("dialog", { name: "Informe clínico" })).toBeNull();
    expect(revokeObjectUrl).toHaveBeenCalledWith("blob:phase8e-report");
    expect(document.activeElement).toBe(viewReport);
    await waitFor(() =>
      expect(
        rendered.client.getQueryData(["exams", "report-file", 73]),
      ).toBeUndefined(),
    );
  });

  it("shows a dedicated loading state while the requested report is pending", async () => {
    const user = userEvent.setup();
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
        .mockImplementationOnce(() => new Promise<Response>(() => undefined)),
    );
    renderDetail();

    await user.click(await screen.findByRole("button", { name: "Ver informe" }));

    expect(screen.getByRole("status").textContent).toContain("Cargando informe");
  });

  it.each([
    [403, "permission_denied"],
    [404, "not_found"],
  ])("renders a neutral report state for HTTP %s", async (status, code) => {
    const user = userEvent.setup();
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
        .mockResolvedValueOnce(
          jsonResponse({ error: { code, message: "private report ownership" } }, status),
        ),
    );
    renderDetail();

    await user.click(await screen.findByRole("button", { name: "Ver informe" }));

    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("Informe no disponible");
    expect(alert.textContent).not.toContain("ownership");
    expect(screen.queryByTitle("Informe clínico del examen")).toBeNull();
    expect(screen.queryByRole("button", { name: "Reintentar informe" })).toBeNull();
  });

  it("handles a report network error without exposing its cause", async () => {
    const user = userEvent.setup();
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
        .mockRejectedValueOnce(new TypeError("private report host")),
    );
    renderDetail();

    await user.click(await screen.findByRole("button", { name: "Ver informe" }));

    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("No se pudo conectar");
    expect(alert.textContent).not.toContain("private report host");
    expect(screen.getByRole("button", { name: "Reintentar informe" })).toBeTruthy();
  });

  it("handles a report server error without automatic retry", async () => {
    const user = userEvent.setup();
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
      .mockResolvedValueOnce(
        jsonResponse(
          { error: { code: "server_error", message: "private report trace" } },
          500,
        ),
      );
    vi.stubGlobal("fetch", fetchMock);
    renderDetail();

    await user.click(await screen.findByRole("button", { name: "Ver informe" }));

    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("temporalmente");
    expect(alert.textContent).not.toContain("private report trace");
    expect(fetchMock).toHaveBeenCalledTimes(2);
  });

  it("rejects an unexpected successful report Content-Type", async () => {
    const user = userEvent.setup();
    const createObjectUrl = vi.spyOn(URL, "createObjectURL");
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
        .mockResolvedValueOnce(
          new Response("internal-path=/private/report", {
            headers: { "Content-Type": "text/html" },
          }),
        ),
    );
    renderDetail();

    await user.click(await screen.findByRole("button", { name: "Ver informe" }));

    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("forma segura");
    expect(alert.textContent).not.toContain("internal-path");
    expect(screen.queryByTitle("Informe clínico del examen")).toBeNull();
    expect(createObjectUrl).not.toHaveBeenCalled();
  });

  it("reuses the one-shot session-expiry behavior for reports", async () => {
    const user = userEvent.setup();
    const onAuthenticationRequired = vi.fn();
    const client = createTestQueryClient(onAuthenticationRequired);
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
        .mockResolvedValueOnce(
          jsonResponse(
            {
              error: {
                code: "authentication_required",
                message: "Authentication credentials were not provided.",
              },
            },
            403,
          ),
        ),
    );
    renderDetail(client);

    await user.click(await screen.findByRole("button", { name: "Ver informe" }));

    await waitFor(() => expect(onAuthenticationRequired).toHaveBeenCalledOnce());
    expect((await screen.findByRole("alert")).textContent).toContain("sesión");
  });

  it("revokes the report object URL when Exam Detail unmounts", async () => {
    const user = userEvent.setup();
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
        .mockResolvedValueOnce(pdfResponse()),
    );
    vi.spyOn(URL, "createObjectURL").mockReturnValue("blob:unmount-report");
    const revokeObjectUrl = vi.spyOn(URL, "revokeObjectURL");
    const result = renderDetail();
    await user.click(await screen.findByRole("button", { name: "Ver informe" }));
    await waitFor(() =>
      expect(screen.getByTitle("Informe clínico del examen").getAttribute("src")).toBe(
        "blob:unmount-report",
      ),
    );

    result.unmount();

    expect(revokeObjectUrl).toHaveBeenCalledWith("blob:unmount-report");
  });

  it("closes the report viewer with Escape and returns focus", async () => {
    const user = userEvent.setup();
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
        .mockImplementationOnce(() => new Promise<Response>(() => undefined)),
    );
    renderDetail();
    const viewReport = await screen.findByRole("button", { name: "Ver informe" });
    await user.click(viewReport);

    await user.keyboard("{Escape}");

    expect(screen.queryByRole("dialog", { name: "Informe clínico" })).toBeNull();
    expect(document.activeElement).toBe(viewReport);
  });

  it("releases an open Sample image before displaying the report", async () => {
    const user = userEvent.setup();
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
      .mockResolvedValueOnce(jpegResponse())
      .mockResolvedValueOnce(pdfResponse());
    vi.stubGlobal("fetch", fetchMock);
    vi.spyOn(URL, "createObjectURL")
      .mockReturnValueOnce("blob:phase8d-image")
      .mockReturnValueOnce("blob:phase8e-report");
    const revokeObjectUrl = vi.spyOn(URL, "revokeObjectURL");
    renderDetail();

    await user.click(await screen.findByRole("button", { name: "Ver imagen" }));
    await waitFor(() =>
      expect(screen.getByRole("img").getAttribute("src")).toBe("blob:phase8d-image"),
    );
    await user.click(screen.getByRole("button", { name: "Ver informe" }));
    await waitFor(() =>
      expect(screen.getByTitle("Informe clínico del examen").getAttribute("src")).toBe(
        "blob:phase8e-report",
      ),
    );

    expect(screen.queryByRole("img")).toBeNull();
    expect(revokeObjectUrl).toHaveBeenCalledWith("blob:phase8d-image");
    expect(requestUrl(fetchMock.mock.calls[1]![0])).toBe(
      "/api/v1/exams/73/samples/91/image/",
    );
    expect(requestUrl(fetchMock.mock.calls[2]![0])).toBe(
      "/api/v1/exams/73/report/file/",
    );
  });
});
