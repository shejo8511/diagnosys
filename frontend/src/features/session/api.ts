import { apiRequest } from "../../api/client";
import { csrfRequestHeaders } from "../../api/csrf";
import type { CurrentUser, SessionCredentials } from "./types";

export function getCurrentUser(signal?: AbortSignal): Promise<CurrentUser> {
  return apiRequest<CurrentUser>("/users/current/", { signal });
}

export async function loginSession(input: SessionCredentials, signal?: AbortSignal): Promise<void> {
  await apiRequest<CurrentUser>("/auth/session/", {
    method: "POST",
    headers: await csrfRequestHeaders(signal),
    body: JSON.stringify({ username: input.username, password: input.password }),
    signal,
  });
}

export async function logoutSession(): Promise<void> {
  await apiRequest<void>("/auth/session/", {
    method: "DELETE",
    headers: await csrfRequestHeaders(),
  });
}
