# Plan unique Atrium PWA

## Décision d'arrêt du chantier natif iOS — 2026-12-01
Le développement et la compilation natifs Apple sont arrêtés pour ce chantier. Ne lancer aucune nouvelle compilation, ne modifier aucun code natif et ne poursuivre aucune recette native. Le nouvel objectif contractuel est la PWA Atrium existante, installable sur iPhone, iPad et Mac, avec notifications et visioconférence en privilégiant les mécanismes HumHub existants. Aucun développement PWA ne commence avant validation explicite de la solution technique, de ses capacités et de ses limites. Android, Windows validé et HumHub production restent hors périmètre.

Le run CI iOS `46724770419` doit être annulé ; l'API GitHub était temporairement indisponible pour cette opération (HTTP 403, rate limit). Vérifier son état avant toute reprise administrative, sans relancer de workflow.

Le chantier natif Apple ci-dessous est conservé comme historique, non comme plan actif. Le nouveau plan PWA est l'unique séquence exécutable. STATUS.md indique l'unique étape active. Aucun changement de séquence ni saut de recette sans arbitrage explicite.

## Plan actif — finalisation du parcours d'installation — 2026-12-01
Installation multinavigateur : un seul bouton d'accueil vers /installation-atrium.html ; sur cette page, installation native directe dès que disponible (beforeinstallprompt capturé et prompt() sur geste utilisateur pour Chromium), sinon instruction minimale spécifique au mécanisme natif Safari ou Firefox selon OS/version. Ne jamais promettre une installation silencieuse ni simuler un événement natif. Android : APK publié inchangé. Détecter les capacités et l'état installé lorsque observable ; aucun tutoriel inutile ni changement de navigateur imposé si une voie native existe. Tester Chrome, Edge, Safari et Firefox ; distinguer essais réels, contrôles structurels et essais différés.
Ce tableau est l'unique plan exécutable. Les anciens tableaux et preuves ci-dessous sont historiques, non prescriptifs. Étape active 03 : vérifier et corriger le parcours direct sur la page commune, sans reprendre le bloc 02.
Le périmètre actif est limité au bloc d'accueil et à `/installation-atrium.html`. Le bloc est servi dans la réponse HumHub, mais sa source active n'a pas été retrouvée dans le module `lefil-atrium` ni dans les tables textuelles inspectées ; ce module n'est pas activé dans `module_enabled`. Ne pas modifier le cœur HumHub ni la base par hypothèse.

| ID | Résultat | État |
|---|---|---|
| 01 | Référence, sauvegarde et mécanismes identifiés | RÉALISÉ |
| 02 | Bloc réduit à quatre pictogrammes et un bouton | RÉALISÉ — source et rendu contrôlés |
| 03 | Page commune : installation directe multinavigateur | EN COURS — exigence directe à vérifier et rétablir |
| 04 | Parcours navigateurs et appareils contrôlés | À FAIRE — essais physiques Apple différés |
| 05 | Notifications et visioconférence contrôlées | À FAIRE |
| 06 | Réception visuelle et non-régression | À FAIRE |
| 07 | Livraison et synchronisation | À FAIRE |

Sauvegarde ciblée : `/home/philippea/backups/atrium-installation-20261201/`. Retour arrière : restaurer les fichiers concernés depuis ce répertoire.

### Correction ciblée du bloc — 2026-12-01
Le point d'injection actif est confirmé dans `/var/www/humhub/protected/modules/messenger-contacts/Events.php`, via `onDashboardContentBeforeRun()` → `renderAtriumV6()` → heredoc `ATRIUMHTML`, sélecteur `.lefil-atrium-pwa-install`. La correction minimale remplace les cinq pictogrammes/libellés par quatre SVG homogènes et ajuste uniquement les styles du bloc : compacité, présence visuelle, absence de halo permanent, focus accessible et zone tactile de 44 px. Le bouton conserve l'URL `/installation-atrium.html`.

Sauvegarde et diff : `/home/philippea/backups/atrium-installation-20261201T02/`. `php -l` a réussi ; le HTML public expose exactement quatre pictogrammes et aucun ancien libellé ; les captures avant/après couvrent 320, 360, 390, 430, 768 et 1280 px. Aucun service n'a été redémarré. Rollback : réinstaller `Events.php.before` avec `humhub:www-data`, mode `640`. La réception esthétique utilisateur et les essais Apple restent distincts de cette réalisation technique.

### Installation mult navigateur — 2026-12-01
La page existante conserve une seule PWA, un seul parcours commun et l'APK Android publié. Le script détecte désormais la capacité effective `beforeinstallprompt` et appelle directement `prompt()` pour tout navigateur qui l'expose ; le test ne dépend plus du nom Edge ou Chrome. Lorsque cette capacité est absente, le parcours reste l'instruction native spécifique déjà prévue pour Safari macOS, Safari iPhone/iPad, Firefox Windows ou autre navigateur. L'événement `appinstalled` désactive aussi l'état différé. Références : documentation MDN sur l'installabilité et le déclenchement du prompt. Aucun accueil, service, dépendance ou compilation n'est concerné.

### Preuves de l'étape 01 — 2026-12-01
La vérification en lecture seule confirme une PWA HumHub existante : manifeste dynamique `web/pwa-manifest`, affichage `standalone`, service worker dynamique avec portée `/`, extension `afterServiceWorkerRegistration` et code Firebase Messaging/`notificationclick`. Le projet Firebase local réutilisable est `humhub-lefil` pour Android. Les versions HumHub et `fcm-push` ne sont pas présentes dans les copies locales ciblées ; elles restent à relever par un accès autorisé avant l'étape notifications. La visioconférence est historiquement raccordée à `/jitsi-meet/room/open`, sans nouvelle session authentifiée. Aucun code, package, production, Android, Windows ou compilation n'a été modifié.

### Preuves de l'étape 02 — 2026-12-01
L'installation active `/var/www/humhub` a été inspectée directement et uniquement en lecture seule. `fcm-push` est en version 2.2.12 et `jitsi-meet` en version 1.2.4. Les mécanismes PWA, FCM et Jitsi sont présents ; les routes manifeste, service worker et Jitsi répondent. Le CLI HumHub ne permet pas d'obtenir la version, car le bootstrap rencontre `custom_pages` et la classe REST manquante. Aucune adaptation n'est indispensable structurellement avant les recettes Apple ; les vérifications à venir doivent porter sur geste utilisateur pour les notifications et permissions caméra/microphone sur parcours authentifié. Aucun changement de production n'est autorisé dans ce lot.

### Étape 03 clôturée / pré-recette étape 04 — 2026-12-01
Étape 03 clôturée sans modification : aucune adaptation indispensable n'a été identifiée. Le module actif `fcm-push 2.2.12` contient les correctifs iOS/PWA de permission au geste utilisateur et de service worker ; le worker public expose Firebase Messaging et `notificationclick`, et sa configuration Firebase est injectée. La syntaxe des scripts FCM est valide. La recette contractuelle reste obligatoirement réelle sur iPhone/iPad : PWA installée depuis l'écran d'accueil, permission accordée par clic, token enregistré, notification HumHub reçue en arrière-plan et ouverture vérifiée. Sans appareil/session authentifiée, l'étape 04 reste ouverte.

### Préparation groupée des étapes 05–06 — 2026-12-01
La page commune active `/installation-atrium.html` est accessible en HTTP 200 et décrit le parcours Apple Safari → Partager → Ajouter à l'écran d'accueil. La route Jitsi active répond et protège l'accès par authentification ; l'API externe et le module sont présents. Le parcours utilisateur unique à remettre sur appareil Apple est : installation, connexion, autorisation/réception de notification, ouverture du contenu, ouverture de la visioconférence, permissions caméra/microphone, appel et retour. Cette préparation ne vaut validation d'aucune étape et ne justifie aucune modification de production.

## Historique — ancien plan PWA (non exécutable)

| ID | Résultat observable | Porte de sortie |
|---|---|---|
| 01 | Acquis sanctuarisés et compatibilité Apple de la PWA établie | État Git, sauvegarde, architecture PWA, prérequis notifications/visio et limites documentés |
| 02 | Compatibilité Apple de la PWA existante vérifiée | Installation iPhone/iPad/Mac et mécanismes HumHub identifiés, sans code modifié |
| 03 | Adaptations strictement nécessaires appliquées | Diff minimal, analyse, contrôles et non-régression validés |
| 04 | Notifications validées | Permission, réception et ouverture vérifiées sur plateformes concernées |
| 05 | Visioconférence validée | Caméra, microphone, permissions, appel et retour vérifiés |
| 06 | Page commune d'installation finalisée | Parcours PWA commun, instructions et preuves vérifiés |
| 07 | Réception générale PWA | Réception utilisateur, rollback et absence de régression documentés |

## Historique conservé — ancien plan natif Apple, arrêté
Deux tentatives GitHub macOS ARM ont échoué avant exécution, dont le run 46719010878 annulé après quinze minutes ; le REX actions/runner-images#15291 confirme un problème de capacité. Le contournement minimal retenu est la catégorie standard gratuite `macos-26-intel`, sans changement de prestataire ni paiement. Le README officiel macOS 26 vérifie la disponibilité de Xcode 26.3 ; conserver Flutter 3.47.0 et les dépendances verrouillées. Appetize accepte les `.app` de simulateur compressées ; sa recommandation d'artefact ARM est une optimisation, donc le build Intel reste recevable pour validation simulateur et doit faire l'objet d'un contrôle explicite d'architecture avant transfert. Ne pas créer de compte ni engager de frais sans autorisation. Ne pas installer Xcode ou Flutter sur le VPS. Une seule compilation active, SHA immuable. Préflight Firebase, dépendances verrouillées, deux simulateurs, tests statiques et tests existants. Conserver le bundle complet avec permissions et liens symboliques dans une archive adaptée ; contrôler l'intégrité, le bundle ID, l'architecture et la plateforme simulateur. Ne pas déclarer la compilation réussie sur la seule présence d'une capture.

## Historique conservé — anciennes étapes 05–06
Installer et lancer exactement le build de 04. Vérifier le chargement réel d'Atrium et la stabilité, pas seulement le lancement du processus. Tester les critères ACCEPTANCE. Utiliser Appetize pour la recette utilisateur Windows après contrôle du format, des appareils disponibles, du quota gratuit et de l'accès autorisé. Conserver une référence de version immuable. Ne pas demander une recompilation pour un simple transfert.

## Historique conservé — ancienne étape 07
Après réception de 06, examiner les voies légitimes de distribution native et leur faisabilité. Ne pas engager de nouvelle démarche administrative ni de paiement sans décision utilisateur. Vérifier signature, installation physique, mises à jour et notifications réelles. Préparer le lien d'installation seulement après validation. Android et production restent inchangés jusqu'à autorisation spécifique.

## Méthode d'exécution par lot
État initial et SHA ; SDD ; mécanismes existants ; documentation officielle et REX ciblés ; faisabilité ; assertions ATDD ; auto-attaque du plan/diff ; sauvegarde proportionnée ; rollback ; correction minimale ; tests et preuves ; mise à jour STATUS ; passage uniquement après validation. En cas d'échec, traiter la cause réelle dans le lot et ne pas recommencer les étapes précédentes.

## Protocole permanent transféré depuis AGENTS.md
Méthode obligatoire : SDD, ATDD, contrôles automatisés bloquants, auto-attaque et non-régression. Un seul objectif fonctionnel à la fois.

1. Lire les instructions applicables, CLAUDE.md si présent, les acquis et le plan courant. Identifier l'environnement réel et le commit exécuté.
2. SDD : spécifier le résultat observable, le périmètre et les critères mesurables avant modification. Tenir un plan unique versionné avec les preuves et décisions; ne pas multiplier les prompts.
3. Examiner d'abord les mécanismes existants, le code exact, la documentation officielle correspondant aux versions, les correctifs et retours d'expérience des développeurs. Distinguer preuves et hypothèses.
4. ATDD : définir les tests avant correction, démontrer le défaut, vérifier la disponibilité des moyens de test, puis démontrer sa disparition.
5. Auto-attaquer le plan et le diff : incompatibilités, erreurs, chemins, doubles traitements, sécurité, régressions et faisabilité. Traiter les lacunes avant de poursuivre.
6. Établir la référence, sauvegarde ciblée hors arborescence web si nécessaire, rollback vérifiable. Préserver permissions et propriétaires. Ne pas écraser les travaux concurrents.
7. Appliquer le changement minimal justifié. Contrôler le diff, effectuer analyse statique et tests pertinents. Aucun contournement des échecs.
8. Compilation Android exclusivement GitHub Actions, jamais sur VPS. Déclenchement manuel unique, exécutions sérialisées. Vérifier branche, SHA, absence de build concurrent, disponibilité des outils. Contrôles bloquants avant build final : dépendances, chemins, SDK/NDK, Firebase réel, package, test réel de clé privée, analyse statique et tests pertinents. Aucun secret affiché. Pas de relance identique sans cause établie.
9. Vérifier APK, version, package, certificat, SHA-256. Tester exactement l'APK produit. Examiner réellement les captures et mesures; leur existence ne prouve pas la conformité. Ne livrer que l'APK testé, nommé Atrium.apk. Conserver la référence précédente.
10. Poursuivre jusqu'au résultat ou au blocage réel sans sollicitation évitable. Documenter preuves, limites, rollback et unique intervention humaine indispensable. Ne pas prétendre avoir testé le téléphone. Aucun autre chantier avant clôture.

## Règles de pilotage transférées depuis AGENTS.md
Lire GOALS.md, PLANS.md, STATUS.md, ACCEPTANCE.md et DECISIONS.md avant toute action. GOALS fixe l'objectif ; PLANS est le seul plan ; ACCEPTANCE définit les preuves ; STATUS porte les résultats ; DECISIONS conserve les acquis. Ne pas redéfinir le chantier. Contrôler dépôt, branche, SHA, état local et exécutions concurrentes avant écriture. Si mauvais dépôt, retrouver ou cloner le dépôt correct hors arborescence web. Appliquer le protocole ci-dessus sans recommencer les diagnostics acquis. Un seul lot actif ; résoudre les obstacles dans ce lot. Mettre à jour STATUS.md après chaque changement significatif, avec preuves, verdict, prochaine action du plan. Toute validation exige les preuves définies dans ACCEPTANCE.md. Exécuter python3 tools/check_pilotage.py avant toute livraison. Ne pas contourner les contrôles ni modifier leur définition pour obtenir un succès. Ne pas modifier master, les tags ou les fichiers Android dans ce chantier. Aucun nouveau paiement, aucune démarche Apple sans autorisation. Toute modification d'objectif exige décision explicite de l'utilisateur. Un changement de méthode interne motivé ne change pas l'objectif. Le pilote lit les preuves GitHub avant chaque ordre ; ne pas inventer d'état ni multiplier les prompts.
