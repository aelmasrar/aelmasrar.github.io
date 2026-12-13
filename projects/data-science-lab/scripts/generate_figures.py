"""Figures déterministes originales ; aucune mesure empirique n'est simulée ici."""
from pathlib import Path
import os
ROOT=Path(__file__).resolve().parents[1]
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'tmp/matplotlib'))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
P=ROOT/'public/figures';P.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#324a43','text.color':'#324a43','axes.edgecolor':'#a7b3ac','savefig.dpi':180})
angle=np.pi/6; Q=np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]])
t=np.linspace(0,2*np.pi,250); circle=np.array([np.cos(t),np.sin(t)]);ellipse=Q@np.diag([3,1])@circle
fig,ax=plt.subplots(figsize=(7.8,4));ax.plot(*circle,color='#b5beb8',ls='--',label='Cercle unité');ax.plot(*ellipse,color='#18594c',lw=2,label='Image par A')
for j,(s,c) in enumerate([(3,'#18594c'),(1,'#a75c32')]):
 v=Q[:,j]*s;ax.arrow(0,0,*v,head_width=.1,length_includes_head=True,color=c);ax.text(*(v*1.08),f'σ{j+1} = {s}',color=c)
ax.set_aspect('equal');ax.set(xlabel='Coordonnée 1',ylabel='Coordonnée 2',xlim=(-3.6,3.8),ylim=(-2.3,2.4));ax.grid(alpha=.12);ax.legend(frameon=False,loc='upper left');fig.tight_layout();fig.savefig(P/'svd.png');plt.close(fig)
s=np.geomspace(.01,10,250);fig,ax=plt.subplots(figsize=(7.8,3.8))
for lam,c in zip([.01,.1,1,10],['#99b69a','#527d65','#18594c','#a75c32']):ax.semilogx(s,s*s/(s*s+lam),color=c,label=f'λ = {lam:g}',lw=2)
ax.set(xlabel='Valeur singulière s',ylabel='Filtre s² / (s² + λ)',ylim=(-.02,1.05));ax.grid(alpha=.12);ax.legend(frameon=False,ncol=2);fig.tight_layout();fig.savefig(P/'ridge.png');plt.close(fig)
fig,ax=plt.subplots(figsize=(8,3));ax.set(xlim=(0,10),ylim=(0,3));ax.axis('off')
labels=['X','A = XW₁ + b₁','H = tanh(A)','Z = HW₂ + b₂','Perte L']
for i,label in enumerate(labels):
 x=.1+i*2;ax.add_patch(FancyBboxPatch((x,1.3),1.6,.6,boxstyle='round,pad=.09',facecolor='#eaf1e9',edgecolor='#779787'));ax.text(x+.8,1.6,label,ha='center',va='center',fontsize=8)
 if i<4:ax.annotate('',(x+2,1.6),(x+1.7,1.6),arrowprops={'arrowstyle':'->','color':'#18594c'})
 if i>0:ax.annotate('',(x-0.05,.8),(x+1.6,.8),arrowprops={'arrowstyle':'->','color':'#a75c32'})
ax.text(5,2.5,'Propagation des valeurs →',ha='center');ax.text(5,.25,'← Accumulation des adjoints',ha='center',color='#a75c32');fig.tight_layout();fig.savefig(P/'backprop.png');plt.close(fig)
# Illustration SVG avec points déterministes et axes principaux calculés.
rng=np.random.default_rng(140);points=rng.normal(size=(64,2))@np.diag([1.25,.36])@Q.T
points-=points.mean(axis=0);_,_,vt=np.linalg.svd(points,full_matrices=False)
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="580" height="390" viewBox="0 0 580 390"><rect width="580" height="390" fill="#f4f5f0"/>']
for x in range(50,560,40):parts.append(f'<path d="M{x} 25V355" stroke="#e1e6df" stroke-width=".7"/>')
for y in range(35,370,40):parts.append(f'<path d="M35 {y}H550" stroke="#e1e6df" stroke-width=".7"/>')
def xy(p):return (290+65*p[0],195-65*p[1])
for p in points:
 x,y=xy(p);parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3" fill="#18594c" opacity=".55"/>')
for j,length,c in [(0,3.25,'#18594c'),(1,1.6,'#a75c32')]:
 v=vt[j];a=xy(-length*v);b=xy(length*v);parts.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{c}" stroke-width="1.7"/>');parts.append(f'<text x="{b[0]+7}" y="{b[1]-7}" font-family="Georgia" font-style="italic" font-size="16" fill="{c}">v{j+1}</text>')
parts.append('<circle cx="290" cy="195" r="4" fill="#f4f5f0" stroke="#18594c"/><text x="42" y="365" font-family="Arial" font-size="10" fill="#69736e">Projection orthogonale · données synthétiques déterministes</text></svg>');(P/'hero.svg').write_text(''.join(parts))
print('4 figures originales générées.')
