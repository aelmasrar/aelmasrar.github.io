"use client";
import { useRef, useState, type ComponentProps } from "react";
import { Check, Copy } from "lucide-react";
export function CodeBlock(props: ComponentProps<"pre">) {
  const ref = useRef<HTMLPreElement>(null);
  const [status, setStatus] = useState("Copier");
  async function copy() {
    try { await navigator.clipboard.writeText(ref.current?.textContent ?? ""); setStatus("Copié"); }
    catch { setStatus("Copie indisponible"); }
  }
  return <div className="code-block"><button type="button" className="copy-button" onClick={copy} aria-label="Copier le code">{status === "Copié" ? <Check size={14} /> : <Copy size={14} />}<span aria-live="polite">{status}</span></button><pre {...props} ref={ref} /></div>;
}
