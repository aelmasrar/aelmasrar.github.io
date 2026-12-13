TITLE='Conditionnement, accélération et certificats KKT'
INTRO='''## Problématique et fondements

Comment le rapport des courbures affecte-t-il le nombre d’itérations, le temps et la précision d’un solveur ? Pour une quadratique SPD, les erreurs de GD se décomposent dans une base propre. Nesterov modifie la récurrence ; Newton résout un système avec la Hessienne. Les KKT certifient un autre aspect : l’optimalité sous contraintes.

## Hypothèses et protocole

Calcul float64 sur CPU. Dimensions modestes, graines 0, 1, 2, spectres contrôlés et même point de départ pour les méthodes. Les constantes L et mu sont fournies par construction, donc leur estimation ne coûte rien ici. Le critère est une norme de gradient absolue, avec budget fini. Les chronométrages incluent les évaluations enregistrées et sont descriptifs ; les coûts d’une factorisation et d’un produit matrice-vecteur diffèrent. Aucune donnée extérieure n’est utilisée.'''
CELLS=[
('m','## Implémentations vérifiables\n\nLes fonctions suivantes sont intégrées depuis les sources Python testées. La référence par faces du simplexe est volontairement limitée aux très petits problèmes.'),
('library','science/optimization.py'),
('m','## Générateur spectral\n\nLa matrice est construite par une rotation orthogonale et un spectre géométrique. Le coefficient optimal est fixé avant la génération du second membre.'),
('c',"""def problem(kappa,seed,dimension=18):
    rng=np.random.default_rng(seed)
    Q,_=np.linalg.qr(rng.normal(size=(dimension,dimension)))
    H=(Q*np.geomspace(1,kappa,dimension))@Q.T
    optimum=rng.normal(size=dimension);c=H@optimum
    f=lambda x:.5*x@H@x-c@x
    g=lambda x:H@x-c
    return H,c,optimum,f,g
H,c,optimum,f,g=problem(1000,0)
np.testing.assert_allclose(np.linalg.eigvalsh(H)[[0,-1]],[1,1000],rtol=1e-10)
print('Dimension :',len(c),'| conditionnement :',np.linalg.cond(H))"""),
('m','## Comparaison appariée sur neuf problèmes\n\nLes trois méthodes reçoivent exactement les mêmes fonctions et initialisations. Un budget dépassé est conservé comme résultat, sans être transformé en succès. Le nombre de lignes d’historique compte les évaluations du critère, pas uniquement les mises à jour.'),
('c',"""records=[];curves={}
for kappa in [10,100,1000]:
    for seed in [0,1,2]:
        H,c,optimum,f,g=problem(kappa,seed);x0=np.zeros_like(c)
        for method in ['GD','Nesterov','Newton']:
            times=[]
            for repeat in range(3):
                start=perf_counter()
                if method=='Newton':x,history,steps=newton_armijo(f,g,lambda x:H,x0,tol=1e-7)
                else:x,history=first_order(f,g,x0,kappa,1,method=='Nesterov',max_iter=30000,tol=1e-7)
                times.append(perf_counter()-start)
            residual=float(np.linalg.norm(g(x)))
            records.append(dict(kappa=kappa,seed=seed,method=method,criterion_evaluations=len(history),gradient_norm=residual,solution_error=float(np.linalg.norm(x-optimum)),seconds_median=float(np.median(times)),converged=residual<=1e-7))
            if seed==0:curves[(kappa,method)]=history[:,0]-f(optimum)
assert all(r['converged'] for r in records)
for kappa in [10,100,1000]:
    print('kappa =',kappa,[(method,int(np.median([r['criterion_evaluations'] for r in records if r['kappa']==kappa and r['method']==method]))) for method in ['GD','Nesterov','Newton']])"""),
('m','## Erreur et plancher arithmétique\n\nUne différence entre deux objectifs proches peut perdre des chiffres, même si les coordonnées de la solution continuent à s’améliorer. Nous conservons la norme du gradient et l’erreur sur la solution comme diagnostics séparés.'),
('c',"""worst_error=max(r['solution_error'] for r in records)
assert worst_error<2e-6
print('Pire erreur sur la solution :',worst_error)
print('Étendue des temps médians (s) :',min(r['seconds_median'] for r in records),max(r['seconds_median'] for r in records))"""),
('m','## Newton amorti hors du cas quadratique\n\nLa somme de log-cosh régularisée a une Hessienne globalement définie positive. Le calcul logaddexp évite le débordement de cosh. Cette expérience vérifie que la recherche linéaire accepte des pas réduits loin de la solution.'),
('c',"""fn=lambda x:float(np.sum(np.logaddexp(x,-x)-np.log(2))+.05*x@x)
gn=lambda x:np.tanh(x)+.1*x
hn=lambda x:np.diag(1-np.tanh(x)**2+.1)
xn,nonlinear_history,accepted_steps=newton_armijo(fn,gn,hn,np.full(5,8.0),tol=1e-8)
assert np.linalg.norm(gn(xn))<1e-8
assert np.any(accepted_steps<1)
print('Pas Armijo acceptés :',accepted_steps.tolist())
print('Gradient final non quadratique :',np.linalg.norm(gn(xn)))"""),
('m','## Données d’un problème sous contraintes\n\nNous minimisons une quadratique strictement convexe sur le simplexe de dimension cinq. Les multiplicateurs des contraintes de positivité ont le signe correspondant à la convention -x <= 0.'),
('c',"""rng=np.random.default_rng(451)
A=rng.normal(size=(5,5));Hc=A.T@A+np.eye(5);cc=np.array([2.,-.5,1.3,-1.,.2])
value,xc,multiplier,dual=simplex_qp(Hc,cc)
residuals=kkt_residual(Hc,cc,xc,multiplier,dual)
assert max(residuals.values())<1e-8
print('Solution contrainte :',xc)
print('Multiplicateurs non négatifs :',dual)
print('Résidus KKT :',json.dumps(residuals,indent=2))"""),
('m','## Référence SciPy indépendante\n\nSLSQP résout les mêmes contraintes sans utiliser l’énumération des faces. L’écart d’objectif et la faisabilité sont vérifiés séparément de son indicateur de succès.'),
('c',"""from scipy.optimize import minimize
start=perf_counter()
reference=minimize(lambda x:.5*x@Hc@x-cc@x,np.ones(5)/5,jac=lambda x:Hc@x-cc,bounds=[(0,None)]*5,constraints={'type':'eq','fun':lambda x:x.sum()-1,'jac':lambda x:np.ones(5)},method='SLSQP',options={'ftol':1e-12,'maxiter':1000})
reference_seconds=perf_counter()-start
assert reference.success
np.testing.assert_allclose(reference.x,xc,atol=2e-6)
np.testing.assert_allclose(reference.fun,value,atol=1e-10)
print('Écart avec SciPy :',abs(reference.fun-value),'| temps (s) :',reference_seconds)"""),
('m','## Résultats et figures\n\nLe plancher utilisé uniquement pour l’échelle logarithmique du graphique vaut 1e-14. Les métriques JSON conservent les valeurs non tronquées.'),
('c',"""fig,axes=plt.subplots(1,3,figsize=(12,3.8))
for method,color in [('GD','#18594c'),('Nesterov','#a75c32'),('Newton','#6b7b9d')]:
    axes[0].semilogy(np.maximum(curves[(1000,method)],1e-14),label=method,color=color)
    counts=[np.median([r['criterion_evaluations'] for r in records if r['kappa']==k and r['method']==method]) for k in [10,100,1000]]
    axes[1].loglog([10,100,1000],counts,'o-',label=method,color=color)
axes[0].set(xlabel='Évaluation du critère',ylabel='Objectif moins optimum',title='Quadratique, kappa = 1000');axes[0].legend(fontsize=8)
axes[1].set(xlabel='Conditionnement',ylabel='Évaluations médianes');axes[1].legend(fontsize=8)
axes[2].bar(np.arange(5),np.maximum(list(residuals.values()),1e-17),color='#18594c');axes[2].set_yscale('log')
axes[2].set_xticks(range(5),['stat.','égalité','primal','dual','compl.'],rotation=30);axes[2].set(ylabel='Résidu KKT',title='QP sur le simplexe')
fig.tight_layout();fig.savefig(OUT/'optimization.png',dpi=180);plt.show()
import shutil
Path('public/figures').mkdir(parents=True,exist_ok=True)
shutil.copyfile(OUT/'optimization.png','public/figures/optimization.png')"""),
('m','## Analyse critique et résultats négatifs\n\nLe conditionnement augmente le nombre de pas du premier ordre sur cette famille à spectre fixé. Newton bénéficie ici d’une Hessienne exacte et de petites dimensions ; le coût de factorisation peut inverser une comparaison en grande dimension. Nesterov n’est pas garanti monotone en objectif. Le critère absolu dépend de l’échelle des données. Une constante L sous-estimée peut rendre un schéma instable ; une Hessienne imprécise change le comportement de Newton. Les temps ne sont pas un benchmark multi-machines.'),
('c',"""gd_1000=int(np.median([r['criterion_evaluations'] for r in records if r['kappa']==1000 and r['method']=='GD']))
nag_1000=int(np.median([r['criterion_evaluations'] for r in records if r['kappa']==1000 and r['method']=='Nesterov']))
metrics={'summary':[f'À kappa=1000 : GD {gd_1000} évaluations médianes du critère, Nesterov {nag_1000}, sur trois graines.',f'Pire erreur de solution sur les neuf quadratiques : {worst_error:.3g}.',f'Résidu KKT maximal du problème contraint : {max(residuals.values()):.3g} ; écart d’objectif SciPy {abs(reference.fun-value):.3g}.'],'quadratic_runs':records,'kkt':residuals,'scipy_objective_gap':float(abs(reference.fun-value)),'scipy_seconds':reference_seconds,'nonlinear_armijo_steps':accepted_steps.tolist()}
(OUT/'optimization.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2))"""),
('m','## Conclusion et références\n\nLa convergence en nombre d’itérations, le temps et le certificat sous contraintes mesurent des propriétés distinctes. Les résultats contrôlés ici portent sur des problèmes synthétiques dont les solutions sont connues. Références : Boyd et Vandenberghe, Convex Optimization (2004), chapitres 4–5 et 9 ; Nesterov, Introductory Lectures on Convex Optimization (2004).')]
