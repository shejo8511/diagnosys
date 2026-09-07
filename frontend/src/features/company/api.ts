import { apiRequest } from "../../api/client";
import type { CurrentCompany } from "./types";

export function getCurrentCompany(signal?: AbortSignal): Promise<CurrentCompany> {
  return apiRequest<CurrentCompany>("/company/current/", { signal });
}
