import { type FormEvent } from "react";
import { Link, useSearchParams } from "react-router";

import { userFacingError } from "../../api/client";
import { Pagination } from "../../shared/components/Pagination";
import { formatDate } from "../../shared/format/date";
import { useExams } from "./hooks";
import {
  DEFAULT_EXAM_ORDERING,
  EXAM_ORDERINGS,
  EXAM_PAGE_SIZE,
  type ExamOrdering,
} from "./types";

function pageFromSearch(value: string | null): number {
  const parsed = Number(value);
  return Number.isInteger(parsed) && parsed > 0 ? parsed : 1;
}

function orderingFromSearch(value: string | null): ExamOrdering {
  return EXAM_ORDERINGS.find((ordering) => ordering === value)
    ?? DEFAULT_EXAM_ORDERING;
}

export function ExamListPage() {
  const [searchParameters, setSearchParameters] = useSearchParams();
  const page = pageFromSearch(searchParameters.get("page"));
  const search = searchParameters.get("search")?.trim() ?? "";
  const ordering = orderingFromSearch(searchParameters.get("ordering"));
  const exams = useExams({ page, search, ordering });

  function updateParameters(next: {
    page?: number;
    search?: string;
    ordering?: ExamOrdering;
  }): void {
    const nextPage = next.page ?? page;
    const nextSearch = next.search ?? search;
    const nextOrdering = next.ordering ?? ordering;
    const parameters = new URLSearchParams();
    if (nextPage > 1) parameters.set("page", String(nextPage));
    if (nextSearch) parameters.set("search", nextSearch);
    if (nextOrdering !== DEFAULT_EXAM_ORDERING) {
      parameters.set("ordering", nextOrdering);
    }
    setSearchParameters(parameters);
  }

  function applySearch(event: FormEvent<HTMLFormElement>): void {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    const searchValue = form.get("search");
    updateParameters({
      page: 1,
      search: typeof searchValue === "string" ? searchValue.trim() : "",
    });
  }

  return (
    <section className="page" aria-labelledby="exam-list-title">
      <header className="page-header">
        <div>
          <p className="eyebrow">Consulta clínica</p>
          <h1 id="exam-list-title">Exámenes</h1>
        </div>
        <p className="read-only-badge">Solo lectura</p>
      </header>

      <div className="filter-bar">
        <form key={search} onSubmit={applySearch} role="search">
          <label htmlFor="exam-search">Buscar por paciente o identificación</label>
          <div className="filter-control-row">
            <input
              id="exam-search"
              name="search"
              type="search"
              defaultValue={search}
              placeholder="Nombre o identificación"
            />
            <button type="submit">Buscar</button>
          </div>
        </form>
        <label className="sort-control" htmlFor="exam-ordering">
          Ordenar por
          <select
            id="exam-ordering"
            value={ordering}
            onChange={(event) => updateParameters({
              page: 1,
              ordering: orderingFromSearch(event.currentTarget.value),
            })}
          >
            <option value="-date_exam">Fecha del examen: reciente primero</option>
            <option value="date_exam">Fecha del examen: antigua primero</option>
            <option value="-date_updated">Actualización: reciente primero</option>
            <option value="date_updated">Actualización: antigua primero</option>
          </select>
        </label>
      </div>

      {exams.isFetching && !exams.isPending && (
        <p className="query-update" role="status" aria-live="polite">
          Actualizando resultados…
        </p>
      )}

      {exams.isPending ? (
        <div className="state-card" role="status" aria-live="polite">
          Cargando exámenes…
        </div>
      ) : exams.isError ? (
        <div className="state-card state-card--error" role="alert">
          <h2>No se pudo cargar la lista</h2>
          <p>{userFacingError(exams.error)}</p>
          <button type="button" onClick={() => void exams.refetch()}>
            Reintentar
          </button>
        </div>
      ) : exams.data.results.length === 0 ? (
        <div className="state-card">
          <h2>No hay exámenes para mostrar</h2>
          <p>No se encontraron resultados en la empresa actual.</p>
        </div>
      ) : (
        <>
          <div className="table-frame">
            <table>
              <caption className="sr-only">Exámenes de la empresa actual</caption>
              <thead>
                <tr>
                  <th scope="col">Fecha</th>
                  <th scope="col">Paciente</th>
                  <th scope="col">Identificación</th>
                  <th scope="col">Tipo</th>
                  <th scope="col"><span className="sr-only">Acción</span></th>
                </tr>
              </thead>
              <tbody>
                {exams.data.results.map((exam) => (
                  <tr key={exam.id}>
                    <td>{formatDate(exam.date_exam)}</td>
                    <td>{exam.patient.full_name}</td>
                    <td>{exam.patient.identification}</td>
                    <td>{exam.type_exam.name}</td>
                    <td className="table-action">
                      <Link to={`/exams/${exam.id}`}>Ver detalle</Link>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Pagination
            ariaLabel="Paginación de exámenes"
            count={exams.data.count}
            hasNext={exams.data.next !== null}
            hasPrevious={exams.data.previous !== null}
            page={page}
            pageSize={EXAM_PAGE_SIZE}
            onPageChange={(nextPage) => updateParameters({ page: nextPage })}
          />
        </>
      )}
    </section>
  );
}
