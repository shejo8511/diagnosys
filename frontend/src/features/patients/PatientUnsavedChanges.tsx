import { useEffect, useRef, type RefObject } from "react";
import { useBlocker } from "react-router";

type Props = { protect: boolean; pending: boolean; bypass: RefObject<boolean> };

export function PatientUnsavedChanges({ protect, pending, bypass }: Props) {
  const dialog = useRef<HTMLDialogElement>(null);
  const blocker = useBlocker(() => protect && !bypass.current);

  useEffect(() => {
    if (!protect) return;
    const preventExit = (event: BeforeUnloadEvent) => {
      if (bypass.current) return;
      event.preventDefault();
      event.returnValue = "";
    };
    window.addEventListener("beforeunload", preventExit);
    return () => window.removeEventListener("beforeunload", preventExit);
  }, [protect, bypass]);

  useEffect(() => {
    if (blocker.state === "blocked") dialog.current?.showModal();
    else if (dialog.current?.open) dialog.current.close();
  }, [blocker.state]);

  return (
    <dialog ref={dialog} className="patient-navigation-dialog" aria-labelledby="patient-leave-title"
      aria-describedby="patient-leave-description" onCancel={event => { event.preventDefault(); blocker.reset?.(); }}>
      <h2 id="patient-leave-title">¿Salir de la edición?</h2>
      <p id="patient-leave-description">{pending
        ? "El guardado está en curso. Salir no cancela la solicitud: los cambios podrían guardarse."
        : "Tiene cambios sin guardar. Si sale, perderá el borrador de esta página."}</p>
      <div className="patient-navigation-actions">
        <button type="button" onClick={() => blocker.reset?.()}>Seguir editando</button>
        <button type="button" onClick={() => blocker.proceed?.()}>
          {pending ? "Salir de todos modos" : "Salir sin guardar"}
        </button>
      </div>
    </dialog>
  );
}
