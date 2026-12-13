import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { MDXRemote } from "next-mdx-remote/rsc";
import remarkMath from "remark-math";
import remarkGfm from "remark-gfm";
import rehypeKatex from "rehype-katex";
import rehypeSlug from "rehype-slug";
import rehypeShiki from "@shikijs/rehype";
import GithubSlugger from "github-slugger";
import { getModule } from "./catalog";
import { mdxComponents } from "@/components/scientific";

export type ContentPart = "course" | "exercises" | "solutions";
export async function loadContent(slug: string, part: ContentPart): Promise<string> {
  if (!getModule(slug)) throw new Error("Module inconnu");
  return readFile(join(process.cwd(), "content", "modules", slug, `${part}.mdx`), "utf8");
}
export function headings(source: string) {
  const slugger = new GithubSlugger();
  return [...source.matchAll(/^## (.+)$/gm)].map((match) => ({ title: match[1], id: slugger.slug(match[1]) }));
}
export function ScientificContent({ source }: { source: string }) {
  return <MDXRemote source={source} components={mdxComponents} options={{ blockJS: true, blockDangerousJS: true, mdxOptions: {
    remarkPlugins: [remarkGfm, remarkMath],
    rehypePlugins: [rehypeSlug, [rehypeKatex, { strict: "error", throwOnError: true, trust: false }], [rehypeShiki, { themes: { light: "github-light", dark: "github-dark" } }]],
  } }} />;
}
