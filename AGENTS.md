# AGENTS.md — Protocole permanent Atrium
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

## Acquis sanctuarisés
v20 ceaf39f5d3f6b680d9b5c6647816c287c42846ce : réception FCM et ouverture du contenu confirmées par l'utilisateur. Préserver enregistrement et reprise après échec, projet humhub-lefil, package net.lefil.atrium, certificat, LDAP, identité graphique et Poppins. Aucun nouveau projet Firebase, modification serveur superflue, dépense supplémentaire ni rétrogradation SDK.

## Chantier C07 — cadre Android
Référence contractuelle : comportement WhatsApp et schéma validé. Barres supérieure et inférieure neutres adaptées au mode clair/sombre; aucun fond mauve imposé, icônes lisibles; zone applicative entièrement entre les barres, aucun texte/bouton derrière elles, dont Discussions Webradio. Préserver les couleurs internes et notifications.
v23 00b7cc56b46358ed58a11e3ab9ac74436a5b24cf : échec visuel utilisateur. v24 9339d807b05832bf06b05cea2f6a2dc7b0a0ec42, run 46515984214 : test intermédiaire non validé, SafeArea(bottom:false) toujours présent. Capitaliser ses preuves, ne pas livrer comme conforme.
Comparer lib/pages/web_view.dart, lib/flavored/web_view.f.dart et lib/util/web_view_global_controller.dart. Le standard appelle setWebViewSafeAreaPadding, le personnalisé v24 non. Examiner les mécanismes natifs et web, éviter double compensation. Aucune marge arbitraire ni bricolage des boutons. Vérifier SDK 36, clavier, écrans d'accueil et contenus, navigation trois boutons et gestuelle, modes clair/sombre. Mesurer les limites effectives de la WebView et zones système. Utiliser l'émulateur GitHub existant; une capture de démarrage seule est insuffisante. Test final Samsung nécessaire.
Sources : https://github.com/humhub/app/issues/293 ; https://github.com/humhub/app/pull/295/files (ancienne rétrogradation SDK à ne pas reproduire) ; https://github.com/humhub/app/pull/305/files ; https://github.com/humhub/humhub/pull/7562/files ; https://developer.android.com/develop/ui/views/layout/edge-to-edge ; https://docs.flutter.dev/ui/adaptive-responsive/safearea-mediaquery .
