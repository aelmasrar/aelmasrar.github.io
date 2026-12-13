"""Vérification HTTP des routes et ressources de l'export effectivement publié."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit,urldefrag
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
import json,sys,hashlib,re,argparse
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'out'
parser=argparse.ArgumentParser();parser.add_argument('url',nargs='?',default='https://aelmasrar.github.io/data-science-lab/');parser.add_argument('--catalog',default='content/catalog.json');args=parser.parse_args()
BASE=args.url.rstrip('/')+'/'
ORIGIN=urlsplit(BASE).netloc
class Links(HTMLParser):
 def __init__(self):super().__init__();self.urls=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  for key in ['href','src']:
   if a.get(key):self.urls.append(a[key])
urls=set();page_urls=set()
for file in OUT.rglob('*.html'):
 relative=file.relative_to(OUT).as_posix()
 page_urls.add(urljoin(BASE,relative[:-10] if relative.endswith('index.html') else relative))
def fetch_text(url):
 with urlopen(url,timeout=20) as response:return url,response.read().decode('utf-8')
# Les noms des chunks changent entre les builds macOS et Linux : lire le HTML déployé.
with ThreadPoolExecutor(max_workers=8) as pool:remote_pages=list(pool.map(fetch_text,sorted(page_urls)))
for page_url,source in remote_pages:
 urls.add(page_url);parser=Links();parser.feed(source)
 for value in parser.urls:
  target=urldefrag(urljoin(page_url,value))[0]
  if urlsplit(target).netloc==ORIGIN and not value.startswith('data:'):urls.add(target)
css_urls=[url for url in urls if urlsplit(url).path.endswith('.css')]
with ThreadPoolExecutor(max_workers=4) as pool:remote_css=list(pool.map(fetch_text,css_urls))
for file_url,source in remote_css:
 for value in re.findall(r'url\([\'"]?([^\)\'\"]+)',source):
  if not value.startswith('data:'):urls.add(urljoin(file_url,value))
def check(url):
 try:
  with urlopen(Request(url,method='HEAD',headers={'User-Agent':'DataScienceLab-LinkCheck/1.0'}),timeout=20) as response:
   return {'url':url,'status':response.status}
 except Exception as exc:return {'url':url,'error':str(exc)}
with ThreadPoolExecutor(max_workers=8) as pool:results=list(pool.map(check,sorted(urls)))
errors=[r for r in results if r.get('status')!=200]
pdf_checks=[]
for m in json.loads((ROOT/args.catalog).read_text()):
 url=urljoin(BASE,'pdfs/'+m['slug']+'.pdf')
 with urlopen(url,timeout=20) as response:data=response.read()
 expected=(ROOT/'public/pdfs'/f'{m["slug"]}.pdf').read_bytes()
 same=hashlib.sha256(data).digest()==hashlib.sha256(expected).digest()
 pdf_checks.append({'slug':m['slug'],'signature':data[:5].decode(),'sha256MatchesLocal':same})
 if not same:errors.append({'url':url,'error':'PDF différent de l’artefact vérifié'})
personal=[]
for filename,expected in [('index.html','704372db88bb664f47925b35e44407c691434cc6'),('styles.css','6eeba40c99f21ac6e835cb9afc46cb48e06bfe44')]:
 url=f'https://{ORIGIN}/'+filename
 with urlopen(url,timeout=20) as response:data=response.read()
 actual=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
 same=actual==expected
 personal.append({'file':filename,'originalGitBlobMatches':same})
 if not same:errors.append({'url':url,'error':'La page personnelle a changé'})
report={'personalSite':personal,'baseUrl':BASE,'checkedUrls':len(results),'errors':errors,'pdfs':pdf_checks}
(ROOT/'reports/public.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
if errors:raise SystemExit(1)
