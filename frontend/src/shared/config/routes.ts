export const APP_BASE_PATH =
  import.meta.env.BASE_URL === "/"
    ? "/"
    : import.meta.env.BASE_URL.replace(/\/$/, "");

export const LEGACY_LOGIN_PATH = "/user/signin/";
export const LEGACY_HOME_PATH = "/user/home/";
export const APP_HOME_PATH = APP_BASE_PATH === "/" ? "/" : `${APP_BASE_PATH}/`;
export const REACT_LOGIN_PATH = `${APP_HOME_PATH}login`;

/** Return only a canonical application pathname, never search/form state. */
export function getSafeReturnPath(value: unknown): string {
  if (typeof value !== "string" || value.length > 2048 || value.includes("\\") ||
    [...value].some((character) => character.charCodeAt(0) <= 32 || character.charCodeAt(0) === 127)) {
    return APP_HOME_PATH;
  }
  const path = value.split(/[?#]/, 1)[0] ?? "";
  if (path === APP_BASE_PATH) return APP_HOME_PATH;
  if (!path.startsWith(APP_HOME_PATH) || path.startsWith("//") || path.includes("%")) {
    return APP_HOME_PATH;
  }
  // React Router matches this route case-insensitively by default.
  const normalizedPath = path.toLowerCase();
  const loginPath = REACT_LOGIN_PATH.toLowerCase();
  if (normalizedPath === loginPath || normalizedPath.startsWith(`${loginPath}/`)) {
    return APP_HOME_PATH;
  }
  try {
    if (new URL(path, "https://return.example.invalid").pathname !== path) return APP_HOME_PATH;
  } catch {
    return APP_HOME_PATH;
  }
  return path;
}

export function reactLoginRoute(returnPath?: string): string {
  return returnPath === undefined
    ? "/login"
    : `/login?returnTo=${encodeURIComponent(getSafeReturnPath(returnPath))}`;
}

export function applicationPath(routerPath: string): string {
  return `${APP_HOME_PATH}${routerPath.replace(/^\//, "")}`;
}

export function routerReturnPath(value: unknown): string {
  const path = getSafeReturnPath(value);
  return APP_BASE_PATH === "/" ? path : path.slice(APP_BASE_PATH.length);
}

type SafeLocation = Pick<Location, "pathname" | "search">;

export function buildLegacyLoginUrl(location: SafeLocation): string {
  const currentPath = `${location.pathname}${location.search}`;
  const withinModernApp =
    APP_BASE_PATH === "/" ||
    location.pathname === APP_BASE_PATH ||
    location.pathname.startsWith(`${APP_BASE_PATH}/`);

  if (!withinModernApp) return LEGACY_LOGIN_PATH;
  return `${LEGACY_LOGIN_PATH}?next=${encodeURIComponent(currentPath)}`;
}
