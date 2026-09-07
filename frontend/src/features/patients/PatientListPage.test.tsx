import { screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";

import { jsonResponse, syntheticPatientPage } from "../../test/fixtures";
import { renderWithClient } from "../../test/render";
import { PatientListPage } from "./PatientListPage";

function requestUrl(input: RequestInfo | URL): string {
  if (typeof input === "string") return input;
  if (input instanceof URL) return input.href;
  return input.url;
}

describe("PatientListPage", () => {
  it("renders an accessible loading state", () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>(() => new Promise<Response>(() => undefined)),
    );
    renderWithClient(<PatientListPage />);
    expect(screen.getByRole("status").textContent).toContain("Cargando pacientes");
  });

  it("renders only the synthetic paginated records returned by the API", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(jsonResponse(syntheticPatientPage())),
    );
    renderWithClient(<PatientListPage />);
    expect((await screen.findByText("Paciente Sintético Uno")).textContent).toContain(
      "Paciente Sintético Uno",
    );
    expect(screen.getByText("Página 1 de 1").textContent).toBe("Página 1 de 1");
    expect(screen.getByRole("link", { name: "Ver detalle" }).getAttribute("href")).toBe(
      "/patients/41",
    );
    expect(screen.getByRole("link", { name: "Nuevo paciente" }).getAttribute("href")).toBe(
      "/patients/new",
    );
  });

  it("uses backend next/previous availability to paginate", async () => {
    const fetchMock = vi.fn<typeof fetch>((input) => {
      const url = requestUrl(input);
      if (url.includes("page=2")) {
        return Promise.resolve(
          jsonResponse(
            syntheticPatientPage({ count: 21, previous: "/api/v1/patients/?page=1" }),
          ),
        );
      }
      return Promise.resolve(
        jsonResponse(
          syntheticPatientPage({ count: 21, next: "/api/v1/patients/?page=2" }),
        ),
      );
    });
    vi.stubGlobal("fetch", fetchMock);
    renderWithClient(<PatientListPage />);
    await screen.findByText("Paciente Sintético Uno");

    await userEvent.click(screen.getByRole("button", { name: "Siguiente" }));

    await waitFor(() => expect(screen.getByText("Página 2 de 2").textContent).toBe("Página 2 de 2"));
    expect(fetchMock.mock.calls.some((call) => requestUrl(call[0]).includes("page=2"))).toBe(true);
  });

  it("shows an empty state", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(
        jsonResponse(syntheticPatientPage({ count: 0, results: [] })),
      ),
    );
    renderWithClient(<PatientListPage />);
    expect((await screen.findByText("No hay pacientes para mostrar")).textContent).toContain(
      "No hay pacientes",
    );
  });

  it("shows a sanitized network error and retry action", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockRejectedValue(new TypeError("private transport text")),
    );
    renderWithClient(<PatientListPage />);
    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("No se pudo conectar");
    expect(alert.textContent).not.toContain("private transport text");
    expect(screen.getByRole("button", { name: "Reintentar" })).toBeTruthy();
  });
});
