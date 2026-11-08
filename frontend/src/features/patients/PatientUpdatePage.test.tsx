import { QueryClientProvider, type QueryClient } from "@tanstack/react-query";
import { act, fireEvent, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { Link, Outlet, createMemoryRouter } from "react-router";
import { RouterProvider } from "react-router/dom";
import { afterAll, beforeAll, describe, expect, it, vi } from "vitest";

import { jsonResponse, patientResponse, syntheticPatient, syntheticPatientPage } from "../../test/fixtures";
import { createTestQueryClient } from "../../test/render";
import { patientQueryKeys } from "./hooks";
import { PatientDetailPage } from "./PatientDetailPage";
import { PatientUpdatePage } from "./PatientUpdatePage";

// jsdom has no top layer. Real focus trapping / responsive layout is reviewed in a browser.
const originalMethods = Object.getOwnPropertyDescriptors(HTMLDialogElement.prototype);
beforeAll(() => {
  HTMLDialogElement.prototype.showModal = function () { this.open = true; this.querySelector("button")?.focus(); };
  HTMLDialogElement.prototype.close = function () { this.open = false; };
});
afterAll(() => {
  for (const method of ["showModal", "close"]) {
    const descriptor = originalMethods[method];
    if (descriptor) Object.defineProperty(HTMLDialogElement.prototype, method, descriptor);
    else Reflect.deleteProperty(HTMLDialogElement.prototype, method);
  }
});

function deferred() {
  let resolve!: (response: Response) => void;
  const promise = new Promise<Response>(done => { resolve = done; });
  return { promise, resolve };
}

async function complete(pending: ReturnType<typeof deferred>, response: Response) {
  await act(async () => {
    pending.resolve(response);
    await pending.promise;
  });
}

function api(options: { get?: () => Promise<Response>; patch?: () => Promise<Response> } = {}) {
  const get = vi.fn(options.get ?? (() => Promise.resolve(patientResponse(syntheticPatient, '"base-opaque"'))));
  const patch = vi.fn(options.patch ?? (() => Promise.resolve(patientResponse({ ...syntheticPatient, full_name: "Synthetic updated" }, '"next-opaque"'))));
  const fetchMock = vi.fn<typeof fetch>((path, init) => {
    if (path === "/api/v1/auth/csrf/") return Promise.resolve(jsonResponse({ csrf_token: "synthetic-csrf" }));
    if (path === "/api/v1/patients/41/") return init?.method === "PATCH" ? patch() : get();
    return Promise.reject(new Error("Unexpected synthetic test endpoint"));
  });
  vi.stubGlobal("fetch", fetchMock);
  return { get, patch, fetchMock };
}

function mount(options: { client?: QueryClient; path?: string } = {}) {
  const client = options.client ?? createTestQueryClient();
  client.setDefaultOptions({ queries: { retry: false, staleTime: 30_000, refetchOnWindowFocus: false } });
  const router = createMemoryRouter([{
    element: <><nav><Link to="/patients">Pacientes</Link><Link to="/exams">Exámenes</Link></nav><Outlet /></>,
    children: [
      { path: "/patients/:patientId/edit", element: <PatientUpdatePage /> },
      { path: "/patients/:patientId", element: <PatientDetailPage /> },
      { path: "/patients", element: <h1>Lista de pacientes</h1> },
      { path: "/exams", element: <h1>Lista de exámenes</h1> },
    ],
  }], { initialEntries: ["/patients", options.path ?? "/patients/41/edit"] });
  const view = render(<QueryClientProvider client={client}><RouterProvider router={router} /></QueryClientProvider>);
  return { client, router, ...view };
}

async function ready() { await screen.findByRole("heading", { name: "Editar paciente" }); }
function input(label: string) { return screen.getByLabelText<HTMLInputElement>(label); }
function change(label = "Nombre completo", value = "Synthetic local") { fireEvent.change(input(label), { target: { value } }); }
function saveButton() { return screen.getByRole<HTMLButtonElement>("button", { name: "Guardar cambios" }); }
async function save() { await userEvent.click(saveButton()); }
function requestBody(init: RequestInit | undefined): unknown {
  if (typeof init?.body !== "string") throw new Error("Expected a serialized JSON test request");
  return JSON.parse(init.body);
}
function failure(status: number, code: string, details?: unknown, headers?: HeadersInit) {
  return jsonResponse({ error: { code, message: "Private technical detail must not render", details } }, status, headers);
}
async function conflictSetup(latest = { ...syntheticPatient, full_name: "Synthetic server" }) {
  const calls = api({ patch: () => Promise.resolve(failure(412, "precondition_failed")) });
  calls.get.mockResolvedValueOnce(patientResponse(syntheticPatient, '"base-opaque"'))
    .mockImplementation(() => Promise.resolve(patientResponse(latest, '"server-opaque"')));
  const view = mount();
  await ready();
  change();
  await save();
  await screen.findByRole("heading", { name: "El paciente cambió mientras editaba" });
  return { ...calls, ...view };
}
async function compare() {
  await userEvent.click(screen.getByRole("button", { name: "Comparar con la versión actual" }));
  await screen.findByRole("button", { name: "Aplicar mis cambios sobre la versión actual" });
}
function applyButton() { return screen.getByRole<HTMLButtonElement>("button", { name: "Aplicar mis cambios sobre la versión actual" }); }

describe("PatientUpdatePage entry and presentation", () => {
  it("loads labeled approved fields and prevents an unchanged save", async () => {
    const calls = api(); mount(); await ready();
    expect(input("Identificación").value).toBe(syntheticPatient.identification);
    expect(input("Nombre completo").value).toBe(syntheticPatient.full_name);
    expect(input("Fecha de nacimiento").value).toBe(syntheticPatient.birthday);
    expect(input("Identificación").maxLength).toBe(10);
    expect(input("Nombre completo").maxLength).toBe(1000);
    expect(input("Fecha de nacimiento").getAttribute("max")).toBeNull();
    expect(screen.getAllByText("Obligatorio")).toHaveLength(3);
    expect(saveButton().disabled).toBe(true);
    expect(document.querySelector('[name="company"], [name="user"], [name="age"], [name="enabled"]')).toBeNull();
    expect(calls.get).toHaveBeenCalledOnce();
  });

  it("requires a fresh edit GET even when a versioned Detail cache is fresh", async () => {
    const pending = deferred(); const calls = api({ get: () => pending.promise });
    const client = createTestQueryClient();
    client.setQueryData(patientQueryKeys.detail(41), { patient: syntheticPatient, etag: '"cached"' });
    mount({ client });
    expect(screen.getByRole("status").textContent).toContain("versión actual");
    expect(screen.queryByRole("button", { name: "Guardar cambios" })).toBeNull();
    await waitFor(() => expect(calls.get).toHaveBeenCalledOnce());
    await complete(pending, patientResponse(syntheticPatient, '"fresh"'));
    await ready(); change(); await save();
    const write = calls.fetchMock.mock.calls.find(([, init]) => init?.method === "PATCH");
    expect(new Headers(write?.[1]?.headers).get("If-Match")).toBe('"fresh"');
  });

  it.each([undefined, 'W/"weak"', "malformed"])("blocks entry without a strong ETag case %s", async etag => {
    api({ get: () => Promise.resolve(jsonResponse(syntheticPatient, 200, etag ? { ETag: etag } : {})) });
    mount();
    expect((await screen.findByRole("alert")).textContent).toContain("revisión válida");
    expect(screen.queryByRole("button", { name: "Guardar cambios" })).toBeNull();
  });

  it("recovers entry only after an explicit valid reload", async () => {
    const calls = api(); calls.get.mockResolvedValueOnce(jsonResponse(syntheticPatient));
    mount(); await screen.findByRole("alert");
    await userEvent.click(screen.getByRole("button", { name: "Recargar versión actual" }));
    await ready(); expect(calls.get).toHaveBeenCalledTimes(2);
  });

  it.each(["bad", "0", "-1", "9007199254740992"])("rejects invalid route %s without a request", id => {
    const calls = api(); mount({ path: `/patients/${id}/edit` });
    expect(screen.getByRole("alert").textContent).toContain("Paciente no disponible");
    expect(calls.fetchMock).not.toHaveBeenCalled();
  });

  it("renders a non-enumerating initial 404", async () => {
    api({ get: () => Promise.resolve(failure(404, "not_found")) }); mount();
    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("Paciente no disponible");
    expect(alert.textContent).not.toMatch(/empresa|Private technical/);
  });

  it("renders an initial network error without leaking diagnostics or retrying", async () => {
    const calls = api({ get: () => Promise.reject(new TypeError("private transport")) }); mount();
    expect((await screen.findByRole("alert")).textContent).toContain("No se pudo conectar");
    expect(document.body.textContent).not.toContain("private transport");
    expect(calls.get).toHaveBeenCalledOnce();
  });

  it("shows client presentation errors and blocks invalid writes", async () => {
    const calls = api(); mount(); await ready(); change("Nombre completo", "  ");
    expect(input("Nombre completo").getAttribute("aria-invalid")).toBe("true");
    expect(input("Nombre completo").getAttribute("aria-describedby")).toBe("patient-full-name-error");
    expect(saveButton().disabled).toBe(true);
    fireEvent.submit(saveButton().closest("form")!);
    await waitFor(() => expect(document.activeElement).toBe(input("Nombre completo")));
    expect(calls.patch).not.toHaveBeenCalled();
  });

  it("does not impose a future-date rule absent from the PATCH contract", async () => {
    api(); mount(); await ready(); change("Fecha de nacimiento", "2099-01-01");
    expect(saveButton().disabled).toBe(false);
  });

  it("preserves an unchanged legacy null birthday without sending it", async () => {
    const calls = api({ get: () => Promise.resolve(patientResponse({ ...syntheticPatient, birthday: null })) });
    mount(); await ready(); expect(screen.getAllByText("Obligatorio")).toHaveLength(2); change(); await save();
    const write = calls.fetchMock.mock.calls.find(([, init]) => init?.method === "PATCH");
    expect(requestBody(write?.[1])).toEqual({ full_name: "Synthetic local" });
  });

  it("blocks clearing an existing birthday", async () => {
    api(); mount(); await ready(); change("Fecha de nacimiento", "");
    expect(saveButton().disabled).toBe(true);
    expect(input("Fecha de nacimiento").getAttribute("aria-invalid")).toBe("true");
  });
});

describe("PatientUpdatePage writes and safe errors", () => {
  it("sends one CSRF/session PATCH with the exact ETag and only dirty approved fields", async () => {
    const calls = api(); const { client, router } = mount(); await ready();
    const list = patientQueryKeys.list({ page: 1 }); const other = ["exams", "detail", 73];
    client.setQueryData(list, syntheticPatientPage()); client.setQueryData(other, { id: 73 });
    change("Nombre completo", "  Synthetic updated  "); await save();
    await screen.findByRole("heading", { name: "Synthetic updated" });
    const writes = calls.fetchMock.mock.calls.filter(([, init]) => init?.method === "PATCH");
    expect(writes).toHaveLength(1);
    expect(writes[0]?.[0]).toBe("/api/v1/patients/41/");
    expect(writes[0]?.[1]?.credentials).toBe("same-origin");
    expect(new Headers(writes[0]?.[1]?.headers).get("If-Match")).toBe('"base-opaque"');
    expect(new Headers(writes[0]?.[1]?.headers).get("X-CSRFToken")).toBe("synthetic-csrf");
    expect(requestBody(writes[0]?.[1])).toEqual({ full_name: "Synthetic updated" });
    expect(client.getQueryData(patientQueryKeys.detail(41))).toEqual({
      patient: { ...syntheticPatient, full_name: "Synthetic updated" }, etag: '"next-opaque"',
    });
    expect(client.getQueryState(list)?.isInvalidated).toBe(true);
    expect(client.getQueryState(other)?.isInvalidated).toBe(false);
    expect(router.state.location.state).toEqual({ patientUpdated: true });
    expect(screen.getByRole("status").textContent).toContain("Paciente actualizado");
    expect(screen.queryByRole("dialog")).toBeNull();
  });

  it("deduplicates rapid submits, disables inputs and never updates optimistically", async () => {
    const pending = deferred(); const calls = api({ patch: () => pending.promise });
    const { client } = mount(); await ready(); change();
    const form = saveButton().closest("form")!; fireEvent.submit(form); fireEvent.submit(form);
    await waitFor(() => expect(calls.patch).toHaveBeenCalledOnce());
    expect(input("Nombre completo").disabled).toBe(true);
    expect(screen.getByRole<HTMLButtonElement>("button", { name: "Guardando…" }).disabled).toBe(true);
    expect(client.getQueryData(patientQueryKeys.detail(41))).toEqual({ patient: syntheticPatient, etag: '"base-opaque"' });
    await complete(pending, patientResponse());
  });

  it("accepts a confirmed no-op response with the same ETag", async () => {
    api({ patch: () => Promise.resolve(patientResponse(syntheticPatient, '"base-opaque"')) });
    const { client } = mount(); await ready(); change("Nombre completo", ` ${syntheticPatient.full_name} `); await save();
    await screen.findByText("Paciente actualizado.");
    expect(client.getQueryData(patientQueryKeys.detail(41))).toEqual({ patient: syntheticPatient, etag: '"base-opaque"' });
  });

  it("maps backend field errors, focuses the first invalid field and keeps the draft", async () => {
    api({ patch: () => Promise.resolve(failure(400, "validation_error", { full_name: ["Synthetic field validation."], birthday: ["Synthetic date validation."] })) });
    mount(); await ready(); change(); await save();
    await screen.findByText("Synthetic field validation.");
    expect(document.activeElement).toBe(input("Nombre completo"));
    expect(input("Nombre completo").value).toBe("Synthetic local");
    expect(saveButton().disabled).toBe(true);
    change(); // same value is not a change: errors must not silently disappear.
    expect(input("Nombre completo").getAttribute("aria-invalid")).toBe("true");
  });

  it("shows safe general validation errors without raw backend detail", async () => {
    api({ patch: () => Promise.resolve(failure(400, "validation_error", { non_field_errors: ["Internal raw detail"] })) });
    mount(); await ready(); change(); await save();
    const alert = await screen.findByRole("alert"); expect(document.activeElement).toBe(alert);
    expect(alert.textContent).not.toMatch(/Internal raw|Private technical/);
  });

  it("maps identification conflict locally without exposing another tenant", async () => {
    api({ patch: () => Promise.resolve(failure(409, "patient_identification_conflict")) });
    mount(); await ready(); change("Identificación", "TEST000001"); await save();
    await screen.findByText("La identificación no está disponible para este cambio.");
    expect(document.activeElement).toBe(input("Identificación"));
    expect(input("Identificación").value).toBe("TEST000001");
    expect(document.body.textContent).not.toMatch(/Private technical|otra empresa/);
  });

  it("removes patient values from a non-enumerating PATCH 404 view", async () => {
    api({ patch: () => Promise.resolve(failure(404, "not_found")) }); mount(); await ready(); change(); await save();
    await screen.findByRole("heading", { name: "Paciente no disponible" });
    expect(screen.queryByLabelText("Nombre completo")).toBeNull();
    expect(document.body.textContent).not.toContain("Synthetic local");
  });

  it.each([428, 500, 0])("requires explicit fresh comparison after ambiguous/contract status %s", async status => {
    const calls = api({ patch: () => status === 0 ? Promise.reject(new TypeError("private transport"))
      : Promise.resolve(failure(status, status === 428 ? "precondition_required" : "server_error")) });
    mount(); await ready(); change(); await save();
    await screen.findByRole("button", { name: "Comparar con la versión actual" });
    expect(input("Nombre completo").value).toBe("Synthetic local");
    expect(saveButton().disabled).toBe(true);
    expect(calls.get).toHaveBeenCalledOnce(); expect(calls.patch).toHaveBeenCalledOnce();
    expect(document.body.textContent).not.toContain("private transport");
  });

  it("does not replace canonical detail after a successful response missing ETag", async () => {
    api({ patch: () => Promise.resolve(jsonResponse({ ...syntheticPatient, full_name: "Synthetic updated" })) });
    const { client } = mount(); await ready(); change(); await save();
    await screen.findByRole("button", { name: "Comparar con la versión actual" });
    expect(client.getQueryData(patientQueryKeys.detail(41))).toEqual({ patient: syntheticPatient, etag: '"base-opaque"' });
  });

  it("explains Retry-After without retrying or erasing the draft", async () => {
    const calls = api({ patch: () => Promise.resolve(failure(429, "rate_limited", undefined, { "Retry-After": "37" })) });
    mount(); await ready(); change(); await save();
    expect((await screen.findByRole("alert")).textContent).toContain("37 segundos");
    expect(input("Nombre completo").value).toBe("Synthetic local");
    expect(calls.patch).toHaveBeenCalledOnce();
  });

  it.each([401, 403])("uses the existing one-shot auth failure path for status %s", async status => {
    const onAuth = vi.fn(); const client = createTestQueryClient(onAuth);
    const calls = api({ patch: () => Promise.resolve(failure(status, "authentication_required")) });
    mount({ client }); await ready(); change(); await save();
    await waitFor(() => expect(onAuth).toHaveBeenCalledOnce());
    expect(client.getQueryData(patientQueryKeys.detail(41))).toBeUndefined();
    expect(calls.patch).toHaveBeenCalledOnce();
  });

  it("keeps CSRF rejection distinct from session expiry", async () => {
    const onAuth = vi.fn(); api({ patch: () => Promise.resolve(failure(403, "permission_denied")) });
    mount({ client: createTestQueryClient(onAuth) }); await ready(); change(); await save();
    expect((await screen.findByRole("alert")).textContent).toContain("solicitud segura");
    expect(onAuth).not.toHaveBeenCalled();
  });
});

describe("PatientUpdatePage explicit three-way reconciliation", () => {
  it("preserves the original base/draft on 412 without GET or PATCH replay", async () => {
    const calls = await conflictSetup();
    expect(calls.get).toHaveBeenCalledOnce(); expect(calls.patch).toHaveBeenCalledOnce();
    expect(input("Nombre completo").value).toBe("Synthetic local");
    expect(input("Nombre completo").disabled).toBe(true); expect(saveButton().disabled).toBe(true);
    expect(document.activeElement?.id).toBe("patient-conflict-title");
    expect(calls.client.getQueryData(patientQueryKeys.detail(41))).toEqual({ patient: syntheticPatient, etag: '"base-opaque"' });
  });

  it("merges non-overlapping fields only after Apply, then saves manually with the new ETag", async () => {
    const calls = await conflictSetup({ ...syntheticPatient, identification: "SERVER0001" }); await compare();
    expect(calls.get).toHaveBeenCalledTimes(2); expect(screen.queryAllByRole("radio")).toHaveLength(0);
    expect(applyButton().disabled).toBe(false);
    await userEvent.click(applyButton());
    expect(input("Identificación").value).toBe("SERVER0001");
    expect(input("Nombre completo").value).toBe("Synthetic local");
    expect(calls.patch).toHaveBeenCalledOnce(); expect(saveButton().disabled).toBe(false);
    calls.patch.mockResolvedValueOnce(patientResponse({ ...syntheticPatient, identification: "SERVER0001", full_name: "Synthetic local" }, '"final"'));
    await save(); await screen.findByText("Paciente actualizado.");
    const writes = calls.fetchMock.mock.calls.filter(([, init]) => init?.method === "PATCH");
    expect(new Headers(writes[1]?.[1]?.headers).get("If-Match")).toBe('"server-opaque"');
    expect(requestBody(writes[1]?.[1])).toEqual({ full_name: "Synthetic local" });
  });

  it("requires explicit choices for every overlapping field with none preselected", async () => {
    const calls = api({ patch: () => Promise.resolve(failure(412, "precondition_failed")) });
    calls.get.mockResolvedValueOnce(patientResponse(syntheticPatient, '"base"'))
      .mockImplementation(() => Promise.resolve(patientResponse({ ...syntheticPatient, identification: "SERVER0001", full_name: "Synthetic server", birthday: "2001-02-03" }, '"latest"')));
    mount(); await ready(); change(); change("Identificación", "LOCAL00001"); change("Fecha de nacimiento", "2002-03-04");
    await save(); await screen.findByRole("button", { name: "Comparar con la versión actual" }); await compare();
    const radios = screen.getAllByRole<HTMLInputElement>("radio");
    expect(radios).toHaveLength(6); expect(radios.every(radio => !radio.checked)).toBe(true);
    expect(applyButton().disabled).toBe(true);
    await userEvent.click(screen.getByRole("radio", { name: "Conservar mi cambio de nombre completo" }));
    await userEvent.click(screen.getByRole("radio", { name: "Usar la versión actual del servidor para identificación" }));
    expect(applyButton().disabled).toBe(true);
    await userEvent.click(screen.getByRole("radio", { name: "Conservar mi cambio de fecha de nacimiento" }));
    expect(applyButton().disabled).toBe(false); await userEvent.click(applyButton());
    expect(input("Identificación").value).toBe("SERVER0001"); expect(input("Nombre completo").value).toBe("Synthetic local");
    expect(input("Fecha de nacimiento").value).toBe("2002-03-04"); expect(calls.patch).toHaveBeenCalledOnce();
  });

  it("treats equal local and server changes as resolved without another write", async () => {
    const calls = await conflictSetup({ ...syntheticPatient, full_name: "Synthetic local" }); await compare();
    expect(screen.getByText("Ambas versiones coinciden")).toBeTruthy();
    expect(screen.getByText(/Si quedan cambios pendientes/)).toBeTruthy();
    await userEvent.click(applyButton()); expect(saveButton().disabled).toBe(true);
    expect(calls.patch).toHaveBeenCalledOnce();
  });

  it("returns safely to conflict state after a second concurrent edit", async () => {
    const calls = await conflictSetup(); await compare();
    await userEvent.click(screen.getByRole("radio", { name: "Conservar mi cambio de nombre completo" }));
    await userEvent.click(applyButton()); await save();
    await screen.findByRole("button", { name: "Comparar con la versión actual" });
    expect(calls.get).toHaveBeenCalledTimes(2); expect(calls.patch).toHaveBeenCalledTimes(2);
    expect(input("Nombre completo").value).toBe("Synthetic local");
    expect(screen.queryAllByRole("radio")).toHaveLength(0); expect(saveButton().disabled).toBe(true);
  });

  it("keeps the draft and blocks saving after a failed explicit comparison", async () => {
    const calls = await conflictSetup(); calls.get.mockRejectedValueOnce(new TypeError("private comparison"));
    await userEvent.click(screen.getByRole("button", { name: "Comparar con la versión actual" }));
    await screen.findByText(/No se pudo obtener una versión válida/);
    expect(saveButton().disabled).toBe(true); expect(input("Nombre completo").value).toBe("Synthetic local");
    expect(calls.patch).toHaveBeenCalledOnce(); expect(calls.get).toHaveBeenCalledTimes(2);
  });

  it("deduplicates comparison clicks and never compares on window focus", async () => {
    const calls = await conflictSetup(); const pending = deferred(); calls.get.mockImplementationOnce(() => pending.promise);
    const button = screen.getByRole("button", { name: "Comparar con la versión actual" });
    fireEvent.click(button); fireEvent.click(button); fireEvent.focus(window);
    await waitFor(() => expect(calls.get).toHaveBeenCalledTimes(2));
    expect(calls.patch).toHaveBeenCalledOnce();
    await complete(pending, patientResponse(syntheticPatient, '"new"'));
  });
});

describe("PatientUpdatePage navigation, accessibility and privacy", () => {
  it("cancels unchanged without prompting or PATCH", async () => {
    const calls = api(); const { router } = mount(); await ready();
    await userEvent.click(screen.getByRole("link", { name: "Cancelar" }));
    await waitFor(() => expect(router.state.location.pathname).toBe("/patients/41"));
    expect(screen.queryByRole("dialog")).toBeNull(); expect(calls.patch).not.toHaveBeenCalled();
  });

  it.each(["Cancelar", "Pacientes", "Exámenes"])("blocks dirty navigation through %s and preserves draft when staying", async name => {
    const calls = api(); const { router } = mount(); await ready(); change();
    await userEvent.click(screen.getByRole("link", { name }));
    expect(await screen.findByRole("dialog")).toBeTruthy();
    expect(router.state.location.pathname).toBe("/patients/41/edit");
    await userEvent.click(screen.getByRole("button", { name: "Seguir editando" }));
    expect(screen.queryByRole("dialog")).toBeNull(); expect(input("Nombre completo").value).toBe("Synthetic local");
    expect(calls.patch).not.toHaveBeenCalled();
  });

  it("blocks browser back and proceeds only after explicit discard", async () => {
    api(); const { router } = mount(); await ready(); change();
    await act(async () => { await router.navigate(-1); });
    await screen.findByRole("dialog");
    await userEvent.click(screen.getByRole("button", { name: "Salir sin guardar" }));
    await screen.findByRole("heading", { name: "Lista de pacientes" });
  });

  it("treats dialog Escape as keep editing", async () => {
    api(); mount(); await ready(); change();
    await userEvent.click(screen.getByRole("link", { name: "Cancelar" }));
    const dialog = await screen.findByRole("dialog");
    fireEvent(dialog, new Event("cancel", { bubbles: false, cancelable: true }));
    await waitFor(() => expect(screen.queryByRole("dialog")).toBeNull());
    expect(input("Nombre completo").value).toBe("Synthetic local");
  });

  it("registers beforeunload only while dirty and removes it after reverting", async () => {
    api(); const view = mount(); await ready();
    const clean = new Event("beforeunload", { cancelable: true }); window.dispatchEvent(clean);
    expect(clean.defaultPrevented).toBe(false); change();
    const dirty = new Event("beforeunload", { cancelable: true }); window.dispatchEvent(dirty);
    expect(dirty.defaultPrevented).toBe(true); change("Nombre completo", syntheticPatient.full_name);
    const reverted = new Event("beforeunload", { cancelable: true }); window.dispatchEvent(reverted);
    expect(reverted.defaultPrevented).toBe(false); view.unmount();
    const unmounted = new Event("beforeunload", { cancelable: true }); window.dispatchEvent(unmounted);
    expect(unmounted.defaultPrevented).toBe(false);
  });

  it("warns that leaving during a PATCH cannot cancel it and does not navigate back on completion", async () => {
    const pending = deferred(); const calls = api({ patch: () => pending.promise });
    const { router } = mount(); await ready(); change(); await save();
    await waitFor(() => expect(calls.patch).toHaveBeenCalledOnce());
    await userEvent.click(screen.getByRole("link", { name: "Pacientes" }));
    expect((await screen.findByRole("dialog")).textContent).toContain("Salir no cancela la solicitud");
    await userEvent.click(screen.getByRole("button", { name: "Salir de todos modos" }));
    await screen.findByRole("heading", { name: "Lista de pacientes" });
    await complete(pending, patientResponse());
    expect(router.state.location.pathname).toBe("/patients");
  });

  it("supports keyboard focus and keeps draft data out of URLs, storage and logs", async () => {
    api(); const log = vi.spyOn(console, "log"); const debug = vi.spyOn(console, "debug");
    const { router } = mount(); await ready(); input("Identificación").focus();
    await userEvent.tab(); expect(document.activeElement).toBe(input("Nombre completo"));
    change(); expect(router.state.location.search).toBe(""); expect(router.state.location.hash).toBe("");
    expect(router.state.location.state).toBeNull(); expect(localStorage.length).toBe(0); expect(sessionStorage.length).toBe(0);
    expect(log).not.toHaveBeenCalled(); expect(debug).not.toHaveBeenCalled(); log.mockRestore(); debug.mockRestore();
  });
});
