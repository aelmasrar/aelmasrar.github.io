export function normalizeBasePath(value: string): string {
  const cleaned = value.trim().replace(/^\/+|\/+$/g, "");
  if (cleaned && (!/^[\w/-]+$/.test(cleaned) || cleaned.split("/").some((x) => !x || x === "." || x === ".."))) {
    throw new Error("NEXT_PUBLIC_BASE_PATH doit être un chemin comme /data-science-lab");
  }
  return cleaned ? `/${cleaned}` : "";
}
export const basePath = normalizeBasePath(process.env.NEXT_PUBLIC_BASE_PATH ?? (process.env.NODE_ENV === "production" ? "/data-science-lab" : ""));
export function assetPath(path: string, prefix = basePath): string {
  if (/^(https?:|#)/.test(path)) return path;
  const rooted = path.startsWith("/") ? path : `/${path}`;
  return prefix && (rooted === prefix || rooted.startsWith(`${prefix}/`)) ? rooted : `${prefix}${rooted}`;
}
