import { useQuery } from "@tanstack/react-query";

import { getCurrentCompany } from "./api";

export const companyQueryKeys = {
  current: ["company", "current"] as const,
};

export function useCurrentCompany() {
  return useQuery({
    queryKey: companyQueryKeys.current,
    queryFn: ({ signal }) => getCurrentCompany(signal),
    staleTime: 5 * 60_000,
  });
}
