"""Exécute les notebooks avec un noyau local, exporte du HTML sans dépendance distante."""
from pathlib import Path
from datetime import datetime, timezone
import os,sys,json,shutil,time,argparse,traceback
from urllib.parse import unquote
ROOT=Path(__file__).resolve().parents[1]
TMP=ROOT/'tmp';TMP.mkdir(exist_ok=True)
os.environ['JUPYTER_PATH']=str(TMP/'jupyter')
os.environ['IPYTHONDIR']=str(TMP/'ipython')
os.environ['MPLCONFIGDIR']=str(TMP/'matplotlib')
os.environ['MPLBACKEND']='module://matplotlib_inline.backend_inline'
# Pas de téléchargement, ni d'accès aux données d'un tiers pendant l'exécution.
import nbformat
from nbclient import NotebookClient
from nbconvert import HTMLExporter
from bs4 import BeautifulSoup
from pygments.formatters import HtmlFormatter
kernel=TMP/'jupyter/kernels/dsl';kernel.mkdir(parents=True,exist_ok=True)
(kernel/'kernel.json').write_text(json.dumps({'argv':[sys.executable,'-m','ipykernel_launcher','-f','{connection_file}'],'display_name':'Data Science Lab','language':'python'}))
parser=argparse.ArgumentParser();parser.add_argument('--module');parser.add_argument('--catalog',default='content/catalog.json');args=parser.parse_args()
catalog_path=ROOT/args.catalog;catalog=json.loads(catalog_path.read_text())
selected=[m for m in catalog if not args.module or m['slug']==args.module]
manifest=json.loads((ROOT/'content/notebooks.json').read_text())
report=json.loads((ROOT/'reports/notebooks.json').read_text())
manifest=[n for n in manifest if n['moduleSlug'] not in {m['slug'] for m in selected}]
report=[n for n in report if n['slug'] not in {m['slug'] for m in selected}]
for m in selected:
 slug=m['slug'];path=ROOT/'notebooks'/f'{slug}.ipynb';nb=nbformat.read(path,as_version=4)
 started=time.monotonic()
 try:
  NotebookClient(nb,timeout=600,kernel_name='dsl',resources={'metadata':{'path':str(ROOT)}},allow_errors=False).execute()
 except Exception:
  private=ROOT/'.private-audit';private.mkdir(exist_ok=True);(private/f'notebook-{slug}.txt').write_text(traceback.format_exc());raise SystemExit(f'{slug}: exécution interrompue ; diagnostic local exclu de Git.')
 duration=round(time.monotonic()-started,2)
 for c in nb.cells:
  if c.cell_type=='code':
   assert c.execution_count is not None
   assert not any(o.output_type=='error' for o in c.outputs)
   c.metadata.pop('execution',None)
 nb.metadata['data_science_lab']['execution_status']='succeeded'
 nbformat.write(nb,path)
 dest=ROOT/'public/notebooks';dest.mkdir(exist_ok=True);shutil.copyfile(path,dest/f'{slug}.ipynb')
 body,_=HTMLExporter(template_name='basic',exclude_input_prompt=True,exclude_output_prompt=True).from_notebook_node(nb)
 soup=BeautifulSoup(body,'html.parser')
 for tag in soup(['script','link','iframe']):tag.decompose()
 for tag in soup.find_all(id=True):tag['id']=unquote(tag['id'])
 for tag in soup.find_all(href=True):
  if tag['href'].startswith('#'):tag['href']=unquote(tag['href'])
 css="""*{box-sizing:border-box}body{max-width:1000px;margin:0 auto;padding:24px;color:#243b34;background:white;font:14px/1.8 Arial,sans-serif}h1,h2,h3{line-height:1.35;color:#18594c}h1{font:32px Georgia,serif}h2{font:25px Georgia,serif;margin-top:35px}pre{overflow:auto;background:#f4f6f1;padding:18px;border:1px solid #e1e6df;border-radius:4px;line-height:1.6;font-size:12px}code{font-family:monospace}img{max-width:100%;height:auto}.cell{margin:18px 0}.output_stderr{background:#fff5e8}.output_text pre{white-space:pre-wrap;background:#f7f8f6}.anchor-link{display:none}.prompt{display:none}table{border-collapse:collapse}td,th{padding:8px;border:1px solid #ddd}a{color:#18594c}"""+HtmlFormatter().get_style_defs('.highlight')
 html='<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+m['title']+' — notebook exécuté</title><style>'+css+'</style></head><body>'+str(soup)+'</body></html>'
 (dest/f'{slug}.html').write_text(html)
 metrics=json.loads((ROOT/'public/results'/f'{slug}.json').read_text())
 if slug=='linear-algebra':summary=[f"Conditionnement construit : {metrics['condition_number']:.3g}.",f"Rang oracle de troncature : {metrics['oracle_rank']} ; erreur de reconstruction : {metrics['oracle_error']:.3g}.",f"Risque théorique {metrics['risk_theory']:.4g} ; Monte-Carlo {metrics['risk_monte_carlo']:.4g} ± {metrics['monte_carlo_se']:.2g} (erreur-type, {metrics['repetitions']} répétitions)."]
 elif slug=='linear-models':summary=[f"Lambda choisi par PRESS : {metrics['selected_lambda']:.4g} ; degrés de liberté : {metrics['effective_df']:.3f}.",f"Écart maximal entre PRESS et réajustements : {metrics['press_max_discrepancy']:.2g}.",f"Risque de la moyenne : théorie {metrics['mean_risk_theory']:.4g} ; Monte-Carlo {metrics['mean_risk_mc']:.4g} ± {metrics['mc_se']:.2g} (erreur-type)."]
 elif slug=='backpropagation':summary=[f"Vérification du gradient : pire meilleure erreur absolue sur cinq directions {metrics['gradient_check_best_worst']:.2g}.",f"Perte d’entraînement : {metrics['initial_train_loss']:.4f} → {metrics['final_train_loss']:.4f} en {metrics['iterations']} itérations.",f"Précision sur le test synthétique : {100*metrics['test_accuracy']:.2f} % ({metrics['test_size']} observations), une graine ; aucune extrapolation métier."]
 else:summary=metrics['summary']
 manifest.append({'moduleSlug':slug,'problem':m['notebookProblem'],'objectives':['Confronter une identité analytique à un calcul indépendant.','Quantifier les écarts et conserver les paramètres de l’expérience.'],'skills':['NumPy et calcul vectorisé','Diagnostic numérique','Analyse scientifique des résultats'],'prerequisites':m['prerequisites'],'ipynbPath':f'/notebooks/{slug}.ipynb','htmlPath':f'/notebooks/{slug}.html','figures':[{'path':f'/results/{slug}.png','caption':{'linear-algebra':'Erreur, résidu et valeurs singulières du problème synthétique.','linear-models':'Risque conditionnel et validation PRESS/GCV à plan fixé.','backpropagation':'Contrôles de gradient, courbes de perte et partition du réseau.'}.get(slug,m['summary'])}],'executedAt':datetime.now(timezone.utc).isoformat(),'summary':summary,'durationSeconds':duration})
 report.append({'slug':slug,'codeCells':sum(c.cell_type=='code' for c in nb.cells),'status':'succeeded','durationSeconds':duration,'metrics':metrics})
 print(f'{slug}: exécuté, {duration}s, contrôles internes réussis.',flush=True)
(ROOT/'content/notebooks.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
(ROOT/'reports/notebooks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
for m in catalog:
 if m['slug'] in {n['moduleSlug'] for n in manifest}:m['notebookStatus']='executed'
catalog_path.write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')
