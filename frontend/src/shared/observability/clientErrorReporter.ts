export type ClientErrorEvent = {
  category: "render" | "route";
  error: unknown;
};

export interface ClientErrorReporter {
  report(event: ClientErrorEvent): void;
}

// Deliberate no-op boundary for a future privacy-reviewed reporting adapter.
// It must never receive API response bodies or clinical record values.
export const clientErrorReporter: ClientErrorReporter = {
  report: () => undefined,
};
