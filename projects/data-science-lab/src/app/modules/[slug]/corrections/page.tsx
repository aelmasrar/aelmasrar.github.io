import { notFound } from "next/navigation";
import { getModule, modules } from "@/lib/catalog";
import { CoursePage } from "@/components/course-page";
export const dynamicParams = false;
export function generateStaticParams() { return modules.map((m) => ({slug:m.slug})); }
export async function generateMetadata({params}:{params:Promise<{slug:string}>}) { return {title:`Corrections — ${getModule((await params).slug)?.title}`}; }
export default async function Page({params}:{params:Promise<{slug:string}>}) { const m = getModule((await params).slug); if (!m) notFound(); return <CoursePage module={m} part="solutions" />; }
