import { Component, type ReactNode } from "react";

import { clientErrorReporter } from "../shared/observability/clientErrorReporter";

type Props = { children: ReactNode };
type State = { failed: boolean };

export class ErrorBoundary extends Component<Props, State> {
  override state: State = { failed: false };

  static getDerivedStateFromError(): State {
    return { failed: true };
  }

  override componentDidCatch(error: unknown): void {
    clientErrorReporter.report({ category: "render", error });
  }

  override render(): ReactNode {
    if (this.state.failed) {
      return (
        <main className="fatal-error" role="alert">
          <h1>No pudimos mostrar esta página</h1>
          <p>Recarga la aplicación. Si el problema continúa, solicita soporte.</p>
        </main>
      );
    }
    return this.props.children;
  }
}
