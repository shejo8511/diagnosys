import { createContext, useContext } from "react";

import type { CurrentCompany } from "./types";

export const CurrentCompanyContext = createContext<CurrentCompany | null>(null);

export function useCompanyContext(): CurrentCompany {
  const company = useContext(CurrentCompanyContext);
  if (!company) throw new Error("Current Company context is unavailable.");
  return company;
}
