# Journal des décisions et acquis

- Android v0.1.0 est sanctuarisé ; référence 9db8f6a37b790c2a435019745a27dafad4e2584c. Aucun nouveau build Android pour résoudre un problème iOS.
- Flutter natif existant retenu. Pas de PWA mobile, pas de réécriture, pas de multiplication des architectures.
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
