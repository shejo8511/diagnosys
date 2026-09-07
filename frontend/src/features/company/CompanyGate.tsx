import type { ReactNode } from "react";

import { userFacingError } from "../../api/client";
import { CurrentCompanyContext } from "./context";
import { useCurrentCompany } from "./hooks";

type CompanyGateProps = { children: ReactNode };

export function CompanyGate({ children }: CompanyGateProps) {
  const currentCompany = useCurrentCompany();

  if (currentCompany.isPending) {
    return (
      <main className="bootstrap-state" role="status" aria-live="polite">
        <p>Cargando contexto de la empresa…</p>
      </main>
    );
  }
  if (currentCompany.isError) {
    return (
      <main className="bootstrap-state" role="alert">
        <h1>No se pudo cargar la empresa</h1>
        <p>{userFacingError(currentCompany.error)}</p>
        <button type="button" onClick={() => void currentCompany.refetch()}>
          Reintentar
        </button>
      </main>
    );
  }

  return (
    <CurrentCompanyContext.Provider value={currentCompany.data}>
      {children}
    </CurrentCompanyContext.Provider>
  );
}
