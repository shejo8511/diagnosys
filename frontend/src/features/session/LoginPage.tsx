import { useEffect, useRef, useState, type FormEvent } from "react";
import { useSearchParams } from "react-router";

import { getSafeReturnPath, LEGACY_LOGIN_PATH } from "../../shared/config/routes";
import { useLoginSession } from "./hooks";

export function LoginPage() {
  const [parameters] = useSearchParams();
  const login = useLoginSession(getSafeReturnPath(parameters.get("returnTo")));
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [now, setNow] = useState(() => Date.now());
  const errorRef = useRef<HTMLDivElement>(null);
  const remaining = Math.max(0, Math.ceil((login.retryUntil - now) / 1000));
  const pending = login.phase === "submitting";

  useEffect(() => {
    if (login.message) errorRef.current?.focus();
  }, [login.message]);

  useEffect(() => {
    if (!login.retryUntil) return;
    const timer = window.setInterval(() => setNow(Date.now()), 1000);
    return () => window.clearInterval(timer);
  }, [login.retryUntil]);

  async function submit(event: FormEvent<HTMLFormElement>): Promise<void> {
    event.preventDefault();
    try {
      await login.submit({ username: username.trim(), password });
    } finally {
      setPassword("");
      setNow(Date.now());
    }
  }

  return (
    <main className="login-page">
      <section className="login-card" aria-labelledby="login-title">
        <div className="login-brand"><span className="brand-mark" aria-hidden="true">D</span><strong>DiagnoSys</strong></div>
        <p className="eyebrow">Bienvenido</p>
        <h1 id="login-title">Iniciar sesión</h1>
        <p className="login-intro">Acceda a su espacio de trabajo.</p>

        {login.message && <div ref={errorRef} tabIndex={-1} className="form-error-summary" role="alert"><p>{login.message}</p></div>}
        {login.phase === "checking" && <p role="status" aria-live="polite">Verificando sesión…</p>}
        {login.phase === "recovery" && <button type="button" onClick={() => void login.retryCheck()}>Comprobar sesión</button>}

        {(login.phase === "anonymous" || pending) && (
          <form className="login-form" aria-label="Iniciar sesión" aria-busy={pending} onSubmit={(event) => void submit(event)}>
            <div className="form-field">
              <label htmlFor="login-username">Usuario</label>
              <input id="login-username" name="username" autoComplete="username" required maxLength={150}
                value={username} disabled={pending} onChange={(event) => setUsername(event.currentTarget.value)} />
            </div>
            <div className="form-field">
              <label htmlFor="login-password">Contraseña</label>
              <input id="login-password" name="password" type="password" autoComplete="current-password" required maxLength={128}
                value={password} disabled={pending} onChange={(event) => setPassword(event.currentTarget.value)} />
            </div>
            <button className="primary-action" type="submit" disabled={pending || remaining > 0}>
              {pending ? "Ingresando…" : "Iniciar sesión"}
            </button>
            {pending && <p role="status" aria-live="polite">Comprobando acceso…</p>}
            {remaining > 0 && <p role="status">Podrá intentarlo nuevamente en {remaining} segundos.</p>}
          </form>
        )}
        <a className="login-legacy-link" href={LEGACY_LOGIN_PATH}>Acceder al sistema clásico</a>
      </section>
    </main>
  );
}
