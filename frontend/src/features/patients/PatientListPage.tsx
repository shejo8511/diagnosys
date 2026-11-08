import { useEffect, useRef } from "react";
import { Link } from "react-router";

import { userFacingError } from "../../api/client";
import { Pagination } from "../../shared/components/Pagination";
import { usePatients } from "./hooks";
import { usePatientSearch } from "./searchController";
import { PATIENT_ORDERINGS, PATIENT_PAGE_SIZE, type PatientOrdering } from "./types";

const orderLabels: Record<PatientOrdering, string> = {
  "-date_updated": "Actualizados recientemente",
  date_updated: "Actualizados hace más tiempo",
  full_name: "Nombre: A a Z",
  "-full_name": "Nombre: Z a A",
};

export function PatientListPage() {
  const search = usePatientSearch();
  const patients = usePatients({ page: search.page,
    ...(search.ordering !== "-date_updated" ? { ordering: search.ordering } : {}),
  }, !search.searching);
  const errorSummary = useRef<HTMLDivElement>(null);
  const searchField = useRef<HTMLInputElement>(null);
  const loading = search.searching ? search.phase === "loading" : patients.isPending;
  const data = search.searching ? search.data : patients.data;
  const searchError = search.phase === "error";

  useEffect(() => {
    if (searchError) errorSummary.current?.focus();
  }, [searchError, search.message]);

  function clear(): void {
    search.clear();
    searchField.current?.focus();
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

      <div className="filter-bar patient-search-controls">
        <form onSubmit={event => { event.preventDefault(); search.submit(); }} autoComplete="off">
          <label htmlFor="patient-search">Buscar por nombre o identificación</label>
          <div className="filter-control-row">
            <input id="patient-search" ref={searchField} type="search" autoComplete="off" spellCheck={false}
              value={search.draft} onChange={event => search.setDraft(event.currentTarget.value)}
              aria-describedby="patient-search-help" aria-invalid={searchError || undefined} />
            <button type="submit" disabled={loading && search.searching && search.draft.trim() === search.submitted}>Buscar</button>
            <button type="button" onClick={clear}>Limpiar</button>
          </div>
          <p id="patient-search-help" className="patient-search-help">Escriba al menos 2 caracteres y pulse Buscar.</p>
        </form>
        <div className="sort-control">
          <label htmlFor="patient-search-order">Ordenar pacientes</label>
          <select id="patient-search-order" value={search.ordering}
            onChange={event => search.order(event.currentTarget.value as PatientOrdering)}>
            {PATIENT_ORDERINGS.map(order => <option key={order} value={order}>{orderLabels[order]}</option>)}
          </select>
        </div>
      </div>

      {searchError && <div ref={errorSummary} tabIndex={-1} className="state-card state-card--error" role="alert">
        <h2>No se pudo completar la búsqueda</h2>
        <p>{search.message}</p>
      </div>}

      {loading ? (
        <div className="state-card" role="status" aria-live="polite">
          {search.searching ? "Buscando pacientes…" : "Cargando pacientes…"}
        </div>
      ) : !search.searching && patients.isError ? (
        <div className="state-card state-card--error" role="alert">
          <h2>No se pudo cargar la lista</h2>
          <p>{userFacingError(patients.error)}</p>
          <button type="button" onClick={() => void patients.refetch()}>Reintentar</button>
        </div>
      ) : data && (
        <>
          <p className="patient-result-count" aria-live="polite" aria-atomic="true">
            {data.count === 1 ? "1 paciente encontrado" : `${data.count} pacientes encontrados`}
          </p>
          {data.results.length === 0 ? (
            <div className="state-card" role="status">
              <h2>No hay pacientes para mostrar</h2>
              <p>{search.searching ? "Pruebe otra búsqueda o pulse Limpiar para ver la lista completa."
                : "La empresa actual todavía no tiene resultados disponibles."}</p>
            </div>
          ) : (
            <>
              <div className="table-frame">
                <table>
                  <caption className="sr-only">Pacientes de la empresa actual</caption>
                  <thead><tr>
                    <th scope="col">Paciente</th>
                    <th scope="col">Identificación</th>
                    <th scope="col">Edad</th>
                    <th scope="col"><span className="sr-only">Acción</span></th>
                  </tr></thead>
                  <tbody>{data.results.map(patient => <tr key={patient.id}>
                    <td>{patient.full_name}</td>
                    <td>{patient.identification}</td>
                    <td>{patient.age ?? "—"}</td>
                    <td className="table-action">
                      <Link to={`/patients/${patient.id}`}>Ver detalle</Link>
                    </td>
                  </tr>)}</tbody>
                </table>
              </div>
              <Pagination ariaLabel="Paginación de pacientes" count={data.count}
                hasNext={search.searching ? search.page < (search.data?.total_pages ?? 1) : patients.data?.next != null}
                hasPrevious={search.searching ? search.page > 1 : patients.data?.previous != null}
                page={search.page} pageSize={PATIENT_PAGE_SIZE} onPageChange={search.move} />
            </>
          )}
        </>
      )}
    </section>
  );
}
