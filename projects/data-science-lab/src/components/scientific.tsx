import type { ComponentProps, ReactNode } from "react";
import { CodeBlock } from "./code-block";
import { assetPath } from "@/lib/paths";
function Box({ kind, title, children }: { kind: string; title?: string; children: ReactNode }) {
  return <aside className={`science-box ${kind.toLowerCase()}`}><div className="box-title">{kind}{title && <span> · {title}</span>}</div><div>{children}</div></aside>;
}
export const mdxComponents = {
  Theorem: (p: {title?: string;children: ReactNode}) => <Box kind="Théorème" {...p} />,
  Proposition: (p: {title?: string;children: ReactNode}) => <Box kind="Proposition" {...p} />,
  Definition: (p: {title?: string;children: ReactNode}) => <Box kind="Définition" {...p} />,
  Proof: (p: {title?: string;children: ReactNode}) => <Box kind="Démonstration" {...p} />,
  Example: (p: {title?: string;children: ReactNode}) => <Box kind="Exemple" {...p} />,
  pre: CodeBlock,
  img: ({src,alt,...props}: ComponentProps<"img">) => <img {...props} className="scientific-image" src={assetPath(String(src ?? ""))} alt={alt ?? ""} loading="lazy" />,
  table: (props: ComponentProps<"table">) => <div className="table-scroll"><table {...props} /></div>,
};
