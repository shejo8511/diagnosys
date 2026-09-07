import react from "@vitejs/plugin-react";
import { loadEnv } from "vite";
import { defineConfig } from "vitest/config";

const DEFAULT_APP_BASE = "/app/";
const DEFAULT_BACKEND = "http://localhost:8000";

function normalizedBase(value: string): string {
  const withLeadingSlash = value.startsWith("/") ? value : `/${value}`;
  return withLeadingSlash.endsWith("/") ? withLeadingSlash : `${withLeadingSlash}/`;
}

function validatedBackend(value: string): URL {
  const target = new URL(value);
  if (target.protocol !== "http:" && target.protocol !== "https:") {
    throw new Error("VITE_DEV_BACKEND_URL must use http or https.");
  }
  return target;
}

export default defineConfig(({ mode }) => {
  const environment = loadEnv(mode, process.cwd(), "VITE_");
  const appBase = normalizedBase(environment.VITE_APP_BASE_PATH ?? DEFAULT_APP_BASE);
  const backend = validatedBackend(
    environment.VITE_DEV_BACKEND_URL ?? DEFAULT_BACKEND,
  );

  return {
    base: appBase,
    plugins: [react()],
    server: {
      proxy: {
        "/api": {
          target: backend.origin,
          changeOrigin: true,
          headers: { origin: backend.origin },
        },
      },
    },
    test: {
      environment: "jsdom",
      setupFiles: "./src/test/setup.ts",
      clearMocks: true,
      restoreMocks: true,
    },
  };
});
