import { screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { Route, Routes } from "react-router";
import { expect, it, vi } from "vitest";

import { jsonResponse, syntheticPatient, syntheticPatientPage } from "../../test/fixtures";
import { renderWithClient } from "../../test/render";
import { PatientDetailPage } from "./PatientDetailPage";
import { PatientListPage } from "./PatientListPage";

it("preserves the ordinary list to detail to edit navigation contract", async () => {
  const patient = syntheticPatient;
  vi.stubGlobal("fetch", vi.fn<typeof fetch>((input) => Promise.resolve(
    (typeof input === "string" ? input : input instanceof URL ? input.href : input.url).includes(`/patients/${patient.id}/`)
      ? jsonResponse(patient, 200, { ETag: '"synthetic-list-detail"' })
      : jsonResponse(syntheticPatientPage()),
  )));
  renderWithClient(<Routes>
    <Route path="/patients" element={<PatientListPage />} />
    <Route path="/patients/:patientId" element={<PatientDetailPage />} />
    <Route path="/patients/:patientId/edit" element={<h1>Edición sintética</h1>} />
  </Routes>, { initialEntries: ["/patients"] });
  await screen.findByText(patient.full_name);
  await userEvent.click(screen.getByRole("link", { name: "Ver detalle" }));
  await userEvent.click(await screen.findByRole("link", { name: "Editar paciente" }));
  expect(await screen.findByRole("heading", { name: "Edición sintética" })).toBeTruthy();
});
