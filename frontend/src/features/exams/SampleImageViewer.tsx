import { useEffect, useRef, type KeyboardEvent } from "react";

import { isApiError, isAuthenticationError } from "../../api/client";
import { useSampleImage } from "./hooks";
import { useSessionSnapshot } from "../session/hooks";

type SampleImageViewerProps = {
  examId: number;
  sampleId: number;
  onClose: () => void;
};

function mediaErrorMessage(error: unknown): string {
  if (isAuthenticationError(error)) return "La sesión ya no está disponible.";
  if (!isApiError(error)) return "La imagen no se pudo mostrar.";
  if (error.status === 403 || error.status === 404) return "Imagen no disponible.";
  if (error.status === 0) return "No se pudo conectar para cargar la imagen.";
  if (error.code === "unexpected_content_type") {
    return "La imagen no se pudo mostrar de forma segura.";
  }
  if (error.status >= 500) return "La imagen no está disponible temporalmente.";
  return "La imagen no se pudo mostrar.";
}

function canRetryMedia(error: unknown): boolean {
  return !isApiError(error) || error.status === 0 || error.status >= 500;
}

function ClinicalImage({ blob }: { blob: Blob }) {
  const imageRef = useRef<HTMLImageElement>(null);

  useEffect(() => {
    const objectUrl = URL.createObjectURL(blob);
    const image = imageRef.current;
    if (image) image.src = objectUrl;
    return () => {
      image?.removeAttribute("src");
      URL.revokeObjectURL(objectUrl);
    };
  }, [blob]);

  return (
    <img
      ref={imageRef}
      className="clinical-image"
      alt="Muestra del examen"
    />
  );
}

export function SampleImageViewer(props: SampleImageViewerProps) {
  const session = useSessionSnapshot();
  if (session.status !== "active") return <p role="alert">La sesión ya no está disponible.</p>;
  return <ActiveSampleImageViewer {...props} />;
}

function ActiveSampleImageViewer({
  examId,
  sampleId,
  onClose,
}: SampleImageViewerProps) {
  const image = useSampleImage(examId, sampleId);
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
      className="clinical-image-viewer"
      role="dialog"
      aria-modal="false"
      aria-labelledby="clinical-image-title"
      onKeyDown={handleKeyDown}
    >
      <header>
        <h3 id="clinical-image-title">Imagen clínica de la muestra</h3>
        <button ref={closeButtonRef} type="button" onClick={onClose}>
          Cerrar imagen
        </button>
      </header>

      {image.isPending && (
        <p role="status" aria-live="polite">
          Cargando imagen…
        </p>
      )}

      {image.isError && (
        <div className="clinical-image-error" role="alert">
          <p>{mediaErrorMessage(image.error)}</p>
          {canRetryMedia(image.error) && (
            <button type="button" onClick={() => void image.refetch()}>
              Reintentar imagen
            </button>
          )}
        </div>
      )}

      {image.data && <ClinicalImage blob={image.data} />}
    </section>
  );
}
