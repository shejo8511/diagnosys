import { render, screen, waitFor } from "@testing-library/react";
import { QueryClientProvider } from "@tanstack/react-query";
import { describe, expect, it, vi } from "vitest";

import { createTestQueryClient } from "../../test/render";
import { jsonResponse, syntheticUser } from "../../test/fixtures";
import { SessionGate } from "./SessionGate";

describe("SessionGate", () => {
  it("shows loading then exposes authenticated content", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(jsonResponse(syntheticUser)),
    );
    const client = createTestQueryClient();
    render(
      <QueryClientProvider client={client}>
        <SessionGate><p>Contenido protegido</p></SessionGate>
      </QueryClientProvider>,
    );
    expect(screen.getByRole("status").textContent).toContain("Verificando");
    expect((await screen.findByText("Contenido protegido")).textContent).toBe(
      "Contenido protegido",
    );
  });

  it("invokes the single session-expiry handler for authentication failure", async () => {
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
    render(
      <QueryClientProvider client={client}>
        <SessionGate><p>No visible</p></SessionGate>
      </QueryClientProvider>,
    );
    expect((await screen.findByRole("alert")).textContent).toContain("sesión terminó");
    await waitFor(() => expect(onAuthenticationRequired).toHaveBeenCalledOnce());
  });
});
