import { useRef, useState, type MouseEvent } from "react";
import { Link, useParams } from "react-router";

import { isApiError, userFacingError } from "../../api/client";
import { formatDate } from "../../shared/format/date";
import { ExamReportViewer } from "./ExamReportViewer";
import { useExam } from "./hooks";
import { SampleImageViewer } from "./SampleImageViewer";

function examIdFromRoute(value: string | undefined): number | null {
  const parsed = Number(value);
  return Number.isInteger(parsed) && parsed > 0 ? parsed : null;
}

function clinicalText(value: string | null): string {
  return value?.trim() || "No registrado";
}

type SelectedSample = {
  examId: number;
  sampleId: number;
};

export function ExamDetailPage() {
  const { examId: routeExamId } = useParams();
  const examId = examIdFromRoute(routeExamId);
  const exam = useExam(examId);
  const [selectedSample, setSelectedSample] = useState<SelectedSample | null>(null);
  const [selectedReportExamId, setSelectedReportExamId] = useState<number | null>(null);
  const imageTriggerRef = useRef<HTMLButtonElement | null>(null);
  const reportTriggerRef = useRef<HTMLButtonElement | null>(null);

  const openImage = (
    selectedExamId: number,
    sampleId: number,
    event: MouseEvent<HTMLButtonElement>,
  ): void => {
    imageTriggerRef.current = event.currentTarget;
    setSelectedReportExamId(null);
    setSelectedSample({ examId: selectedExamId, sampleId });
  };

  const closeImage = (): void => {
    imageTriggerRef.current?.focus();
    setSelectedSample(null);
  };

  const openReport = (
    selectedExamId: number,
    event: MouseEvent<HTMLButtonElement>,
  ): void => {
    reportTriggerRef.current = event.currentTarget;
    setSelectedSample(null);
    setSelectedReportExamId(selectedExamId);
  };

  const closeReport = (): void => {
    reportTriggerRef.current?.focus();
    setSelectedReportExamId(null);
  };

  if (examId === null) {
    return (
      <section className="page state-card" role="alert">
        <h1>Examen no disponible</h1>
        <p>El identificador solicitado no es válido.</p>
        <Link to="/exams">Volver a exámenes</Link>
      </section>
    );
  }

  if (exam.isPending) {
    return (
      <section className="page state-card" role="status" aria-live="polite">
        Cargando detalle del examen…
      </section>
    );
  }

  if (exam.isError) {
    const notFound = isApiError(exam.error) && exam.error.status === 404;
    return (
      <section className="page state-card" role="alert">
        <h1>{notFound ? "Examen no disponible" : "No se pudo cargar el examen"}</h1>
        <p>
          {notFound
            ? "El registro solicitado no existe o no está disponible."
            : userFacingError(exam.error)}
        </p>
        {!notFound && (
          <button type="button" onClick={() => void exam.refetch()}>
            Reintentar
          </button>
        )}
        <Link to="/exams">Volver a exámenes</Link>
      </section>
    );
  }

  return (
    <section className="page" aria-labelledby="exam-detail-title">
      <Link className="back-link" to="/exams">← Volver a exámenes</Link>
      <header className="page-header">
        <div>
          <p className="eyebrow">Detalle de examen</p>
          <h1 id="exam-detail-title">{exam.data.type_exam.name}</h1>
          <p>{exam.data.patient.full_name}</p>
        </div>
        <p className="read-only-badge">Solo lectura</p>
      </header>

      <dl className="detail-grid">
        <div>
          <dt>Paciente</dt>
          <dd>
            <Link to={`/patients/${exam.data.patient.id}`}>
              {exam.data.patient.full_name}
            </Link>
          </dd>
        </div>
        <div>
          <dt>Identificación</dt>
          <dd>{exam.data.patient.identification}</dd>
        </div>
        <div>
          <dt>Fecha del examen</dt>
          <dd>{formatDate(exam.data.date_exam)}</dd>
        </div>
        <div>
          <dt>Estado</dt>
          <dd>{exam.data.enabled ? "Activo" : "Inactivo"}</dd>
        </div>
      </dl>

      <section className="content-section" aria-labelledby="clinical-summary-title">
        <h2 id="clinical-summary-title">Resumen clínico</h2>
        <dl className="narrative-grid">
          <div>
            <dt>Motivo del examen</dt>
            <dd>{clinicalText(exam.data.exam_reason)}</dd>
          </div>
          <div>
            <dt>Diagnóstico general</dt>
            <dd>{clinicalText(exam.data.diagnostic_general)}</dd>
          </div>
          <div>
            <dt>Resultados</dt>
            <dd>{clinicalText(exam.data.results)}</dd>
          </div>
          <div>
            <dt>Procedimientos adicionales</dt>
            <dd>{clinicalText(exam.data.additional_procedures)}</dd>
          </div>
        </dl>
      </section>

      <section className="content-section" aria-labelledby="report-view-title">
        <div className="section-heading-row">
          <h2 id="report-view-title">Informe clínico</h2>
          <span>Solo lectura</span>
        </div>
        <p>
          Consulte un informe previamente generado. Esta acción no genera ni
          modifica el informe.
        </p>
        <button
          className="report-view-action"
          type="button"
          onClick={(event) => openReport(exam.data.id, event)}
        >
          Ver informe
        </button>
        {selectedReportExamId === exam.data.id && (
          <ExamReportViewer
            key={selectedReportExamId}
            examId={selectedReportExamId}
            onClose={closeReport}
          />
        )}
      </section>

      <section className="content-section" aria-labelledby="sample-list-title">
        <div className="section-heading-row">
          <h2 id="sample-list-title">Muestras registradas</h2>
          <span>{exam.data.samples.length}</span>
        </div>
        {exam.data.samples.length === 0 ? (
          <p>No hay muestras registradas para este examen.</p>
        ) : (
          <div className="sample-list">
            {exam.data.samples.map((sample) => (
              <article className="sample-card" key={sample.id}>
                <h3>{sample.name}</h3>
                <dl>
                  <div>
                    <dt>Fecha</dt>
                    <dd>{formatDate(sample.save_date)}</dd>
                  </div>
                  <div>
                    <dt>Incluida en informe</dt>
                    <dd>{sample.select ? "Sí" : "No"}</dd>
                  </div>
                  <div>
                    <dt>Diagnóstico</dt>
                    <dd>{clinicalText(sample.diagnostic)}</dd>
                  </div>
                </dl>
                <button
                  className="sample-image-action"
                  type="button"
                  onClick={(event) => openImage(exam.data.id, sample.id, event)}
                >
                  Ver imagen
                </button>
              </article>
            ))}
          </div>
        )}
        {selectedSample?.examId === exam.data.id && (
          <SampleImageViewer
            key={`${selectedSample.examId}:${selectedSample.sampleId}`}
            examId={selectedSample.examId}
            sampleId={selectedSample.sampleId}
            onClose={closeImage}
          />
        )}
        <p className="scope-note">
          Las imágenes se cargan únicamente cuando usted solicita verlas.
        </p>
      </section>

      <aside className="legacy-action" aria-labelledby="legacy-exam-title">
        <div>
          <h2 id="legacy-exam-title">¿Necesita el flujo clínico completo?</h2>
          <p>La captura, edición y generación de informes siguen en el sistema clásico.</p>
        </div>
        <a href={`/exam/stream/detailExams/${exam.data.id}/`}>
          Abrir examen en el sistema clásico
        </a>
      </aside>
    </section>
  );
}
