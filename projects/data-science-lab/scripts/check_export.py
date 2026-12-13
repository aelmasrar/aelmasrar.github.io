"""Vérifie les liens, ancres, ressources et mathématiques du véritable export statique."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,os
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'out'
PREFIX=os.environ.get('NEXT_PUBLIC_BASE_PATH','/data-science-lab').rstrip('/')
class Page(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set();self.math=0;self.errors=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if a.get('id'):self.ids.add(a['id'])
  if 'katex-error' in a.get('class',''):self.errors+=1
  if 'katex-mathml' in a.get('class',''):self.math+=1
  for key in ['href','src']:
   if a.get(key):self.links.append((tag,a[key]))
parsed={}
for file in OUT.rglob('*.html'):
 p=Page();p.feed(file.read_text());parsed[file.resolve()]=p
errors=[];count=0
for file,page in parsed.items():
 if page.errors:errors.append(f'{file}: mathématique en erreur')
 for tag,url in page.links:
  parts=urlsplit(url)
  if parts.scheme or parts.netloc or url.startswith(('data:','mailto:','javascript:')):continue
  target=unquote(parts.path)
  if target.startswith('/'):
   if PREFIX and target!=PREFIX and not target.startswith(PREFIX+'/'):
    errors.append(f'{file.relative_to(OUT)}: préfixe absent pour {url}');continue
   relative=target[len(PREFIX):] if PREFIX else target
   resolved=OUT/relative.lstrip('/')
  elif target:resolved=file.parent/target
  else:resolved=file
  if resolved.is_dir():resolved=resolved/'index.html'
  if not resolved.exists():errors.append(f'{file.relative_to(OUT)}: cible absente {url}');continue
  if parts.fragment and resolved.resolve() in parsed and unquote(parts.fragment) not in parsed[resolved.resolve()].ids:
   errors.append(f'{file.relative_to(OUT)}: ancre absente {url}')
  count+=1
catalog=json.loads((ROOT/'content/catalog.json').read_text())
for m in catalog:
 for part in ['','exercices','corrections']:
  file=(OUT/'modules'/m['slug']/part/'index.html').resolve()
  if file not in parsed or parsed[file].math<5:errors.append(f'{file}: rendu mathématique absent ou incomplet')
report={'htmlFiles':len(parsed),'internalLinksAndResources':count,'mathExpressions':sum(p.math for p in parsed.values()),'basePath':PREFIX,'errors':errors}
(ROOT/'reports/export.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
if errors:raise SystemExit(1)
