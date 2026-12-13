# Confidentialité et publication

Le laboratoire est public. Seuls les contenus scientifiques, les implémentations,
les références, les métadonnées des jeux autorisés et les résultats nécessaires à
la reproductibilité sont destinés au dépôt.

## Contrôles obligatoires

- Examiner les fichiers choisis et `git diff --cached --stat`, puis le diff complet.
- Exécuter `python3 scripts/privacy_audit.py --staged` et
  `python3 scripts/secret_scan.py --staged` avant chaque commit.
- Exécuter l'audit des artefacts après le build ; les PDF et notebooks font partie
  du périmètre, pas seulement les sources textuelles.
- Examiner l'historique accessible avec Gitleaks. Les diagnostics sont masqués et
  conservés uniquement dans `.private-audit/`, qui ne doit jamais être suivi.
- Installer le hook local avec `git config core.hooksPath .githooks`.

Gitleaks est téléchargé depuis son dépôt officiel et son empreinte est vérifiée.
Les journaux CI affichent uniquement des catégories et des compteurs, sans valeur
secrète. La détection automatique réduit le risque ; la revue du diff demeure
nécessaire. `.gitignore` ne protège pas un fichier déjà suivi ou un ancien commit.

## Exposition historique identifiée

L'audit initial de la phase 2 a identifié un ancien chemin de poste local dans
`PROGRESS.md`. La version courante est corrigée. Les anciennes versions restent
accessibles dans l'historique. Aucun identifiant d'authentification n'a été détecté
par Gitleaks lors de cet audit. L'historique n'est pas réécrit sans accord explicite.

## Protections GitHub

Le déploiement exécute les contrôles de confidentialité et de secrets avant la
compilation et la publication. La protection native contre les secrets et la
protection des push dépendent des réglages et droits administratifs GitHub ; leur
activation n'est pas revendiquée sans confirmation de leur état effectif.

En cas de secret d'authentification exposé : suspendre sa republication, révoquer
ou remplacer l'identifiant immédiatement, puis examiner l'étendue de l'exposition.
Ne jamais recopier la valeur dans une issue, un rapport ou un journal.
