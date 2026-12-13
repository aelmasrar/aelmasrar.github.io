import { modules } from "@/lib/catalog";
import { CatalogBrowser } from "@/components/catalog-browser";
export const metadata = { title: "Le catalogue scientifique" };
export default function CatalogPage() { return <div className="page-container"><p className="eyebrow">LE PROGRAMME / {modules.length} MODULES</p><h1>Le catalogue scientifique.</h1><p className="page-intro">Une progression des structures mathématiques aux modèles appris.<br />Chaque module relie une question, une démonstration et ses limites.</p><CatalogBrowser /></div>; }
