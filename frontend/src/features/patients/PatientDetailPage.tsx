import { Link, useLocation, useParams } from "react-router";

import { isApiError, userFacingError } from "../../api/client";
import { formatDate } from "../../shared/format/date";
import { usePatient } from "./hooks";
import { patientIdFromRoute } from "./formModel";

export function PatientDetailPage() {
  const { patientId: routePatientId } = useParams();
  const patientId = patientIdFromRoute(routePatientId);
  const patient = usePatient(patientId);
  const location = useLocation();

  if (patientId === null) {
    return (
      <section className="page state-card" role="alert">
        <h1>Paciente no disponible</h1>
        <p>El identificador solicitado no es válido.</p>
        <Link to="/patients">Volver a pacientes</Link>
      </section>
    );
  }

  if (patient.isPending) {
    return (
      <section className="page state-card" role="status" aria-live="polite">
        Cargando detalle del paciente…
      </section>
    );
  }

  if (patient.isError) {
    const notFound = isApiError(patient.error) && patient.error.status === 404;
    return (
      <section className="page state-card" role="alert">
        <h1>{notFound ? "Paciente no disponible" : "No se pudo cargar el paciente"}</h1>
        <p>
          {notFound
            ? "El registro solicitado no existe o no está disponible."
            : userFacingError(patient.error)}
        </p>
        {!notFound && (
          <button type="button" onClick={() => void patient.refetch()}>
            Reintentar
          </button>
        )}
        <Link to="/patients">Volver a pacientes</Link>
      </section>
    );
  }

  return (
    <section className="page" aria-labelledby="patient-detail-title">
      <Link className="back-link" to="/patients">← Volver a pacientes</Link>
      {(location.state as { patientUpdated?: boolean } | null)?.patientUpdated === true &&
        <p className="patient-save-success" role="status">Paciente actualizado.</p>}
      <header className="page-header">
        <div>
          <p className="eyebrow">Ficha de paciente</p>
          <h1 id="patient-detail-title">{patient.data.patient.full_name}</h1>
        </div>
        <Link to={`/patients/${patientId}/edit`}>Editar paciente</Link>
      </header>
      <dl className="detail-grid">
        <div>
          <dt>Identificación</dt>
          <dd>{patient.data.patient.identification}</dd>
        </div>
        <div>
          <dt>Fecha de nacimiento</dt>
          <dd>{formatDate(patient.data.patient.birthday)}</dd>
        </div>
        <div>
          <dt>Edad</dt>
          <dd>{patient.data.patient.age ?? "No registrada"}</dd>
        </div>
        <div>
          <dt>Estado</dt>
          <dd>{patient.data.patient.enabled ? "Activo" : "Inactivo"}</dd>
        </div>
      </dl>
    </section>
  );
}
