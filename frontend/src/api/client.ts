export const API_BASE_PATH = "/api/v1";

export type ApiResponse<T> = { data: T; headers: Headers };

function safeResponseHeaders(source?: Headers): Headers {
  const headers = new Headers();
  for (const name of ["ETag", "Retry-After", "X-Request-ID"]) {
    const value = source?.get(name);
    if (value !== undefined && value !== null) headers.set(name, value);
  }
  return headers;
}

/** Validate HTTP entity-tag syntax only; never interpret the opaque token. */
export function requireStrongEtag(headers: Headers): string {
  const etag = headers.get("ETag");
  if (etag === null || !/^"[\x21\x23-\x7e\x80-\xff]+"$/.test(etag)) {
    throw new ApiError(200, "invalid_etag", "A valid strong resource ETag is required.");
  }
  return etag;
}

type ErrorEnvelope = {
  error: {
    code: string;
    message: string;
    details?: unknown;
  };
};

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null;
}

function parseErrorEnvelope(value: unknown): ErrorEnvelope | null {
  if (!isRecord(value) || !isRecord(value.error)) {
    return null;
  }
  const { code, message, details } = value.error;
  if (typeof code !== "string" || typeof message !== "string") {
    return null;
  }
  return { error: { code, message, details } };
}

function defaultErrorCode(status: number): string {
  if (status === 401 || status === 403) return "authentication_required";
  if (status === 404) return "not_found";
  if (status >= 500) return "server_error";
  return "request_failed";
}

function defaultErrorMessage(status: number): string {
  if (status === 404) return "The requested resource is unavailable.";
  if (status >= 500) return "The service is temporarily unavailable.";
  return "The request could not be completed.";
}

export class ApiError extends Error {
  readonly status: number;
  readonly code: string;
  readonly details: unknown;
  readonly retryAfterSeconds: number | undefined;
  readonly headers: Headers;
  readonly requestId: string | undefined;

  constructor(
    status: number,
    code: string,
    message: string,
    details?: unknown,
    options?: ErrorOptions & { retryAfterSeconds?: number; headers?: Headers },
  ) {
    super(message, options);
    this.name = "ApiError";
    this.status = status;
    this.code = code;
    this.details = details;
    this.retryAfterSeconds = options?.retryAfterSeconds;
    this.headers = safeResponseHeaders(options?.headers);
    this.requestId = this.headers.get("X-Request-ID") ?? undefined;
  }
}

export function parseRetryAfter(value: string | null, now = Date.now()): number | undefined {
  if (value === null || value.length > 128) return undefined;
  const trimmed = value.trim();
  let seconds: number;
  if (/^\d{1,10}$/.test(trimmed)) {
    seconds = Number(trimmed);
  } else if (/^(Mon|Tue|Wed|Thu|Fri|Sat|Sun), /.test(trimmed)) {
    seconds = Math.ceil((Date.parse(trimmed) - now) / 1000);
  } else {
    return undefined;
  }
  return Number.isFinite(seconds) && seconds >= 0 && seconds <= 86_400
    ? seconds
    : undefined;
}

export function isApiError(error: unknown): error is ApiError {
  return error instanceof ApiError;
}

export function isAuthenticationError(error: unknown): boolean {
  return (
    isApiError(error) &&
    (error.status === 401 ||
      (error.status === 403 && error.code === "authentication_required"))
  );
}

export function apiUrl(path: string): string {
  if (!path.startsWith("/") || path.startsWith("//")) {
    throw new TypeError("API paths must be absolute paths within /api/v1.");
  }
  return `${API_BASE_PATH}${path}`;
}

async function parseJson(response: Response): Promise<unknown> {
  try {
    return await response.json();
  } catch {
    throw new ApiError(
      response.status,
      "invalid_response",
      "The service returned an invalid JSON response.",
    );
  }
}

async function apiResponse(
  path: string,
  accept: string,
  init: RequestInit,
): Promise<Response> {
  const headers = new Headers(init.headers);
  headers.set("Accept", accept);

  let response: Response;
  try {
    response = await fetch(apiUrl(path), {
      ...init,
      credentials: "same-origin",
      headers,
    });
  } catch (cause) {
    throw new ApiError(
      0,
      "network_error",
      "The service could not be reached.",
      undefined,
      { cause },
    );
  }

  if (!response.ok) {
    let envelope: ErrorEnvelope | null = null;
    try {
      envelope = parseErrorEnvelope(await response.json());
    } catch {
      // The response body is intentionally not copied into the client error.
    }
    throw new ApiError(
      response.status,
      envelope?.error.code ?? defaultErrorCode(response.status),
      envelope?.error.message ?? defaultErrorMessage(response.status),
      envelope?.error.details,
      { headers: response.headers, retryAfterSeconds: response.status === 429
        ? parseRetryAfter(response.headers.get("Retry-After")) : undefined },
    );
  }

  return response;
}

export async function apiRequest<T>(
  path: string,
  init: RequestInit = {},
): Promise<T> {
  return (await apiRequestWithMetadata<T>(path, init)).data;
}

export async function apiRequestWithMetadata<T>(
  path: string,
  init: RequestInit = {},
): Promise<ApiResponse<T>> {
  const headers = new Headers(init.headers);
  if (init.body !== undefined && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  const response = await apiResponse(path, "application/json", {
    ...init,
    headers,
  });

  if (response.status === 204) {
    return { data: undefined as T, headers: safeResponseHeaders(response.headers) };
  }
  return { data: (await parseJson(response)) as T, headers: safeResponseHeaders(response.headers) };
}

type BinaryRequestOptions = {
  acceptedContentTypes: readonly string[];
  signal?: AbortSignal;
};

function normalizedContentType(value: string | null): string {
  return value?.split(";", 1)[0]?.trim().toLowerCase() ?? "";
}

export async function apiBlobRequest(
  path: string,
  options: BinaryRequestOptions,
): Promise<Blob> {
  const acceptedContentTypes = new Set(
    options.acceptedContentTypes.map((value) => value.toLowerCase()),
  );
  if (acceptedContentTypes.size === 0) {
    throw new TypeError("At least one accepted binary Content-Type is required.");
  }
  const response = await apiResponse(
    path,
    [...acceptedContentTypes].join(", "),
    { signal: options.signal },
  );
  if (!acceptedContentTypes.has(normalizedContentType(response.headers.get("Content-Type")))) {
    throw new ApiError(
      response.status,
      "unexpected_content_type",
      "The service returned an unsupported media type.",
    );
  }
  try {
    return await response.blob();
  } catch (cause) {
    throw new ApiError(
      response.status,
      "invalid_response",
      "The service returned an invalid binary response.",
      undefined,
      { cause },
    );
  }
}

export function userFacingError(error: unknown): string {
  if (!isApiError(error)) return "Ocurrió un error inesperado.";
  if (error.status === 0) return "No se pudo conectar con el servicio.";
  if (error.status === 404) return "El recurso solicitado no está disponible.";
  if (error.status >= 500) return "El servicio no está disponible temporalmente.";
  return "No se pudo completar la solicitud.";
}
