# Critères de recette PWA et portes de validation

Avant chaque lot : assertions testables, environnement réel, SHA, fichiers autorisés, preuve de faisabilité, rollback. Après : diff, résultats exacts, preuve de non-régression. Toute assertion non exécutée reste non validée.

| Porte | Critères obligatoires |
|---|---|
| 01 | Dépôt exact, SHA, branche, sauvegarde et état des processus vérifiés ; historique natif préservé |
| 02 | PWA existante, manifeste, service worker, HTTPS, viewport, installation Apple et mécanismes HumHub identifiés sans modification |
| 03 | Adaptations strictement nécessaires seulement, analyse et tests pertinents réussis, Android/Windows/production inchangés |
| 04 | Notifications : permission, service worker, réception en PWA installée, ouverture vers le bon contenu et comportement refusé documentés |
| 05 | Visioconférence : accès caméra/micro, permissions, appel, retour et échec réseau vérifiés sur plateformes concernées |
| 06 | Page commune d'installation claire, liens et instructions vérifiés sur Android, Windows, iPhone, iPad et Mac |
| 07 | Réception utilisateur, SHA publié, rollback, absence de régression et aucune publication non autorisée |

## Parcours d'installation actif
Le bloc d'accueil doit contenir exactement le titre contractuel, quatre pictogrammes non cliquables sans libellé individuel et un seul lien « Installer Atrium » vers `/installation-atrium.html`. La page commune doit exposer des instructions distinctes pour Android, Windows, Mac, iPhone et iPad. Les essais physiques Apple différés ne sont jamais déclarés réussis.

## Contrôles exécutables
Exécuter `python3 tools/check_pilotage.py` depuis la racine Git. Le contrôle vérifie la présence des référentiels, leur état et les modifications Android ; il ne remplace pas les tests PWA. Aucun statut VALIDÉ sans preuve explicite (URL ou référence de test dans STATUS). Aucun contrôle ne doit être désactivé. Ne pas modifier les critères pour faire passer un échec. La protection serveur de master doit être vérifiée séparément avec les droits d'administration appropriés ; aucune déclaration de protection sans preuve. En l'absence de protection serveur, interdiction contractuelle de fusion ou push master demeure.

## Non-régression
Référence Android publiée v0.1.0, APK Atrium.apk, SHA de référence 9db8f6a37b790c2a435019745a27dafad4e2584c. Aucun changement Android, workflow Android, tags, secrets Android, VPS ou production. Si un fichier Dart commun doit changer, justifier le besoin, prévoir tests ciblés Android et obtenir la preuve de non-régression avant réception. Préserver les données de production, utiliser compte de recette autorisé ; aucun message ou publication réelle sans accord.

## Contrôle du point d'entrée
AGENTS.md doit rester court (15 lignes non vides au maximum), référencer les cinq documents et le contrôle exécutable. Les procédures résident dans PLANS.md ; les acquis dans DECISIONS.md. Le script vérifie ces références et la présence des sections transférées. Ne pas confondre réussite documentaire et recette applicative.
