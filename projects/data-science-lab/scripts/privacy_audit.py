"""Contrôle public sans divulgation : chemins/positions et catégories, jamais de valeurs."""
from pathlib import Path
import argparse,subprocess,re,json,sys,zlib,struct
ROOT=Path(__file__).resolve().parents[1]
LOCAL_PATH=re.compile(r'/(?:Users|home)/[A-Za-z0-9._-]+(?:/[^\s"<>]*)?|[A-Z]:[\\/](?:Users|Documents and Settings)[\\/][^\\/\s]+')
PRIVATE_KEY=re.compile(r'-----BEGIN (?:OPENSSH |RSA |EC |DSA )?PRIVATE KEY-----')
SESSION=re.compile(r'(?:^|[\s"\x27])(?:sessionid|session_token|auth_token|refresh_token|client_secret)\s*[=:]\s*["\x27]?[A-Za-z0-9_./+\-=]{12,}',re.I)
FORBIDDEN={'.pem','.key','.p12','.pfx','.log','.bak','.backup'}
def run_git(*args,repo=ROOT):return subprocess.check_output(['git',*args],cwd=repo)
def inspect(data,path):
 findings=[]
 if path.suffix=='.pdf':
  # Les PDF de l'index sont matérialisés uniquement dans le dossier exclu.
  target=ROOT/'.private-audit/pdf-current.pdf';target.parent.mkdir(exist_ok=True);target.write_bytes(data)
  fields=[]
  for command in [['pdfinfo',str(target)],['pdftotext',str(target),'-']]:
   p=subprocess.run(command,capture_output=True);fields.append(p.stdout.decode('utf-8','replace'))
  text='\n'.join(fields)
 elif path.suffix=='.png':
  text='';offset=8
  while offset+12<=len(data):
   size=int.from_bytes(data[offset:offset+4],'big');kind=data[offset+4:offset+8];payload=data[offset+8:offset+8+size]
   if kind in [b'tEXt',b'iTXt']:text+=payload.decode('utf-8','replace')
   elif kind==b'zTXt':
    try:text+=zlib.decompress(payload.split(b'\0',1)[1][1:]).decode('utf-8','replace')
    except (ValueError,zlib.error):pass
   offset+=size+12
 elif path.suffix=='.ipynb':
  try:
   nb=json.loads(data); strings=[]
   def collect(value,key=''):
    if key in ['image/png','image/jpeg']:return
    if isinstance(value,str):strings.append(value)
    elif isinstance(value,list):
     for item in value:collect(item,key)
    elif isinstance(value,dict):
     for k,v in value.items():collect(v,k)
   collect(nb);text='\n'.join(strings)
   for cell in nb.get('cells',[]):
    if any(o.get('output_type')=='error' for o in cell.get('outputs',[])):findings.append({'category':'notebook-error-output','line':0})
  except (ValueError,TypeError):return [{'category':'invalid-notebook','line':0}]
 else:
  if b'\0' in data[:1000]:return []
  text=data.decode('utf-8','replace')
 for category,pattern in [('local-absolute-path',LOCAL_PATH),('private-key',PRIVATE_KEY),('session-credential',SESSION)]:
  for match in pattern.finditer(text):
   # Un chemin générique du runner CI n'identifie aucun poste personnel.
   if category=='local-absolute-path' and match[0].startswith('/home/runner/'):continue
   findings.append({'category':category,'line':text.count('\n',0,match.start())+1})
 return findings

def current(staged=False,artifacts=False):
 names=run_git('ls-files','-z').decode().split('\0') if staged else run_git('ls-files','--cached','--others','--exclude-standard','-z').decode().split('\0')
 files={n:None for n in names if n}
 if artifacts:
  for base in ['out','public']:
   for p in (ROOT/base).rglob('*'):
    if p.is_file():files[p.relative_to(ROOT).as_posix()]=None
 findings=[]
 for name in sorted(files):
  p=Path(name)
  if p.name.startswith('.env') and p.name!='.env.example' or p.suffix in FORBIDDEN or any(x in p.parts for x in ['.private-audit','.local-tools','.ipynb_checkpoints']):
   findings.append({'file':name,'category':'forbidden-file','line':0});continue
  try:data=run_git('show',':./'+name) if staged else (ROOT/p).read_bytes()
  except (FileNotFoundError,subprocess.CalledProcessError):continue
  findings.extend(dict(file=name,**f) for f in inspect(data,p))
 return len(files),findings

def history(repo):
 # Le site personnel est intentionnellement public ; le contrôle de confidentialité
 # est limité aux sources et artefacts du laboratoire, sans modifier l'historique.
 commits=run_git('rev-list','--all',repo=repo).decode().splitlines();seen=set();findings=[];count=0
 for commit in commits:
  tree=run_git('ls-tree','-r','-z',commit,repo=repo).decode().split('\0')
  for entry in tree:
   if not entry:continue
   meta,name=entry.split('\t',1);oid=meta.split()[2]
   if not name.startswith('projects/data-science-lab/') and repo!=ROOT:continue
   if (name,oid) in seen:continue
   seen.add((name,oid));count+=1
   data=run_git('cat-file','blob',oid,repo=repo)
   findings.extend(dict(file=name,commit=commit,**f) for f in inspect(data,Path(name)))
 return count,findings
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--staged',action='store_true');parser.add_argument('--artifacts',action='store_true');parser.add_argument('--history',type=Path);args=parser.parse_args()
 count,findings=history(args.history.resolve()) if args.history else current(args.staged,args.artifacts)
 report={'scope':'history' if args.history else 'staged' if args.staged else 'working-tree','filesChecked':count,'findingCount':len(findings),'findings':findings}
 out=ROOT/'.private-audit';out.mkdir(exist_ok=True);(out/f'privacy-{report["scope"]}.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({'scope':report['scope'],'filesChecked':count,'findingCount':len(findings),'categories':sorted(set(f['category'] for f in findings))}))
 if findings:raise SystemExit(1)
