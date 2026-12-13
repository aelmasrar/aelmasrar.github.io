"""Compile les sources MDX en vrais PDF LuaLaTeX, sans perte des environnements."""
from pathlib import Path
import json,re,subprocess,shutil,hashlib,argparse
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--module');parser.add_argument('--catalog',default='content/catalog.json');args=parser.parse_args()
catalog=json.loads((ROOT/args.catalog).read_text())
if args.module:catalog=[m for m in catalog if m['slug']==args.module]
refs=json.loads((ROOT/'content/references.json').read_text())
dest=ROOT/'public/pdfs';dest.mkdir(exist_ok=True)
tmp=ROOT/'tmp/latex';tmp.mkdir(parents=True,exist_ok=True)
sources=ROOT/'latex/modules';sources.mkdir(parents=True,exist_ok=True)
def tex_escape(s):
 return s.replace('\\',r'\textbackslash{}').replace('&',r'\&').replace('%',r'\%').replace('_',r'\_').replace('#',r'\#')
envs={'Theorem':'theorem','Proposition':'proposition','Definition':'definition','Proof':'proof','Example':'example'}
def convert(text, section):
 text=re.sub(r'^## \d+\. ', '## ', text, flags=re.M)
 blocks={}
 def environment(match):
  tag,title,body=match.group(1),match.group(2),match.group(3)
  token=f'LABSCIENTIFICBOX{len(blocks)}TOKEN'
  blocks[token]='\\begin{'+envs[tag]+'}'+('['+tex_escape(title)+']' if title else '')+'\n'+convert(body,'course')+'\n\\end{'+envs[tag]+'}\n'
  return '\n'+token+'\n'
 text=re.sub(r'<(Theorem|Proposition|Definition|Proof|Example)(?: title="([^"]*)")?>\s*(.*?)\s*</\1>',environment,text,flags=re.S)
 text=re.sub(r'```[^\n]*\n(.*?)```', lambda m: m[0].replace('ᵀ','^T').replace('₂','_2'), text, flags=re.S)
 text=re.sub(r'!\[([^\]]+)\]\(/figures/([^\)]+)\)',lambda m:'\n\\begin{figure}[htbp]\n\\centering\n\\includegraphics[width=0.92\\linewidth]{public/figures/'+m[2]+'}\n\\caption{'+tex_escape(m[1])+'}\n\\end{figure}\n',text)
 # Les équations display sont numérotées dans le document imprimé.
 text=re.sub(r'\$\$\s*\n(.*?)\n\s*\$\$',lambda m:'\n\\begin{equation}\n'+m[1]+'\n\\end{equation}\n',text,flags=re.S)
 result=subprocess.run(['pandoc','--from=markdown+raw_tex+tex_math_dollars','--to=latex','--shift-heading-level-by=-1','--no-highlight','--wrap=none'],input=text,text=True,capture_output=True,check=True)
 output=result.stdout
 for token,body in blocks.items():output=output.replace(token,body)
 if section!='course':
  output=re.sub(r'\\section\{(.*?)\}',lambda m: '\\section*{'+m[1]+'}\n\\markboth{'+m[1]+'}{}\n\\addcontentsline{toc}{section}{'+m[1]+'}',output,flags=re.S)
 return output
report=json.loads((ROOT/'reports/pdfs.json').read_text()) if (ROOT/'reports/pdfs.json').exists() else []
report=[r for r in report if r['slug'] not in {m['slug'] for m in catalog}]
for m in catalog:
 slug=m['slug'];parts=[]
 for section,title in [('course','Cours et démonstrations'),('exercises','Énoncés des cinq exercices'),('solutions','Corrections détaillées')]:
  source=(ROOT/'content/modules'/slug/f'{section}.mdx').read_text()
  parts.append('\\clearpage\n\\part*{'+title+'}\n\\addcontentsline{toc}{part}{'+title+'}\n'+('\\setcounter{equation}{0}\n\\renewcommand{\\theequation}{'+('E' if section=='exercises' else 'C')+'.\\arabic{equation}}\n' if section!='course' else '')+convert(source,section))
 bibliography='\\section*{Références bibliographiques}\n\\addcontentsline{toc}{section}{Références bibliographiques}\n\\begin{enumerate}\n'
 for key in m['referenceIds']:
  r=refs[key];bibliography+='\\item '+tex_escape(r['authors'])+' ('+r['year']+'). \\emph{'+tex_escape(r['title'])+'}. \\url{'+r['url']+'}.\n'
 bibliography+='\\end{enumerate}\n'
 title=tex_escape(m['title'])
 cover=r'''\begin{document}
\begin{titlepage}
\thispagestyle{empty}
{\sffamily\color{labgreen}\Large DATA SCIENCE LAB}\par
\vspace{8mm}\hrule\vspace{30mm}
{\sffamily\small '''+tex_escape(m['englishTitle'])+r'''}\par
\vspace{12mm}
{\raggedright\hyphenpenalty=10000\color{labgreen}\Huge '''+title+r'''\par}
\vspace{17mm}
{\Large Cours avancé, démonstrations et exercices corrigés}\par
\vspace{12mm}
{\large Niveau fin d'école d'ingénieurs / Master 2}\par
\vfill
\begin{minipage}{0.9\textwidth}
Ce document présente un périmètre démontré et des calculs reproductibles. Les hypothèses et limites sont explicitées ; une relecture disciplinaire indépendante reste souhaitable. Les exercices et leurs corrections sont séparés dans la dernière partie.
\end{minipage}
\vspace{15mm}\par
{\sffamily Décembre 2026 \hfill Édition 1.0}
\end{titlepage}
\begingroup\small\setlength{\parskip}{0pt}\tableofcontents\endgroup
'''
 tex=(ROOT/'latex/preamble.tex').read_text()+'\n'+cover+'\n'.join(parts)+bibliography+'\n\\end{document}\n'
 path=sources/f'{slug}.tex';path.write_text(tex)
 for run in range(2):
  proc=subprocess.run(['lualatex','-interaction=nonstopmode','-halt-on-error',f'-output-directory={tmp}',str(path)],cwd=ROOT,text=True,capture_output=True)
  if proc.returncode:
   private=ROOT/'.private-audit';private.mkdir(exist_ok=True);(private/f'latex-{slug}.txt').write_text(proc.stdout+proc.stderr);raise SystemExit(f'Erreur LuaLaTeX pour {slug} ; diagnostic local exclu de Git.')
 shutil.copyfile(tmp/f'{slug}.pdf',dest/f'{slug}.pdf')
 shutil.copyfile(path,ROOT/'public/sources'/f'{slug}.tex')
 info=subprocess.run(['pdfinfo',str(dest/f'{slug}.pdf')],capture_output=True,text=True,check=True).stdout
 pages=int(re.search(r'Pages:\s+(\d+)',info)[1])
 log=(tmp/f'{slug}.log').read_text()
 warnings=[line for line in log.splitlines() if 'Overfull' in line or 'Missing character' in line or 'undefined' in line.lower()]
 content_hash=hashlib.sha256(b''.join((ROOT/'content/modules'/slug/f'{part}.mdx').read_bytes() for part in ['course','exercises','solutions'])+(ROOT/'latex/preamble.tex').read_bytes()).hexdigest()
 report.append({'slug':slug,'sourceSha256':content_hash,'pages':pages,'engine':'LuaLaTeX','passes':2,'sha256':hashlib.sha256((dest/f'{slug}.pdf').read_bytes()).hexdigest(),'warnings':warnings})
 print(f'{slug}: {pages} pages compilées ; {len(warnings)} avertissements à inspecter.',flush=True)
(ROOT/'reports/pdfs.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
