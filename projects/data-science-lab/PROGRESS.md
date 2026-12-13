# Data Science Lab — état vérifié de la première version

Mise à jour : 14 décembre 2026. Périmètre révisé : trois domaines, un cours avancé et un notebook exécuté par domaine, cinq exercices corrigés par domaine. L'ancien programme de 28 modules est conservé dans `content/roadmap.json` ; il n'est pas publié comme un ensemble de cours disponibles.

## Préservation du projet

L’architecture, l’identité visuelle et les trois modules initiaux sont conservés. Les sources du laboratoire sont regroupées dans `projects/data-science-lab/` dans le dépôt public.

## Ressources scientifiques terminées

| Domaine | Module | Cours MDX | Exercices/corrections | PDF compilé | Notebook |
|---|---|---|---|---|---|
| Mathématiques | `linear-algebra` | Rédigé avec preuves | 5 / 5 | 11 pages | Exécuté, 5 cellules de code |
| Machine Learning | `linear-models` | Rédigé avec preuves | 5 / 5 | 11 pages | Exécuté, 5 cellules de code |
| Deep Learning | `backpropagation` | Rédigé avec preuves | 5 / 5 | 11 pages | Exécuté, 6 cellules de code |

Le nombre de pages inclut couverture, sommaire, cours, exercices, corrections et bibliographie. Les PDF sont de vrais documents LuaLaTeX, compilés en deux passes depuis les mêmes MDX que le site. Les dernières compilations ne signalent aucun débordement, caractère absent ou référence indéfinie. Les sources complètes sont dans `latex/modules/` et `public/sources/` ; les empreintes des fichiers et des contenus sont dans `reports/pdfs.json`.

### Contenu démontré

- Mathématiques : existence de la SVD, pseudo-inverse et minimisateurs de norme minimale, Eckart–Young pour les normes 2 et Frobenius, perturbations singulières, filtrage et risque de troncature. Exercices sur les spectres répétés, le blanchiment, les filtres oracle, le conditionnement et la rotation d'un axe.
- Machine Learning : existence/unicité de ridge, filtres spectraux, risques des coefficients et de prédiction, interprétation bayésienne, identité PRESS et limites de GCV. Exercices sur les pénalités semi-définies, l'estimation de risque, le calcul exact de PRESS, les unités et une minimaxité restreinte.
- Deep Learning : dérivée et courbure softmax, adjoints matriciels, accumulation sur un graphe, stabilité numérique, contrôles directionnels, produits de Jacobiennes. Exercices sur les poids partagés, la convexité, les selles profondes, le pas des différences finies et les blocs résiduels.

### Exécutions effectivement obtenues

- SVD : conditionnement construit proche de `1e8` ; risque de troncature théorique `0.0007201287`, Monte-Carlo `0.0007198817`, erreur-type `2.21e-7`, 4 000 répétitions. Le rang oracle 7 utilise la solution connue et n'est pas présenté comme une règle opérationnelle.
- Ridge : écart maximal entre PRESS et réajustements `7.49e-15` ; risque de moyenne théorique `0.0392386`, Monte-Carlo `0.0392756`, erreur-type `0.000336`, 3 000 répétitions.
- Rétropropagation : pire meilleure erreur absolue sur cinq directions `2.76e-12` ; perte d'entraînement `1.18627 → 0.10998` sur 1 200 itérations. La précision de test de 100 % concerne seulement 108 observations des anneaux synthétiques séparés par construction.

Les sorties, métriques JSON et figures sont conservées. Les rendus HTML n'appellent aucun script distant. Aucun résultat de performance sur un jeu réel n'est annoncé. Les expériences utilisent une graine par protocole ; leur variabilité entre graines reste à étudier.

## Interface terminée

- Accueil éditorial responsive, trois domaines, cartes et statistiques issues du catalogue.
- Navigation latérale hiérarchisée, menu mobile et navigation entre modules/parties.
- Recherche locale insensible aux accents, filtres domaine/niveau et état sans résultat.
- Thèmes clair/sombre persistants, focus clavier et lien d'évitement.
- Cours MDX, KaTeX, Shiki, copie du code et tables des matières.
- Consultation/téléchargement PDF, sources LaTeX et séparation énoncés/corrections.
- Pages de notebooks avec problématique, compétences, prérequis, objectifs, résultats, figures, rendu HTML, téléchargement et Colab conditionnel au dépôt configuré.
- Pages About, méthodologie et erreur 404.

## Vérifications réalisées

- `npm run typecheck` : réussi.
- `npm run lint` : réussi, sans avertissement.
- `npm test` : 15 tests réussis.
- `npm run check:content` : 3 cours, 15 exercices/corrections, 711 expressions KaTeX, 3 PDF et 3 notebooks vérifiés.
- `npm run build` : export statique réussi sous `/data-science-lab`.
- `npm run check:export` : 23 fichiers HTML (pages applicatives, erreurs et rendus notebooks), 677 liens/ressources internes et 711 expressions rendues ; aucune cible ou ancre absente.
- Playwright/Chrome : 6 tests réussis, ordinateur et mobile ; recherche, navigation, responsive, thèmes, ressources, copie de code et lecture des notebooks.
- Audit npm après alignement de toutes les dépendances KaTeX : installation signalant 0 vulnérabilité.
- PDF : rendu des 33 pages et inspection des planches ; corrections de la numérotation, de la table des matières et des caractères du pseudo-code.

Node 26 émet un avertissement de dépréciation de `module.register()` dans l'outillage. Il n'empêche aucun contrôle. GitHub Actions utilise Node 24 LTS.

## Publication

GitHub Pages publie le laboratoire sous `/data-science-lab/`, à partir des sources `projects/data-science-lab/`. Le déploiement préserve les fichiers de la page personnelle.

Publication réussie : https://aelmasrar.github.io/data-science-lab/

Sources publiques : https://github.com/aelmasrar/aelmasrar.github.io/tree/main/projects/data-science-lab

Exécution GitHub Actions : https://github.com/aelmasrar/aelmasrar.github.io/actions/runs/49172999397 — succès. Commit de publication : `273f4fd5d84eba51673314233041b40f6c161785`. Le pipeline a réinstallé les dépendances, exécuté les vérifications, compilé l’export, réussi les six tests Chromium et publié l’artefact.

Vérification après publication : 118 URL HTTP, dont les fichiers JavaScript/CSS/polices réellement référencés par le HTML déployé ; aucune erreur. Les trois PDF téléchargés ont la même empreinte SHA-256 que les fichiers locaux. Les six tests navigateur passent également directement sur l’URL publique (ordinateur et mobile). Les fichiers personnels `index.html` et `styles.css` publiés correspondent exactement à leurs blobs Git d’origine. Voir `reports/public.json` et `reports/deployment.json`.

Le workflow autonome se trouve dans `.github/workflows/pages.yml`. La variante d'intégration au site personnel est `deploy/personal-pages.yml`. La reproduction des notebooks/PDF à la demande est décrite dans le README et dans `science.yml`.

## Suite du projet

- Première version fonctionnelle publiée et vérifiée : aucun blocage technique connu.
- Organiser une relecture scientifique indépendante : aucune validation humaine n'est revendiquée.
- Choisir les licences du code et des contenus avec le propriétaire.
- Enrichir progressivement le catalogue et les expériences ; aucun des 25 modules supplémentaires n'est déclaré terminé.

## Phase 2 — publication progressive

Le module 4, **Optimisation convexe et conditions KKT**, est terminé : cours,
cinq exercices corrigés, PDF LuaLaTeX de 10 pages inspecté, notebook exécuté de
27 cellules. Il couvre Slater, les KKT, les vitesses de GD, Nesterov sur les
quadratiques et Newton avec Armijo. Les expériences utilisent trois graines,
trois conditionnements, des chronométrages répétés et une comparaison à SciPy.
Le notebook mesure 14 450 évaluations médianes pour GD contre 553 pour Nesterov
à un conditionnement de 1 000, sur cette famille contrôlée ; aucune supériorité
universelle n'est revendiquée.

La confidentialité est contrôlée par Gitleaks et par un audit des sources,
notebooks, PDF, figures et export. Aucun secret détecté dans les fichiers ou
l'historique examiné. Un ancien chemin local de `PROGRESS.md` reste dans des
versions historiques ; la version courante est corrigée. Les détails internes
ne sont pas versionnés. Voir `SECURITY.md` pour les contrôles permanents.

Modules 5 à 9 restant à produire : estimation statistique et inférence bayésienne,
régression robuste, SVM et noyaux, optimisation des réseaux, attention et
Transformers. Le catalogue public ne contient que les unités vérifiées.
L'approfondissement des trois notebooks initiaux reste à réaliser.
