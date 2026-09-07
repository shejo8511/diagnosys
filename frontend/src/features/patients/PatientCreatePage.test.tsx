import { fireEvent, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { Route, Routes } from "react-router";
import { describe, expect, it, vi } from "vitest";

import type { QueryClient } from "@tanstack/react-query";
import { CurrentCompanyContext } from "../company/context";
import {
  jsonResponse,
  syntheticCompany,
  syntheticPatient,
} from "../../test/fixtures";
import { createTestQueryClient, renderWithClient } from "../../test/render";
import { PatientCreatePage } from "./PatientCreatePage";

function renderCreate(client?: QueryClient) {
  return renderWithClient(
    <CurrentCompanyContext.Provider value={syntheticCompany}>
      <Routes>
        <Route path="/patients/new" element={<PatientCreatePage />} />
        <Route path="/patients" element={<h1>Lista de pacientes</h1>} />
        <Route path="/patients/:patientId" element={<h1>Detalle confirmado</h1>} />
      </Routes>
    </CurrentCompanyContext.Provider>,
    { initialEntries: ["/patients/new"], client },
  );
}

async function fillValidForm() {
  const user = userEvent.setup();
  await user.type(screen.getByLabelText("Identificación"), "P8C000001");
  await user.type(
    screen.getByLabelText("Nombre completo"),
    "Paciente Sintético de Escritura",
  );
  fireEvent.change(screen.getByLabelText("Fecha de nacimiento"), {
    target: { value: "2000-03-04" },
  });
  return user;
}

describe("PatientCreatePage", () => {
  it("renders the supported labeled fields, Company context, and safe cancel link", async () => {
    renderCreate();
    expect(screen.getByRole("heading", { name: "Nuevo paciente" })).toBeTruthy();
    expect(screen.getByLabelText("Identificación").getAttribute("maxlength")).toBe("10");
    expect(screen.getByLabelText("Nombre completo").getAttribute("maxlength")).toBe("1000");
    expect(screen.getByLabelText("Fecha de nacimiento").getAttribute("type")).toBe("date");
    expect(screen.getByText("Clínica Sintética").textContent).toBe("Clínica Sintética");
    expect(screen.getByRole("link", { name: "Cancelar" }).getAttribute("href")).toBe(
      "/patients",
    );
    expect(document.querySelector('[name="company"], [name="company_id"]')).toBeNull();

    const user = userEvent.setup();
    await user.type(screen.getByLabelText("Identificación"), "P8C");
    expect(localStorage.length).toBe(0);
    expect(sessionStorage.length).toBe(0);
  });

  it("associates required and presentation errors without making a request", async () => {
    const fetchMock = vi.fn<typeof fetch>();
    vi.stubGlobal("fetch", fetchMock);
    renderCreate();

    await userEvent.click(screen.getByRole("button", { name: "Guardar paciente" }));

    const summary = screen.getByRole("alert");
    expect(summary.textContent).toContain("Complete los campos requeridos");
    expect(screen.getByLabelText("Identificación").getAttribute("aria-invalid")).toBe(
      "true",
    );
    expect(screen.getByText("Ingrese el nombre completo.").id).toBe(
      "patient-full-name-error",
    );
    expect(screen.getByText("Ingrese la fecha de nacimiento.").id).toBe(
      "patient-birthday-error",
    );
    expect(document.activeElement).toBe(summary);
    expect(fetchMock).not.toHaveBeenCalled();

    const user = await fillValidForm();
    fireEvent.change(screen.getByLabelText("Fecha de nacimiento"), {
      target: { value: "2099-01-01" },
    });
    await user.click(screen.getByRole("button", { name: "Guardar paciente" }));
    expect(screen.getByText(/no puede estar en el futuro/i)).toBeTruthy();
    expect(fetchMock).not.toHaveBeenCalled();
  });

  it("disables the form and starts only one mutation during rapid double submit", async () => {
    const pendingPost = new Promise<Response>(() => undefined);
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
      .mockImplementationOnce(() => pendingPost);
    vi.stubGlobal("fetch", fetchMock);
    renderCreate();
    await fillValidForm();
    const submitButton = screen.getByRole("button", { name: "Guardar paciente" });
    const form = submitButton.closest("form");
    expect(form).not.toBeNull();

    fireEvent.submit(form!);
    fireEvent.submit(form!);

    await waitFor(() => expect(fetchMock).toHaveBeenCalledTimes(2));
    expect(screen.getByRole("button", { name: "Guardando…" }).hasAttribute("disabled")).toBe(
      true,
    );
    expect(screen.getByRole("status").textContent).toContain("Guardando paciente");
    expect(screen.getByLabelText("Identificación").hasAttribute("disabled")).toBe(true);
  });

  it("renders backend field validation and accessible association", async () => {
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
        .mockResolvedValueOnce(
          jsonResponse(
            {
              error: {
                code: "validation_error",
                message: "Invalid request.",
                details: { full_name: ["Synthetic safe field error."] },
              },
            },
            400,
          ),
        ),
    );
    renderCreate();
    const user = await fillValidForm();

    await user.click(screen.getByRole("button", { name: "Guardar paciente" }));

    expect(await screen.findByText("Synthetic safe field error.")).toBeTruthy();
    expect(screen.getByLabelText("Nombre completo").getAttribute("aria-describedby")).toBe(
      "patient-full-name-error",
    );
    expect(screen.getByRole("alert").textContent).toContain("Revise los campos");
  });

  it("sanitizes a general server error", async () => {
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
        .mockResolvedValueOnce(
          jsonResponse(
            { error: { code: "server_error", message: "private backend trace" } },
            500,
          ),
        ),
    );
    renderCreate();
    const user = await fillValidForm();
    await user.click(screen.getByRole("button", { name: "Guardar paciente" }));

    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("temporalmente");
    expect(alert.textContent).not.toContain("private backend trace");
  });

  it("describes network ambiguity and never retries the POST", async () => {
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
      .mockRejectedValueOnce(new TypeError("unknown post result"));
    vi.stubGlobal("fetch", fetchMock);
    renderCreate();
    const user = await fillValidForm();
    await user.click(screen.getByRole("button", { name: "Guardar paciente" }));

    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("No se pudo confirmar si el paciente fue guardado");
    expect(alert.textContent).toContain("Revise la lista");
    expect(alert.textContent).not.toContain("unknown post result");
    expect(fetchMock).toHaveBeenCalledTimes(2);
  });

  it("handles a CSRF denial without replaying the write", async () => {
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
      .mockResolvedValueOnce(
        jsonResponse(
          { error: { code: "permission_denied", message: "Permission denied." } },
          403,
        ),
      );
    vi.stubGlobal("fetch", fetchMock);
    renderCreate();
    const user = await fillValidForm();
    await user.click(screen.getByRole("button", { name: "Guardar paciente" }));

    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("solicitud segura");
    expect(fetchMock).toHaveBeenCalledTimes(2);
  });

  it("navigates to the server-confirmed Patient Detail after success", async () => {
    vi.stubGlobal(
      "fetch",
      vi
        .fn<typeof fetch>()
        .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
        .mockResolvedValueOnce(jsonResponse(syntheticPatient, 201)),
    );
    renderCreate();
    const user = await fillValidForm();
    await user.click(screen.getByRole("button", { name: "Guardar paciente" }));

    expect(await screen.findByRole("heading", { name: "Detalle confirmado" })).toBeTruthy();
  });

  it("cancels safely without an API request", async () => {
    const fetchMock = vi.fn<typeof fetch>();
    vi.stubGlobal("fetch", fetchMock);
    renderCreate();
    await userEvent.click(screen.getByRole("link", { name: "Cancelar" }));

    expect(await screen.findByRole("heading", { name: "Lista de pacientes" })).toBeTruthy();
    expect(fetchMock).not.toHaveBeenCalled();
  });

  it("uses the global session-expiry path and does not replay an expired write", async () => {
    const onAuthenticationRequired = vi.fn();
    const client = createTestQueryClient(onAuthenticationRequired);
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(jsonResponse({ csrf_token: "synthetic-csrf" }))
      .mockResolvedValueOnce(
        jsonResponse(
          {
            error: {
              code: "authentication_required",
              message: "Authentication required.",
            },
          },
          403,
        ),
      );
    vi.stubGlobal("fetch", fetchMock);
    renderCreate(client);
    const user = await fillValidForm();
    await user.click(screen.getByRole("button", { name: "Guardar paciente" }));

    await waitFor(() => expect(onAuthenticationRequired).toHaveBeenCalledOnce());
    expect(screen.getByRole("alert").textContent).toContain("La sesión terminó");
    expect(fetchMock).toHaveBeenCalledTimes(2);
  });
});
