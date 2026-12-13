import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
# Catalogue éditorial : ordre, périmètre et références, sans résultat expérimental annoncé.
rows=[
('foundations','linear-algebra','Algèbre linéaire et décompositions matricielles','Advanced Linear Algebra and Matrix Decompositions','M2','SVD, projections orthogonales et approximation de rang faible.','Produit scalaire, rang, applications linéaires','svd','nla,least-squares'),
('foundations','matrix-calculus','Calcul matriciel et différentiation automatique','Matrix Calculus and Automatic Differentiation','M2','Des différentielles de Fréchet au reverse-mode sur un graphe de calcul.','Calcul différentiel, traces, algèbre linéaire','autodiff','ad,convex'),
('foundations','probability','Probabilités et lois multivariées','Probability Theory and Multivariate Distributions','M2','Conditionnement gaussien, covariance et transformations de variables.','Intégration, matrices symétriques positives','gaussian','statistics,probml'),
('foundations','statistical-inference','Inférence statistique et estimation bayésienne','Statistical Inference and Bayesian Estimation','M2','Vraisemblance, information de Fisher et conjugaison normale.','Probabilités, calcul différentiel','bayes','statistics,probml'),
('foundations','optimization','Optimisation convexe et numérique','Convex and Numerical Optimization','M2','Optimalité, dualité et convergence des méthodes de premier ordre.','Gradient, Hessienne, normes','optimization','convex,nla'),
('foundations','information-theory','Théorie de l’information','Information Theory','M2','Entropie, divergence de Kullback–Leibler et information mutuelle.','Probabilités discrètes, convexité','entropy','information,probml'),
('foundations','numerical-analysis','Analyse numérique et stabilité','Numerical Analysis and Stability','M2','Conditionnement, erreur arrière et résolution des systèmes linéaires.','Normes matricielles, séries de Taylor','conditioning','higham,least-squares'),
('foundations','stochastic-processes','Processus stochastiques et séries temporelles','Stochastic Processes and Time Series Foundations','M2','Stationnarité faible, autocovariance et représentation causale AR(1).','Espérance conditionnelle, convergence dans L2','ar1','timeseries,statistics'),
('machine-learning','linear-models','Modèles linéaires et régression régularisée','Linear Models and Regularized Regression','M2','Ridge, biais–variance et trajectoires de régularisation.','SVD, estimation, optimisation convexe','ridge','esl,convex'),
('machine-learning','robust-regression','Statistiques et régression robustes','Robust Statistics and Robust Regression','Approfondissement','Contamination, fonctions d’influence et M-estimation de Huber.','Régression, convergence statistique','huber','robust,esl'),
('machine-learning','kernel-methods','SVM et méthodes à noyaux','Support Vector Machines and Kernel Methods','M2','Marges, dualité quadratique et espaces de caractéristiques.','Optimisation convexe, matrices de Gram','kernel','esl,convex'),
('machine-learning','ensembles','Arbres et méthodes d’ensemble','Decision Trees and Ensemble Learning','M2','Impureté, réduction de variance et boosting comme descente fonctionnelle.','Probabilités conditionnelles, risque quadratique','ensemble','esl,probml'),
('machine-learning','dimensionality-reduction','Réduction de dimension','Dimensionality Reduction','M2','ACP, théorème variationnel et stabilité des sous-espaces.','SVD, covariance, valeurs propres','pca','esl,nla'),
('machine-learning','clustering-em','Clustering et espérance-maximisation','Clustering and Expectation-Maximization','M2','Distorsion, variables latentes et monotonie de l’algorithme EM.','Gaussiennes, Jensen, optimisation','em','probml,esl'),
('machine-learning','learning-theory','Théorie de l’apprentissage et généralisation','Statistical Learning Theory and Generalization','Approfondissement','Concentration uniforme, classes finies et complexité de Rademacher.','Probabilités, inégalités de concentration','generalization','learning,statistics'),
('machine-learning','forecasting','Prévision des séries temporelles','Time Series Forecasting','M2','Prévision conditionnelle, incertitude et validation chronologique.','AR(1), projection dans L2','forecast','timeseries,esl'),
('machine-learning','conformal-prediction','Incertitude et prédiction conforme','Uncertainty Quantification and Conformal Prediction','Approfondissement','Calibration par rangs et garantie marginale à taille finie.','Échangeabilité, quantiles, régression','conformal','conformal,statistics'),
('machine-learning','interpretability','Interprétabilité et explicabilité','Model Interpretability and Explainability','Approfondissement','Attributions de Shapley, dépendance des variables et limites causales.','Espérance conditionnelle, combinatoire','shapley','shap,lime'),
('deep-learning','backpropagation','Réseaux de neurones et rétropropagation','Neural Networks and Backpropagation','M2','Dérivées vectorielles, adjoints et gradients couche par couche.','Calcul matriciel, règle de chaîne','backprop','deep,ad'),
('deep-learning','deep-optimizers','Algorithmes d’optimisation en Deep Learning','Optimization Algorithms for Deep Learning','M2','SGD, momentum et corrections de biais dans Adam.','Optimisation lisse, espérance conditionnelle','momentum','adam,deep'),
('deep-learning','gradient-dynamics','Dynamique des gradients et stabilité','Gradient Dynamics and Training Stability','Approfondissement','Produits de Jacobiennes, amplification et saturation.','Valeurs singulières, équations différentielles','gradients','deep,nla'),
('deep-learning','initialization','Initialisation et fonctions d’activation','Weight Initialization and Activation Functions','M2','Propagation des seconds moments et initialisation de He.','Indépendance, moments, loi normale','initialization','he-init,glorot'),
('deep-learning','normalization','Normalisation et régularisation','Normalization and Regularization','M2','BatchNorm, dropout et pénalisation explicite.','Variance, différentiation, risque empirique','normalization','batchnorm,deep'),
('deep-learning','convolutions','Réseaux convolutifs et apprentissage résiduel','Convolutional Neural Networks and Residual Learning','M2','Équivariance aux translations et conditionnement des blocs résiduels.','Opérateurs linéaires, Jacobiennes','convolution','resnet,deep'),
('deep-learning','recurrent-networks','Réseaux récurrents','Recurrent Neural Networks','M2','BPTT, mémoire, stabilité et mécanismes de portes.','Systèmes dynamiques, règle de chaîne','rnn','deep,ad'),
('deep-learning','transformers','Attention et Transformers','Attention Mechanisms and Transformers','Approfondissement','Attention normalisée, masques causaux et équivariance.','Calcul matriciel, softmax, probabilités','attention','attention,deep'),
('deep-learning','generative-models','Autoencodeurs, inférence variationnelle et diffusion','Autoencoders, Variational Inference and Diffusion Models','Approfondissement','ELBO, reparamétrisation et processus de bruit gaussien.','KL, Jensen, lois conditionnelles','diffusion','vae,diffusion'),
('deep-learning','contrastive-learning','Transfert et apprentissage contrastif','Transfer Learning and Contrastive Learning','Approfondissement','Risque sous changement de domaine, InfoNCE et représentations.','Entropie croisée, représentation, validation','contrastive','simclr,probml'),
]
refs={
'nla':('L. N. Trefethen, D. Bau III','Numerical Linear Algebra','1997','https://epubs.siam.org/doi/book/10.1137/1.9780898719574'),
'least-squares':('Å. Björck','Numerical Methods for Least Squares Problems','1996','https://epubs.siam.org/doi/book/10.1137/1.9781611971484'),
'ad':('A. G. Baydin et al.','Automatic Differentiation in Machine Learning: a Survey','2018','https://arxiv.org/abs/1502.05767'),
'convex':('S. Boyd, L. Vandenberghe','Convex Optimization','2004','https://stanford.edu/~boyd/cvxbook/'),
'statistics':('L. Wasserman','All of Statistics','2004','https://link.springer.com/book/10.1007/978-0-387-21736-9'),
'probml':('K. P. Murphy','Probabilistic Machine Learning: An Introduction','2022','https://probml.github.io/pml-book/book1.html'),
'information':('T. M. Cover, J. A. Thomas','Elements of Information Theory, 2nd edition','2006','https://doi.org/10.1002/047174882X'),
'higham':('N. J. Higham','Accuracy and Stability of Numerical Algorithms, 2nd edition','2002','https://epubs.siam.org/doi/book/10.1137/1.9780898718027'),
'timeseries':('P. J. Brockwell, R. A. Davis','Introduction to Time Series and Forecasting, 3rd edition','2016','https://link.springer.com/book/10.1007/978-3-319-29854-2'),
'esl':('T. Hastie, R. Tibshirani, J. Friedman','The Elements of Statistical Learning, 2nd edition','2009','https://hastie.su.domains/ElemStatLearn/'),
'robust':('P. J. Huber, E. M. Ronchetti','Robust Statistics, 2nd edition','2009','https://doi.org/10.1002/9780470434697'),
'learning':('S. Shalev-Shwartz, S. Ben-David','Understanding Machine Learning: From Theory to Algorithms','2014','https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/'),
'conformal':('A. N. Angelopoulos, S. Bates','A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification','2021','https://arxiv.org/abs/2107.07511'),
'shap':('S. M. Lundberg, S.-I. Lee','A Unified Approach to Interpreting Model Predictions','2017','https://arxiv.org/abs/1705.07874'),
'lime':('M. T. Ribeiro, S. Singh, C. Guestrin','“Why Should I Trust You?”: Explaining the Predictions of Any Classifier','2016','https://arxiv.org/abs/1602.04938'),
'deep':('I. Goodfellow, Y. Bengio, A. Courville','Deep Learning','2016','https://www.deeplearningbook.org/'),
'adam':('D. P. Kingma, J. Ba','Adam: A Method for Stochastic Optimization','2014','https://arxiv.org/abs/1412.6980'),
'he-init':('K. He et al.','Delving Deep into Rectifiers: Surpassing Human-Level Performance on ImageNet Classification','2015','https://arxiv.org/abs/1502.01852'),
'glorot':('X. Glorot, Y. Bengio','Understanding the Difficulty of Training Deep Feedforward Neural Networks','2010','https://proceedings.mlr.press/v9/glorot10a.html'),
'batchnorm':('S. Ioffe, C. Szegedy','Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift','2015','https://arxiv.org/abs/1502.03167'),
'resnet':('K. He et al.','Deep Residual Learning for Image Recognition','2015','https://arxiv.org/abs/1512.03385'),
'attention':('A. Vaswani et al.','Attention Is All You Need','2017','https://arxiv.org/abs/1706.03762'),
'vae':('D. P. Kingma, M. Welling','Auto-Encoding Variational Bayes','2013','https://arxiv.org/abs/1312.6114'),
'diffusion':('J. Ho, A. Jain, P. Abbeel','Denoising Diffusion Probabilistic Models','2020','https://arxiv.org/abs/2006.11239'),
'simclr':('T. Chen et al.','A Simple Framework for Contrastive Learning of Visual Representations','2020','https://arxiv.org/abs/2002.05709'),
}
modules=[]
for i,(domain,slug,title,english,level,summary,prereqs,figure,refids) in enumerate(rows):
    modules.append(dict(slug=slug,title=title,englishTitle=english,domain=domain,level=level,summary=summary,prerequisites=prereqs.split(', '),figure=figure,referenceIds=refids.split(','),order=i+1,edition='Première édition',notebookStatus='planned',notebookProblem='Construire une expérience contrôlée autour de : '+summary[0].lower()+summary[1:]))
(root/'content/roadmap.json').write_text(json.dumps(modules,ensure_ascii=False,indent=2)+'\n')
(root/'content/references.json').write_text(json.dumps({k:dict(authors=a,title=t,year=y,url=u) for k,(a,t,y,u) in refs.items()},ensure_ascii=False,indent=2)+'\n')
print(f'{len(modules)} modules enregistrés ; {len(refs)} références.')
