"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import { ArrowUpRight, BookOpen, FlaskConical, Menu, Moon, Search, Sun, X } from "lucide-react";
import { domains, modules } from "@/lib/catalog";

export function ThemeToggle() {
  const [dark, setDark] = useState(false);
  function toggle() {
    const next = document.documentElement.dataset.theme !== "dark";
    document.documentElement.dataset.theme = next ? "dark" : "light";
    setDark(next);
    try { localStorage.setItem("dsl-theme", next ? "dark" : "light"); } catch { /* Préférence en mémoire de la page si le stockage est bloqué. */ }
  }
  return <button className="icon-button" onClick={toggle} aria-label="Changer le thème clair ou sombre">{dark ? <Sun size={18} /> : <Moon size={18} />}</button>;
}
export function Shell({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const [open, setOpen] = useState(false);
  useEffect(() => { if (!window.location.hash) window.scrollTo({ top: 0, behavior: "instant" }); }, [pathname]);
  const active = (href: string) => pathname === href || (href !== "/" && pathname.startsWith(`${href}/`));
  return <><a className="skip-link" href="#main">Aller au contenu</a>
    <header className="topbar"><Link href="/" className="brand" onClick={() => setOpen(false)}><span className="brand-symbol">∑</span><span>Data Science <strong>Lab</strong><small>NOTES · PREUVES · EXPÉRIENCES</small></span></Link>
      <div className="topbar-right"><Link href="/modules/" className="search-link"><Search size={16} /><span>Rechercher un concept</span><kbd>/</kbd></Link><ThemeToggle /><button className="icon-button mobile-menu" onClick={() => setOpen(!open)} aria-expanded={open} aria-controls="sidebar" aria-label="Ouvrir ou fermer la navigation">{open ? <X size={20} /> : <Menu size={20} />}</button></div></header>
    {open && <button className="nav-overlay" onClick={() => setOpen(false)} aria-label="Fermer la navigation" />}
    <aside id="sidebar" className={`sidebar ${open ? "is-open" : ""}`}><nav aria-label="Navigation principale" onClick={() => setOpen(false)}>
      <p className="nav-label">LE LABORATOIRE</p>
      <Link className={`nav-item ${active("/") ? "active" : ""}`} href="/"><FlaskConical size={17} />Vue d’ensemble</Link>
      <Link className={`nav-item ${active("/modules") ? "active" : ""}`} href="/modules/"><BookOpen size={17} />Tous les modules<span className="nav-count">{modules.length}</span></Link>
      <Link className={`nav-item ${active("/notebooks") ? "active" : ""}`} href="/notebooks/">Notebooks<span className="nav-count">{modules.length}</span></Link>
      <p className="nav-label curriculum-label">LES TROIS DOMAINES</p>
      {domains.map((domain) => <details key={domain.id} open={modules.some((m) => m.domain === domain.id && pathname.includes(m.slug)) || undefined}><summary><span className={`domain-dot ${domain.id}`} />{domain.short}<span>{modules.filter((m) => m.domain === domain.id).length}</span></summary><div className="chapter-links">{modules.filter((m) => m.domain === domain.id).map((m,index) => <Link key={m.slug} className={pathname.includes(m.slug) ? "selected" : ""} href={`/modules/${m.slug}/`}><span>{String(index+1).padStart(2,"0")}</span>{m.title}</Link>)}</div></details>)}
      <div className="nav-bottom"><Link className="nav-item" href="/methodologie/">Méthodologie scientifique<ArrowUpRight size={14} /></Link><Link className="nav-item" href="/about/">À propos du projet<ArrowUpRight size={14} /></Link><div className="sidebar-note"><span className="status-dot" />Édition de travail ouverte<p>Les hypothèses avant les conclusions.</p></div></div>
    </nav></aside><div className="workspace"><main id="main">{children}</main><footer><span>Data Science Lab</span><span>Sources, preuves et expériences · 2026</span><Link href="/methodologie/">Rigueur & reproductibilité ↗</Link></footer></div>
  </>;
}
