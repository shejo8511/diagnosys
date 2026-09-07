import { Link, useRouteError } from "react-router";

import { clientErrorReporter } from "../shared/observability/clientErrorReporter";

export function RouteErrorPage() {
  const error = useRouteError();
  clientErrorReporter.report({ category: "route", error });
  return (
    <main className="fatal-error" role="alert">
      <h1>Página no disponible</h1>
      <p>No pudimos abrir esta ruta de forma segura.</p>
      <Link to="/">Volver al inicio</Link>
    </main>
  );
}
