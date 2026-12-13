"""Prépare un instantané de fichiers suivis, sans jeton ni dépendances locales."""
from pathlib import Path
import subprocess,json,base64,sys
R=Path(__file__).resolve().parents[1];D=R/'tmp/publish';D.mkdir(parents=True,exist_ok=True)
if len(sys.argv)>1:
 index=int(sys.argv[1]);chunk=int(sys.argv[2]);payload=json.loads((D/f'{index}.json').read_text());print(json.dumps(payload['content'][chunk*12000:(chunk+1)*12000],ensure_ascii=False));raise SystemExit
paths=[p for p in subprocess.check_output(['git','ls-files','-z'],cwd=R).decode().split('\0') if p]
manifest=[]
for i,p in enumerate(paths+['@root-workflow']):
 actual=R/('deploy/personal-pages.yml' if p=='@root-workflow' else p);data=actual.read_bytes()
 try:content=data.decode('utf-8');encoding='utf-8'
 except UnicodeDecodeError:content=base64.b64encode(data).decode();encoding='base64'
 target='.github/workflows/pages.yml' if p=='@root-workflow' else 'projects/data-science-lab/'+p
 payload={'path':target,'encoding':encoding,'content':content};(D/f'{i}.json').write_text(json.dumps(payload,ensure_ascii=False))
 manifest.append({'index':i,'path':target,'encoding':encoding,'bytes':len(data),'chunks':(len(content)+11999)//12000})
(D/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False))
print(f'{len(manifest)} fichiers, {sum(m["bytes"] for m in manifest)} octets, {sum(m["chunks"] for m in manifest)} fragments ; sources publiques uniquement.')
