import { QueryClientProvider } from "@tanstack/react-query";
import { render, screen, waitFor } from "@testing-library/react";
import { createMemoryRouter, matchRoutes } from "react-router";
import { RouterProvider } from "react-router/dom";
import { describe, expect, it, vi } from "vitest";

import { jsonResponse } from "../test/fixtures";
import { createTestQueryClient } from "../test/render";
import { appRoutes } from "./router";

vi.hoisted(() => { vi.stubEnv("BASE_URL", "/app/"); });

describe("application router guard", () => {
  it("defines only the approved modern routes", () => {
    const childPaths = appRoutes[0]?.children?.map((route) => route.path ?? "index");
    expect(childPaths).toEqual([
      "index",
      "patients",
      "patients/new",
      "patients/:patientId",
      "patients/:patientId/edit",
      "exams",
      "exams/:examId",
    ]);
  });

  it("matches Patient Create statically without consuming it as a Patient id", () => {
    const createMatch = matchRoutes(appRoutes, "/patients/new");
    const detailMatch = matchRoutes(appRoutes, "/patients/41");
    expect(createMatch?.at(-1)?.route.path).toBe("patients/new");
    expect(detailMatch?.at(-1)?.route.path).toBe("patients/:patientId");
    expect(matchRoutes(appRoutes, "/patients/41/edit")?.at(-1)?.route.path).toBe("patients/:patientId/edit");
  });

  it.each(["/patients", "/patients/41/edit"])("guards route %s with current-session bootstrap", async path => {
    const onAuthenticationRequired = vi.fn();
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(
        jsonResponse(
          { error: { code: "authentication_required", message: "Required." } },
          403,
        ),
      ),
    );
    const client = createTestQueryClient(onAuthenticationRequired);
    const memoryRouter = createMemoryRouter(appRoutes, {
      initialEntries: [path],
    });
    render(
      <QueryClientProvider client={client}>
        <RouterProvider router={memoryRouter} />
      </QueryClientProvider>,
    );
    await screen.findByLabelText("Usuario");
    expect(memoryRouter.state.location.pathname).toBe("/login");
    expect(new URLSearchParams(memoryRouter.state.location.search).get("returnTo")).toBe(`/app${path}`);
    await waitFor(() => expect(onAuthenticationRequired).toHaveBeenCalledOnce());
  });
});
