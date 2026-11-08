import { act, fireEvent, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { Route, Routes, useLocation } from "react-router";
import { describe, expect, it, vi } from "vitest";

import { clearSessionCache } from "../session/lifecycle";
import { jsonResponse, patientResponse, syntheticPatient, syntheticPatientPage } from "../../test/fixtures";
import { renderWithClient } from "../../test/render";
import { PatientDetailPage } from "./PatientDetailPage";
import { PatientListPage } from "./PatientListPage";
import type { PatientSearchPage } from "./types";

const term = "Synthetic private lookup";
function page(overrides: Partial<PatientSearchPage> = {}) {
  return { count: 1, page: 1, page_size: 20, total_pages: 1, results: [syntheticPatient], ...overrides };
}
function pending() {
  let resolve!: (value: Response) => void;
  const promise = new Promise<Response>(done => { resolve = done; });
  return { promise, resolve };
}
async function complete(waiting: ReturnType<typeof pending>, response: Response) {
  await act(async () => { waiting.resolve(response); await waiting.promise; });
}
function urlOf(input: RequestInfo | URL): string {
  return typeof input === "string" ? input : input instanceof URL ? input.href : input.url;
}
function api(search: (init?: RequestInit) => Promise<Response> = () => Promise.resolve(jsonResponse(page()))) {
  const post = vi.fn(search);
  const fetchMock = vi.fn<typeof fetch>((url, init) => {
    if (url === "/api/v1/auth/csrf/") return Promise.resolve(jsonResponse({ csrf_token: "synthetic-search-csrf" }));
    if (url === "/api/v1/patients/search/") return post(init);
    if (url === "/api/v1/patients/41/") return Promise.resolve(patientResponse());
    return Promise.resolve(jsonResponse(syntheticPatientPage()));
  });
  vi.stubGlobal("fetch", fetchMock);
  return { post, fetchMock };
}
function Location() { const location = useLocation(); return <span data-testid="location">{location.pathname}{location.search}</span>; }
function mount() {
  return renderWithClient(<><Location /><Routes>
    <Route path="/patients" element={<PatientListPage />} />
    <Route path="/patients/:patientId" element={<PatientDetailPage />} />
    <Route path="/patients/:patientId/edit" element={<h1>Edición sintética</h1>} />
  </Routes></>, { initialEntries: ["/patients"] });
}
function field() { return screen.getByRole<HTMLInputElement>("searchbox", { name: "Buscar por nombre o identificación" }); }
function enter(value = term) { fireEvent.change(field(), { target: { value } }); }
async function search() { await userEvent.click(screen.getByRole("button", { name: "Buscar" })); }
function body(init?: RequestInit) {
  if (typeof init?.body !== "string") throw new Error("Expected a JSON test request");
  return JSON.parse(init.body) as { query: string; ordering: string; page: number };
}

describe("private Patient search", () => {
  it("loads the ordinary list and waits for explicit submission", async () => {
    const calls = api(); mount();
    await screen.findByText(syntheticPatient.full_name);
    enter();
    expect(calls.post).not.toHaveBeenCalled();
    expect(calls.fetchMock).toHaveBeenCalledTimes(1);
    await search();
    await screen.findByText("1 paciente encontrado");
    expect(calls.post).toHaveBeenCalledTimes(1);
    const init = calls.post.mock.calls[0]?.[0];
    expect(body(init)).toEqual({ query: term, ordering: "-date_updated", page: 1 });
    expect(init?.method).toBe("POST");
    expect(init?.cache).toBe("no-store");
    expect(new Headers(init?.headers).get("X-CSRFToken")).toBe("synthetic-search-csrf");
    expect(field().value).toBe(term);
  });

  it("Enter submits once using only transient memory, with no sensitive URL or cache key", async () => {
    const calls = api(); const view = mount();
    const storage = vi.spyOn(Storage.prototype, "setItem");
    const indexed = vi.fn(); vi.stubGlobal("indexedDB", { open: indexed });
    const logs = vi.spyOn(console, "log"); const debug = vi.spyOn(console, "debug");
    await screen.findByText(syntheticPatient.full_name);
    enter(); field().focus(); await userEvent.keyboard("{Enter}");
    await waitFor(() => expect(calls.post).toHaveBeenCalledTimes(1));
    expect(screen.getByTestId("location").textContent).toBe("/patients");
    expect(calls.fetchMock.mock.calls.every(([url]) => !urlOf(url).includes(term))).toBe(true);
    expect(JSON.stringify(view.client.getQueryCache().getAll().map(q => q.queryKey))).not.toContain(term);
    expect(view.client.getMutationCache().getAll()).toHaveLength(0);
    expect(storage).not.toHaveBeenCalled(); expect(indexed).not.toHaveBeenCalled();
    expect(logs).not.toHaveBeenCalled(); expect(debug).not.toHaveBeenCalled();
  });

  it("sorts and paginates using the submitted query, ignoring an unsubmitted draft", async () => {
    const calls = api(init => Promise.resolve(jsonResponse(page({ count: 21, total_pages: 2, page: body(init).page }))));
    mount(); await screen.findByText(syntheticPatient.full_name);
    enter(); await search(); await screen.findByText("21 pacientes encontrados");
    await userEvent.click(screen.getByRole("button", { name: "Siguiente" }));
    await screen.findByText("Página 2 de 2");
    enter("Unsubmitted draft");
    await userEvent.selectOptions(screen.getByLabelText("Ordenar pacientes"), "full_name");
    await screen.findByText("Página 1 de 2");
    expect(calls.post.mock.calls.map(([init]) => body(init))).toEqual([
      { query: term, ordering: "-date_updated", page: 1 },
      { query: term, ordering: "-date_updated", page: 2 },
      { query: term, ordering: "full_name", page: 1 },
    ]);
    expect(screen.getByTestId("location").textContent).toBe("/patients");
  });

  it("sorts the ordinary list without a blank search request", async () => {
    const calls = api(); mount(); await screen.findByText(syntheticPatient.full_name);
    await userEvent.selectOptions(screen.getByLabelText("Ordenar pacientes"), "full_name");
    await waitFor(() => expect(calls.fetchMock.mock.calls.some(([url]) => urlOf(url).includes("ordering=full_name"))).toBe(true));
    expect(calls.post).not.toHaveBeenCalled();
  });

  it("clears and aborts the request, resets controls and ignores a late response", async () => {
    const waiting = pending(); const calls = api(() => waiting.promise); mount();
    await screen.findByText(syntheticPatient.full_name); enter(); await search();
    await screen.findByText("Buscando pacientes…");
    const signal = calls.post.mock.calls[0]?.[0]?.signal;
    await userEvent.click(screen.getByRole("button", { name: "Limpiar" }));
    expect(signal?.aborted).toBe(true); expect(field().value).toBe("");
    expect(document.activeElement).toBe(field());
    expect(screen.getByLabelText<HTMLSelectElement>("Ordenar pacientes").value).toBe("-date_updated");
    await complete(waiting, jsonResponse(page({ count: 99, total_pages: 5 })));
    expect(screen.queryByText("99 pacientes encontrados")).toBeNull();
    expect(calls.post).toHaveBeenCalledTimes(1);
  });

  it("cancels an older explicit search and ignores its out-of-order response", async () => {
    const old = pending(); const calls = api(); calls.post.mockImplementationOnce(() => old.promise);
    mount(); await screen.findByText(syntheticPatient.full_name); enter(); await search();
    await screen.findByText("Buscando pacientes…"); enter("New explicit search"); await search();
    await waitFor(() => expect(calls.post).toHaveBeenCalledTimes(2));
    expect(calls.post.mock.calls[0]?.[0]?.signal?.aborted).toBe(true);
    await complete(old, jsonResponse(page({ count: 88, total_pages: 5 })));
    expect(screen.queryByText("88 pacientes encontrados")).toBeNull();
  });

  it("aborts and clears on session reset without a request from stale state", async () => {
    const waiting = pending(); const calls = api(() => waiting.promise); const view = mount();
    await screen.findByText(syntheticPatient.full_name); enter(); await search();
    await screen.findByText("Buscando pacientes…");
    act(() => { clearSessionCache(view.client, "logged-out"); });
    expect(field().value).toBe("");
    expect(calls.post.mock.calls[0]?.[0]?.signal?.aborted).toBe(true);
    enter(); await search(); expect(calls.post).toHaveBeenCalledTimes(1);
    await complete(waiting, jsonResponse(page({ count: 88, total_pages: 5 })));
    expect(screen.queryByText("88 pacientes encontrados")).toBeNull();
  });

  it("does not POST when unmounted during CSRF bootstrap", async () => {
    const waiting = pending(); const calls = api();
    calls.fetchMock.mockImplementation((url) => urlOf(url).includes("/csrf/") ? waiting.promise : Promise.resolve(jsonResponse(syntheticPatientPage())));
    const view = mount(); await screen.findByText(syntheticPatient.full_name); enter(); await search(); view.unmount();
    await complete(waiting, jsonResponse({ csrf_token: "synthetic-csrf" }));
    expect(calls.fetchMock.mock.calls.some(([url]) => urlOf(url).endsWith("/patients/search/"))).toBe(false);
  });

  it("aborts on unmount and starts with an empty draft when remounted", async () => {
    const waiting = pending(); const calls = api(() => waiting.promise); const view = mount();
    await screen.findByText(syntheticPatient.full_name); enter(); await search(); await screen.findByText("Buscando pacientes…");
    view.unmount(); expect(calls.post.mock.calls[0]?.[0]?.signal?.aborted).toBe(true);
    mount(); expect(field().value).toBe("");
    await complete(waiting, jsonResponse(page()));
    expect(calls.post).toHaveBeenCalledTimes(1);
  });

  it.each([400, 403, 429, 500])("handles %s without echo, retry or loss of the draft", async status => {
    const calls = api(() => Promise.resolve(jsonResponse({ error: { code: status === 403 ? "permission_denied" : "validation_error",
      message: term, details: { query: [term] } } }, status, { "Retry-After": "30" })));
    mount(); await screen.findByText(syntheticPatient.full_name); enter(); await search();
    const alert = await screen.findByRole("alert");
    expect(alert.textContent).not.toContain(term); expect(field().value).toBe(term);
    expect(document.activeElement).toBe(alert);
    expect(screen.getByRole<HTMLButtonElement>("button", { name: "Buscar" }).disabled).toBe(false);
    expect(calls.post).toHaveBeenCalledTimes(1);
    if (status === 429) expect(alert.textContent).toContain("30 segundos");
  });

  it.each([401, 403])("expires the session for authenticated-envelope failure %s", async status => {
    const calls = api(() => Promise.resolve(jsonResponse({ error: { code: "authentication_required", message: term } }, status)));
    const view = mount(); await screen.findByText(syntheticPatient.full_name); enter(); await search();
    await waitFor(() => expect(field().value).toBe(""));
    expect(calls.post).toHaveBeenCalledTimes(1); expect(view.client.getMutationCache().getAll()).toHaveLength(0);
  });

  it.each(["network", "malformed-error", "malformed-success"])("handles %s with safe focused feedback", async kind => {
    const calls = api(() => kind === "network" ? Promise.reject(new TypeError(term))
      : Promise.resolve(kind === "malformed-error" ? new Response(term, { status: 500 }) : jsonResponse({ query: term })));
    mount(); await screen.findByText(syntheticPatient.full_name); enter(); await search();
    const alert = await screen.findByRole("alert");
    expect(alert.textContent).not.toContain(term); expect(document.activeElement).toBe(alert);
    expect(field().value).toBe(term); expect(calls.post).toHaveBeenCalledTimes(1);
  });

  it.each(["", " ", "a", "x".repeat(129)])("rejects invalid draft length without a request", async value => {
    const calls = api(); mount(); await screen.findByText(syntheticPatient.full_name); enter(value); await search();
    expect((await screen.findByRole("alert")).textContent).toContain("2 y 128");
    expect(calls.post).not.toHaveBeenCalled();
  });

  it("announces loading, count and empty state, and supports keyboard controls", async () => {
    const waiting = pending(); api(() => waiting.promise); mount();
    await screen.findByText(syntheticPatient.full_name); field().focus(); enter(); await userEvent.keyboard("{Enter}");
    expect((await screen.findByRole("status")).textContent).toContain("Buscando");
    await complete(waiting, jsonResponse(page({ count: 0, results: [] })));
    const count = await screen.findByText("0 pacientes encontrados");
    expect(count.getAttribute("aria-live")).toBe("polite");
    expect(screen.getByRole("status").textContent).toContain("Pruebe otra búsqueda");
    screen.getByRole("button", { name: "Limpiar" }).focus(); await userEvent.keyboard("{Enter}");
    expect(field().value).toBe(""); expect(document.activeElement).toBe(field());
  });

  it("opens detail then edit from results and discards the search on navigation", async () => {
    api(); mount(); await screen.findByText(syntheticPatient.full_name); enter(); await search();
    await screen.findByText("1 paciente encontrado");
    await userEvent.click(screen.getByRole("link", { name: "Ver detalle" }));
    await userEvent.click(await screen.findByRole("link", { name: "Editar paciente" }));
    expect(await screen.findByRole("heading", { name: "Edición sintética" })).toBeTruthy();
    expect(screen.getByTestId("location").textContent).toBe("/patients/41/edit");
  });
});
