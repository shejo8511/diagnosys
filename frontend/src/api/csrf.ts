import { apiRequest } from "./client";

type CsrfBootstrap = {
  csrf_token: string;
};

export async function fetchCsrfToken(signal?: AbortSignal): Promise<string> {
  const response = await apiRequest<CsrfBootstrap>("/auth/csrf/", { signal });
  if (!response.csrf_token) {
    throw new Error("The CSRF bootstrap response did not contain a token.");
  }
  return response.csrf_token;
}

export async function csrfRequestHeaders(signal?: AbortSignal): Promise<Record<string, string>> {
  return { "X-CSRFToken": await fetchCsrfToken(signal) };
}
