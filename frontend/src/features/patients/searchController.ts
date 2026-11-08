import { useQueryClient } from "@tanstack/react-query";
import { useCallback, useEffect, useRef, useState } from "react";

import { isApiError, isAuthenticationError } from "../../api/client";
import { clearSessionCache, getSessionSnapshot, subscribeSession } from "../session/lifecycle";
import { searchPatients } from "./api";
import type { PatientOrdering, PatientSearchPage } from "./types";

type SearchState = {
  draft: string;
  submitted: string;
  ordering: PatientOrdering;
  page: number;
  phase: "idle" | "loading" | "ready" | "error";
  data?: PatientSearchPage;
  message?: string;
};
const emptyState = (): SearchState => ({
  draft: "", submitted: "", ordering: "-date_updated", page: 1, phase: "idle",
});

/** Sensitive terms and results live only in this mounted controller, never in
 * TanStack query/mutation caches, URLs or persisted variables. */
export function usePatientSearch() {
  const client = useQueryClient();
  const [state, setState] = useState<SearchState>(emptyState);
  const mounted = useRef(false);
  const active = useRef<AbortController | null>(null);
  const clear = useCallback(() => {
    active.current?.abort();
    active.current = null;
    setState(emptyState());
  }, []);

  useEffect(() => {
    mounted.current = true;
    const unsubscribe = subscribeSession(client, clear);
    return () => {
      mounted.current = false;
      active.current?.abort();
      active.current = null;
      unsubscribe();
    };
  }, [client, clear]);

  async function execute(query: string, ordering: PatientOrdering, page: number): Promise<void> {
    const session = getSessionSnapshot(client);
    if (!mounted.current || session.status !== "active") return;
    if (state.phase === "loading" && state.submitted === query && state.ordering === ordering && state.page === page) return;
    active.current?.abort();
    const controller = new AbortController();
    active.current = controller;
    setState(current => ({ ...current, submitted: query, ordering, page, phase: "loading", data: undefined, message: undefined }));
    try {
      const data = await searchPatients({ query, ordering, page }, controller.signal);
      if (!mounted.current || controller.signal.aborted || session.version !== getSessionSnapshot(client).version) return;
      setState(current => ({ ...current, phase: "ready", data }));
    } catch (error) {
      if (!mounted.current || controller.signal.aborted || session.version !== getSessionSnapshot(client).version) return;
      if (isAuthenticationError(error)) {
        clearSessionCache(client, "expired");
        return;
      }
      let message = "No se pudo completar la búsqueda. Intente nuevamente.";
      if (isApiError(error)) {
        if (error.status === 400) message = "Revise la búsqueda, el orden y la página solicitada.";
        else if (error.status === 403) message = "No se pudo validar la solicitud. Recargue la página antes de volver a buscar.";
        else if (error.status === 429) message = error.retryAfterSeconds === undefined
          ? "Demasiadas búsquedas. Espere antes de volver a intentarlo."
          : `Demasiadas búsquedas. Espere ${error.retryAfterSeconds} segundos antes de volver a intentarlo.`;
        else if (error.status === 0) message = "No se pudo conectar con el servicio. Compruebe su conexión y vuelva a buscar.";
        else if (error.status >= 500) message = "El servicio no está disponible temporalmente. Intente nuevamente más tarde.";
      }
      setState(current => ({ ...current, phase: "error", data: undefined, message }));
    }
  }

  function submit(): void {
    const query = state.draft.trim();
    if ([...query].length < 2 || [...query].length > 128) {
      active.current?.abort();
      setState(current => ({ ...current, phase: "error", data: undefined,
        message: "Escriba entre 2 y 128 caracteres para buscar." }));
      return;
    }
    void execute(query, state.ordering, 1);
  }

  function order(ordering: PatientOrdering): void {
    if (state.submitted) void execute(state.submitted, ordering, 1);
    else setState(current => ({ ...current, ordering, page: 1 }));
  }

  function move(page: number): void {
    if (state.submitted) void execute(state.submitted, state.ordering, page);
    else setState(current => ({ ...current, page }));
  }

  return { ...state, clear, submit, order, move,
    setDraft: (draft: string) => setState(current => ({ ...current, draft })),
    searching: state.submitted !== "",
  };
}
