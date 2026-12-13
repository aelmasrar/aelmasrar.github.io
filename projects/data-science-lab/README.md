# Data Science Lab

Portfolio scientifique et plateforme pédagogique statique en français, avec Next.js, TypeScript strict, React, Tailwind CSS, MDX, KaTeX et Shiki.

Site public : **https://aelmasrar.github.io/data-science-lab/**

Sources : [projects/data-science-lab dans le dépôt GitHub](https://github.com/aelmasrar/aelmasrar.github.io/tree/main/projects/data-science-lab).

Le catalogue conserve les trois unités initiales et s’enrichit progressivement :

| Domaine | Cours | Ressources |
|---|---|---|
| Mathématiques | Algèbre linéaire et décompositions matricielles | SVD, approximation de rang faible, pseudo-inverse, stabilité ; 5 exercices corrigés ; notebook de problème inverse |
| Machine Learning | Modèles linéaires et régression régularisée | Ridge, biais–variance, degrés de liberté, PRESS ; 5 exercices corrigés ; notebook de validation et risque |
| Deep Learning | Réseaux de neurones et rétropropagation | Adjoints, softmax stable, tests de gradient, Jacobiennes ; 5 exercices corrigés ; réseau NumPy entraîné |
| Mathématiques | Optimisation convexe et conditions KKT | Dualité, Slater, GD, Nesterov, Newton ; 5 exercices corrigés ; étude de conditionnement et certificats KKT |

Les PDF sont réellement compilés avec LuaLaTeX. Les notebooks sont exécutés avec `nbclient` dans un noyau propre ; les figures et sorties sont conservées. Les exemples sont synthétiques et leurs limites sont documentées. Les tests logiciels ne valent pas une relecture scientifique indépendante.

## Installation et site local

Node.js 24 LTS recommandé (Node 26 fonctionne aussi). Aucune variable secrète et aucun service externe ne sont nécessaires.

```sh
npm ci
npm run dev
```

Le mode développement sert le site à `http://localhost:3000`. Le mode production utilise par défaut le préfixe `/data-science-lab`.

```sh
npm run verify
python3 scripts/serve_export.py
```

L’aperçu de l’export est alors disponible à `http://127.0.0.1:4173/data-science-lab/`. Ce petit serveur sert uniquement à la prévisualisation et aux tests ; l’hébergement final ne nécessite aucun serveur applicatif.

## Contrôles

```sh
npm run typecheck
npm run lint
npm test
npm run check:content
npm run build
npm run check:export
npx playwright install chromium
npm run test:navigation
```

Une installation Chrome existante peut être sélectionnée avec la variable locale `PLAYWRIGHT_CHROME_PATH`. Ne pas versionner sa valeur.

Pour revérifier la publication :

```sh
python3 scripts/check_public.py https://aelmasrar.github.io/data-science-lab/
PLAYWRIGHT_BASE_URL=https://aelmasrar.github.io/data-science-lab/ npm run test:navigation
```

Le contrôle HTTP lit les ressources du HTML déployé, car les noms des chunks peuvent varier entre les builds macOS et Linux.

Les contrôles couvrent les métadonnées, la recherche, les filtres, les chemins, la copie de code, les trois domaines, les 15 énoncés/corrections, les expressions KaTeX, les PDF, les sorties Jupyter, toutes les cibles et ancres de l’export, puis la navigation desktop/mobile. Les rapports synthétiques sont dans `reports/`. Le rapport Playwright détaillé est local et ignoré par Git.

## Architecture

```text
content/catalog.json             modules effectivement consultables
content/roadmap.json             programme futur, sans routes publiques
content/references.json          bibliographie vérifiable
content/modules/<slug>/          course.mdx, exercises.mdx, solutions.mdx
content/notebooks.json           manifeste généré après exécution
src/app/                        routes statiques
src/components/                 navigation, catalogue, lecture, code
src/lib/                        recherche, chemins, compilation MDX
notebooks/                      notebooks exécutés, versionnés
public/notebooks/               téléchargements et rendus HTML autonomes
public/results/                 figures et métriques réellement calculées
public/pdfs/                    PDF compilés
public/sources/                 sources LaTeX téléchargeables
latex/                          charte et documents LaTeX complets
scripts/                        génération, exécution et vérifications
reports/                        compilation, exécution et validation
```

Les sources MDX sont locales et de confiance ; aucun contenu soumis par un visiteur n’est compilé. Aucun Python ne s’exécute dans le navigateur. Les rendus HTML Jupyter sont dépourvus de scripts distants. La recherche fonctionne sur les métadonnées locales et leurs mots-clés, pas sur un service en ligne. Les polices de l’interface sont système et KaTeX embarque ses polices.

## Ajouter un contenu

1. Ajouter une entrée à `content/catalog.json` avec un slug unique, un domaine existant, un ordre, un titre, un résumé, des prérequis et des références.
2. Créer les trois fichiers MDX sous `content/modules/<slug>/`. Utiliser les composants `Definition`, `Theorem`, `Proposition`, `Proof`, `Example` ; les mathématiques utilisent `$...$` et `$$...$$`.
3. Ajouter le notebook et son protocole au générateur `scripts/create_notebooks.py`, puis l’exécuter. Son manifeste est produit à partir des sorties réelles.
4. Générer les figures originales et compiler les PDF.
5. Exécuter `npm run verify`, puis les tests de navigation.

Le catalogue, les cartes, les filtres, la navigation latérale, les pages, les tables des matières et les liens entre modules sont générés automatiquement. Il n’est pas nécessaire de modifier l’interface pour ajouter une unité. Le catalogue actif contient uniquement des unités complètes ; la feuille de route n’est pas exposée comme un catalogue de cours disponibles.

## Reproduire les notebooks et les PDF

Python 3.15 recommandé pour les versions exactes enregistrées. Installer Pandoc, LuaLaTeX, les fontes TeX Gyre, les paquets LaTeX français et Poppler (`pdfinfo`, `pdftoppm`). Sur une distribution Linux, le workflow `science.yml` donne la liste des paquets système.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-notebooks.txt
.venv/bin/python scripts/generate_figures.py
.venv/bin/python scripts/create_notebooks.py
.venv/bin/python scripts/execute_notebooks.py
.venv/bin/python scripts/build_pdfs.py
npm run verify
```

Le script Jupyter déclare un noyau sous `tmp/`, exécute toutes les cellules et refuse une cellule en erreur. Il enregistre les `.ipynb`, rendus HTML, métriques JSON et figures PNG. Les assertions portent sur Eckart–Young, le risque Monte-Carlo avec son erreur-type, PRESS, la stabilité des logits et les gradients directionnels. Les variations de BLAS et d’arrondi peuvent modifier les derniers chiffres ; les seuils de contrôle sont documentés dans le code.

Les `.tex` sont générés depuis les mêmes MDX que le site et contiennent le préambule complet. Pour recompiler une source isolée, se placer à la racine du projet afin que les chemins `public/figures/` soient résolus. Deux passes LuaLaTeX sont effectuées. `reports/pdfs.json` enregistre les pages, les empreintes des contenus et des PDF et les avertissements. Le contrôle refuse un PDF qui n’est plus synchronisé avec son cours.

## GitHub Pages

### Dépôt de projet autonome

Le workflow `.github/workflows/pages.yml` installe, vérifie, exporte, teste dans Chromium puis publie `out/`. Dans les réglages du dépôt, choisir **Pages → Source → GitHub Actions**. Les mises à jour de `main` déclenchent les déploiements. Les pull requests sont vérifiées sans publication.

`NEXT_PUBLIC_BASE_PATH` doit être le nom réel du dépôt précédé de `/`, ou une chaîne vide pour un domaine à la racine. Next Link ajoute ce préfixe ; les ressources statiques passent par `assetPath`. `trailingSlash: true` produit des fichiers `index.html` et les images ne requièrent pas d’optimiseur serveur. Une valeur de préfixe avec URL, query string ou segments ambigus est refusée.

Le lien Colab apparaît si `NEXT_PUBLIC_GITHUB_REPOSITORY` est défini avec un vrai dépôt public. `NEXT_PUBLIC_NOTEBOOK_DIRECTORY` vaut `notebooks` par défaut. Ces valeurs ne sont pas des secrets.

### Intégration dans le dépôt personnel existant

Le dépôt public `aelmasrar/aelmasrar.github.io` héberge le laboratoire et la page personnelle. Le projet est conservé sous `projects/data-science-lab/` et publié à `/data-science-lab/`. Le workflow conservé dans `deploy/personal-pages.yml` est installé comme workflow de déploiement à la racine du dépôt. Il conserve les fichiers personnels suivis par Git, construit le laboratoire et les assemble sous `_site/` ; il ne modifie pas la page personnelle. Le chemin des notebooks Colab est adapté à ce placement.

Pour contribuer depuis le dépôt public, cloner `aelmasrar/aelmasrar.github.io` puis travailler dans `projects/data-science-lab/`.

Le workflow `science.yml` permet de reproduire les artefacts lourds à la demande dans un dépôt autonome et de les télécharger. La publication rapide utilise les ressources déjà compilées et vérifie leur intégrité.

## État, limites et licences

Consulter `PROGRESS.md` pour le dernier état vérifié et `AGENTS.md` pour les conventions. Le programme des 28 modules demeure une feuille de route ; il n’est plus le périmètre de cette livraison. Les notebooks actuels utilisent une seule graine par expérience et ne constituent pas une étude de variabilité entre entraînements.

Aucune licence n’est choisie à la place du propriétaire : le code et les contenus doivent recevoir leurs conditions de réutilisation avant une diffusion sous licence ouverte. Les références bibliographiques restent la propriété de leurs auteurs et éditeurs.

Les protections permanentes et la procédure de revue avant publication sont décrites dans `SECURITY.md`. Les dépendances scientifiques sont inventoriées dans `reports/dependency-licenses.json`.
