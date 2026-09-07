import { useQuery, useQueryClient, type QueryClient } from "@tanstack/react-query";
import { useCallback, useEffect, useRef, useState, useSyncExternalStore } from "react";
import { useNavigate } from "react-router";

import { isApiError, isAuthenticationError } from "../../api/client";
import { routerReturnPath } from "../../shared/config/routes";
import { getCurrentCompany } from "../company/api";
import { companyQueryKeys } from "../company/hooks";
import { getCurrentUser, loginSession, logoutSession } from "./api";
import { activateSession, clearSessionCache, getSessionSnapshot, subscribeSession } from "./lifecycle";
import type { SessionCredentials } from "./types";

export const sessionQueryKeys = {
  current: ["session", "current"] as const,
};

export function useCurrentUser() {
  return useQuery({
    queryKey: sessionQueryKeys.current,
    queryFn: ({ signal }) => getCurrentUser(signal),
    staleTime: 5 * 60_000,
  });
}

export function useSessionSnapshot() {
  const client = useQueryClient();
  return useSyncExternalStore(
    useCallback((listener: () => void) => subscribeSession(client, listener), [client]),
    useCallback(() => getSessionSnapshot(client), [client]),
  );
}

async function bootstrapSession(client: QueryClient, signal: AbortSignal): Promise<boolean> {
  const version = clearSessionCache(client, "authenticating");
  const user = await getCurrentUser(signal);
  const company = await getCurrentCompany(signal);
  if (signal.aborted || getSessionSnapshot(client).version !== version) return false;
  client.setQueryData(sessionQueryKeys.current, user);
  client.setQueryData(companyQueryKeys.current, company);
  return activateSession(client, version);
}

type LoginState = {
  phase: "checking" | "anonymous" | "submitting" | "recovery";
  message: string | null;
  retryUntil: number;
};

const initialLoginState: LoginState = { phase: "checking", message: null, retryUntil: 0 };

/** Credentials never enter TanStack mutation variables or its cache. */
export function useLoginSession(returnPath: string) {
  const client = useQueryClient();
  const navigate = useNavigate();
  const [state, setState] = useState<LoginState>(initialLoginState);
  const operation = useRef<AbortController | null>(null);
  const inFlight = useRef(false);
  const mounted = useRef(false);

  const checkSession = useCallback(async (signal: AbortSignal): Promise<void> => {
    try {
      if (await bootstrapSession(client, signal)) {
        if (mounted.current && !signal.aborted) {
          await navigate(routerReturnPath(returnPath), { replace: true });
        }
      }
    } catch (error) {
      if (!mounted.current || signal.aborted) return;
      setState({
        phase: isAuthenticationError(error) ? "anonymous" : "recovery",
        message: isAuthenticationError(error)
          ? null
          : "No se pudo comprobar la sesión y su empresa. Intente comprobarla nuevamente.",
        retryUntil: 0,
      });
    }
  }, [client, navigate, returnPath]);

  useEffect(() => {
    mounted.current = true;
    const controller = new AbortController();
    operation.current = controller;
    void checkSession(controller.signal);
    return () => {
      mounted.current = false;
      controller.abort();
      operation.current?.abort();
    };
  }, [checkSession]);

  async function submit(input: SessionCredentials): Promise<void> {
    if (inFlight.current || state.phase !== "anonymous" || state.retryUntil > Date.now()) return;
    inFlight.current = true;
    const controller = new AbortController();
    operation.current = controller;
    setState({ phase: "submitting", message: null, retryUntil: 0 });
    try {
      await loginSession(input, controller.signal);
      if (mounted.current && !controller.signal.aborted) {
        await checkSession(controller.signal);
      }
    } catch (error) {
      if (!mounted.current || controller.signal.aborted) return;
      if (isApiError(error) && error.status === 429) {
        setState({
          phase: "anonymous",
          message: "Demasiados intentos. Intente nuevamente más tarde.",
          retryUntil: Date.now() + (error.retryAfterSeconds ?? 0) * 1000,
        });
      } else if (isAuthenticationError(error)) {
        setState({ phase: "anonymous", message: "Credenciales inválidas.", retryUntil: 0 });
      } else if (isApiError(error) && (error.status === 400 || error.status === 403)) {
        setState({ phase: "anonymous", message: "No se pudo validar el acceso. Revise los datos e intente nuevamente.", retryUntil: 0 });
      } else {
        setState({
          phase: "recovery",
          message: "No se pudo confirmar el inicio de sesión. Compruebe la sesión antes de volver a intentarlo.",
          retryUntil: 0,
        });
      }
    } finally {
      inFlight.current = false;
    }
  }

  async function retryCheck(): Promise<void> {
    if (inFlight.current) return;
    inFlight.current = true;
    setState(initialLoginState);
    const controller = new AbortController();
    operation.current = controller;
    try {
      await checkSession(controller.signal);
    } finally {
      inFlight.current = false;
    }
  }

  return { ...state, submit, retryCheck };
}

export function useLogoutSession() {
  const client = useQueryClient();
  const [pending, setPending] = useState(false);
  const [message, setMessage] = useState<string | null>(null);
  const inFlight = useRef(false);

  async function submit(): Promise<void> {
    if (inFlight.current) return;
    inFlight.current = true;
    const version = getSessionSnapshot(client).version;
    setPending(true);
    setMessage(null);
    try {
      await logoutSession();
      if (getSessionSnapshot(client).version === version) clearSessionCache(client, "logged-out");
    } catch (error) {
      if (getSessionSnapshot(client).version !== version) return;
      if (isAuthenticationError(error)) {
        clearSessionCache(client, "logged-out");
      } else {
        setMessage("No se pudo confirmar el cierre de sesión. Puede volver a intentarlo.");
      }
    } finally {
      inFlight.current = false;
      setPending(false);
    }
  }

  return { pending, message, submit };
}
