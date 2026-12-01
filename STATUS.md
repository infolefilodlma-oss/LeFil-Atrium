# État de référence — 2026-12-01

Objectif : GOALS.md. Plan : PLANS.md. Étape active : 04. Trois étapes préparatoires réalisées ; leur validation fonctionnelle reste à établir. Aucun pourcentage de réussite fonctionnelle ne doit être déduit de ce décompte.

| ID | État | Preuve / résultat |
|---|---|---|
| 01 | RÉALISÉ | Arborescence iOS, Xcode, Podfile et composants Flutter vérifiés sur GitHub ; référence Android 9db8f6a37b790c2a435019745a27dafad4e2584c |
| 02 | RÉALISÉ | Codex rapporte configuration Firebase iOS dans humhub-lefil et secret GitHub ; contrôle CI non exécuté |
| 03 | RÉALISÉ | Codex rapporte adaptations iOS et contrôles plist/YAML ; branche ios-atrium-development a6943d34f34139d8c2e2bfbf99f4ed1092649e8b ; tests fonctionnels non exécutés |
| 04 | BLOQUÉ | Runs 46698226949 et 46704167328 terminés en failure, jobs annulés sans étapes ; second run runner_id=0, aucun artefact |
| 05 | À FAIRE | Aucun simulateur testé |
| 06 | À FAIRE | Appetize retenu ; aucun build importé ni lien de recette |
| 07 | À FAIRE | Distribution après recette ; D-U-N-S demandé, pas de paiement, aucune nouvelle démarche |

## Preuves directes
- https://github.com/infolefilodlma-oss/LeFil-Atrium/actions/runs/46698226949
- https://github.com/infolefilodlma-oss/LeFil-Atrium/actions/runs/46704167328
- https://github.com/infolefilodlma-oss/LeFil-Atrium/commit/a6943d34f34139d8c2e2bfbf99f4ed1092649e8b
- master avant création du référentiel : 3d569b93ed1a7795f320d02a6058a9f897c85c7c

## Prochaine action
Étape 04 : résoudre l'accès à une infrastructure de compilation compatible, sans relance identique et sans dépense. Aucun changement Xcode/Firebase sans défaut démontré.

## Format obligatoire de mise à jour
Date UTC ; étape active ; objectif inchangé ; résultat attendu ; actions réellement exécutées ; SHA/run/artefact/tests ; verdict ; non-régression ; prochaine action du plan ; intervention humaine uniquement si indispensable. Les statuts sont À FAIRE, EN COURS, RÉALISÉ, VALIDÉ, ÉCHOUÉ, BLOQUÉ. RÉALISÉ n'est pas VALIDÉ. Pour VALIDÉ fournir des preuves vérifiables et satisfaire ACCEPTANCE. Conserver l'historique des échecs et décisions. Ne pas écrire de secret.

## Contrôle de gouvernance
Run 46710109874 : contrôle exécuté sur Ubuntu, échec sur deux différences Android antérieures au chantier iOS (android/settings.gradle et workflow Android). Comparaison GitHub du point de départ réel 3d569b93ed1a7795f320d02a6058a9f897c85c7c vers a6943d3 : aucun fichier Android modifié. Corriger la référence de comparaison, sans modifier Android ni neutraliser le contrôle. Protection serveur master : lecture refusée HTTP 403 ; aucun ruleset visible. Vérification administrative à réaliser.

- Contrôle corrigé 46710314093 : succès confirmé par GitHub. https://github.com/infolefilodlma-oss/LeFil-Atrium/actions/runs/46710314093
- Protection master : champ GitHub protected=false constaté ; aucune protection administrative activée par cette intervention.
- Réorganisation documentaire : AGENTS.md devient un point d'entrée, règles et acquis conservés. Étape active 04 inchangée.

## Reprise étape 04 — 2026-12-01
- SHA exécuté : `de6da9c4db86f6922fc58611e3adc2671926b699` sur `ios-atrium-development`.
- Préflight local : impossible et interdit par le plan ; le VPS ne fournit ni Flutter ni Xcode.
- Run CI unique déclenché après les deux échecs de capacité précédents : https://github.com/infolefilodlma-oss/LeFil-Atrium/actions/runs/46716052075
- État observé : `queued`, job macOS `142888304050`, aucun step de build exécuté au moment de cette mise à jour.
- Verdict : étape 04 toujours BLOQUÉE ; aucun `.app`, test simulateur ou artefact ne peut être déclaré.
- Non-régression : aucun fichier Android, production web ou code applicatif modifié ; compilation locale non lancée.
- Prochaine action : attendre le résultat de ce run unique ; analyser les logs et artefacts s'il démarre, sans relance identique.

## Correction étape 04 — 2026-12-01
- Échec constaté : run CI 46716052075, SHA `de6da9c4db86f6922fc58611e3adc2671926b699`, échec de compilation signalé dans `lib/util/extensions.dart:110`.
- Correction appliquée exclusivement : `distinctBy<Key>(Key Function(E element) by)` devient `distinctBy<K>(K Function(E element) by)` ; corps de méthode et logique fonctionnelle inchangés.
- Contrôles avant CI : `python3 tools/check_pilotage.py` réussi ; diff limité à cette signature et aux présents journaux de pilotage ; aucune dépendance modifiée.
- Non-régression locale : vérification du diff et des fichiers de dépendances ; validation Dart complète réservée au runner CI, Flutter/Dart absents du VPS.
- Prochaine action : commit contrôlé puis une seule nouvelle compilation CI sur le SHA corrigé ; étape 04 reste non validée jusqu'à artefact `.app` complet et preuves simulateur.

## Nouvelle compilation étape 04 — 2026-12-01
- Commit publié : `8d9698f160f665373b7dcb0a5166d35df4343c4d` ; hook pre-push et contrôle de pilotage réussis.
- Compilation unique déclenchée sur ce SHA : https://github.com/infolefilodlma-oss/LeFil-Atrium/actions/runs/46719010878
- État observé : run `queued`, job macOS `142898968463` attribué mais aucun step terminé au moment de la mise à jour.
- Verdict : correction livrée à CI ; étape 04 reste non validée tant que le runner n'a pas produit l'artefact `.app`, les tests simulateur et les preuves d'intégrité.

## Contournement capacité runner — 2026-12-01
- Run 46719010878 annulé après 15 minutes sans step exécuté ; annotation GitHub : job non acquis par un runner hosted, capacité macOS ARM.
- REX vérifié : https://github.com/actions/runner-images/issues/15291
- Documentation image vérifiée : https://github.com/actions/runner-images/blob/main/images/macos/macos-26-Readme.md ; Xcode 26.3 est disponible sur macOS 26.
- Compatibilité vérifiée : Appetize exige un `.zip`/`.tar.gz` contenant un `.app` de simulateur et recommande ARM pour l'optimisation, sans l'imposer : https://docs.appetize.io/platform/app-management/uploading-apps/ios
- Correction minimale préparée : `.github/workflows/lefil-atrium-ios-development.yml` passe de `macos-26` à `macos-26-intel`; Xcode 26.3, Flutter 3.47.0, dépendances et contrôles restent inchangés.
- Non-régression : aucun code applicatif, fichier Android, dépendance ou production web modifié. Aucun paiement ni changement de prestataire.
- Prochaine action : contrôle du diff, commit contrôlé, puis une seule exécution CI sur la catégorie Intel ; vérifier l'architecture de l'artefact avant toute recette Appetize.

## Réception du dispositif de pilotage — 2026-12-01
- Dépôt VPS réutilisé : `/home/philippea/atrium-app` ; remote officiel `https://github.com/infolefilodlma-oss/LeFil-Atrium.git` via `atrium-official` ; branche `ios-atrium-development`.
- SHA de réception : `dc5f66ebec14532bbe2eb90e479b0723a83c3ade` ; contrôle `python3 tools/check_pilotage.py` réussi.
- Fichiers de pilotage présents : AGENTS.md, GOALS.md, PLANS.md, STATUS.md, ACCEPTANCE.md, DECISIONS.md, tools/check_pilotage.py et `.github/workflows/atrium-pilotage.yml`.
- Hooks versionnés `.githooks/pre-commit` et `.githooks/pre-push` installés par `core.hooksPath=.githooks`; aucun hook actif préexistant n’a été écrasé.
- Recette locale : conformes pre-commit/pre-push acceptés ; dépôt incomplet, mauvaise branche, modification Android et push master refusés.
- Protection GitHub master effectivement activée : revue obligatoire, check `pilotage`, historique linéaire, conversations résolues, administrateurs inclus, force-push et suppression interdits.
- Non-régression : aucun fichier Android, de production web ou de compilation iOS modifié ; compilation iOS non lancée.
- Retour arrière ciblé : supprimer `core.hooksPath` de la configuration locale, retirer `.githooks/`, et restaurer la protection master précédente uniquement via l’API GitHub après validation administrative.
