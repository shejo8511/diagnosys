import { screen } from "@testing-library/react";
import { Route, Routes } from "react-router";
import { describe, expect, it, vi } from "vitest";

import { jsonResponse, patientResponse } from "../../test/fixtures";
import { renderWithClient } from "../../test/render";
import { PatientDetailPage } from "./PatientDetailPage";

function renderDetail(path = "/patients/41") {
  return renderWithClient(
    <Routes>
      <Route path="/patients/:patientId" element={<PatientDetailPage />} />
    </Routes>,
    { initialEntries: [path] },
  );
}

describe("PatientDetailPage", () => {
  it("renders the authorized synthetic patient contract", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(patientResponse()),
    );
    renderDetail();
    expect((await screen.findByRole("heading", { level: 1 })).textContent).toBe(
      "Paciente Sintético Uno",
    );
    expect(screen.getByText("0000000041").textContent).toBe("0000000041");
    expect(screen.getByRole("link", { name: "Editar paciente" }).getAttribute("href")).toBe("/patients/41/edit");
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
    expect(alert.textContent).toContain("Paciente no disponible");
    expect(alert.textContent).not.toContain("empresa");
  });

  it("renders a sanitized network-error state", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockRejectedValue(new TypeError("host detail")),
    );
    renderDetail();
    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("No se pudo conectar");
    expect(alert.textContent).not.toContain("host detail");
  });

  it("rejects malformed route identifiers without an API call", () => {
    const fetchMock = vi.fn<typeof fetch>();
    vi.stubGlobal("fetch", fetchMock);
    renderDetail("/patients/not-a-number");
    expect(screen.getByRole("alert").textContent).toContain("identificador");
    expect(fetchMock).not.toHaveBeenCalled();
  });
});
