import notebookManifest from "../../content/notebooks.json";
export interface NotebookResource {
  moduleSlug: string;
  problem: string;
  objectives: string[];
  skills: string[];
  prerequisites: string[];
  ipynbPath: string;
  htmlPath: string;
  figures: { path: string; caption: string }[];
  executedAt: string;
  summary: string[];
  durationSeconds: number;
}
export const notebookResources: NotebookResource[] = notebookManifest;
export function getNotebook(slug: string) { return notebookResources.find((n) => n.moduleSlug === slug); }
export function colabUrl(repository: string | undefined, branch: string, path: string): string | undefined {
  if (!repository) return undefined;
  if (!/^[\w.-]+\/[\w.-]+$/.test(repository) || !path.endsWith(".ipynb") || path.split("/").some((x) => x === ".." || !x)) throw new Error("Dépôt ou chemin de notebook invalide");
  return `https://colab.research.google.com/github/${repository}/blob/${encodeURIComponent(branch)}/${path.split("/").map(encodeURIComponent).join("/")}`;
}
