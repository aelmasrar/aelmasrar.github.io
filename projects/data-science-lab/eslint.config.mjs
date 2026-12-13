// Les images scientifiques locales sont servies directement dans cet export statique.
import { defineConfig, globalIgnores } from "eslint/config";
import nextVitals from "eslint-config-next/core-web-vitals";
import nextTs from "eslint-config-next/typescript";
export default defineConfig([...nextVitals, ...nextTs, { rules: { "@next/next/no-img-element": "off" } }, globalIgnores(["out/**", ".next/**", "next-env.d.ts", "tmp/**", ".venv/**", "test-results/**", "playwright-report/**", ".private-audit/**", ".internal/**", ".local-tools/**"])]);
