type PaginationProps = {
  ariaLabel: string;
  count: number;
  hasNext: boolean;
  hasPrevious: boolean;
  page: number;
  pageSize: number;
  onPageChange: (page: number) => void;
};

export function Pagination({
  ariaLabel,
  count,
  hasNext,
  hasPrevious,
  page,
  pageSize,
  onPageChange,
}: PaginationProps) {
  const pageCount = Math.max(1, Math.ceil(count / pageSize));

  return (
    <nav className="pagination" aria-label={ariaLabel}>
      <button
        type="button"
        disabled={!hasPrevious || page <= 1}
        onClick={() => onPageChange(page - 1)}
      >
        Anterior
      </button>
      <p aria-live="polite">
        Página {page} de {pageCount}
      </p>
      <button
        type="button"
        disabled={!hasNext}
        onClick={() => onPageChange(page + 1)}
      >
        Siguiente
      </button>
    </nav>
  );
}
