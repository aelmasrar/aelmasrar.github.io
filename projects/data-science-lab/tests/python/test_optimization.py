import numpy as np
from scipy.optimize import minimize
from science.optimization import first_order,newton_armijo,simplex_qp,kkt_residual

def test_quadratic_rates_and_newton():
 H=np.diag([1.,10.,100.]);b=np.array([1.,2.,3.]);target=np.linalg.solve(H,b)
 f=lambda x:.5*x@H@x-b@x;g=lambda x:H@x-b
 gd,hg=first_order(f,g,np.zeros(3),100,1,max_iter=4000)
 acc,ha=first_order(f,g,np.zeros(3),100,1,True,max_iter=4000)
 xn,hn,_=newton_armijo(f,g,lambda x:H,np.zeros(3))
 np.testing.assert_allclose(gd,target,atol=2e-8);np.testing.assert_allclose(acc,target,atol=2e-8)
 np.testing.assert_allclose(xn,target,atol=1e-12);assert len(ha)<len(hg) and len(hn)==2
 assert np.max(np.diff(hg[:,0]))<1e-12

def test_simplex_qp_kkt_and_reference():
 rng=np.random.default_rng(42);A=rng.normal(size=(5,5));H=A.T@A+np.eye(5);c=rng.normal(size=5)
 value,x,lam,dual=simplex_qp(H,c)
 assert max(kkt_residual(H,c,x,lam,dual).values())<1e-8
 ref=minimize(lambda z:.5*z@H@z-c@z,np.ones(5)/5,jac=lambda z:H@z-c,bounds=[(0,None)]*5,constraints={'type':'eq','fun':lambda z:z.sum()-1,'jac':lambda z:np.ones(5)},method='SLSQP',options={'ftol':1e-12})
 assert ref.success;np.testing.assert_allclose(value,ref.fun,atol=1e-9)
