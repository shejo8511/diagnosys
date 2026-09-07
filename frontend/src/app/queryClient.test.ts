import { describe, expect, it } from "vitest";

import { ApiError } from "../api/client";
import { shouldRetryQuery } from "./queryClient";

describe("query retry policy", () => {
  it.each([401, 403, 404])("does not retry HTTP %s", (status) => {
    expect(shouldRetryQuery(0, new ApiError(status, "request_failed", "safe"))).toBe(false);
  });

  it("allows one retry for network and server failures", () => {
    expect(shouldRetryQuery(0, new ApiError(0, "network_error", "safe"))).toBe(true);
    expect(shouldRetryQuery(0, new ApiError(503, "server_error", "safe"))).toBe(true);
    expect(shouldRetryQuery(1, new ApiError(503, "server_error", "safe"))).toBe(false);
  });
});
