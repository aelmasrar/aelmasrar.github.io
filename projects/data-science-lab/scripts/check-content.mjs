import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import assert from 'node:assert/strict';
import katex from 'katex';
const read=(p)=>fs.readFileSync(p,'utf8');
const catalog=JSON.parse(read('content/catalog.json'));
const refs=JSON.parse(read('content/references.json'));
const notebooks=JSON.parse(read('content/notebooks.json'));
const pdfs=JSON.parse(read('reports/pdfs.json'));
let mathCount=0,exerciseCount=0;
for(const m of catalog){
 assert.match(m.slug,/^[a-z0-9-]+$/);assert.ok(m.summary.length>30);
 for(const id of m.referenceIds){assert.ok(refs[id]);assert.equal(new URL(refs[id].url).protocol,'https:');}
 for(const part of ['course','exercises','solutions']){
  const source=read(`content/modules/${m.slug}/${part}.mdx`);
  assert.ok(source.length>1500,`${m.slug}/${part} trop court`);
  assert.ok(!/TODO|Lorem ipsum|à compléter/i.test(source));
  if(part!=='course'){assert.equal([...source.matchAll(/^## (?:Exercice|Correction) \d/gm)].length,5);if(part==='exercises')exerciseCount+=5;}
  for(const tag of ['Theorem','Proposition','Definition','Proof','Example'])assert.equal((source.match(new RegExp(`<${tag}[ >]`,'g'))??[]).length,(source.match(new RegExp(`</${tag}>`,'g'))??[]).length);
  const withoutCode=source.replace(/```[\s\S]*?```/g,'');
  for(const match of withoutCode.matchAll(/\$\$([\s\S]*?)\$\$|\$([^$\n]+)\$/g)){
   katex.renderToString(match[1]??match[2],{displayMode:!!match[1],strict:'error',throwOnError:true,trust:false});mathCount++;
  }
  for(const match of source.matchAll(/!\[[^\]]+\]\((\/[^)]+)\)/g))assert.ok(fs.existsSync(path.join('public',match[1])));
 }
 const pdf=fs.readFileSync(`public/pdfs/${m.slug}.pdf`);assert.equal(pdf.subarray(0,5).toString(),'%PDF-');
 const report=pdfs.find(p=>p.slug===m.slug);assert.ok(report);assert.deepEqual(report.warnings,[]);const sourceBuffer=Buffer.concat(['course','exercises','solutions'].map(part=>fs.readFileSync(`content/modules/${m.slug}/${part}.mdx`)).concat([fs.readFileSync('latex/preamble.tex')]));assert.equal(report.sourceSha256,crypto.createHash('sha256').update(sourceBuffer).digest('hex'),'PDF non synchronisé avec le cours');assert.ok(report.pages>=3);assert.equal(report.sha256,crypto.createHash('sha256').update(pdf).digest('hex'));
 const n=notebooks.find(n=>n.moduleSlug===m.slug);assert.ok(n);
 for(const file of [n.ipynbPath,n.htmlPath,...n.figures.map(f=>f.path)])assert.ok(fs.existsSync(path.join('public',file)));
 const nb=JSON.parse(read(path.join('public',n.ipynbPath)));for(const cell of nb.cells.filter(c=>c.cell_type==='code')){assert.notEqual(cell.execution_count,null);assert.ok(!cell.outputs.some(o=>o.output_type==='error'));}
 assert.ok(nb.cells.some(c=>c.outputs?.some(o=>o.data?.['image/png'])),'Figure notebook non intégrée');
 assert.ok(!/<script|https?:\/\/[^" ]+\.js/.test(read(path.join('public',n.htmlPath))),'HTML notebook avec script distant');
}
assert.equal(new Set(catalog.map(m=>m.slug)).size,catalog.length);
console.log(`${catalog.length} cours, ${exerciseCount} exercices et corrections, ${mathCount} expressions KaTeX, ${pdfs.length} PDF et ${notebooks.length} notebooks contrôlés.`);
