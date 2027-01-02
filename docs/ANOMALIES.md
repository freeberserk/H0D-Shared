# Suivi des anomalies H0D V2

Mise à jour : 2026-12-14. Aucune des vingt anomalies de H0D-00 n'est déclarée définitivement clôturée. Le rapport original complet n'a pas été retrouvé, malgré consultation des échanges et fichiers accessibles. Les identifiants A01–A20 ci-dessous proviennent du bilan historique H0D-01B ; leur association aux descriptions originales n'est pas garantie. Ne pas remplacer l'audit original par une reconstruction. Source : [bilan original](../H0D-01B-Bilan.md), [P0](P0.md), [transmission 01B](transmissions/2026-12-14-H0D-01B.md).

| ID de suivi repris du bilan | État vérifiable | Description originale |
|---|---|---|
| A01 | Protections partielles P0 en PR, tests ciblés réussis ; non fusionné | À récupérer de H0D-00 |
| A02 | Protections partielles P0 en PR, tests ciblés réussis ; non fusionné | À récupérer de H0D-00 |
| A03 | Protections partielles P0 en PR, tests ciblés réussis ; non fusionné | À récupérer de H0D-00 |
| A04 | Risques transactionnels ouverts ; aucun patch | À récupérer de H0D-00 |
| A05 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A06 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A07 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A08 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A09 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A10 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A11 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A12 | Risques transactionnels ouverts ; aucun patch | À récupérer de H0D-00 |
| A13 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A14 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A15 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A16 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A17 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A18 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A19 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |
| A20 | Ouvert ; traitement spécialisé à confirmer | À récupérer de H0D-00 |

## Risques confirmés indépendamment de la correspondance Axx

Voir preuves de code et fonctions dans [P0.md](P0.md). Suppressions prématurées d'Actors et Items : chemins protégés dans les trois PR, pas tous les chemins de maintenance. Dédoublonnage bibliothèque, associations par index, créations partielles, concurrence : ouverts. Perte/duplication de loot lors d'une livraison suivie d'un échec de persistance ; achats concurrents même acheteur/marchands distincts ; interruption ou compensation insuffisante : ouverts H0D-10/11. Aucun journal durable opérationnel dans ce lot.

## Anomalies supplémentaires de la recette BAC (identifiants de suivi proposés dans la conversation)

| ID | Observation / preuve | État et action |
|---|---|---|
| BAC-ANO-01 | DEF calculée ERROR sur cinq Actors ; huit équipements sans H0D_Armure_Amelioration_Defense_Total ; Brok : conteneur DEF=3, agrégat et DEF totale ERROR | Ouvert, priorité haute ; réparation expérimentale réussie, candidat TM/Faction, BAC-06R restant |
| BAC-ANO-02 | addScalar avec undefined dans les calculs attaque / armure ; 42 emplacements de 14 Items sans champs d'amélioration | Ouvert, priorité haute ; initialisation manuelle validée sur un PNJ, correctif candidat non BAC |
| BAC-ANO-03 | 41 visibilityFormula contenant le délimiteur de formule dynamique, erreurs Unexpected operator { observées ; 7 templates | Ouvert ; vérifier syntaxe CSB et corriger isolément après diagnostic |
| BAC-ANO-04 | 55 warnings dans le Catalogue 0.1.37 avec Equipment Builder désactivé ; contenu non inspecté | Ouvert, priorité à établir |
| BAC-ANO-05 | Libellé Conseil « Adopter » ; MJ demande « Adapter » | Demandé, non modifié ; garder API historique |

Détail BAC-ANO-03 : Arme 7 ; Armure 3 ; Don/Talent 19 ; Objet 1 ; Ressource 1 ; Arme machine 3 ; Pièce détachable 7 ; Modificateur et quatre templates Actor 0. Le comptage n'est pas un audit complet des autres formules.

## Résolutions partielles / faux négatifs

- Windows : npm check et un test vendor échouaient à cause du chemin URL en .pathname ; correction fileURLToPath dans deux fichiers, 25/25 et syntaxe OK, CI Shared réussie. Résolu dans le dépôt source, pas une clôture Axx.
- Faction CI initiale : assertion textuelle historique, correctif au second commit, CI réussie.
- Profil pillard-recrue retiré du registre actif ; erreur du premier script BAC, remplacé par sang-neuf-rouge, aucun patch fonctionnel.
- Token du Rat : premier contrôle taille false, relecture après synchronisation 1×1 ; résultat fonctionnel confirmé, cause exacte du faux négatif non démontrée.
- Flags autres scopes : écart au premier test Actor fraîchement créé ; test après rechargement confirme conservation CSB ; cause initiale non démontrée.
- Brok : neuf propriétés d'amélioration ajoutées sur un Item jetable et persistées ; total calculé=0 et colonne conteneur=3. DEF agrégée toujours ERROR. Correction expérimentale insuffisante ; ne pas fermer BAC-ANO-01/02.

Références : [ticket CSB #541](https://gitlab.com/custom-system-builder/custom-system-builder/-/work_items/541) ; [changelog](https://gitlab.com/custom-system-builder/custom-system-builder/-/blob/main/CHANGELOG.md). Les fixes 6.1.0 (ordre/initialisation), 6.1.1 (colonnes cachées), 6.1.2 (formules non textuelles) sont des indices pertinents, pas la preuve que notre cas est résolu.

## Actualisation après BAC-06F–Q (14/12)

| ID | Nouvelle preuve / état |
|---|---|
| BAC-ANO-01/02 | Sous CSB 6.1.2, Brok réparé DEF15 ; nouveau Sang-neuf reproduit erreur. Armure native initialise les inputs, Builder non. 45 champs ajoutés et persistés : DEF11, +2 DEF→13, +2 ATK→6, désactivation→11/4, jet dégâts indépendant et combiné (+10 test) corrects. Candidats TM #39 et Faction #27 CI vertes ; aucune clôture sans BAC du code durable. |
| BAC-ANO-06 | Affichage du champ H0D_Creature_DEF_Armure_Aff incohérent (0 malgré agrégat 3 ou 2) ; ouvert, diagnostic à poursuivre. |
| BAC-ANO-07 | H0D_Creature_Arme_Degats_Aff affiche la base seule ; rollMessage indépendant et combiné incluent améliorations, testés. Améliorer affichage effectif, sans changer règles. Ouvert. |
| BAC-ANO-08 | Contraste, largeur carte et HTML brut dans infobulle observés dans chat ; ouvert. |

Le compteur 116 erreurs au reload n'est pas attribué exhaustivement. Les défauts résiduels des autres PNJ ne sont pas corrigés par le test local. Aucune A01–A20 clôturée. Voir [preuves et PR](transmissions/2026-12-14-H0D-01B-stabilisation.md).

## BAC-06R — association Conseil (15/12)

- BAC-ANO-01/02 : génération générique initiale validée pour slots et persistance (DEF11, PV18), mais erreurs CSB à la création ; pas de clôture globale.
- BAC-ANO-09 (nouveau suivi) : équipement Conseil mal associé (Bouclier de conseil avec propriétés Kit de garde). Défaut constaté sur Kael ; code par index remplacé par identité kind/entryKey dans Faction #27, head 42831e73a68d4cbc5b649faf3c6d2dfa1b3ec53a. CI completed; success ; BAC restant. Ne pas réparer Kael automatiquement. Voir [transmission](transmissions/2026-12-15-H0D-01B-conseil.md).

## BAC-06R — bilan ciblé du 15/12

- BAC-ANO-09 : correction d'association testée sur Maela au head 42831e73, 6/6 Items conformes, zéro écart après F5 ; doublon refusé 7/7. Correctif candidat validé dans ce périmètre, pas publié ; Kael et fiches historiques non réparés.
- BAC-ANO-01/02 : persistance des defaults et calculs de DEF validés sur deux créations de test aux SHA respectifs ; erreurs addScalar pendant création restent ouvertes. P0 skip/update/replace 12/12 avec un Token sur dernier head. Pas de clôture globale.
- Erreur de recette game.scenes.flatMap corrigée par Array.from ; échec avant appel Builder, aucun correctif produit nécessaire.

Voir [bilan BAC-06R](transmissions/2026-12-15-H0D-01B-BAC-06R.md).

## Extension Creature (15/12)

- BAC-ANO-01/02 : intégration TM dans Creature PR #8, CI verte ; BAC-06S restant.
- Association par index détectée aussi dans le code Creature ; remplacée par kind/entryKey dans #8, test simulé d'ordre inversé réussi. Aucune corruption Creature observée attribuée à ce défaut, aucune clôture historique. [transmission Creature / BAC-06S](transmissions/2026-12-15-H0D-01B-creature.md).

## BAC-06S — bilan ciblé

Creature #8 : arme et deux mutations du serpent conformes, neuf inputs persistés, cooldown0 après reload ; erreurs larger/cooldown pendant création restent ouvertes. P0 16/16 avec un Token. Pas de clôture globale BAC-ANO-01/02 ou Axx. [bilan BAC-06S et candidat v1.29](transmissions/2026-12-15-H0D-01B-BAC-06S.md).

## BAC PNJ v1.29 — résultats intermédiaires

- BAC-ANO-10 : divergence historique du lanceur H0D Attaques et de la fiche CSB. Trois tirs macro stock19 inchangé, bonus munition absent, DEF9/marges correctes ; tir fiche à24m bonus munition+1, malus -2, stock19→18. Source confirme limitation volontaire de la macro ; pas de correction implémentée. Convergence vers résolution commune proposée, à arbitrer. Pas de clôture Axx.
- BAC-ANO-08 : contraste du titre Perception toujours faible ; erreurs addScalar de synchronisation non résolues. [recette PNJ v1.29 et divergence Attaques](transmissions/2026-12-15-H0D-01B-BAC-PNJ-v129.md).

## BAC PNJ v1.29 — bilan ciblé

- BAC-ANO-08 : HTML brut confirmé après critique et raté, contraste ouvert ; dégâts affichés malgré RATÉ, application effective non démontrée. Correction non implémentée.
- BAC-ANO-10 : divergence macro/fiche ouverte ; simulations verdict/portée réussies sur fiche, aucune convergence implémentée.
- Échec de recette actor.sheet.close() (hasAttribute null) avant reload ; contourné sans fermeture automatique, synchronisation 7/7. Défaut CSB de fermeture non résolu.
- Stocks Actor19/Token15 distincts préservés ; pas d'anomalie de perte de données constatée. Liaison par défaut proposée, aucun relink. [bilan ciblé PNJ v1.29](transmissions/2026-12-15-H0D-01B-BAC-PNJ-bilan.md).

## Extension Equipment (15/12)

- BAC-ANO-01/02 : préparation des slots et réinjection dans Equipment #8, CI verte après correction du banc de test ; BAC réel restant.
- Association par index dans buildStock détectée et remplacée par identité stable dans candidat ; test de retour inversé réussi, pas de corruption réelle observée ni de clôture Axx.
- Reconstruction de références existantes : garde conservatoire candidate (à valider MJ), pas de maintenance historique ; risques de concurrence et échec partiel monde ouverts. [candidat Equipment / BAC-06T](transmissions/2026-12-15-H0D-01B-equipment.md).

## BAC-06T — résultats ciblés et blocage

- Initialisation slots, garde P0, association de stock et livraison/refus ciblés réussis localement sur Equipment #8 ; aucune clôture Axx ni certification générale.
- Stockage ressource absent malgré select default PJ : défaut de préparation structurelle confirmé, correction expérimentale sur un seul témoin ; pas de correctif permanent.
- Perte persistante des PV actuels 18→0 confirmée sur deux Actors, moment et chemin exact à déterminer ; blocage BAC-06T et Forge. Hypothèse borne dynamique CSB non confirmée. Erreurs addScalar et visibilityFormula ouvertes. [diagnostic BAC-06T](transmissions/2026-12-15-H0D-01B-BAC-06T-diagnostic.md).

### Rectification du diagnostic PV
La sauvegarde avant correction du stockage contient déjà 0 PV (11 Items). L'écriture du stockage n'est donc pas le déclencheur de cette perte. Lecture locale NumberField.js : fallback max 0 et validation sur mouseleave sans modification volontaire possible ; causalité runtime encore à démontrer. Voir [diagnostic BAC-06T](transmissions/2026-12-15-H0D-01B-BAC-06T-diagnostic.md).

### Confirmation NumberField
Clamp 18→0 démontré au débogueur sur témoin PNJ : max0, maximum calculé undefined, puis source/runtime0. Audit TM #39 : 22 bornes dynamiques potentiellement exposées (20 PJ, 1 PNJ, 1 machine). Correction stockage candidate Equipment #8 815d486d, CI verte, non installée. Protection des bornes et erreurs de calcul ouvertes ; aucune clôture Axx. [diagnostic BAC-06T](transmissions/2026-12-15-H0D-01B-BAC-06T-diagnostic.md).

### Qualification expérimentale des bornes
Validation de type 15/15, double borne 11/11 en simulation, interception temporaire ciblée d'un PNJ réel : verrouillage signalé par CSB pendant panne simulée puis retour min0/max18 et PV source/runtime12 après dégâts. Pas de validation globale des 22 champs, des bornes capturées au rendu, des sources invalides ou des tableaux dynamiques. Erreurs addScalar et stockage toujours visibles. Aucun correctif permanent des bornes. Voir [diagnostic BAC-06T](transmissions/2026-12-15-H0D-01B-BAC-06T-diagnostic.md).

## BAC-06T — diagnostic addScalar et agrégation DEF (15/12)

- addScalar : cause immédiate démontrée sur attaque (total amélioration undefined sur Item et contexte malgré 9 inputs présents) ; valeurs finales à zéro et attaque +2 conformes, mais erreurs persistantes. Ne pas généraliser à toutes les formules.
- Nouveau défaut fonctionnel : DEF +2 d'armure active enregistrée/calculée, DEF_Aff/Hid2, agrégat0 et DEF11 au lieu de13, persistant après F5. Cause exacte ouverte ; ne pas inventer d'identifiant Axx ni de lien causal avec addScalar. Examiner lookup/contexte et ordre de calcul.
- Health Estimate : HP undefined sur Watcher standard, observation ponctuelle, cause ouverte. Types numériques hétérogènes observés, causalité non démontrée. Aucune clôture historique. [Transmission](transmissions/2026-12-15-H0D-01B-BAC-06T-addScalar.md).

## BAC-06T — 28 décembre 2026

Le scénario DEF +2 passe après F5 sur le pilote. Les erreurs addScalar en préparation restent à qualifier. Pour BAC-ANO-09, dix réaffectations persistent sur les trois témoins du Conseil, sans réparation des originaux. Les flèches de Maela ont la quantité attendue de 20 malgré le nom du lot de 10. Les deux piles sans stockage et la charge du module de refroidissement restent à arbitrer. Aucune clôture générale.

[Jalon Conseil du 28 décembre](transmissions/2026-12-28-H0D-01B-BAC-06T-conseil.md).

## Création de Tarek — 28 décembre 2026

Le générateur du Conseil associe les six pièces correctement. Le DD effectif reste indisponible sur le nouvel acteur avant et après F5. Les contrôles DD et calculs échouent sur la même propriété. La PR Faction #28 vise cette entrée. Six erreurs addScalar de préparation restent à qualifier malgré la disponibilité finale des lignes d’armure et d’attaque. [Bilan Tarek](transmissions/2026-12-28-H0D-01B-BAC-06T-tarek.md).

**DD isolé sur copies de Tarek le 28 décembre.** L’entrée `H0D_Creature_DD_Capacites` manque. Avec la chaîne `"0"` du modèle, le DD utilisé vaut 16. Avec `"19"`, il vaut 19. La création et la persistance avec #28 ont été vérifiées sur Nerys. Les six erreurs `addScalar` restent ouvertes.


**Nerys le 28 décembre.** Le DD est stable à 16 avec #28. Les deux attaques et les deux calculs de DEF de la tenue déclenchent encore `addScalar` pendant la préparation, malgré des relevés finaux complets. [Bilan Nerys](transmissions/2026-12-28-H0D-01B-BAC-06T-nerys.md).

**Lecture prématurée des améliorations le 28 décembre.** Sur les copies de Nerys et Tarek, quatre erreurs d’attaque et six de DEF surviennent avant que le total d’amélioration soit disponible. La variante de TM #44 les évite sans masquer une dépendance manquante. Les bonus d’amélioration finaux étaient tous nuls. [Bilan des bonus CSB](transmissions/2026-12-28-H0D-01B-BAC-06T-bonus.md).

**Inventaire du 28 décembre.** Sur 26 cas, TM #44 élimine les erreurs addScalar d’attaque et de DEF pendant la comparaison sur copies. Cinq erreurs de portée et cinq de délai subsistent à la construction. Le filtre de stockage échoue encore sur deux acteurs. La copie F5 d’Eron porte le marqueur de conseiller unique et doit être distinguée de l’original avant nettoyage. [Bilan des bonus et inventaire](transmissions/2026-12-28-H0D-01B-BAC-06T-bonus.md).

**Portée, délai et Eron le 29 décembre.** La variante de TM #45 évite les dix erreurs de préparation ciblées. Les attaques du Rat et de son jeton restent indisponibles. L’original d’Eron est sélectionné malgré le marqueur unique également présent sur la copie F5. [Bilan portée et Eron](transmissions/2026-12-29-H0D-01B-BAC-06T-portee.md).

**Confirmation sur le modèle complet de TM #45 le 29 décembre.** L’ajout sur copies des neuf entrées d’amélioration manquantes par arme rétablit les deux attaques du Rat et de son jeton. Sans ajout, les six calculs manquants restent reproductibles. Le dernier export confirme que la copie F5 d’Eron ne porte plus le marqueur unique. [Bilan et périmètre](transmissions/2026-12-29-H0D-01B-BAC-06T-portee.md).

**Recette du 29 décembre.** Sur huit des 26 cas, TM #45 seul laisse 213 résultats absents par passage. Les emplacements d’amélioration et les trois DD complétés en mémoire permettent de retrouver les résultats. Les erreurs de filtre des deux piles disparaissent dans chaque variante à porteur explicite. Le porteur réel reste indéterminé. Aucune réparation des sources. [Recette du pilote](transmissions/2026-12-29-H0D-01B-BAC-06T-recette.md).

**Préparation au chargement du 29 décembre.** Deux échecs Foundry sont relevés sur les acteurs portant les piles sans stockage. Après le filtre de la batterie et compareText sur une valeur indéfinie, ItemContainer.js ligne 942 signale une lecture impossible de la propriété error. Ces échecs sont distincts du témoin TM #45 conforme après F5. [Contrôle après F5](transmissions/2026-12-29-H0D-01B-BAC-06T-f5-pr45.md).

**Stockage au redémarrage du 29 décembre.** Deux piles de cinq sans champ de stockage, deux erreurs compareText et deux filtres PJ non calculables. TM #46 propose une comparaison sans attribution automatique pour les ressources. Aucun porteur déduit, aucune réparation de données et aucune clôture. [Redémarrage et filtre des ressources](transmissions/2026-12-29-H0D-01B-BAC-06T-redemarrage.md).

**Filtre de ressources sur copies, 29 décembre 2026.** Les deux cas réels sans champ passent sans erreur de filtre interceptée. Deux écarts de représentation pour null injecté, avec propriété absente dans les valeurs préparées et comparaison des entrées sérialisées conforme. Aucune attribution de porteur, aucun changement des sources. [Essais du filtre de stockage](transmissions/2026-12-29-H0D-01B-BAC-06T-filtre-stockage.md).

**Filtre après F5, 29 décembre 2026.** Les deux cas null restent nuls dans les données sérialisées des copies temporaires, puis apparaissent absents à la lecture des propriétés préparées. Les deux écarts précédents sont expliqués. Le témoin sans porteur se prépare avec #46. Les échecs de préparation persistent sur les deux fiches d’origine inchangées. [Persistance du filtre de stockage](transmissions/2026-12-29-H0D-01B-BAC-06T-f5-pr46.md).

**Restauration du 29 décembre 2026.** Les deux échecs de préparation associés aux batteries sans stockage sont reproduits dans la copie restaurée. Les messages addScalar et larger restent présents aux mêmes fréquences que dans le relevé à froid. Aucune clôture de ces anomalies. [Ouverture de la restauration](transmissions/2026-12-29-H0D-01B-BAC-06T-restauration.md).

**Filtre sur restauration, 29 décembre 2026.** Les deux erreurs compareText et les deux échecs de préparation disparaissent après F5. Le journal contient encore 190 messages addScalar et cinq larger. Les huit messages addScalar supplémentaires correspondent aux calculs de DEF des deux fiches qui terminent désormais leur chargement. Aucune réparation des autres mondes. [Filtre sur les deux fiches restaurées](transmissions/2026-12-29-H0D-01B-BAC-06T-filtre-restauration.md).

### BAC-06T · 2 janvier 2027 · Affichage de DEF sur quatre fiches historiques · Ouvert

Sur quatre fiches, `H0D_Creature_DEF_Armure_Aff` rejoint la liste des calculs manquants à la seconde préparation avec les seules formules ajustées. Aucun écart numérique de DEF totale observé entre les deux passages. Avec les entrées absentes complétées en mémoire, les deux bilans concordent et aucun calcul ne manque. Vérifier le chargement réel sur quatre témoins. [Formules historiques et DEF](transmissions/2027-01-02-H0D-01B-BAC-06T-formules-historiques.md).

### BAC-06T · 2 janvier 2027 · DEF stable sur les quatre copies après F5

Les quatre témoins complétés terminent leurs calculs sans valeur manquante. Les fiches historiques demeurent inchangées. Le journal de démarrage conserve 190 erreurs `addScalar`, cinq `larger` et dix avertissements de calcul incomplet, dont un sur un objet du monde. Vérification du traitement des fiches historiques encore ouverte. [Persistance de la DEF](transmissions/2027-01-02-H0D-01B-BAC-06T-def-f5.md).

### BAC-06T · 2 janvier 2027 · Calculs historiques et charge d’un objet du monde

Après F5, aucun résultat manquant dans les 26 bilans ciblés. Il reste à compter les erreurs transitoires au démarrage. Sur un objet indépendant contrôlé en lecture seule, `H0D_Objet_Charge_Totale` reste absent. La donnée unitaire ne figure pas dans l’entrée correspondante du Catalogue. Ne pas déduire une charge métier du défaut du modèle. [Essai intégré sur la restauration](transmissions/2027-01-02-H0D-01B-BAC-06T-restauration-lot.md).

### BAC-06T · 2 janvier 2027 · Erreurs de calcul absentes au rechargement local

Sur la restauration corrigée, les deux erreurs ciblées ne se reproduisent plus après F5. Les neuf avertissements de calcul incomplet liés aux acteurs ont disparu. L’avertissement de charge d’objet demeure. Les messages Foundry relatifs aux anciens accès à CanvasLayer et KeyboardManager et à la largeur de fenêtre sont distincts. Aucune clôture générale de BAC-06T. [Journal de chargement après correction](transmissions/2027-01-02-H0D-01B-BAC-06T-chargement-lot.md).

### BAC-06T · 2 janvier 2027 · Périmètre du contrôle de redémarrage

Les 52 préparations observées sur copies avec le modèle complet de #46 ne signalent aucune erreur de calcul. Le journal commence au lancement du script. Le nombre d’erreurs au démarrage complet du serveur reste indéterminé pour cet essai. La charge totale de l’objet indépendant reste manquante. [Relecture et modèle complet #46](transmissions/2027-01-02-H0D-01B-BAC-06T-redemarrage-pr46.md).

### BAC-06T · 2 janvier 2027 · Écart entre le fichier servi et le modèle enregistré

Le changement du fichier du module laisse le modèle du monde inchangé, conformément à l’absence de synchronisation automatique. Huit expressions connues et la révision diffèrent. Aucune autre différence dans les données système comparées. Le contrôle distinct de charge d’objet reste ouvert. [Fichier #46 servi et modèle du monde](transmissions/2027-01-02-H0D-01B-BAC-06T-service-pr46.md).

### BAC-06T · 2 janvier 2027 · Écart du modèle résolu dans la restauration

La révision et le bloc `system` du modèle Créature de la restauration correspondent au fichier #46 après F5. Les erreurs `addScalar` et `larger` ne réapparaissent pas. L’avertissement de charge d’objet demeure. Les autres mondes n’ont pas été contrôlés dans cet essai. [Modèle Créature #46 enregistré dans la restauration](transmissions/2027-01-02-H0D-01B-BAC-06T-modele-monde-pr46.md).

### BAC-06T · 2 janvier 2027 · Risque de perte lors de la reprise du pilote

Le pilote et H0D Test partagent quatre documents ayant des empreintes différentes. Une scène de H0D Test contient six jetons contre deux dans le pilote. Quatre jetons non liés seraient perdus si la scène était remplacée. Les modèles et les données de deux fiches nécessitent un traitement distinct. Aucun écrasement effectué. [Inventaires des trois mondes H0D](transmissions/2027-01-02-H0D-01B-BAC-06T-inventaires-locaux.md).
