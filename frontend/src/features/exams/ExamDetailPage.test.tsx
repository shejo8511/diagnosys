import { screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import type { QueryClient } from "@tanstack/react-query";
import { Route, Routes } from "react-router";
import { describe, expect, it, vi } from "vitest";

import {
  jsonResponse,
  syntheticExamDetail,
  syntheticExamSample,
} from "../../test/fixtures";
import { createTestQueryClient, renderWithClient } from "../../test/render";
import { ExamDetailPage } from "./ExamDetailPage";

function renderDetail(path = "/exams/73", client?: QueryClient) {
  return renderWithClient(
    <Routes>
      <Route path="/exams/:examId" element={<ExamDetailPage />} />
    </Routes>,
    { initialEntries: [path], client },
  );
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

describe("ExamDetailPage", () => {
  it("renders an accessible loading state", () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>(() => new Promise<Response>(() => undefined)),
    );
    renderDetail();
    expect(screen.getByRole("status").textContent).toContain(
      "Cargando detalle del examen",
    );
  });

  it("renders read-only clinical and sample metadata with safe links", async () => {
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValue(jsonResponse(syntheticExamDetail));
    vi.stubGlobal("fetch", fetchMock);
    renderDetail();

    expect((await screen.findByRole("heading", { level: 1 })).textContent).toBe(
      "Estudio Sintético",
    );
    expect(screen.getByText("Diagnóstico general ficticio.").textContent).toBe(
      "Diagnóstico general ficticio.",
    );
    expect(screen.getByText("Muestra sintética A").textContent).toBe(
      "Muestra sintética A",
    );
    expect(screen.getByText("Hallazgo ficticio de prueba.").textContent).toBe(
      "Hallazgo ficticio de prueba.",
    );
    expect(
      screen.getByRole("link", { name: "Paciente Sintético Uno" }).getAttribute("href"),
    ).toBe("/patients/41");
    expect(
      screen
        .getByRole("link", { name: "Abrir examen en el sistema clásico" })
        .getAttribute("href"),
    ).toBe("/exam/stream/detailExams/73/");
    expect(screen.queryByRole("img")).toBeNull();
    expect(screen.getByRole("button", { name: "Ver imagen" })).toBeTruthy();
    expect(screen.getByRole("button", { name: "Ver informe" })).toBeTruthy();
    expect(screen.queryByTitle("Informe clínico del examen")).toBeNull();
    expect(fetchMock).toHaveBeenCalledOnce();
    expect(
      screen.queryByRole("button", { name: /capturar|editar|generar informe/i }),
    ).toBeNull();
  });

  it("fetches and renders an authorized image only after explicit interaction", async () => {
    const user = userEvent.setup();
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
      .mockResolvedValueOnce(jpegResponse());
    vi.stubGlobal("fetch", fetchMock);
    const createObjectUrl = vi
      .spyOn(URL, "createObjectURL")
      .mockReturnValue("blob:phase8d-sample");
    const revokeObjectUrl = vi.spyOn(URL, "revokeObjectURL");
    const rendered = renderDetail();

    const viewImage = await screen.findByRole("button", { name: "Ver imagen" });
    expect(fetchMock).toHaveBeenCalledOnce();
    await user.click(viewImage);

    const dialog = await screen.findByRole("dialog", {
      name: "Imagen clínica de la muestra",
    });
    const image = await screen.findByRole("img", { name: "Muestra del examen" });
    await waitFor(() => expect(image.getAttribute("src")).toBe("blob:phase8d-sample"));
    expect(dialog.getAttribute("aria-modal")).toBe("false");
    expect(createObjectUrl).toHaveBeenCalledOnce();
    expect(requestUrl(fetchMock.mock.calls[1]![0])).toBe(
      "/api/v1/exams/73/samples/91/image/",
    );
    expect(requestUrl(fetchMock.mock.calls[1]![0])).not.toContain("0000000041");
    expect(requestUrl(fetchMock.mock.calls[1]![0])).not.toContain("Paciente");

    const close = screen.getByRole("button", { name: "Cerrar imagen" });
    expect(document.activeElement).toBe(close);
    await user.click(close);
    expect(screen.queryByRole("dialog")).toBeNull();
    expect(revokeObjectUrl).toHaveBeenCalledWith("blob:phase8d-sample");
    expect(document.activeElement).toBe(viewImage);
    await waitFor(() =>
      expect(
        rendered.client.getQueryData(["exams", "sample-image", 73, 91]),
      ).toBeUndefined(),
    );
  });

  it("shows a dedicated loading state while the on-demand image is pending", async () => {
    const user = userEvent.setup();
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
        .mockImplementationOnce(() => new Promise<Response>(() => undefined)),
    );
    renderDetail();

    await user.click(await screen.findByRole("button", { name: "Ver imagen" }));

    expect(screen.getByRole("status").textContent).toContain("Cargando imagen");
  });

  it.each([
    [403, "permission_denied"],
    [404, "not_found"],
  ])("renders a neutral unavailable state for HTTP %s", async (status, code) => {
    const user = userEvent.setup();
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
        .mockResolvedValueOnce(
          jsonResponse({ error: { code, message: "private ownership detail" } }, status),
        ),
    );
    renderDetail();

    await user.click(await screen.findByRole("button", { name: "Ver imagen" }));

    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("Imagen no disponible");
    expect(alert.textContent).not.toContain("ownership");
    expect(screen.queryByRole("img")).toBeNull();
    expect(screen.queryByRole("button", { name: "Reintentar imagen" })).toBeNull();
  });

  it("handles a media network error without exposing its cause", async () => {
    const user = userEvent.setup();
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
        .mockRejectedValueOnce(new TypeError("private media host")),
    );
    renderDetail();

    await user.click(await screen.findByRole("button", { name: "Ver imagen" }));

    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("No se pudo conectar");
    expect(alert.textContent).not.toContain("private media host");
    expect(screen.getByRole("button", { name: "Reintentar imagen" })).toBeTruthy();
  });

  it("handles a media server error without an automatic retry", async () => {
    const user = userEvent.setup();
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
      .mockResolvedValueOnce(
        jsonResponse(
          { error: { code: "server_error", message: "private media trace" } },
          500,
        ),
      );
    vi.stubGlobal("fetch", fetchMock);
    renderDetail();

    await user.click(await screen.findByRole("button", { name: "Ver imagen" }));

    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("temporalmente");
    expect(alert.textContent).not.toContain("private media trace");
    expect(fetchMock).toHaveBeenCalledTimes(2);
  });

  it("rejects an unexpected successful Content-Type before image rendering", async () => {
    const user = userEvent.setup();
    const createObjectUrl = vi.spyOn(URL, "createObjectURL");
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
        .mockResolvedValueOnce(
          new Response("internal-path=/private/sample", {
            headers: { "Content-Type": "text/plain" },
          }),
        ),
    );
    renderDetail();

    await user.click(await screen.findByRole("button", { name: "Ver imagen" }));

    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("forma segura");
    expect(alert.textContent).not.toContain("internal-path");
    expect(screen.queryByRole("img")).toBeNull();
    expect(createObjectUrl).not.toHaveBeenCalled();
  });

  it("reuses the one-shot session-expiry behavior for media", async () => {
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
    renderDetail("/exams/73", client);

    await user.click(await screen.findByRole("button", { name: "Ver imagen" }));

    await waitFor(() => expect(onAuthenticationRequired).toHaveBeenCalledOnce());
    expect((await screen.findByRole("alert")).textContent).toContain("sesión");
  });

  it("keeps nested identifiers aligned when the selected Sample changes", async () => {
    const user = userEvent.setup();
    const detailWithTwoSamples = {
      ...syntheticExamDetail,
      samples: [
        syntheticExamSample,
        { ...syntheticExamSample, id: 92, name: "Muestra sintética B" },
      ],
    };
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse(detailWithTwoSamples))
      .mockResolvedValueOnce(jpegResponse())
      .mockResolvedValueOnce(jpegResponse());
    vi.stubGlobal("fetch", fetchMock);
    vi.spyOn(URL, "createObjectURL")
      .mockReturnValueOnce("blob:sample-91")
      .mockReturnValueOnce("blob:sample-92");
    const revokeObjectUrl = vi.spyOn(URL, "revokeObjectURL");
    renderDetail();

    const actions = await screen.findAllByRole("button", { name: "Ver imagen" });
    await user.click(actions[0]!);
    await waitFor(() => expect(screen.getByRole("img").getAttribute("src")).toBe("blob:sample-91"));
    await user.click(actions[1]!);
    await waitFor(() => expect(screen.getByRole("img").getAttribute("src")).toBe("blob:sample-92"));

    expect(requestUrl(fetchMock.mock.calls[1]![0])).toBe(
      "/api/v1/exams/73/samples/91/image/",
    );
    expect(requestUrl(fetchMock.mock.calls[2]![0])).toBe(
      "/api/v1/exams/73/samples/92/image/",
    );
    expect(revokeObjectUrl).toHaveBeenCalledWith("blob:sample-91");
  });

  it("revokes the object URL when Exam Detail unmounts", async () => {
    const user = userEvent.setup();
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
        .mockResolvedValueOnce(jpegResponse()),
    );
    vi.spyOn(URL, "createObjectURL").mockReturnValue("blob:unmount-sample");
    const revokeObjectUrl = vi.spyOn(URL, "revokeObjectURL");
    const result = renderDetail();
    await user.click(await screen.findByRole("button", { name: "Ver imagen" }));
    await waitFor(() => expect(screen.getByRole("img").getAttribute("src")).toBe("blob:unmount-sample"));

    result.unmount();

    expect(revokeObjectUrl).toHaveBeenCalledWith("blob:unmount-sample");
  });

  it("closes the viewer with Escape and returns focus", async () => {
    const user = userEvent.setup();
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse(syntheticExamDetail))
        .mockImplementationOnce(() => new Promise<Response>(() => undefined)),
    );
    renderDetail();
    const viewImage = await screen.findByRole("button", { name: "Ver imagen" });
    await user.click(viewImage);

    await user.keyboard("{Escape}");

    expect(screen.queryByRole("dialog")).toBeNull();
    expect(document.activeElement).toBe(viewImage);
  });

  it("renders a non-enumerating 404 state", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(
        jsonResponse({ error: { code: "not_found", message: "Not found." } }, 404),
      ),
    );
    renderDetail();
    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("Examen no disponible");
    expect(alert.textContent).not.toContain("empresa");
  });

  it("renders a sanitized network-error state", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockRejectedValue(new TypeError("private host detail")),
    );
    renderDetail();
    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("No se pudo conectar");
    expect(alert.textContent).not.toContain("private host detail");
  });

  it("renders a sanitized server-error state", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(
        jsonResponse(
          { error: { code: "server_error", message: "private backend trace" } },
          500,
        ),
      ),
    );
    renderDetail();
    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("temporalmente");
    expect(alert.textContent).not.toContain("private backend trace");
  });

  it("rejects malformed route identifiers without an API call", () => {
    const fetchMock = vi.fn<typeof fetch>();
    vi.stubGlobal("fetch", fetchMock);
    renderDetail("/exams/not-a-number");
    expect(screen.getByRole("alert").textContent).toContain("identificador");
    expect(fetchMock).not.toHaveBeenCalled();
  });
});
