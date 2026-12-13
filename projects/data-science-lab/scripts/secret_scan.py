"""Appelle Gitleaks avec sorties intégralement masquées, y compris dans les rapports."""
from pathlib import Path
import subprocess,argparse,json,shutil
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--staged',action='store_true');parser.add_argument('--history',type=Path);args=parser.parse_args()
executable=ROOT/'.local-tools/gitleaks'
if not executable.exists():
 found=shutil.which('gitleaks')
 if not found:raise SystemExit('Gitleaks requis : exécuter python3 scripts/install_gitleaks.py.')
 executable=Path(found)
private=ROOT/'.private-audit';private.mkdir(exist_ok=True)
if args.history:command=[str(executable),'git',str(args.history.resolve()),'--log-opts=--all']
elif args.staged:command=[str(executable),'git',str(ROOT),'--pre-commit','--staged']
else:
 # Scanner seulement les fichiers publiables ; les outils et diagnostics restent privés.
 stage=private/'scan-files';stage.mkdir(exist_ok=True)
 names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
 for name in names:
  if name and (ROOT/name).is_file():
   dest=stage/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,dest)
 command=[str(executable),'dir',str(stage)]
command+=['--redact=100','--no-banner','--report-format=json','--report-path='+str(private/'gitleaks.json')]
result=subprocess.run(command,capture_output=True,text=True,cwd=ROOT)
(private/'gitleaks-console.txt').write_text(result.stdout+result.stderr)
if result.returncode not in [0,1]:raise SystemExit('Gitleaks : erreur technique ; consulter le diagnostic local exclu de Git.')
findings=json.loads((private/'gitleaks.json').read_text()) if (private/'gitleaks.json').exists() else []
summary={'scanner':'Gitleaks','findingCount':len(findings),'rules':sorted(set(f['RuleID'] for f in findings)),'scope':'history' if args.history else 'staged' if args.staged else 'files'}
print(json.dumps(summary))
raise SystemExit(result.returncode)
