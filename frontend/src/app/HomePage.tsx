import { Link } from "react-router";

import { useCompanyContext } from "../features/company/context";

export function HomePage() {
  const company = useCompanyContext();
  return (
    <section className="page welcome" aria-labelledby="welcome-title">
      <p className="eyebrow">Espacio de trabajo moderno</p>
      <h1 id="welcome-title">{company.company_name}</h1>
      <p>
        La primera función migrada permite consultar pacientes sin modificar
        registros clínicos ni reemplazar los flujos existentes.
      </p>
      <Link className="primary-action" to="/patients">Consultar pacientes</Link>
    </section>
  );
}
