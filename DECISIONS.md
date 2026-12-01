# Journal des décisions et acquis

- Android v0.1.0 est sanctuarisé ; référence 9db8f6a37b790c2a435019745a27dafad4e2584c. Aucun nouveau build Android pour résoudre un problème iOS.
- Flutter natif existant et historique Apple conservés comme acquis ; décision du 2026-12-01 : PWA Atrium existante prioritaire pour iPhone, iPad et Mac, sans reprise native.
- iOS sur branche ios-atrium-development, master intact. Protocole AGENTS.md conservé.
- Firebase humhub-lefil réutilisé ; bundle net.lefil.atrium. Pas de nouveau projet Firebase ni de configuration fictive. Configuration iOS rapportée réalisée par Codex ; validation CI à venir.
- Flutter version .fvmrc : 3.47.0. Xcode 26.3 prévu. Vérifier compatibilité réelle avant exécution.
- Les deux runners macos-15 et macos-26 ont échoué avant toute étape, runs 46698226949 et 46704167328. Ne pas traiter cela comme un défaut de code. Pas de relance à l'identique.
- Appetize retenu pour recette interactive sur PC Windows sans équipement Apple. Pas de compte payant. Artefact simulateur nécessaire.
- Apple Developer : demande D-U-N-S rapportée envoyée, inscription et exonération non finalisées, pas de paiement. Aucune nouvelle démarche avant fabrication et recette ; distribution distincte.
- Pilotage : un plan versionné, un état factuel, critères de recette, décisions capitalisées. Tout changement de périmètre exige accord utilisateur.
- 2026-12-01 : référentiel installé sur branche iOS uniquement. Contrôles automatiques à intégrer et vérifier ; pas de revendication de protection GitHub serveur sans preuve.

## Sources de travail
- https://docs.flutter.dev/platform-integration/ios/setup
- https://docs.flutter.dev/deployment/ios
- https://firebase.google.com/docs/ios/setup/
- https://firebase.google.com/docs/cloud-messaging/flutter/get-started
- https://github.com/actions/runner-images/issues/15291
- https://github.com/actions/runner/issues/4833
- https://docs.appetize.io/
- https://docs.github.com/en/actions
- https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches

Vérifier l'actualité des sources pour toute nouvelle décision. Ajouter date, raison, preuve, impact, rollback à tout nouvel arbitrage. Ne pas effacer les acquis.

- Référence du contrôle de périmètre iOS : 3d569b93ed1a7795f320d02a6058a9f897c85c7c, ancêtre confirmé de a6943d3. Le SHA APK 9db8f6a demeure la référence de livraison, distincte du point de départ de la branche. Premier contrôle CI 46710109874 : échec légitime sur différences historiques hors chantier ; correction de la base seule.

## Acquis historiques transférés depuis AGENTS.md
v20 ceaf39f5d3f6b680d9b5c6647816c287c42846ce : réception FCM et ouverture du contenu confirmées par l'utilisateur. Préserver enregistrement et reprise après échec, projet humhub-lefil, package net.lefil.atrium, certificat, LDAP, identité graphique et Poppins. Aucun nouveau projet Firebase, modification serveur superflue, dépense supplémentaire ni rétrogradation SDK.

## Chantier C07 — cadre Android
Référence contractuelle : comportement WhatsApp et schéma validé. Barres supérieure et inférieure neutres adaptées au mode clair/sombre; aucun fond mauve imposé, icônes lisibles; zone applicative entièrement entre les barres, aucun texte/bouton derrière elles, dont Discussions Webradio. Préserver les couleurs internes et notifications.
v23 00b7cc56b46358ed58a11e3ab9ac74436a5b24cf : échec visuel utilisateur. v24 9339d807b05832bf06b05cea2f6a2dc7b0a0ec42, run 46515984214 : test intermédiaire non validé, SafeArea(bottom:false) toujours présent. Capitaliser ses preuves, ne pas livrer comme conforme.
Comparer lib/pages/web_view.dart, lib/flavored/web_view.f.dart et lib/util/web_view_global_controller.dart. Le standard appelle setWebViewSafeAreaPadding, le personnalisé v24 non. Examiner les mécanismes natifs et web, éviter double compensation. Aucune marge arbitraire ni bricolage des boutons. Vérifier SDK 36, clavier, écrans d'accueil et contenus, navigation trois boutons et gestuelle, modes clair/sombre. Mesurer les limites effectives de la WebView et zones système. Utiliser l'émulateur GitHub existant; une capture de démarrage seule est insuffisante. Test final Samsung nécessaire.
Sources : https://github.com/humhub/app/issues/293 ; https://github.com/humhub/app/pull/295/files (ancienne rétrogradation SDK à ne pas reproduire) ; https://github.com/humhub/app/pull/305/files ; https://github.com/humhub/humhub/pull/7562/files ; https://developer.android.com/develop/ui/views/layout/edge-to-edge ; https://docs.flutter.dev/ui/adaptive-responsive/safearea-mediaquery .

- 2026-12-01 : AGENTS.md réduit à un point d'entrée ; procédure transférée intégralement dans PLANS.md et acquis dans DECISIONS.md. Référence de retour arrière : c428a090d2b51d560c1f2e805034827e58cf9e27. Aucun changement de l'objectif ni du code applicatif.
- 2026-12-01 : dépôt officiel reçu sur `/home/philippea/atrium-app`, branche `ios-atrium-development`, SHA `dc5f66ebec14532bbe2eb90e479b0723a83c3ade`. Remote historique conservé et remote officiel ajouté ; aucun reset ni force-push.
- 2026-12-01 : hooks `.githooks/pre-commit` et `.githooks/pre-push` versionnés puis activés par `core.hooksPath`. Ils bloquent dépôt incohérent, branche master, push master et périmètre Android, puis exécutent le contrôle de pilotage.
- 2026-12-01 : protection GitHub `master` appliquée et vérifiée par l’API : check `pilotage` requis, une approbation, historique linéaire, conversations résolues, enforcement administrateur, force-push et suppression désactivés. Compilation iOS exclue de cette intervention.
- 2026-12-01 : reprise de l’étape 04 sur `de6da9c4db86f6922fc58611e3adc2671926b699`. Un seul run CI macOS a été déclenché après les échecs de capacité `46698226949` et `46704167328` ; run `46716052075` encore en attente, sans artefact ni revendication de compilation. Rollback : annuler uniquement les modifications documentaires locales si nécessaire ; ne pas relancer sans cause nouvelle.
- 2026-12-01 : après annulation du run `46719010878` sans step exécuté, contournement de capacité retenu : `macos-26-intel` standard gratuit. Justification : REX `actions/runner-images#15291`; README macOS 26 confirme Xcode 26.3; Appetize accepte les builds `.app` de simulateur et recommande ARM sans l'exiger. Aucun changement de code, dépendance, prestataire ou coût. Rollback ciblé : restaurer uniquement `runs-on: macos-26` si la catégorie Intel échoue pour une cause autre que capacité.
- Preuve de faisabilité conservée : le workflow garde Xcode 26.3, Flutter `.fvmrc` et les dépendances verrouillées ; l'architecture de l'artefact sera contrôlée après compilation.
- 2026-12-01 : réorientation utilisateur vers la PWA Atrium existante. Android publié, Windows validé, page commune d'installation et mécanismes HumHub sont conservés. Étape active 01 : sanctuariser, vérifier la compatibilité Apple, puis seulement décider d'éventuelles adaptations. Aucun développement PWA, aucune compilation et aucun changement de production avant validation technique. Rollback : restaurer le référentiel documentaire précédent par le commit parent, sans toucher au code ni aux plateformes protégées.
- 2026-12-01 : étape 01 vérifiée en lecture seule. La PWA publique utilise le manifeste HumHub dynamique en `display=standalone`, un service worker dynamique et `afterServiceWorkerRegistration`; son service worker contient Firebase Messaging et `notificationclick`. Le projet Firebase local `humhub-lefil` est conservé. Les versions HumHub et `fcm-push` ne sont pas établies par les copies locales disponibles : aucune hypothèse ni réinstallation ne sera faite. La preuve historique locale Jitsi conserve `/jitsi-meet/room/open`, sans nouvelle recette authentifiée. Aucun code applicatif, Android, Windows ou production modifié. Rollback : annuler ce lot documentaire par le commit parent.
- 2026-12-01 : étape 02 vérifiée directement sur `/var/www/humhub`, sans anciennes copies ni écriture. `fcm-push 2.2.12` et `jitsi-meet 1.2.4` sont présents. Les routes PWA et Jitsi répondent ; HTTPS, `display=standalone`, service worker racine et intégration Firebase sont confirmés. La version HumHub reste indéterminée : le CLI échoue au bootstrap sur `custom_pages` et `BaseContentController` manquant. Décision : aucune adaptation de production n'est indispensable structurellement à ce stade ; ne pas corriger ce bootstrap dans le chantier PWA. Les recettes Apple devront établir le geste de permission FCM et les permissions caméra/microphone Jitsi en session authentifiée. Rollback : annuler uniquement le lot documentaire par le commit parent.
- 2026-12-01 : étape 03 clôturée sans modification, aucune adaptation indispensable identifiée. Pré-recette étape 04 : `fcm-push 2.2.12` actif ; correctifs iOS/PWA #96 et clic iOS documentés dans son changelog ; scripts FCM valides et configuration Firebase présente dans le worker public. Décision : exploiter exclusivement la PWA et le module existants, sans réinstallation ni changement Android/Windows/production. Aucune validation de notification ne sera déclarée avant réception effective sur iPhone/iPad. Test réel requis : installation écran d'accueil, geste d'autorisation, token, notification HumHub en arrière-plan et ouverture. Obstacle actuel : appareil et session authentifiée indisponibles ; version HumHub non lisible via CLI défaillant. Rollback : annuler seulement le lot documentaire.
