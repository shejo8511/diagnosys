import { screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";

import { jsonResponse, syntheticCompany } from "../../test/fixtures";
import { renderWithClient } from "../../test/render";
import { CompanyGate } from "./CompanyGate";

describe("CompanyGate", () => {
  it("provides current Company context before rendering children", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockResolvedValue(jsonResponse(syntheticCompany)),
    );
    renderWithClient(<CompanyGate><p>Empresa lista</p></CompanyGate>);
    expect(screen.getByRole("status").textContent).toContain("empresa");
    expect((await screen.findByText("Empresa lista")).textContent).toBe("Empresa lista");
  });

  it("renders a sanitized recoverable error state", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn<typeof fetch>().mockRejectedValue(new TypeError("network details")),
    );
    renderWithClient(<CompanyGate><p>No visible</p></CompanyGate>);
    const alert = await screen.findByRole("alert");
    expect(alert.textContent).toContain("No se pudo conectar");
    expect(alert.textContent).not.toContain("network details");
  });
});
