import { QueryClientProvider, type QueryClient } from "@tanstack/react-query";
import { render, type RenderResult } from "@testing-library/react";
import type { ReactElement } from "react";
import { MemoryRouter } from "react-router";

import {
  createAppQueryClient,
  type AuthenticationRequiredHandler,
} from "../app/queryClient";

export function createTestQueryClient(
  onAuthenticationRequired: AuthenticationRequiredHandler = () => undefined,
): QueryClient {
  const client = createAppQueryClient(onAuthenticationRequired);
  client.setDefaultOptions({ queries: { retry: false } });
  return client;
}

export function renderWithClient(
  element: ReactElement,
  options: { initialEntries?: string[]; client?: QueryClient } = {},
): RenderResult & { client: QueryClient } {
  const client = options.client ?? createTestQueryClient();
  const result = render(
    <QueryClientProvider client={client}>
      <MemoryRouter initialEntries={options.initialEntries ?? ["/"]}>
        {element}
      </MemoryRouter>
    </QueryClientProvider>,
  );
  return { ...result, client };
}
