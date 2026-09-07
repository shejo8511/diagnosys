import { createContext, useContext } from "react";

import type { CurrentUser } from "./types";

export const CurrentUserContext = createContext<CurrentUser | null>(null);

export function useSessionUser(): CurrentUser {
  const user = useContext(CurrentUserContext);
  if (!user) throw new Error("Current user context is unavailable.");
  return user;
}
