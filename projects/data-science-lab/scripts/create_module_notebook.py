"""Construit un notebook autonome en intégrant les fonctions Python testées."""
from pathlib import Path
import argparse,ast,sys,importlib
import nbformat
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))

def library_cells(relative):
 source=(ROOT/relative).read_text();tree=ast.parse(source);lines=source.splitlines();cells=[]
 for node in tree.body:
  if isinstance(node,ast.Expr) and isinstance(node.value,ast.Constant) and isinstance(node.value.value,str):continue
  block='\n'.join(lines[node.lineno-1:node.end_lineno])
  cells.append(nbformat.v4.new_code_cell(block))
 return cells
COMMON="""from pathlib import Path
from time import perf_counter
import json
import numpy as np
import matplotlib.pyplot as plt
OUT=Path('public/results'); OUT.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({'figure.dpi':110,'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
print('Calculs NumPy en float64 ; CPU. Les temps sont descriptifs de cette exécution.')
"""
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('module');args=parser.parse_args()
 spec=importlib.import_module('scripts.notebook_specs.'+args.module.replace('-','_'))
 cells=[nbformat.v4.new_markdown_cell('# '+spec.TITLE),nbformat.v4.new_markdown_cell(spec.INTRO),nbformat.v4.new_code_cell(COMMON)]
 for kind,value in spec.CELLS:
  if kind=='library':cells+=library_cells(value)
  elif kind=='m':cells.append(nbformat.v4.new_markdown_cell(value))
  else:cells.append(nbformat.v4.new_code_cell(value))
 nb=nbformat.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Data Science Lab (Python)','language':'python','name':'dsl'},'language_info':{'name':'python'},'data_science_lab':{'module':args.module,'execution_status':'pending'}})
 for i,c in enumerate(nb.cells):c.id=f'{args.module}-{i:03}'
 nbformat.write(nb,ROOT/'notebooks'/f'{args.module}.ipynb')
 print(f'{args.module} : {len(cells)} cellules pédagogiques, source sans résultat inventé.')
