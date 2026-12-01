# Critères de recette et portes de validation

Avant chaque lot : assertions testables, environnement réel, SHA, fichiers autorisés, preuve de faisabilité, rollback. Après : diff, résultats exacts, preuve de non-régression. Toute assertion non exécutée reste non validée.

| Porte | Critères obligatoires |
|---|---|
| 01 | Dépôt exact, SHA, architecture iOS existante, dépendances identifiées |
| 02 | Plist authentique : humhub-lefil, net.lefil.atrium, sender 914666467884, identifiant Firebase iOS ; pas de secret exposé |
| 03 | Identité Atrium, extension/groupe cohérents, ressources validées, aucun profil HumHub requis pour simulateur, analyse et tests pertinents, Android inchangé |
| 04 | Checkout SHA exact, outils disponibles, tests statiques et unitaires réussis, .app complet, plateforme simulateur, bundle ID, architecture, empreinte SHA-256, archive conservant les attributs nécessaires |
| 05 | Installation et lancement iPhone ET iPad, chargement réel de l'accueil, absence de crash, navigation, zones système, orientation, clavier, clair/sombre, captures examinées et journaux ; compte de recette autorisé pour tests authentifiés |
| 06 | Deux liens de recette Appetize vers le même build identifié, réellement ouverts, validation utilisateur sur Windows ; aucun paiement ni partage public non autorisé |
| 07 | Voie de distribution autorisée, signature et installation physique iPhone/iPad, authentification, notifications APNs réelles, caméra/micro/visio si applicables, mises à jour et recette utilisateur |

## Contrôles exécutables
Exécuter python3 tools/check_pilotage.py depuis la racine Git. En CI utiliser --base avec le SHA de départ effectif de la branche iOS (3d569b93ed1a7795f320d02a6058a9f897c85c7c) pour contrôler le périmètre. La référence APK publiée reste distincte. Ce contrôle vérifie la présence des référentiels, leur état et les modifications Android ; il ne remplace pas les tests fonctionnels. Aucun statut VALIDÉ sans preuve explicite (URL ou référence de test dans STATUS). Les contrôles CI requis doivent être installés et vérifiés avant toute fusion ; ne pas fusionner master pendant IOS. Ne pas modifier les critères pour faire passer un échec. La protection serveur de master doit être vérifiée séparément avec les droits d'administration appropriés ; aucune déclaration de protection sans preuve. En l'absence de protection serveur, interdiction contractuelle de fusion ou push master demeure.

## Non-régression
Référence Android publiée v0.1.0, APK Atrium.apk, SHA de référence 9db8f6a37b790c2a435019745a27dafad4e2584c. Aucun changement Android, workflow Android, tags, secrets Android, VPS ou production. Si un fichier Dart commun doit changer, justifier le besoin, prévoir tests ciblés Android et obtenir la preuve de non-régression avant réception. Préserver les données de production, utiliser compte de recette autorisé ; aucun message ou publication réelle sans accord.

## Contrôle du point d'entrée
AGENTS.md doit rester court (15 lignes non vides au maximum), référencer les cinq documents et le contrôle exécutable. Les procédures résident dans PLANS.md ; les acquis dans DECISIONS.md. Le script vérifie ces références et la présence des sections transférées. Ne pas confondre réussite documentaire et recette applicative.
