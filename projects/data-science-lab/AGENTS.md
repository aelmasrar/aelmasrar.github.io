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
- Aucun déploiement distant ou commit automatique sans demande de l'utilisateur.
