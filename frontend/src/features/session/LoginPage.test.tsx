import { QueryClientProvider, type QueryClient } from "@tanstack/react-query";
import { act, fireEvent, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { createMemoryRouter } from "react-router";
import { RouterProvider } from "react-router/dom";
import { describe, expect, it, vi } from "vitest";

import { appRoutes } from "../../app/router";
import { ApiError } from "../../api/client";
import { createTestQueryClient } from "../../test/render";
import {
  jsonResponse, syntheticCompany, syntheticExamDetail, syntheticPatientPage, syntheticUser,
} from "../../test/fixtures";

vi.hoisted(() => { vi.stubEnv("BASE_URL", "/app/"); });

function denied(status = 403, code = "authentication_required") {
  return jsonResponse({ error: { code, message: "private-server-message", details: {} } }, status);
}

function backend(initiallyAuthenticated = false) {
  let authenticated = initiallyAuthenticated;
  const fetchMock = vi.fn<typeof fetch>().mockImplementation((path, request) => {
    if (path === "/api/v1/auth/csrf/") return Promise.resolve(jsonResponse({ csrf_token: "synthetic-csrf" }));
    if (path === "/api/v1/auth/session/" && request?.method === "POST") {
      authenticated = true;
      return Promise.resolve(jsonResponse(syntheticUser));
    }
    if (path === "/api/v1/auth/session/" && request?.method === "DELETE") {
      authenticated = false;
      return Promise.resolve(new Response(null, { status: 204 }));
    }
    if (!authenticated) return Promise.resolve(denied());
    if (path === "/api/v1/users/current/") return Promise.resolve(jsonResponse(syntheticUser));
    if (path === "/api/v1/company/current/") return Promise.resolve(jsonResponse(syntheticCompany));
    if (typeof path === "string" && path.startsWith("/api/v1/patients/")) return Promise.resolve(jsonResponse(syntheticPatientPage()));
    if (path === "/api/v1/exams/73/") return Promise.resolve(jsonResponse(syntheticExamDetail));
    if (typeof path === "string" && path.endsWith("/image/")) return Promise.resolve(new Response(new Blob(["synthetic-image"]), { headers: { "Content-Type": "image/jpeg" } }));
    if (typeof path === "string" && path.endsWith("/report/file/")) return Promise.resolve(new Response(new Blob(["synthetic-report"]), { headers: { "Content-Type": "application/pdf" } }));
    return Promise.resolve(denied(404, "not_found"));
  });
  vi.stubGlobal("fetch", fetchMock);
  return { fetchMock, expire: () => { authenticated = false; } };
}

function renderApp(path = "/app/login", client: QueryClient = createTestQueryClient()) {
  const router = createMemoryRouter(appRoutes, { basename: "/app", initialEntries: [path] });
  const rendered = render(<QueryClientProvider client={client}><RouterProvider router={router} /></QueryClientProvider>);
  return { ...rendered, router, client };
}

async function fillLogin() {
  const user = userEvent.setup();
  await user.type(await screen.findByLabelText("Usuario"), "synthetic-login");
  await user.type(screen.getByLabelText("Contraseña"), "Phase10-private-password!");
  return user;
}

function posts(fetchMock: ReturnType<typeof vi.fn<typeof fetch>>) {
  return fetchMock.mock.calls.filter(([, init]) => init?.method === "POST");
}

describe("React login and session routes", () => {
  it("renders labeled fields, password-manager semantics and a legacy access link", async () => {
    backend();
    renderApp();
    const username = await screen.findByLabelText("Usuario");
    expect(username.getAttribute("autocomplete")).toBe("username");
    const password = screen.getByLabelText("Contraseña");
    expect(password.getAttribute("type")).toBe("password");
    expect(password.getAttribute("autocomplete")).toBe("current-password");
    expect(screen.getByRole("form", { name: "Iniciar sesión" })).toBeTruthy();
    expect(screen.getByRole("link", { name: "Acceder al sistema clásico" }).getAttribute("href")).toBe("/user/signin/");
  });

  it("redirects an existing session away from login to the validated destination", async () => {
    backend(true);
    const { router } = renderApp("/app/login?returnTo=%2Fapp%2Fexams%2F73");
    await waitFor(() => expect(router.state.location.pathname).toBe("/app/exams/73"));
    expect(screen.queryByLabelText("Contraseña")).toBeNull();
  });

  it("redirects a protected route once and drops clinical search state", async () => {
    backend();
    const onExpired = vi.fn();
    const { router } = renderApp("/app/exams/73?search=private", createTestQueryClient(onExpired));
    await screen.findByLabelText("Usuario");
    expect(router.state.location.pathname).toBe("/app/login");
    expect(new URLSearchParams(router.state.location.search).get("returnTo")).toBe("/app/exams/73");
    expect(router.state.location.search).not.toContain("private");
    expect(onExpired).toHaveBeenCalledOnce();
  });

  it("logs in, discards stale clinical cache, refetches user/company and returns safely", async () => {
    const { fetchMock } = backend();
    const { client, router } = renderApp("/app/login?returnTo=%2Fapp%2Fpatients");
    const user = await fillLogin();
    client.setQueryData(["patients", "detail", 999], { name: "previous-user-private" });
    client.setQueryData(["exams", "detail", 999], { report: "previous-user-report" });
    await user.click(screen.getByRole("button", { name: "Iniciar sesión" }));
    await waitFor(() => expect(router.state.location.pathname).toBe("/app/patients"));
    expect(client.getQueryData(["patients", "detail", 999])).toBeUndefined();
    expect(client.getQueryData(["exams", "detail", 999])).toBeUndefined();
    expect(fetchMock.mock.calls.filter(([path]) => path === "/api/v1/users/current/")).toHaveLength(2);
    expect(fetchMock.mock.calls.filter(([path]) => path === "/api/v1/company/current/")).toHaveLength(1);
    expect(posts(fetchMock)).toHaveLength(1);
    expect(client.getMutationCache().getAll()).toHaveLength(0);
    expect(JSON.stringify(client.getQueryCache().getAll().map((query) => query.state))).not.toContain("Phase10-private-password!");
    expect(localStorage.length).toBe(0);
    expect(sessionStorage.length).toBe(0);
  });

  it("falls back home after login when returnTo is external", async () => {
    backend();
    const { router } = renderApp("/app/login?returnTo=https%3A%2F%2Fevil.example");
    const user = await fillLogin();
    await user.click(screen.getByRole("button", { name: "Iniciar sesión" }));
    await waitFor(() => expect(router.state.location.pathname).toBe("/app"));
  });

  it("keeps invalid credentials local, generic, cleared and unretried", async () => {
    const { fetchMock } = backend();
    const { router } = renderApp();
    const user = await fillLogin();
    fetchMock.mockResolvedValueOnce(jsonResponse({ csrf_token: "csrf" })).mockResolvedValueOnce(denied());
    await user.click(screen.getByRole("button", { name: "Iniciar sesión" }));
    expect((await screen.findByRole("alert")).textContent).toBe("Credenciales inválidas.");
    expect(screen.getByLabelText<HTMLInputElement>("Contraseña").value).toBe("");
    expect(router.state.location.pathname).toBe("/app/login");
    expect(posts(fetchMock)).toHaveLength(1);
    expect(document.activeElement).toBe(screen.getByRole("alert"));
    expect(document.body.textContent).not.toContain("private-server-message");
  });

  it("prevents double submission while a login is pending", async () => {
    const { fetchMock } = backend();
    renderApp();
    await fillLogin();
    fetchMock.mockResolvedValueOnce(jsonResponse({ csrf_token: "csrf" }))
      .mockImplementationOnce(() => new Promise<Response>(() => undefined));
    const form = screen.getByRole("form", { name: "Iniciar sesión" });
    fireEvent.submit(form);
    fireEvent.submit(form);
    await waitFor(() => expect(posts(fetchMock)).toHaveLength(1));
    expect(screen.getByRole<HTMLButtonElement>("button", { name: "Ingresando…" }).disabled).toBe(true);
    expect(screen.getByRole("status").textContent).toContain("Comprobando acceso");
  });

  it("keeps CSRF denial generic and does not redirect or retry the POST", async () => {
    const { fetchMock } = backend();
    const { router } = renderApp();
    const user = await fillLogin();
    fetchMock.mockResolvedValueOnce(jsonResponse({ csrf_token: "csrf" }))
      .mockResolvedValueOnce(denied(403, "permission_denied"));
    await user.click(screen.getByRole("button", { name: "Iniciar sesión" }));
    expect((await screen.findByRole("alert")).textContent).toContain("No se pudo validar el acceso");
    expect(screen.getByLabelText<HTMLInputElement>("Contraseña").value).toBe("");
    expect(router.state.location.pathname).toBe("/app/login");
    expect(posts(fetchMock)).toHaveLength(1);
  });

  it("aborts a pending login on unmount and keeps credentials out of either cache", async () => {
    const { fetchMock } = backend();
    const rendered = renderApp();
    await fillLogin();
    fetchMock.mockResolvedValueOnce(jsonResponse({ csrf_token: "csrf" }))
      .mockImplementationOnce(() => new Promise<Response>(() => undefined));
    fireEvent.submit(screen.getByRole("form", { name: "Iniciar sesión" }));
    await waitFor(() => expect(posts(fetchMock)).toHaveLength(1));
    const signal = posts(fetchMock)[0]?.[1]?.signal;
    rendered.unmount();
    expect(signal?.aborted).toBe(true);
    expect(rendered.client.getQueryCache().getAll()).toHaveLength(0);
    expect(rendered.client.getMutationCache().getAll()).toHaveLength(0);
    expect(screen.queryByLabelText("Contraseña")).toBeNull();
  });

  it("shows a bounded 429 countdown and never retries when it expires", async () => {
    const { fetchMock } = backend();
    renderApp();
    const user = await fillLogin();
    fetchMock.mockResolvedValueOnce(jsonResponse({ csrf_token: "csrf" })).mockResolvedValueOnce(new Response(
      JSON.stringify({ error: { code: "rate_limited", message: "private rate data" } }),
      { status: 429, headers: { "Retry-After": "2", "Content-Type": "application/json" } },
    ));
    await user.click(screen.getByRole("button", { name: "Iniciar sesión" }));
    expect((await screen.findByRole("alert")).textContent).toContain("Demasiados intentos");
    expect(screen.getByRole<HTMLButtonElement>("button", { name: "Iniciar sesión" }).disabled).toBe(true);
    await waitFor(() => expect(screen.getByRole<HTMLButtonElement>("button", { name: "Iniciar sesión" }).disabled).toBe(false), { timeout: 4000 });
    expect(posts(fetchMock)).toHaveLength(1);
    expect(screen.getByLabelText<HTMLInputElement>("Contraseña").value).toBe("");
  });

  it("recovers an ambiguous login by checking the session, without resending credentials", async () => {
    const { fetchMock } = backend();
    renderApp();
    const user = await fillLogin();
    fetchMock.mockResolvedValueOnce(jsonResponse({ csrf_token: "csrf" }))
      .mockRejectedValueOnce(new TypeError("private network failure"));
    await user.click(screen.getByRole("button", { name: "Iniciar sesión" }));
    expect((await screen.findByRole("alert")).textContent).toContain("No se pudo confirmar");
    await user.click(screen.getByRole("button", { name: "Comprobar sesión" }));
    await screen.findByLabelText("Usuario");
    expect(posts(fetchMock)).toHaveLength(1);
    expect(screen.getByLabelText<HTMLInputElement>("Contraseña").value).toBe("");
  });

  it("rechecks company bootstrap after a successful POST without another login", async () => {
    const { fetchMock } = backend();
    const { router } = renderApp();
    const user = await fillLogin();
    const original = fetchMock.getMockImplementation()!;
    let companyFailure = true;
    fetchMock.mockImplementation((path, init) => {
      if (path === "/api/v1/company/current/" && companyFailure) {
        companyFailure = false;
        return Promise.resolve(denied(503, "server_error"));
      }
      return original(path, init);
    });
    await user.click(screen.getByRole("button", { name: "Iniciar sesión" }));
    await screen.findByRole("button", { name: "Comprobar sesión" });
    expect(router.state.location.pathname).toBe("/app/login");
    await user.click(screen.getByRole("button", { name: "Comprobar sesión" }));
    await waitFor(() => expect(router.state.location.pathname).toBe("/app"));
    expect(posts(fetchMock)).toHaveLength(1);
  });

  it("confirmed logout removes all previous-user cache and both clinical Blob URLs", async () => {
    const { fetchMock } = backend(true);
    vi.spyOn(URL, "createObjectURL").mockReturnValueOnce("blob:synthetic-image").mockReturnValueOnce("blob:synthetic-pdf");
    const revoke = vi.spyOn(URL, "revokeObjectURL");
    const { client, router } = renderApp("/app/exams/73");
    const user = userEvent.setup();
    await user.click(await screen.findByRole("button", { name: "Ver imagen" }));
    await screen.findByAltText("Muestra del examen");
    await user.click(screen.getByRole("button", { name: "Ver informe" }));
    await screen.findByTitle("Informe clínico del examen");
    client.setQueryData(["patients", "list"], { clinical: "previous-user" });
    await user.click(screen.getByRole("button", { name: "Cerrar sesión" }));
    await screen.findByLabelText("Usuario");
    expect(router.state.location.pathname).toBe("/app/login");
    expect(router.state.location.search).toBe("");
    expect(client.getQueryCache().getAll()).toHaveLength(0);
    expect(client.getMutationCache().getAll()).toHaveLength(0);
    expect(revoke).toHaveBeenCalledWith("blob:synthetic-image");
    expect(revoke).toHaveBeenCalledWith("blob:synthetic-pdf");
    expect(screen.queryByAltText("Muestra del examen")).toBeNull();
    expect(screen.queryByTitle("Informe clínico del examen")).toBeNull();
    expect(fetchMock.mock.calls.filter(([, init]) => init?.method === "DELETE")).toHaveLength(1);
  });

  it("does not claim logout succeeded after a network failure and supports explicit retry", async () => {
    const { fetchMock } = backend(true);
    const { router } = renderApp("/app/");
    const user = userEvent.setup();
    const logout = await screen.findByRole<HTMLButtonElement>("button", { name: "Cerrar sesión" });
    fetchMock.mockResolvedValueOnce(jsonResponse({ csrf_token: "csrf" })).mockRejectedValueOnce(new TypeError("private failure"));
    await user.click(logout);
    expect((await screen.findByRole("alert")).textContent).toContain("No se pudo confirmar el cierre");
    expect(router.state.location.pathname).toBe("/app/");
    expect(fetchMock.mock.calls.filter(([, init]) => init?.method === "DELETE")).toHaveLength(1);
    await user.click(screen.getByRole("button", { name: "Cerrar sesión" }));
    await screen.findByLabelText("Usuario");
    expect(router.state.location.pathname).toBe("/app/login");
  });

  it("prevents duplicate logout requests while pending", async () => {
    const { fetchMock } = backend(true);
    renderApp("/app/");
    const logout = await screen.findByRole("button", { name: "Cerrar sesión" });
    fetchMock.mockResolvedValueOnce(jsonResponse({ csrf_token: "csrf" }))
      .mockImplementationOnce(() => new Promise<Response>(() => undefined));
    fireEvent.click(logout);
    fireEvent.click(logout);
    await waitFor(() => expect(fetchMock.mock.calls.filter(([, init]) => init?.method === "DELETE")).toHaveLength(1));
    expect(logout.hasAttribute("disabled")).toBe(true);
  });

  it("boots a different user after logout without displaying the previous identity", async () => {
    const { fetchMock } = backend(true);
    const { router, client } = renderApp("/app/");
    await userEvent.click(await screen.findByRole("button", { name: "Cerrar sesión" }));
    const user = await fillLogin();
    const original = fetchMock.getMockImplementation()!;
    fetchMock.mockImplementation((path, init) => path === "/api/v1/users/current/"
      ? Promise.resolve(jsonResponse({ ...syntheticUser, id: 8, username: "second-synthetic-user", first_name: "Segunda", last_name: "Identidad" }))
      : original(path, init));
    await user.click(screen.getByRole("button", { name: "Iniciar sesión" }));
    await waitFor(() => expect(router.state.location.pathname).toBe("/app"));
    expect(client.getQueryData(["session", "current"])).toMatchObject({ id: 8 });
    await screen.findByText("Segunda Identidad");
    expect(document.body.textContent).not.toContain(syntheticUser.username);
  });

  it("session expiry removes an open report and redirects once without retaining filters", async () => {
    const server = backend(true);
    vi.spyOn(URL, "createObjectURL").mockReturnValue("blob:expired-report");
    const revoke = vi.spyOn(URL, "revokeObjectURL");
    const onExpired = vi.fn();
    const { client, router } = renderApp("/app/exams/73?search=private", createTestQueryClient(onExpired));
    await userEvent.click(await screen.findByRole("button", { name: "Ver informe" }));
    await screen.findByTitle("Informe clínico del examen");
    server.expire();
    await act(async () => {
      await expect(client.fetchQuery({ queryKey: ["expiry-probe"], queryFn: () => Promise.reject(new ApiError(403, "authentication_required", "safe")) })).rejects.toBeInstanceOf(ApiError);
    });
    await screen.findByLabelText("Usuario");
    expect(onExpired).toHaveBeenCalledOnce();
    expect(new URLSearchParams(router.state.location.search).get("returnTo")).toBe("/app/exams/73");
    expect(revoke).toHaveBeenCalledWith("blob:expired-report");
    expect(client.getQueryCache().getAll()).toHaveLength(0);
    expect(screen.queryByTitle("Informe clínico del examen")).toBeNull();
  });
});
