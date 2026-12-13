"""Méthodes déterministes : hypothèses lisses explicitées dans le cours associé."""
import numpy as np
from itertools import combinations

def first_order(fun, grad, x0, L, mu=0.0, accelerated=False, max_iter=20000, tol=1e-8):
    if L<=0 or mu<0 or mu>L:raise ValueError('Échelles de courbure invalides')
    x=np.array(x0,dtype=float);z=x.copy();history=[]
    beta=(np.sqrt(L)-np.sqrt(mu))/(np.sqrt(L)+np.sqrt(mu)) if accelerated and mu>0 else 0.0
    t=1.0
    for k in range(max_iter):
        g=grad(x);history.append((fun(x),np.linalg.norm(g)))
        if np.linalg.norm(g)<=tol:break
        nxt=z-grad(z)/L
        if accelerated:
            if mu==0:
                tn=(1+np.sqrt(1+4*t*t))/2;momentum=(t-1)/tn;t=tn
            else:momentum=beta
            z=nxt+momentum*(nxt-x)
        else:z=nxt.copy()
        x=nxt
    return x,np.array(history)

def newton_armijo(fun, grad, hess, x0, tol=1e-9, max_iter=100, c1=1e-4, contraction=.5):
    x=np.array(x0,dtype=float);history=[];steps=[]
    for _ in range(max_iter):
        g=grad(x);history.append((fun(x),np.linalg.norm(g)))
        if np.linalg.norm(g)<=tol:break
        direction=np.linalg.solve(hess(x),-g)
        slope=float(g@direction)
        if slope>=0:raise ValueError('La Hessienne ne donne pas une direction de descente')
        step=1.0
        while fun(x+step*direction)>fun(x)+c1*step*slope:
            step*=contraction
            if step<1e-14:raise RuntimeError('Recherche linéaire sans progrès')
        x+=step*direction;steps.append(step)
    return x,np.array(history),np.array(steps)

def simplex_qp(H,c,tol=1e-9):
    """Énumération exacte des faces d'un petit QP SPD sur le simplexe (coût exponentiel)."""
    n=len(c);best=None
    for size in range(1,n+1):
        for free_tuple in combinations(range(n),size):
            free=np.array(free_tuple);A=H[np.ix_(free,free)]
            K=np.block([[A,np.ones((size,1))],[np.ones((1,size)),np.zeros((1,1))]])
            solution=np.linalg.solve(K,np.r_[c[free],1.0]);x=np.zeros(n);x[free]=solution[:-1]
            lagrange=float(solution[-1]);dual=H@x-c+lagrange
            if x.min()>=-tol and dual.min()>=-tol:
                value=.5*x@H@x-c@x
                if best is None or value<best[0]:best=(float(value),x,lagrange,dual)
    if best is None:raise RuntimeError('Aucune face ne satisfait les conditions KKT')
    return best

def kkt_residual(H,c,x,lagrange,dual):
    return {'stationarity':float(np.linalg.norm(H@x-c+lagrange-dual,np.inf)),
            'equality':float(abs(x.sum()-1)),'primal_inequality':float(max(0,-x.min())),
            'dual_feasibility':float(max(0,-dual.min())),
            'complementarity':float(np.linalg.norm(x*dual,np.inf))}
