# Plan unique Atrium Apple

Ordre obligatoire. Les identifiants sont stables. STATUS.md indique l'unique étape active. Aucun changement de séquence ni saut de recette sans arbitrage explicite.

| ID | Résultat observable | Porte de sortie |
|---|---|---|
| 01 | Architecture Flutter iOS existante identifiée | Référence Git et composants vérifiés |
| 02 | Firebase iOS authentique configuré | Projet/bundle/app ID contrôlés, secret disponible |
| 03 | Identité et configurations Atrium adaptées | Diff iOS, analyse statique, protection Android |
| 04 | Bundle .app simulateur réellement compilé | SHA exact, architecture, intégrité, logs, artefact complet |
| 05 | Application fonctionnelle sur iPhone et iPad virtuels | Assertions ATDD et captures examinées |
| 06 | Recette interactive depuis Windows | Deux liens Appetize vérifiés, même build, réception utilisateur |
| 07 | Installation native chez les adhérents | Distribution autorisée, signature et installation physique vérifiées |

## Exécution de l'étape active 04
Deux tentatives GitHub macOS ont échoué avant exécution. Ne pas relancer à l'identique. Examiner les journaux d'attribution et les catégories de runner réellement disponibles ; privilégier un environnement de compilation distant autorisé sans dépense, compatible Flutter 3.47.0, Xcode et SDK. Si une alternative est retenue, documenter son accès, son coût, sa disponibilité et sa compatibilité avant modification. Ne pas créer de compte ni engager de frais sans autorisation. Ne pas installer Xcode ou Flutter sur le VPS. Une seule compilation active, SHA immuable. Préflight Firebase, dépendances verrouillées, deux simulateurs, tests statiques et tests existants. Conserver le bundle complet avec permissions et liens symboliques dans une archive adaptée ; contrôler l'intégrité, le bundle ID, l'architecture et la plateforme simulateur. Ne pas déclarer la compilation réussie sur la seule présence d'une capture.

## Étapes 05–06
Installer et lancer exactement le build de 04. Vérifier le chargement réel d'Atrium et la stabilité, pas seulement le lancement du processus. Tester les critères ACCEPTANCE. Utiliser Appetize pour la recette utilisateur Windows après contrôle du format, des appareils disponibles, du quota gratuit et de l'accès autorisé. Conserver une référence de version immuable. Ne pas demander une recompilation pour un simple transfert.

## Étape 07
Après réception de 06, examiner les voies légitimes de distribution native et leur faisabilité. Ne pas engager de nouvelle démarche administrative ni de paiement sans décision utilisateur. Vérifier signature, installation physique, mises à jour et notifications réelles. Préparer le lien d'installation seulement après validation. Android et production restent inchangés jusqu'à autorisation spécifique.

## Méthode d'exécution par lot
État initial et SHA ; SDD ; mécanismes existants ; documentation officielle et REX ciblés ; faisabilité ; assertions ATDD ; auto-attaque du plan/diff ; sauvegarde proportionnée ; rollback ; correction minimale ; tests et preuves ; mise à jour STATUS ; passage uniquement après validation. En cas d'échec, traiter la cause réelle dans le lot et ne pas recommencer les étapes précédentes.
