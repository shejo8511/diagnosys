import { useEffect, useRef, type KeyboardEvent } from "react";

import { isApiError, isAuthenticationError } from "../../api/client";
import { useExamReportFile } from "./hooks";
import { useSessionSnapshot } from "../session/hooks";

type ExamReportViewerProps = {
  examId: number;
  onClose: () => void;
};

function reportErrorMessage(error: unknown): string {
  if (isAuthenticationError(error)) return "La sesión ya no está disponible.";
  if (!isApiError(error)) return "El informe no se pudo mostrar.";
  if (error.status === 403 || error.status === 404) return "Informe no disponible.";
  if (error.status === 0) return "No se pudo conectar para cargar el informe.";
  if (error.code === "unexpected_content_type") {
    return "El informe no se pudo mostrar de forma segura.";
  }
  if (error.status >= 500) return "El informe no está disponible temporalmente.";
  return "El informe no se pudo mostrar.";
}

function canRetryReport(error: unknown): boolean {
  return !isApiError(error) || error.status === 0 || error.status >= 500;
}

function ClinicalReportFrame({ blob }: { blob: Blob }) {
  const frameRef = useRef<HTMLIFrameElement>(null);

  useEffect(() => {
    const objectUrl = URL.createObjectURL(blob);
    const frame = frameRef.current;
    if (frame) frame.src = objectUrl;
    return () => {
      frame?.removeAttribute("src");
      URL.revokeObjectURL(objectUrl);
    };
  }, [blob]);

  return (
    <iframe
      ref={frameRef}
      className="clinical-report-frame"
      title="Informe clínico del examen"
    />
  );
}

export function ExamReportViewer(props: ExamReportViewerProps) {
  const session = useSessionSnapshot();
  if (session.status !== "active") return <p role="alert">La sesión ya no está disponible.</p>;
  return <ActiveExamReportViewer {...props} />;
}

function ActiveExamReportViewer({ examId, onClose }: ExamReportViewerProps) {
  const report = useExamReportFile(examId);
  const closeButtonRef = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    closeButtonRef.current?.focus();
  }, []);

  const handleKeyDown = (event: KeyboardEvent<HTMLElement>): void => {
    if (event.key === "Escape") {
      event.preventDefault();
      onClose();
    }
  };

  return (
    <section
      className="clinical-report-viewer"
      role="dialog"
      aria-modal="false"
      aria-labelledby="clinical-report-title"
      onKeyDown={handleKeyDown}
    >
      <header>
        <h3 id="clinical-report-title">Informe clínico</h3>
        <button ref={closeButtonRef} type="button" onClick={onClose}>
          Cerrar informe
        </button>
      </header>

      {report.isPending && (
        <p role="status" aria-live="polite">
          Cargando informe…
        </p>
      )}

      {report.isError && (
        <div className="clinical-report-error" role="alert">
          <p>{reportErrorMessage(report.error)}</p>
          {canRetryReport(report.error) && (
            <button type="button" onClick={() => void report.refetch()}>
              Reintentar informe
            </button>
          )}
        </div>
      )}

      {report.data && <ClinicalReportFrame blob={report.data} />}
    </section>
  );
}
