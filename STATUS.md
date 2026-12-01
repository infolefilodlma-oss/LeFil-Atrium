# État de référence — 2026-12-01

## État actif prioritaire
Étape active : 03 — EN COURS. Bloc 02 RÉALISÉ selon les preuves du commit 0b2981e3d932b75e17910ec00b5c54c3a3d67e65 ; réception esthétique non déclarée. Parcours direct multinavigateur à vérifier/corriger selon GOALS et ACCEPTANCE. Les états antérieurs ci-dessous sont historiques. Aucun changement de production effectué par cette mise à jour documentaire. Synchronisation VPS et contrôle local à effectuer avant intervention.


## Arrêt immédiat du natif iOS — 2026-12-01
- Décision : arrêter le développement et la compilation natifs iOS ; ne lancer aucune nouvelle compilation.
- Nouvelle cible : PWA Le Fil Atrium installable sur iPhone et iPad, avec notifications et visioconférence via les mécanismes HumHub existants.
- Condition préalable : aucune implémentation PWA avant validation de la solution technique.
- Run CI concerné : `46724770419`, SHA `ee9e21d54c359f4cd461541f9e59cb2e3c997156`; demande d'annulation non vérifiable immédiatement car l'API GitHub répond HTTP 403 pour dépassement de quota.
- Arrêt local vérifié : aucun processus Flutter, Xcode, CocoaPods ou simulateur actif sur le VPS.
- Préservation : commits et fichiers existants conservés ; Android, Windows, HumHub production et code applicatif non modifiés.
- Étape 04 native : ARRÊTÉE, sans déclaration de succès ni artefact supplémentaire.
- Prochaine étape : produire une étude technique PWA/notifications/visioconférence pour validation, sans développement.

## Réorientation publiée — 2026-12-01
- Référentiel documentaire initial publié sur `ios-atrium-development` : SHA `14fa5cf59da5ec4f2749d90a6f27bd17ab08fb0`; preuve de publication ajoutée dans le SHA final `cd9a07dd2d055d6eafd52d692cf8201d7c3f5b0e`.
- Remote GitHub : `https://github.com/infolefilodlma-oss/LeFil-Atrium.git`; branche VPS et branche distante concordantes après publication.
- Sauvegarde préalable : `/home/philippea/backups/atrium-before-pwa-reorientation-20261201.bundle`.
- Six Markdown réorientés ; protocole SDD, ATDD, auto-attaque, sauvegarde, rollback et non-régression conservés.
- Contrôles positifs : dépôt officiel, branche iOS de travail, contrôle documentaire réussi.
- Contrôles négatifs conservés et actifs : dépôt incohérent, branche master, push master, référentiel incomplet et périmètre Android interdit.
- Aucun code applicatif, Android, Windows, HumHub production ou compilation modifié ; aucun développement PWA commencé.
- Annulation distante demandée via GitHub pour le run `46724770419`; dernier état API observé : `in_progress`, conclusion non encore publiée. Aucun nouveau workflow n'a été lancé.

## Étape 01 — vérification locale PWA — 2026-12-01
- État Git vérifié : dépôt `/home/philippea/atrium-app`, branche `ios-atrium-development`, HEAD `8254fdd5d92cb727b2b7afd62375fe08cb6156e3`; aucun processus Flutter, Xcode, CocoaPods ou simulateur actif.
- `python3 tools/check_pilotage.py` réussi. Les répertoires non suivis `patches/` et `windows/` sont préexistants et conservés ; aucun fichier Android, Windows ou production n'a été modifié.
- PWA de production observée en lecture seule : HTTPS, manifeste HumHub `/index.php?r=web%2Fpwa-manifest%2Findex` avec `display=standalone`, icônes 48–512 px et `start_url`; service worker `/index.php?r=web%2Fpwa-service-worker%2Findex...` enregistré avec portée `/`; callback `afterServiceWorkerRegistration` réservé aux modules comme `fcm-push`.
- Service worker public : intégration Firebase Messaging et traitement `notificationclick` présents. Cela établit l'architecture existante, pas une réception sur appareil Apple.
- Firebase local vérifié sans secret : projet `humhub-lefil`, projet numérique `914666467884`, package Android `net.lefil.atrium`. Aucun fichier iOS Firebase n'est présent dans le dépôt ; aucune configuration n'a été modifiée.
- Visioconférence : preuve historique locale de la route HumHub `/jitsi-meet/room/open` et du module Jitsi Meet conservée dans `/home/philippea/c04-sanctuarisation-20261130/`; aucun nouveau parcours authentifié de production n'a été lancé.
- Obstacle : les copies locales ciblées ne contiennent ni manifeste de version HumHub ni version `fcm-push`; ces versions restent non établies et ne sont pas inventées. La validation fonctionnelle des notifications et de la visioconférence reste aux étapes 04–05.
- Verdict : étape 01 RÉALISÉE pour la sanctuarisation et l'architecture observée, non VALIDÉE fonctionnellement. Aucun développement, installation, compilation ou changement de production effectué.

## Étape 02 — installation HumHub active — 2026-12-01
- Vérification directe en lecture seule de l'installation active : `/var/www/humhub`, servie par `atrium.le-fil.net`; aucun accès aux anciennes copies locales utilisé.
- Module de notifications actif et lisible : `fcm-push` version `2.2.12`, manifeste compatible HumHub `1.18`; le code contient la configuration Web API Key/App ID/VAPID, l'enregistrement de token et le service worker Firebase.
- Module de visioconférence actif et lisible : `jitsi-meet` version `1.2.4`; route `/conference/<name>` vers `jitsi-meet/room/open`, chargement `external_api.js` et `JitsiMeetExternalAPI` confirmés.
- Routes actives vérifiées en lecture seule : manifeste PWA HTTP 200, service worker PWA HTTP 200, route Jitsi HTTP 200 avec redirection vers l'authentification pour une session anonyme, liste des notifications HTTP 200 avec authentification requise.
- Compatibilité Apple : HTTPS, manifeste `display=standalone`, portée service worker `/`, et intégration FCM existants. Adaptation strictement indispensable identifiée : aucune modification de code ou de production à ce stade ; les étapes suivantes doivent vérifier l'autorisation de notification déclenchée par geste utilisateur et le parcours authentifié caméra/microphone.
- Version HumHub non établie : `php protected/yii version` échoue avant exécution utile, d'abord sur la route inexistante puis sur `custom_pages` (`humhub\\modules\\rest\\components\\BaseContentController` absent). Aucun numéro n'est déduit et aucune correction n'est appliquée.
- Verdict : étape 02 RÉALISÉE pour l'inventaire direct et la compatibilité structurelle, non VALIDÉE fonctionnellement sur iPhone/iPad. Obstacles reportés aux étapes 04–05 : accès authentifié/appareil Apple et clarification de la version HumHub active.

Objectif : GOALS.md. Plan : PLANS.md. Étape active : 04. Le chantier natif Apple est arrêté et son historique est conservé. Aucun pourcentage de réussite fonctionnelle ne doit être déduit de ce décompte.

| ID | État | Preuve / résultat |
|---|---|---|
| 01 | RÉALISÉ | Référence, sauvegarde ciblée et mécanismes actifs identifiés |
| 02 | RÉALISÉ | Bloc corrigé dans `messenger-contacts/Events.php`, quatre pictogrammes, bouton et rendu contrôlés |
| 03 | RÉALISÉ | Page d'installation modifiée uniquement pour distinguer iPhone et iPad ; JS et destination contrôlés |
| 04 | À FAIRE | APK conservé, lien HTTP 200, cinq parcours documentés ; essais physiques Apple différés |
| 05 | À FAIRE | Notifications et visioconférence |
| 06 | À FAIRE | Réception visuelle et non-régression |
| 07 | À FAIRE | Livraison documentaire |

## Preuves directes
- https://github.com/infolefilodlma-oss/LeFil-Atrium/actions/runs/46698226949
- https://github.com/infolefilodlma-oss/LeFil-Atrium/actions/runs/46704167328
- https://github.com/infolefilodlma-oss/LeFil-Atrium/commit/a6943d34f34139d8c2e2bfbf99f4ed1092649e8b
- master avant création du référentiel : 3d569b93ed1a7795f320d02a6058a9f897c85c7c

## Prochaine action
Étape 02 : identifier la source active du bloc d'accueil ou obtenir l'autorisation ciblée nécessaire ; ne pas modifier le cœur HumHub ni la base par conjecture.

## Réorientation — parcours d'installation — 2026-12-01
- Référence : dépôt `/home/philippea/atrium-app`, branche `ios-atrium-development`, SHA initial `5bfeb7482e834f586fe934c7309f4281e62dd570`; hooks et protections conservés.
- Sauvegarde ciblée hors web : `/home/philippea/backups/atrium-installation-20261201/`, avec fichiers concernés, HTML de référence et captures aux largeurs 390/1280.
- Bloc de référence : titre exact, cinq pictogrammes/libellés Windows, Mac, Android, iPhone, iPad et lien unique `https://atrium.le-fil.net/installation-atrium.html`.
- Tentative ciblée sur l'extension existante non effective : `lefil-atrium` n'est pas activé dans `module_enabled`; après redémarrage complet de PHP, le bloc servi reste inchangé. Les modifications de l'extension ont été restaurées aux SHA `f4f760a1...` et `b39809c0...`.
- Blocage réel étape 02 : source du bloc présent dans la réponse active mais absente du module, des fichiers applicatifs inspectés et des tables textuelles actives. Aucun changement du cœur ou de la base n'est engagé.
- Page d'installation effective : parcours `iphone` et `ipad` séparés, APK et lien officiel conservés. Tests : HTTP 200, lien APK HTTP 200, JavaScript syntaxiquement valide.
- Non-régression : aucune modification Android, Windows, Firebase, notifications, visioconférence ou compilation. Rollback : restaurer `installation-atrium.html.before`, les deux fichiers du module et le patch versionné `patches/atrium-installation-page-20261201.patch`.

## Étape 03 clôturée et étape 04 — notifications Apple — 2026-12-01
- Aucune adaptation indispensable identifiée à l'étape 02 : étape 03 clôturée sans modification.
- Installation active vérifiée en lecture seule : `/var/www/humhub/protected/modules/fcm-push/module.json`, version `2.2.12`, compatible HumHub `1.18` selon son manifeste. Le changelog actif contient les correctifs iOS/PWA #96 de 2.2.7 et le traitement des clics iOS de 2.2.8.
- Contrôles automatiques : service worker public HTTP 200 ; Firebase Messaging, `notificationclick`, deux scripts Firebase compat et configuration Firebase (`apiKey`, `appId`, `messagingSenderId`, `projectId`) présents ; syntaxe Node des deux scripts FCM réussie.
- Contrôle négatif interprété correctement : `Notification.requestPermission` et `navigator.serviceWorker` ne sont pas attendus dans le worker public ; la demande de permission est dans le script de page, au clic utilisateur, conformément au code FCM actif.
- Test réel préparé mais non exécutable ici : sur iPhone/iPad sous iOS/iPadOS 16.4+, ajouter `https://atrium.le-fil.net` à l'écran d'accueil, ouvrir la PWA, se connecter, cliquer « Enable Mobile notifications », accepter l'autorisation, puis déclencher une notification HumHub depuis un autre compte/session et vérifier bannière, écran verrouillé/centre de notifications, badge et ouverture du contenu.
- Obstacle bloquant : aucune session authentifiée ni appareil Apple disponible dans cet environnement ; aucune réception effective ne peut être prouvée. La version HumHub reste également non déterminée, le CLI échouant au bootstrap sur `custom_pages`.
- Verdict : étape 03 RÉALISÉE sans changement ; étape 04 EN COURS, non validée. Android, Windows, production et dépendances préservés.

## Préparation groupée des essais Apple — étapes 05–06 — 2026-12-01
- Étape 04 conservée EN ATTENTE de validation réelle sur Apple ; aucune réception de notification n'est déclarée.
- Page commune active vérifiée en lecture seule : `https://atrium.le-fil.net/installation-atrium.html` répond HTTP 200, contient le manifeste PWA et le choix « Apple — iPhone et iPad ». Le parcours documenté est Safari → Partager → Ajouter à l'écran d'accueil → ouvrir Atrium.
- Parcours visio préparé : route active `/index.php?r=jitsi-meet%2Froom%2Fopen&name=atrium` répond HTTP 200 et demande l'authentification en session anonyme ; la route applicative `/conference/<name>` et l'API Jitsi sont présentes côté HumHub.
- Parcours Apple unique à exécuter sur appareil : installer depuis la page commune, ouvrir la PWA, se connecter, activer les notifications par geste, vérifier réception et ouverture d'une notification, ouvrir la visio Atrium, accepter caméra/microphone, vérifier l'appel et le retour à la PWA.
- Résultat : étapes 05 et 06 préparées, non validées. Aucun changement de page, production, code, Android ou Windows ; aucune compilation déclenchée.

## Correction ciblée du bloc d'installation — 2026-12-01
- Étape 02 RÉALISÉE techniquement, étape 04 active et toujours non validée pour les essais physiques Apple.
- Point d'injection confirmé sur l'installation active : `/var/www/humhub/protected/modules/messenger-contacts/Events.php`, événement `onDashboardContentBeforeRun()`, méthode `renderAtriumV6()`, heredoc `ATRIUMHTML`, bloc `.lefil-atrium-pwa-install`.
- Sauvegarde avant modification : `/home/philippea/backups/atrium-installation-20261201T02/Events.php.before`, SHA-256 `81345a930d0d9957250ea0dd35c16d7e8a32451499c02cc394d2566183d5282c` ; diff ciblé : `Events.php.diff` dans le même répertoire. Rollback : réinstaller ce fichier avec propriétaire `humhub:www-data`, mode `640`.
- Modification effectivement déployée : quatre SVG violets non cliquables (ordinateur fixe, portable, tablette, smartphone), suppression des libellés système, titre conservé, bouton unique et destination exacte `https://atrium.le-fil.net/installation-atrium.html`; styles limités au bloc, hauteur tactile minimale 44 px, halo supprimé, focus visible conservé.
- Prévalidation : `php -l` réussi ; fichier actif après déploiement SHA-256 `8de8463a9f65a48fd2c72e965be054586d15b532a531a5b4bef2e5903dd0cd40`, propriétaire et mode préservés.
- HTML public vérifié : quatre pictogrammes, aucun ancien libellé, un bouton avec destination exacte. Captures avant/après produites aux largeurs 320, 360, 390, 430, 768 et 1280 dans `/home/philippea/backups/atrium-installation-20261201T02/captures/`; examen visuel 390 et 1280 réalisé, sans débordement observé.
- Non-régression : seul `Events.php` a été modifié dans HumHub ; page d'installation, Android, Windows, PWA, notifications, visioconférence, base de données et services restent inchangés ; aucun service redémarré et aucune compilation lancée. Réception esthétique utilisateur encore à recueillir.

## Installation mult navigateur — 2026-12-01
- Objectif sanctuarisé : minimum de manipulations sur une page commune, sans reconstruction de l'accueil ni compilation.
- Fichier actif modifié : `/var/www/humhub/installation-atrium.html`, sauvegarde `/home/philippea/backups/atrium-installation-20261201T03/installation-atrium.html.before`.
- Correction : le clic exploite désormais `beforeinstallprompt` et `prompt()` dès que ces capacités existent, indépendamment du nom du navigateur ; l'événement `appinstalled` nettoie l'état. Sans capacité programmatique, les instructions natives existantes restent spécifiques à Safari macOS, Safari iPhone/iPad et Firefox Windows. Le téléchargement APK Android reste inchangé.
- Contrôles : JavaScript syntaxiquement valide avant et après publication ; HTML servi contrôlé ; captures de la page produites à 390 et 1280 px ; bloc d'accueil recontrôlé avec quatre pictogrammes et aucun ancien libellé.
- Preuve de production : SHA-256 après `e0e34829f80b7aca9f2f35d10c4c6b10244c5a6291de82e0278cee1968429054`, propriétaire `humhub:www-data`, mode `640`. Aucun service redémarré, aucune dépendance, Android, Windows, PWA, notification, visioconférence ou compilation modifiés.
- Limite : la réception native réelle nécessite des navigateurs/appareils correspondants ; elle n'est pas déclarée validée par la seule présence des API. Rollback : restaurer le fichier sauvegardé avec ses permissions.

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

## Exécution macos-26-intel — 2026-12-01
- Commit workflow/documentation : `ee9e21d54c359f4cd461541f9e59cb2e3c997156`.
- Run unique déclenché automatiquement par le push : https://github.com/infolefilodlma-oss/LeFil-Atrium/actions/runs/46724770419 ; job `142919576952` sur `macos-26-intel`.
- Étapes vérifiées avec succès : checkout SHA, sélection Xcode 26.3, installation Flutter 3.47.0, préflight outils/simulateurs et validation Firebase.
- État courant : installation des dépendances verrouillées en cours ; aucun artefact `.app` ni résultat de tests encore disponible.
- Verdict : capacité Intel validée opérationnellement ; étape 04 reste ouverte jusqu'à la fin de l'installation, analyse, tests, compilation, installation simulateurs et contrôle d'architecture.

## Réception du dispositif de pilotage — 2026-12-01
- Dépôt VPS réutilisé : `/home/philippea/atrium-app` ; remote officiel `https://github.com/infolefilodlma-oss/LeFil-Atrium.git` via `atrium-official` ; branche `ios-atrium-development`.
- SHA de réception : `dc5f66ebec14532bbe2eb90e479b0723a83c3ade` ; contrôle `python3 tools/check_pilotage.py` réussi.
- Fichiers de pilotage présents : AGENTS.md, GOALS.md, PLANS.md, STATUS.md, ACCEPTANCE.md, DECISIONS.md, tools/check_pilotage.py et `.github/workflows/atrium-pilotage.yml`.
- Hooks versionnés `.githooks/pre-commit` et `.githooks/pre-push` installés par `core.hooksPath=.githooks`; aucun hook actif préexistant n’a été écrasé.
- Recette locale : conformes pre-commit/pre-push acceptés ; dépôt incomplet, mauvaise branche, modification Android et push master refusés.
- Protection GitHub master effectivement activée : revue obligatoire, check `pilotage`, historique linéaire, conversations résolues, administrateurs inclus, force-push et suppression interdits.
- Non-régression : aucun fichier Android, de production web ou de compilation iOS modifié ; compilation iOS non lancée.
- Retour arrière ciblé : supprimer `core.hooksPath` de la configuration locale, retirer `.githooks/`, et restaurer la protection master précédente uniquement via l’API GitHub après validation administrative.
