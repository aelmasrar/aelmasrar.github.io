import { describe,it,expect } from "vitest";
import { filterModules,modules,domains,normalizeSearch } from "@/lib/catalog";
import { assetPath,normalizeBasePath } from "@/lib/paths";
import { colabUrl,notebookResources } from "@/lib/notebooks";

describe("Catalogue et recherche locale",()=>{
 it("couvre les trois domaines avec des identifiants uniques",()=>{expect(new Set(modules.map(m=>m.slug)).size).toBe(modules.length);expect(new Set(modules.map(m=>m.domain))).toEqual(new Set(domains.map(d=>d.id)));});
 it("cherche sans distinguer accents et casse",()=>{expect(normalizeSearch(" RÉGRESSION ")).toBe("regression");expect(filterModules("DECOMPOSITIONS")[0].slug).toBe("linear-algebra");});
 it("reconnaît les titres anglais et les prérequis",()=>{expect(filterModules("Backpropagation")[0].slug).toBe("backpropagation");expect(filterModules("SVD").some(m=>m.slug==="linear-algebra")).toBe(true);});
 it("combine les mots et les filtres",()=>{expect(filterModules("regularized regression", "machine-learning","M2").map(m=>m.slug)).toEqual(["linear-models"]);expect(filterModules("regression", "deep-learning")).toEqual([]);expect(filterModules("absent")).toEqual([]);});
 it("ne crée aucune ressource notebook sans exécution",()=>{expect(notebookResources.length).toBe(modules.length);for(const n of notebookResources){expect(n.summary.length).toBeGreaterThan(0);expect(n.executedAt).toMatch(/^\d{4}-/);expect(n.ipynbPath).toMatch(/\.ipynb$/);}});
});
describe("Chemins GitHub Pages",()=>{
 it("normalise le préfixe et accepte une publication à la racine",()=>{expect(normalizeBasePath(" /science/ ")).toBe("/science");expect(normalizeBasePath("")).toBe("");});
 it.each(["https://example.com","/../foo","/a//b","/a?b","/a#b"])("rejette un préfixe dangereux : %s",value=>{expect(()=>normalizeBasePath(value)).toThrow();});
 it("préfixe les ressources sans duplication",()=>{expect(assetPath("/pdfs/cours.pdf","/lab")).toBe("/lab/pdfs/cours.pdf");expect(assetPath("/lab/pdfs/cours.pdf","/lab")).toBe("/lab/pdfs/cours.pdf");expect(assetPath("#partie","/lab")).toBe("#partie");});
 it("construit Colab seulement avec un dépôt réel configuré",()=>{expect(colabUrl(undefined,"main","notebooks/a.ipynb")).toBeUndefined();expect(colabUrl("aelmasrar/data-science-lab","main","notebooks/a.ipynb")).toBe("https://colab.research.google.com/github/aelmasrar/data-science-lab/blob/main/notebooks/a.ipynb");expect(()=>colabUrl("owner/repo","main","../a.ipynb")).toThrow();});
});
