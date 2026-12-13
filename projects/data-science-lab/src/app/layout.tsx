import type { Metadata } from "next";
import "katex/dist/katex.min.css";
import "./globals.css";
import { Shell } from "@/components/shell";
export const metadata: Metadata = {
  title: { default: "Data Science Lab — Comprendre, démontrer, expérimenter", template: "%s · Data Science Lab" },
  description: "Notes scientifiques en français : fondements mathématiques, machine learning et deep learning. Démonstrations, exercices corrigés et documents LaTeX.",
};
const themeScript = `try{var t=localStorage.getItem('dsl-theme');document.documentElement.dataset.theme=t||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')}catch(e){document.documentElement.dataset.theme='light'}`;
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="fr" suppressHydrationWarning><head><script dangerouslySetInnerHTML={{__html:themeScript}} /></head><body><Shell>{children}</Shell></body></html>;
}
