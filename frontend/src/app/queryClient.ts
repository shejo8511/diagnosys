import { MutationCache, QueryCache, QueryClient } from "@tanstack/react-query";

import { ApiError, isApiError, isAuthenticationError } from "../api/client";
import { clearSessionCache, getSessionSnapshot } from "../features/session/lifecycle";

export type AuthenticationRequiredHandler = () => void;

export function shouldRetryQuery(failureCount: number, error: unknown): boolean {
  if (failureCount >= 1) return false;
  if (!isApiError(error)) return true;
  if ([401, 403, 404].includes(error.status)) return false;
  return error.status === 0 || error.status >= 500;
}

export function createAppQueryClient(
  onAuthenticationRequired: AuthenticationRequiredHandler = () => undefined,
): QueryClient {
  const mutationVersions = new WeakMap<object, number>();
  const handleAuthenticationError = (error: unknown): void => {
    if (isAuthenticationError(error) && getSessionSnapshot(client).status === "active") {
      clearSessionCache(client, "expired");
      // SessionGate owns the single React-router redirect and unmounts clinical UI.
      onAuthenticationRequired();
    }
  };
  const client = new QueryClient({
    queryCache: new QueryCache({
      onError: handleAuthenticationError,
    }),
    mutationCache: new MutationCache({
      onMutate: (_variables, mutation) => {
        const session = getSessionSnapshot(client);
        if (session.status !== "active") {
          throw new ApiError(0, "session_changed", "The session changed.");
        }
        mutationVersions.set(mutation, session.version);
      },
      onSuccess: (_data, _variables, _context, mutation) => {
        if (mutationVersions.get(mutation) !== getSessionSnapshot(client).version) {
          throw new ApiError(0, "session_changed", "The session changed.");
        }
      },
      onError: (error, _variables, _context, mutation) => {
        if (mutationVersions.get(mutation) === getSessionSnapshot(client).version) {
          handleAuthenticationError(error);
        }
      },
      onSettled: (_data, error, _variables, _context, mutation) => {
        // A feature's async onSuccess may span logout while invalidating reads.
        // Reject before mutateAsync resolves and the form navigates afterwards.
        if (error === null && mutationVersions.get(mutation) !== getSessionSnapshot(client).version) {
          throw new ApiError(0, "session_changed", "The session changed.");
        }
      },
    }),
    defaultOptions: {
      queries: {
        retry: shouldRetryQuery,
        refetchOnWindowFocus: false,
        staleTime: 30_000,
      },
      mutations: { retry: false, networkMode: "always" },
    },
  });
  return client;
}

export const queryClient = createAppQueryClient();
