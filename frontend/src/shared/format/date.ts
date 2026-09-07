export function formatDate(value: string | null): string {
  if (!value) return "No registrada";

  return new Intl.DateTimeFormat("es-EC", {
    dateStyle: "medium",
    timeZone: "UTC",
  }).format(new Date(value));
}
