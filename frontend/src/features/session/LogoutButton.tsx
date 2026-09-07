import { useLogoutSession } from "./hooks";

export function LogoutButton() {
  const logout = useLogoutSession();
  return (
    <div className="logout-action">
      <button type="button" disabled={logout.pending} onClick={() => void logout.submit()}>
        {logout.pending ? "Cerrando sesión…" : "Cerrar sesión"}
      </button>
      {logout.pending && <span role="status">Confirmando cierre…</span>}
      {logout.message && <p role="alert">{logout.message}</p>}
    </div>
  );
}
