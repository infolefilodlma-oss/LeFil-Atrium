# Atrium — contrat d'objectif PWA

## Contrat actif prioritaire — 2026-12-01
Installation multinavigateur : un seul bouton d'accueil vers /installation-atrium.html ; sur cette page, installation native directe dès que disponible (beforeinstallprompt capturé et prompt() sur geste utilisateur pour Chromium), sinon instruction minimale spécifique au mécanisme natif Safari ou Firefox selon OS/version. Ne jamais promettre une installation silencieuse ni simuler un événement natif. Android : APK publié inchangé. Détecter les capacités et l'état installé lorsque observable ; aucun tutoriel inutile ni changement de navigateur imposé si une voie native existe. Tester Chrome, Edge, Safari et Firefox ; distinguer essais réels, contrôles structurels et essais différés.
Seules les modifications ciblées du bloc existant et de la page commune en production sont autorisées. Les restrictions historiques de production ne s'appliquent pas à ces deux éléments. Le bloc corrigé est acquis ; ne pas le reprendre sans défaut constaté.

## Résultat final
Une PWA Atrium existante, utilisant https://atrium.le-fil.net/, installable sur iPhone, iPad et Mac, avec notifications et visioconférence validées. Préserver l'APK Android publié et la PWA Windows validée. Conserver une page commune d'installation. Aucun développement natif Apple ne doit reprendre.

## Objectif actif — finalisation du parcours d'installation
Finaliser exclusivement le bloc « Retrouvez Atrium sur vos appareils » et la page commune d'installation. Le bloc doit contenir le titre exact, quatre pictogrammes violets non cliquables sur une seule rangée et le seul bouton orange « Installer Atrium ». La page doit appliquer le contrat multinavigateur ci-dessus sans promesse non vérifiée. Aucun autre élément de l'accueil, Android, Windows ou service HumHub ne doit être modifié.

Exigence permanente d'installation mult navigateur : exploiter d'abord les capacités réelles du navigateur. Si `beforeinstallprompt` et `prompt()` sont disponibles, le bouton déclenche directement l'installation native, quel que soit le navigateur compatible. Sinon, afficher uniquement l'instruction native indispensable au système et au navigateur concernés : Edge/Chrome, Safari macOS, Safari iPhone/iPad, Firefox Windows ou autre mécanisme natif disponible. Android conserve le téléchargement direct de l'APK publié. Ne jamais afficher un tutoriel générique lorsqu'une installation directe est possible.

## Périmètre
Réutiliser la PWA Atrium existante et les mécanismes HumHub existants pour authentification, notifications et visioconférence. Vérifier d'abord la compatibilité Apple, puis appliquer uniquement les adaptations nécessaires. Aucun changement Android, Windows validé ou production hors des deux éléments autorisés. Aucun nouveau service, paiement, prestataire ou projet Firebase sans décision explicite. Ne pas modifier master ni publier une version non reçue.

## Réception
Les preuves techniques sont définies dans ACCEPTANCE.md. Le résultat final exige l'installation PWA réelle sur iPhone/iPad/Mac, la validation des notifications et de la visioconférence, la page commune d'installation et la réception utilisateur. Aucune nouvelle PWA ; les adaptations ciblées du parcours existant sont autorisées. Aucun objectif parallèle.
