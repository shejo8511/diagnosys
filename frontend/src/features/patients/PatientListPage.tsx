import { Link, useSearchParams } from "react-router";

import { userFacingError } from "../../api/client";
import { Pagination } from "../../shared/components/Pagination";
import { usePatients } from "./hooks";
import { PATIENT_PAGE_SIZE } from "./types";

function pageFromSearch(value: string | null): number {
  const parsed = Number(value);
  return Number.isInteger(parsed) && parsed > 0 ? parsed : 1;
}

export function PatientListPage() {
  const [searchParameters, setSearchParameters] = useSearchParams();
  const page = pageFromSearch(searchParameters.get("page"));
  const patients = usePatients({ page });

  function moveToPage(nextPage: number): void {
    setSearchParameters(nextPage === 1 ? {} : { page: String(nextPage) });
  }

  return (
    <section className="page" aria-labelledby="patient-list-title">
      <header className="page-header">
        <div>
          <p className="eyebrow">Consulta clínica</p>
          <h1 id="patient-list-title">Pacientes</h1>
        </div>
        <Link className="primary-action" to="/patients/new">Nuevo paciente</Link>
      </header>

      {patients.isPending ? (
        <div className="state-card" role="status" aria-live="polite">
          Cargando pacientes…
        </div>
      ) : patients.isError ? (
        <div className="state-card state-card--error" role="alert">
          <h2>No se pudo cargar la lista</h2>
          <p>{userFacingError(patients.error)}</p>
          <button type="button" onClick={() => void patients.refetch()}>
            Reintentar
          </button>
        </div>
      ) : patients.data.results.length === 0 ? (
        <div className="state-card">
          <h2>No hay pacientes para mostrar</h2>
          <p>La empresa actual todavía no tiene resultados disponibles.</p>
        </div>
      ) : (
        <>
          <div className="table-frame">
            <table>
              <caption className="sr-only">Pacientes de la empresa actual</caption>
              <thead>
                <tr>
                  <th scope="col">Paciente</th>
                  <th scope="col">Identificación</th>
                  <th scope="col">Edad</th>
                  <th scope="col"><span className="sr-only">Acción</span></th>
                </tr>
              </thead>
              <tbody>
                {patients.data.results.map((patient) => (
                  <tr key={patient.id}>
                    <td>{patient.full_name}</td>
                    <td>{patient.identification}</td>
                    <td>{patient.age ?? "—"}</td>
                    <td className="table-action">
                      <Link to={`/patients/${patient.id}`}>Ver detalle</Link>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pagination
            ariaLabel="Paginación de pacientes"
            count={patients.data.count}
            hasNext={patients.data.next !== null}
            hasPrevious={patients.data.previous !== null}
            page={page}
            pageSize={PATIENT_PAGE_SIZE}
            onPageChange={moveToPage}
          />
        </>
      )}
    </section>
  );
}
