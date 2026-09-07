import { screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";

import { jsonResponse, syntheticExamPage } from "../../test/fixtures";
import { renderWithClient } from "../../test/render";
import { ExamListPage } from "./ExamListPage";

function requestUrl(input: RequestInfo | URL): string {
  if (typeof input === "string") return input;
  if (input instanceof URL) return input.href;
  return input.url;
}

describe("ExamListPage", () => {
  it("renders an accessible loading state", () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>(() => new Promise<Response>(() => undefined)),
    );
    renderWithClient(<ExamListPage />);
    expect(screen.getByRole("status").textContent).toContain("Cargando exámenes");
  });

  it("renders the synthetic exam page and detail link", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(jsonResponse(syntheticExamPage())),
    );
    renderWithClient(<ExamListPage />);

    expect((await screen.findByText("Estudio Sintético")).textContent).toBe(
      "Estudio Sintético",
    );
    expect(screen.getByText("Paciente Sintético Uno").textContent).toBe(
      "Paciente Sintético Uno",
    );
    expect(screen.getByRole("link", { name: "Ver detalle" }).getAttribute("href")).toBe(
      "/exams/73",
    );
    expect(screen.queryByRole("button", { name: /crear|editar|eliminar/i })).toBeNull();
  });

  it("renders an empty state", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(
        jsonResponse(syntheticExamPage({ count: 0, results: [] })),
      ),
    );
    renderWithClient(<ExamListPage />);
    expect((await screen.findByText("No hay exámenes para mostrar")).textContent).toContain(
      "No hay exámenes",
    );
  });

  it("shows a sanitized network error and retry action", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockRejectedValue(new TypeError("private transport text")),
    );
    renderWithClient(<ExamListPage />);
    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("No se pudo conectar");
    expect(alert.textContent).not.toContain("private transport text");
    expect(screen.getByRole("button", { name: "Reintentar" })).toBeTruthy();
  });

  it("preserves server filters and ordering while paginating", async () => {
    const fetchMock = vi.fn<typeof fetch>().mockResolvedValue(
      jsonResponse(syntheticExamPage({ count: 21, previous: "/api/v1/exams/?page=1" })),
    );
    vi.stubGlobal("fetch", fetchMock);
    renderWithClient(<ExamListPage />, {
      initialEntries: ["/exams?page=2&search=Sintético&ordering=date_updated"],
    });
    await screen.findByText("Estudio Sintético");

    await userEvent.click(screen.getByRole("button", { name: "Anterior" }));

    await waitFor(() => expect(fetchMock.mock.calls.length).toBeGreaterThan(1));
    const lastUrl = new URL(
      requestUrl(fetchMock.mock.calls.at(-1)![0]),
      "https://example.invalid",
    );
    expect(lastUrl.searchParams.get("page")).toBe("1");
    expect(lastUrl.searchParams.get("search")).toBe("Sintético");
    expect(lastUrl.searchParams.get("ordering")).toBe("date_updated");
  });

  it("applies search and allowlisted sorting through server parameters", async () => {
    const user = userEvent.setup();
    const fetchMock = vi.fn<typeof fetch>().mockResolvedValue(
      jsonResponse(syntheticExamPage()),
    );
    vi.stubGlobal("fetch", fetchMock);
    renderWithClient(<ExamListPage />);
    await screen.findByText("Estudio Sintético");

    const search = screen.getByRole("searchbox", {
      name: "Buscar por paciente o identificación",
    });
    await user.type(search, "0000000041");
    await user.click(screen.getByRole("button", { name: "Buscar" }));
    await waitFor(() => expect(fetchMock.mock.calls.length).toBeGreaterThan(1));

    await user.selectOptions(
      screen.getByRole("combobox", { name: "Ordenar por" }),
      "date_exam",
    );
    await waitFor(() => expect(fetchMock.mock.calls.length).toBeGreaterThan(2));

    const lastUrl = new URL(
      requestUrl(fetchMock.mock.calls.at(-1)![0]),
      "https://example.invalid",
    );
    expect(lastUrl.searchParams.get("search")).toBe("0000000041");
    expect(lastUrl.searchParams.get("ordering")).toBe("date_exam");
    expect(lastUrl.searchParams.has("patient_id")).toBe(false);
  });
});
