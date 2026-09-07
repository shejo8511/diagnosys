import { NavLink, Outlet } from "react-router";

import { useCompanyContext } from "../features/company/context";
import { useSessionUser } from "../features/session/context";
import { LogoutButton } from "../features/session/LogoutButton";
import { LEGACY_HOME_PATH } from "../shared/config/routes";

function displayName(firstName: string, lastName: string, username: string): string {
  const fullName = `${firstName} ${lastName}`.trim();
  return fullName || username;
}

export function AppShell() {
  const user = useSessionUser();
  const company = useCompanyContext();

  return (
    <div className="app-layout">
      <a className="skip-link" href="#main-content">Saltar al contenido</a>
      <header className="app-header">
        <div className="brand-block">
          <span className="brand-mark" aria-hidden="true">D</span>
          <div>
            <strong>DiagnoSys</strong>
            <span>{company.company_name}</span>
          </div>
        </div>
        <div className="user-block">
          <span>{displayName(user.first_name, user.last_name, user.username)}</span>
          <small>{company.membership.name}</small>
          <LogoutButton />
        </div>
      </header>
      <div className="app-body">
        <nav className="primary-nav" aria-label="Navegación principal">
          <NavLink end to="/">Inicio</NavLink>
          <NavLink to="/patients">Pacientes</NavLink>
          <NavLink to="/exams">Exámenes</NavLink>
          <a href={LEGACY_HOME_PATH}>Volver al sistema clásico</a>
        </nav>
        <main id="main-content" className="main-content">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
