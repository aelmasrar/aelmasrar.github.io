import Link from "next/link";
export default function NotFound() { return <div className="page-container narrow"><p className="eyebrow">404 / PAGE INTROUVABLE</p><h1>Revenons aux fondements.</h1><p className="page-intro">Cette page n’existe pas dans l’édition actuelle du laboratoire.</p><Link className="button primary" href="/modules/">Consulter les modules →</Link></div>; }
