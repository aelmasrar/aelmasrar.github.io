import catalog from "../../content/catalog.json";
import bibliography from "../../content/references.json";

export const domains = [
  { id: "foundations", label: "Mathematical Foundations", short: "Fondements mathématiques", code: "01", description: "Les structures, les lois et les garanties qui rendent les méthodes compréhensibles." },
  { id: "machine-learning", label: "Machine Learning", short: "Machine Learning", code: "02", description: "De la formulation du risque à l’interprétation des modèles et de leur incertitude." },
  { id: "deep-learning", label: "Deep Learning", short: "Deep Learning", code: "03", description: "Les architectures profondes étudiées par leurs opérateurs et leur dynamique." },
] as const;
export type DomainId = typeof domains[number]["id"];
export type Module = Omit<typeof catalog[number], "domain"> & { domain: DomainId };
export const modules = catalog as Module[];
export const references = bibliography;
export type ReferenceId = keyof typeof bibliography;
export function getModule(slug: string): Module | undefined { return modules.find((m) => m.slug === slug); }
export function getDomain(id: string) { return domains.find((d) => d.id === id); }
export function normalizeSearch(value: string) { return value.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim(); }
export function filterModules(query: string, domain: string = "all", level: string = "all", data = modules): Module[] {
  const terms = normalizeSearch(query).split(/\s+/).filter(Boolean);
  return data.filter((m) => (domain === "all" || m.domain === domain) && (level === "all" || m.level === level) && terms.every((term) => normalizeSearch(`${m.title} ${m.englishTitle} ${m.summary} ${m.prerequisites.join(" ")}`).includes(term)));
}
