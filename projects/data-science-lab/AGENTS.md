# Data Science Lab — conventions

- Site Next.js intégralement statique, TypeScript strict. Aucun secret, service payant ou traitement serveur à l'exécution.
- Métadonnées canoniques dans `content/catalog.json`. Les trois sources MDX de chaque module sont `course.mdx`, `exercises.mdx`, `solutions.mdx`.
- Contenu français, dimensions et hypothèses explicites. Une preuve logicielle ne vaut pas relecture scientifique indépendante.
- Ne jamais annoncer une expérience ou un notebook exécuté sans artefact réel. La phase notebooks reste explicitement prévue tant que ses fichiers n'existent pas.
- Les sources MDX sont fiables et locales ; ne jamais compiler un contenu fourni par un visiteur.
- Les URL Next Link ne reçoivent pas manuellement le basePath. Les ressources publiques passent par `assetPath`.
- Les PDF sont produits à partir des mêmes sources, avec Pandoc et LuaLaTeX. Conserver les `.tex`, les figures sources et le rapport de compilation ; inspecter le rendu.
- Cinq exercices et cinq corrections distincts par module. Ne pas masquer les limites ou les approfondissements manquants.
- Mettre à jour `PROGRESS.md` en fin de session avec les contrôles réellement passés et les limites éditoriales.
- Avant livraison : `npm run typecheck`, `npm run lint`, `npm test`, `npm run build`, `npm run check:export`.
- Les opérations courantes du projet sont préautorisées : commandes, dépendances locales, fichiers, données publiques redistribuables, calculs, notebooks, LaTeX, tests, corrections, commits, push et déploiement GitHub Pages après vérifications. Aucune confirmation fonctionnelle intermédiaire n'est nécessaire ; respecter les autorisations techniques de l'environnement.
- Aucune dépense, suppression irréversible, modification extérieure au projet, réécriture d'historique ou force push sans accord explicite. Préserver la page personnelle du dépôt parent.
- Avant publication, auditer les fichiers suivis, le diff sélectionné, les artefacts générés et l'historique accessible. Ne pas utiliser d'ajout global non contrôlé.
- Ne publier aucun secret, identifiant de session, chemin local absolu, compte système, document confidentiel, conversation privée, prompt privé ou donnée non redistribuable. En cas de doute, exclure le fichier.
- Les rapports publics se limitent aux éléments scientifiques et techniques reproductibles. Placer les diagnostics internes détaillés sous `.private-audit/`, exclu de Git ; ne jamais y recopier volontairement un secret.
- Exécuter le contrôle de confidentialité et Gitleaks avant les commits et dans CI. Ne jamais afficher les valeurs détectées. Une exposition passée doit être signalée par sa nature et son emplacement, sans valeur ; un secret d'authentification exposé requiert révocation ou rotation immédiate. Ne pas réécrire l'historique sans accord.
- Publier progressivement les seuls modules disposant d'un cours, de cinq exercices corrigés, d'un PDF compilé et inspecté, et d'un notebook exécuté dans un noyau propre. Vérifier GitHub Actions et le site public après chaque déploiement.
