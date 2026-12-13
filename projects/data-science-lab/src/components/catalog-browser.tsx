"use client";
import { useEffect, useRef, useState, useSyncExternalStore } from "react";
import Link from "next/link";
import { ArrowUpRight, Search } from "lucide-react";
import { domains, filterModules, getDomain, modules, type Module } from "@/lib/catalog";

export function ModuleCard({ module: m }: { module: Module }) {
  return <Link className="module-card" href={`/modules/${m.slug}/`}><div className="module-card-top"><span className={`eyebrow ${m.domain}`}>{getDomain(m.domain)?.short}</span><span className="module-number">{String(m.order).padStart(2,"0")}</span></div><h3>{m.title}</h3><p>{m.summary}</p><div className="module-card-bottom"><span>{m.level} · 5 exercices</span><ArrowUpRight size={19} /></div></Link>;
}
function subscribeToUrl(callback: () => void) {
  window.addEventListener("popstate",callback);
  return () => window.removeEventListener("popstate",callback);
}
export function CatalogBrowser() {
  const urlSearch = useSyncExternalStore(subscribeToUrl, () => location.search, () => "");
  const params = new URLSearchParams(urlSearch);
  const [queryOverride, setQuery] = useState<string>();
  const [domainOverride, setDomain] = useState<string>();
  const query = queryOverride ?? params.get("q") ?? "";
  const requestedDomain = params.get("domain");
  const domain = domainOverride ?? (domains.some((d) => d.id === requestedDomain) ? requestedDomain! : "all");
  const [level, setLevel] = useState("all");
  const inputRef = useRef<HTMLInputElement>(null);
  useEffect(() => {
    const onKey = (event: KeyboardEvent) => { if (event.key === "/" && !["INPUT","TEXTAREA"].includes((event.target as HTMLElement).tagName)) { event.preventDefault(); inputRef.current?.focus(); } };
    document.addEventListener("keydown", onKey); return () => document.removeEventListener("keydown", onKey);
  }, []);
  const results = filterModules(query,domain,level);
  return <><div className="catalog-tools"><div className="search-field"><Search size={18} /><input ref={inputRef} aria-label="Rechercher dans les modules" placeholder="Un concept, une méthode, un prérequis…" value={query} onChange={(e) => setQuery(e.target.value)} /><kbd>/</kbd></div><label className="level-filter">Niveau<select value={level} onChange={(e) => setLevel(e.target.value)}><option value="all">Tous les niveaux</option><option value="M2">M2</option><option value="Approfondissement">Approfondissement</option></select></label></div>
    <div className="filter-tabs" role="group" aria-label="Filtrer par domaine"><button className={domain === "all" ? "selected" : ""} onClick={() => setDomain("all")}>Tous <span>{modules.length}</span></button>{domains.map((d) => <button key={d.id} className={domain === d.id ? "selected" : ""} onClick={() => setDomain(d.id)}>{d.short} <span>{modules.filter((m) => m.domain === d.id).length}</span></button>)}</div>
    <p className="results-count" role="status">{results.length} module{results.length > 1 ? "s" : ""}{query && ` pour « ${query} »`}</p><div className="module-grid">{results.map((m) => <ModuleCard key={m.slug} module={m} />)}</div>{!results.length && <div className="empty-results"><h2>Aucun module ne correspond.</h2><p>Essayez « matrice », « gradient » ou un titre anglais.</p><button className="button secondary" onClick={() => {setQuery("");setDomain("all");setLevel("all");}}>Réinitialiser la recherche</button></div>}</>;
}
