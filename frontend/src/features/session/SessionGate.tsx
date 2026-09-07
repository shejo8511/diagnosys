import type { ReactNode } from "react";
import { Navigate, useInRouterContext, useLocation } from "react-router";

import { isAuthenticationError, userFacingError } from "../../api/client";
import { REACT_LOGIN_PATH, applicationPath, reactLoginRoute } from "../../shared/config/routes";
import { CurrentUserContext } from "./context";
import { useCurrentUser, useSessionSnapshot } from "./hooks";

type SessionGateProps = { children: ReactNode };

export function SessionGate({ children }: SessionGateProps) {
  const session = useSessionSnapshot();
  const inRouter = useInRouterContext();
  if (session.status !== "active") {
    return (
      <>
        {inRouter && <SessionRedirect expired={session.status === "expired"} />}
        <main className="bootstrap-state" role="alert">
          <h1>La sesión terminó</h1>
          <p>Inicie sesión para continuar.</p>
          <a href={REACT_LOGIN_PATH}>Ir a iniciar sesión</a>
        </main>
      </>
    );
  }
  return <CurrentSessionGate>{children}</CurrentSessionGate>;
}

function SessionRedirect({ expired }: { expired: boolean }) {
  const location = useLocation();
  return <Navigate replace to={reactLoginRoute(expired ? applicationPath(location.pathname) : undefined)} />;
}

function CurrentSessionGate({ children }: SessionGateProps) {
  const currentUser = useCurrentUser();

  if (currentUser.isPending) {
    return (
      <main className="bootstrap-state" role="status" aria-live="polite">
        <p>Verificando sesión…</p>
      </main>
    );
  }

  if (currentUser.isError) {
    if (isAuthenticationError(currentUser.error)) {
      return (
        <main className="bootstrap-state" role="alert">
          <h1>La sesión terminó</h1>
          <p>Inicie sesión para continuar.</p>
          <a href={REACT_LOGIN_PATH}>Ir a iniciar sesión</a>
        </main>
      );
    }
    return (
      <main className="bootstrap-state" role="alert">
        <h1>No se pudo iniciar la aplicación</h1>
        <p>{userFacingError(currentUser.error)}</p>
        <button type="button" onClick={() => void currentUser.refetch()}>
          Reintentar
        </button>
      </main>
    );
  }

  return (
    <CurrentUserContext.Provider value={currentUser.data}>
      {children}
    </CurrentUserContext.Provider>
  );
}
