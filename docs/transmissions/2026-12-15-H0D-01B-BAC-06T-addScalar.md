# H0D-01B — BAC-06T : stockage, addScalar et agrégation DEF (15/12/2026)

Suite du [diagnostic PV](2026-12-15-H0D-01B-BAC-06T-diagnostic.md). Recettes rapportées par captures du MJ dans la conversation de reprise « Structuration ». Foundry 14.368 / CSB 6.1.2, monde local isolé h0d-test-pv-pilot. Aucun changement de code fonctionnel, merge, release, migration ou Forge. Les preuves locales ne constituent pas une certification globale.

## Références et limites

- TM #41, branche h0d-01b/bac-creature-v129, 4696063efba790c92aaeda746d8b74439fbd2cfe, CI 49619881568 success (revérifiée à la reprise). Créature v1.29, révision 3034657913 observée sur JSON candidat, template installé et témoins.
- Equipment #8, branche h0d-01b/csb-equipment-defaults, 815d486d59275c3283c03f1c6f8d02389b5d09ee, CI 49583841062 success (revérifiée à la reprise). Le résultat stockage est attribué au candidat dans les échanges de reprise ; le contrôle local du SHA installé n'est pas reproduit dans les captures de cette reprise. Ne pas assimiler manifeste ou comportement à une preuve d'installation bit à bit.
- Stockage après F5 : témoin Verrouillage, PV12, 12 Items, deux piles Batterie vide distinctes de quantité5 et stockage PJ. PASS ciblé de persistance et conservation des PV ; pas de comparaison exhaustive avant/après livraison dans les captures de reprise. Après arrêt complet et sauvegarde comparée par diff -qr (PASS, restauration non testée), redémarrage : PV source/runtime12, 12 Items, versions attendues.
- Nomenclature armure : clé canonique H0D_Armure_Bonus_Defense, aucune occurrence de H0D_Armure_Bonus_Def dans candidat, template installé, Actor et template Armure examinés ; quatre armures, trois opérandes DEF disponibles au runtime. Cinq armes, 35 valeurs observées (29 nombres, 6 chaînes numériques, aucune undefined), dix totaux d'amélioration disponibles après calcul. Hétérogénéité non démontrée causale ; aucune conversion de données. Health Estimate signale ponctuellement HP undefined sur Watcher standard ; cause non déterminée, distincte d'addScalar. Réouverture isolée du PNJ sans addScalar visible.

## Diagnostic contrôlé addScalar

- Création d'un seul nouveau témoin expérimental à partir de Verrouillage, conservation des identifiants embarqués. Arrêt dans Formula.js L523 : UncomputableError, H0D_Creature_PV_Max_Calc absent, source H0D_Creature_PV_Max_Aff pendant _prepareEntityData. Pas de preuve de nouvelle perte de PV.
- Point d'arrêt conditionnel Formula.js L551, message addScalar : H0D_Creature_Armes_Container.<id>.H0D_Creature_Arme_Attaque_Aff. Bonus arme0, H0D_Arme_Amelioration_Attaque_Total undefined dans props/mathTokens et sur l'Item lié Lame courte de fosse du nouveau témoin. Les neuf inputs des trois slots sont présents (false/Aucun/'0'). Cause immédiate démontrée ; ordre précis de préparation/calcul ou cause interne du total absent encore à déterminer.
- Après reprise, erreurs addScalar également sur DEF_Aff/DEF_Hid des armures ; CSB annonce 3 boucles, 343 propriétés calculées. Création 11/12 initialement (comparaison JSON Items échouée) ; comparaison récursive indépendante de l'ordre des clés : 12/12 IDs, zéro différence détectée hors _stats, anciens Actors, Items monde et scènes intacts selon contrôles initiaux. Faux négatif de comparaison initiale, cause exacte de la différence de sérialisation non démontrée.
- Comparaison finale Actor/Items 19/19, puis 13/13 calculs par équipement (5 attaques à4 et 8 valeurs DEF_Aff/Hid à0) : indisponibilité transitoire démontrée pour les calculs contrôlés à bonus nul, pas toutes les erreurs.
- Test expérimental slot1 Attaque +2 sur Lame courte de fosse du nouveau témoin uniquement : total Item2, attaque individuelle4→6, trois propriétés source conformes ; PV12/max18, DEF11, 12 Items, autres Actors/Items intacts selon snapshots. 11/11 puis contrôle du bonus effectif PASS. Erreurs addScalar persistent, trois boucles/343 propriétés.

## Nouvelle anomalie fonctionnelle : agrégation DEF

- Test expérimental slot1 Defense +2 sur Armure rouge incomplète active du seul témoin addScalar, sans changer l'amélioration d'attaque : total Item2, DEF_Aff2, DEF_Hid2, stockage PJ ; les trois autres armures contribuent individuellement 0. Attendu agrégat2/DEF13 ; obtenu agrégat0/DEF11. Test initial 11/13. Attaque6, PV12/max18, 12 Items, autres Actors et autres Items intacts selon contrôles.
- F5 : source amélioration2, runtime2, DEF_Aff2, DEF_Hid2, agrégat0, DEF11, attaque6, PV source/runtime12, max18, inventaire12. 9/11, défaut persistant. Aucune perte de l'amélioration enregistrée. Lien causal exact avec addScalar non démontré. Le scénario à zéro masquait cette divergence ; ne pas classer l'ensemble des erreurs comme bénignes.
- Formule candidate H0D_Creature_Armure_DEF_Total_Calc : `${sum(lookup('H0D_Creature_Armures_Container','H0D_Creature_Armure_DEF_Hid'))}$`. Examiner implémentation locale exacte de lookup, contexte et moment d'évaluation ; distinguer agrégation trop précoce, filtrage/lecture ou autre mécanisme. Aucun remplacement par 0 ni modification mécanique.

## Reprise

1. Lire FormulaFunctionImporter.js local CSB6.1.2 (lookup et dépendances) et tracer l'agrégat au débogueur si nécessaire. Conserver le témoin addScalar avec deux améliorations expérimentales +2 et le témoin Verrouillage intact ; ne pas relancer création, ne pas réinitialiser les données. Les valeurs expérimentales ne sont pas des décisions mécaniques.
2. Proposer le correctif étroit après preuve, arbitrage MJ avant changement de formule/comportement ; tests à bonus nul/non nul, armures actives/inactives, conservation et F5. Qualifier addScalar et autres erreurs séparément ; aucune suppression globale des logs ni valeur inconnue remplacée par zéro.
3. Qualifier les limites du pilote PV (bornes capturées, source invalide, concurrence) puis extension contrôlée aux 21 champs restants après validation. Compléter BAC-06T, Machine, réparation historique, anomalies résiduelles et recette transversale. H0D-01B ouvert, H0D-02 non lancé ; Forge bloqué. Aucun merge, publication ou migration autorisé. ROADMAP inchangée.

## Point de suivi — 16/12/2026 : mécanisme de l'agrégation identifié

**État : piste de correctif étroit validée en isolation, recette au démarrage réel encore ouverte.** Ce complément actualise les points 1–2 de la reprise ci-dessus, sans clôturer BAC-06T.

- Trace locale `BAC-06T-lookup-trace.log` : 10 appels ciblés au retour de lookup (FormulaFunctionImporter.js L102). Pour les trois témoins PV, Verrouillage et addScalar, les deux lignes actives Armure rouge incomplète et Bouclier de ferraille léger sont absentes/undefined au moment du total, les deux tenues inactives valent 0 ; lookup renvoie [0,0]. Les erreurs addScalar sur DEF_Hid/DEF_Aff de ces lignes précèdent les agrégations. Après initialisation, export `BAC-06T-armures-runtime.json` : témoin addScalar, amélioration Defense2, DEF_Hid/Aff2, agrégat0. Les deux autres témoins restent à 0, ce qui masque la divergence.
- Lecture des sources locales exactes CSB6.1.2 (`BAC-06T-CSB-preparation.txt`) : TemplateSystem._prepareEntityData collecte les calculs acteur et équipement, réinitialise leurs propriétés calculées, puis répète uniquement les calculs ayant levé UncomputableError. FormulaFunctionImporter.lookup ignore les valeurs manquantes si au moins une valeur exploitable existe. La somme partielle est donc considérée comme calculée et n'est pas réévaluée lorsque les lignes différées deviennent disponibles. Ce mécanisme explique l'agrégation DEF observée ; il ne constitue pas un diagnostic exhaustif de toutes les erreurs addScalar ou autres erreurs CSB.
- Correctif candidat H0D, localisé à H0D_Creature_Armure_DEF_Total_Calc : vérifier toutes les lignes non supprimées et demander le report via UncomputableError natif si une DEF_Hid est absente ; conserver sum(lookup(...)) comme calcul. Aucun patch du moteur CSB, aucune valeur inconnue remplacée par zéro.

```text
${%{const rows=Object.values(entity.getRollData().H0D_Creature_Armures_Container??{}).filter(r=>!r.$deleted);if(rows.some(r=>r.H0D_Creature_Armure_DEF_Hid==null))throwUncomputableError('DEF en attente');return 0;}%+sum(lookup('H0D_Creature_Armures_Container','H0D_Creature_Armure_DEF_Hid'))}$
```

- Test isolé avec ComputablePhrase réel (`BAC-06T-test-formule.json`) : données partielles, ancienne 0 / candidate UncomputableError ; données complètes 2/2 ; vide 0/0 ; ligne supprimée 2/2. PASS des quatre cas ciblés.
- Test de deux copies temporaires en mémoire (`BAC-06T-validation-temporaire.json`) : ancienne et candidate donnent toutes deux agrégat2, 12 Items ; témoin source et nombre d'Actors inchangés. Le défaut de démarrage n'est pas reproduit par ce test : il ne valide pas à lui seul la correction en conditions réelles.
- Sauvegarde JSON du témoin addScalar vérifiée (12 Items, PV12/max18 source, DEF de base11, amélioration Defense2). Modification expérimentale de sa seule formule dans le monde h0d-test-pv-pilot, avec garde monde/témoin et comparaison des Items. Capture MJ : formuleEnregistree=true, equipementsInchanges=true, nombreItems=12. Le logpoint indique encore l'ancien résultat partiel lors de l'update ; la recette après F5 reste indispensable. Aucun autre template ou module modifié, aucune intégration fonctionnelle dans GitHub.
- Prochain jalon : F5 sur le pilote local, contrôler formule persistée, agrégat2/DEF13, attaque6, PV12/max18, inventaire12 et témoins non modifiés ; tests de régression et restauration si nécessaire. Examiner séparément les autres agrégats similaires, erreurs addScalar et stockage avant qualification globale. Ne pas conclure à un correctif validé avant preuves.

### Règles opérationnelles de suivi (MJ, 16/12)

Les tests dans les mondes locaux dédiés sont autorisés sans demande préalable répétée, avec explication de l'objectif et de l'impact, sauvegarde avant modifications sensibles et preuves. Tenir H0D-Shared à jour aux jalons significatifs (cause identifiée, piste vérifiée, correction validée, blocage ou régression), pas à chaque étape intermédiaire. Priorité : sécuriser Forge. Aucun déploiement Forge, migration, merge ou release fonctionnel sans validation préalable ; H0D-01B reste ouvert.

## Recette ciblée F5 — 16/12/2026 : PASS du défaut d'agrégation DEF

Export MJ `BAC-06T-validation-F5.json`, après correction expérimentale enregistrée sur le seul témoin addScalar et rechargement du monde local :

| Contrôle | Avant correction (F5) | Après correction (F5) |
| --- | --- | --- |
| Bonus individuel DEF_Hid/Aff Armure rouge | 2 | 2 |
| H0D_Creature_Armure_DEF_Total_Calc | 0 | 2 |
| H0D_Creature_DEF_Total_Calc/Aff | 11 | 13 |
| Lame courte de fosse, attaque | 6 | 6 |
| PV actuels / max | 12 / 18 | 12 / 18 |
| Items embarqués | 12 | 12 |

Comparaison avec `BAC-06T-addScalar-avant-correction.json` : 12/12 IDs identiques, aucune différence sur les propriétés system.props exportées des 12 Items (comparaison JSON structurelle indépendante de l'ordre des clés). Témoin Verrouillage : agrégat0, DEF11, PV12/18, 12 Items, attaques individuelles4. Témoin PV : agrégat0, DEF11, PV0/18, 11 Items ; NumberField : préparation toujours incomplète dans l'export, à traiter séparément (erreur compareText précédemment attestée). Cet export ne prouve pas l'absence de toutes les erreurs console ni l'absence de différence sur des champs non exportés. La formule candidate avait été vérifiée enregistrée avant F5 ; le nouvel export atteste le résultat mais ne réexporte pas sa définition.

**Statut : correction du scénario cible agrégation DEF validée après F5 sur le pilote local uniquement.** Régressions actives/inactives, retour à zéro, restauration, agrégats analogues et autres anomalies à qualifier. Aucune intégration aux templates partagés ni publication, merge, migration ou Forge. H0D-01B et BAC-06T restent ouverts.

## Recette de non-régression DEF — 16/12/2026 : PASS ciblé

Export MJ `BAC-06T-regression-DEF.json` : cinq scénarios successifs sur le seul témoin addScalar (monde local, modification temporaire de l'armure rouge puis restauration) :

| Scénario | Bonus Item | Agrégat | DEF | PV / max | Items |
| --- | ---: | ---: | ---: | --- | ---: |
| Active +2 | 2 | 2 | 13 | 12 / 18 | 12 |
| Inactive | 2 | 0 | 11 | 12 / 18 | 12 |
| Réactivée | 2 | 2 | 13 | 12 / 18 | 12 |
| Amélioration à zéro | 0 | 0 | 11 | 12 / 18 | 12 |
| Restaurée active +2 | 2 | 2 | 13 | 12 / 18 | 12 |

Aucune erreur rapportée par l'export ; restauration fonctionnelle du bonus de test confirmée. PASS 5/5 des résultats attendus, conservation des PV et du nombre d'Items pour chaque scénario. Ce relevé ne certifie pas tous les champs ni les autres Actors pour cette séquence.

Audit statique du corps de l'Actor Créature avant correction (sauvegarde JSON, révision 3034657913) : 15 agrégats `sum(lookup(...))` au total, dont celui DEF corrigé expérimentalement. Les 14 agrégats analogues sont 9 de modules (PV, DEF, attaque, dégâts, initiative, vitesse, Vigueur, Réflexes, Volonté), 2 d'armures (attaque, dégâts), 3 d'inventaire (DEF, attaque, dégâts). Ils constituent des candidats à contrôler, pas 14 bugs établis. Les colonnes de modules lisent des bonus avec condition active ; les armures et objets utilisent notamment des totaux de traits. Prochaine recherche : trace des retours partiels de lookup sur l'ensemble des colonnes, puis qualification par conteneur et tests à bonus non nuls si nécessaire. Examiner ultérieurement le template Machine et les autres agrégats pertinents ; ne pas appliquer un remplacement massif sans preuve. Aucun code partagé, merge, release, migration ou Forge.

## Diagnostic transversal du 16/12/2026 — agrégats et préparation des fiches

Le journal local `BAC-06T-agregats-partiels(2).log` contient 4 773 lignes. Le logpoint filtré sur le retour de `lookup` signale deux résultats partiels (lignes 280 et 587), tous deux pour `H0D_Creature_Armure_DEF_Total_Calc` sur les témoins PV et Verrouillage. Les deux lignes actives manquent au calcul, qui reçoit [0,0]. Aucun signal partiel sur le témoin addScalar corrigé. Aucun des 14 autres agrégats repérés ne déclenche ce signal dans cet export. La trace ne mesure pas leur couverture et ne détecte ni les exceptions avant retour, ni les résultats vides. Le chargement avait été interrompu au débogueur, puis a repris. Conserver le périmètre étroit du correctif.

**Défaut indépendant sur NumberField.** Dans l'export source des Items de `BAC-06T-validation-F5.json`, la pile Batterie vide de quantité 5 du témoin NumberField n'a pas de propriété `H0D_Stockage`. Le même ID embarqué sur les trois autres témoins porte PJ. Le journal signale un argument undefined dans le filtre de stockage de Batterie vide (L50–60), puis l'échec de préparation de NumberField (L113–121). Le gestionnaire d'erreur d'ItemContainer.js L942 tente d'appeler `ui.notifications.error` alors que le service est indisponible. Contrôler les données historiques en lecture seule avant de décider du traitement. Aucune valeur de stockage déduite automatiquement.

**Calculs résiduels.** Neuf avertissements de propriétés non calculées concernent huit identifiants distincts, dont le Rat pâle contaminé en contexte Actor puis Token. Sont aussi concernés Brok, Eron des Racines, trois Sang-neuf Rouge, le Serpent à venin rouge et le Module de refroidissement. Distinguer les calculs encore manquants en sortie de boucle des erreurs transitoires. Les clés des listes repliées ne figurent pas dans l'export. Le message général de fin de calcul de TemplateSystem.js L310 est inconditionnel.

Suivi documentaire uniquement. BAC-06T reste ouvert, aucun changement de code partagé ou déploiement Forge.

## Périmètre du défaut de stockage — 16/12/2026

L'export local `BAC-06T-audit-stockage.json` recense huit Items du modèle Ressource `H0DResTpl0000001` parmi les acteurs du monde et le répertoire des objets. Sur sept piles embarquées de Batterie vide (quantité 5 chacune), cinq portent PJ en source et en mémoire. Deux n'ont pas de clé `H0D_Stockage` en source et aucune valeur en mémoire, chez le témoin NumberField et chez Sang-neuf Rouge — 5. La seconde occurrence établit que le défaut de données dépasse le témoin expérimental. Le journal précédent identifie explicitement l'échec de préparation de NumberField. Il ne permet pas d'attribuer avec certitude le second message compareText à Sang-neuf Rouge — 5.

La Lentille optique intacte (quantité 1, répertoire du monde) n'a pas non plus de stockage renseigné. Aucun impact sur un acteur n'est établi pour cet objet. Sur les piles du témoin addScalar, la définition du champ propose PJ par défaut et Monture comme autre choix. Cela ne permet pas de reconstituer le porteur historique des deux piles concernées.

Le corps de la fiche Créature du témoin addScalar utilise aussi H0D_Stockage pour filtrer armes, armures, munitions et inventaire. Priorité au contrôle en lecture seule des Items embarqués correspondant aux filtres des acteurs. Périmètre hors Forge, hors compendiums et hors acteurs synthétiques de scène. Aucune réaffectation, migration ou modification fonctionnelle.

## Audit transversal du 16/12/2026 — quatre DEF absentes malgré un stockage renseigné

L'export local `BAC-06T-stockage-equipements.json` couvre 15 fiches et 102 Items embarqués de premier niveau correspondant aux modèles des cinq filtres examinés. Les 48 armes, 33 armures, 14 objets ou munitions et 5 des 7 ressources portent PJ en source et en mémoire. Les deux seules clés H0D_Stockage absentes sont celles des batteries déjà signalées sur NumberField et Sang-neuf Rouge — 5. Ces deux fiches renvoient PV actuels « 0 », PV max et DEF indisponibles. L'audit ne démontre ni perte de PV ni cause certaine de la panne sur Sang-neuf Rouge — 5.

**Piste distincte à qualifier.** Eron des Racines et les trois premières fiches Sang-neuf Rouge (sans suffixe, — 2, — 3) ont des PV max calculés (31, 18, 18, 18) et une DEF indisponible malgré le stockage PJ de tous les Items examinés. Dans le journal précédent, chacun des sept Items de modèle Armure de ces fiches apparaît trois fois pour DEF_Hid et trois fois pour DEF_Aff dans les erreurs de calcul. Ces quatre fiches figurent aussi parmi les avertissements de propriétés non calculées. Sang-neuf Rouge — 4, avec les mêmes noms d'armures que les trois autres Sang-neuf, donne DEF11 et PV max18. Les noms seuls ne garantissent pas des données identiques.

Contrôle suivant en lecture seule sur les fiches et leurs témoins comparables. Comparer les révisions, formules, entrées et valeurs calculées des armures pour distinguer propriété absente, formule manquante et calcul différé. Aucune réaffectation ni correction globale. Périmètre limité aux fiches et Items sélectionnés par l'export, hors Forge, acteurs synthétiques et compendiums.

## Compatibilité des armures existantes — 16/12/2026

**Diagnostic et test hors Foundry.** L'export MJ `BAC-06T-comparaison-armures.json` couvre 17 Items de modèle Armure sur 7 fiches. Tous portent la révision 937103928 et le même corps entre eux. Les composants de body.contents correspondent au JSON Armure v2.0 de TM #41. Le panneau racine du JSON de référence contient 17 attributs de présentation ou configuration supplémentaires, donc les corps bruts ne sont pas strictement identiques au JSON de référence.

- Eron et Sang-neuf Rouge sans suffixe, — 2 et — 3 ont au total sept pièces actives sans les neuf entrées des trois emplacements d'amélioration dans les propriétés source. Le total d'amélioration DEF manque en mémoire, malgré un bonus de base et un total de trait disponibles. La formule du total dépend des trois cases Installee. Cela explique un opérande manquant sur les sept pièces, distinct du retour partiel de lookup.
- Sang-neuf Rouge — 4 partage la révision acteur 3034657910 des quatre fiches en défaut. Ses deux pièces ont leurs entrées et produisent le total d'amélioration 0, DEF finale 11. Le témoin addScalar conserve sa DEF13. Les quatre pièces du — 5 ont les neuf entrées, mais leurs totaux manquent également. Poursuivre séparément le diagnostic de préparation avec la batterie sans stockage.

**Essai du planificateur de la PR.** Exécution sous Node 24.24.0 de `scripts/h0d-equipment-defaults.js` et du modèle `data/templates/H0D_Armure-v2.0.json` à 4696063efba790c92aaeda746d8b74439fbd2cfe sur les 17 jeux de propriétés source. Script identique à celui de TM #39, c39646baf7c592b8dc9544c348ef5934c9363bf6. Neuf ajouts proposés sur chacune des sept pièces concernées (63 au total), aucun sur les dix autres. Propriétés source intactes, toutes les valeurs existantes préservées, aucun ajout au second passage. Aucun document Foundry modifié. Le recalcul CSB après initialisation des quatre fiches reste à démontrer sur copies isolées. Aucun traitement automatique des données historiques.

**État des candidats.** TM #41 et Equipment #8 restent en brouillon, contrôles GitHub réussis aux SHA précédemment relevés. Le template Créature de TM #41 porte toujours la somme lookup sans la protection testée sur addScalar. Equipment #8 consomme le planificateur pour la génération, sans réparation de l'existant. Distinguer validation de la création, intégration du correctif d'agrégation et recette des fiches historiques. Aucun merge, déploiement Forge ou migration.

## Recette CSB des valeurs initiales d'armure — 16/12/2026

**PASS ciblé sur cinq fiches, 30 contrôles réussis sur 30.** Test comparatif du MJ sur des copies en mémoire dans h0d-test-pv-pilot, Foundry 14.368 / CSB 6.1.2. Sources locales `BAC-06T-resultats-armures.json` et `localhost-1797459190729.log`. Empreinte SHA-256 du texte normalisé de planEquipmentImprovementDefaults conforme à la fonction commune aux PR TM #39 et #41 (1adaa348c535967bc7ce8e7f98b423776e193b1d5db05f1fef15a7188e6d9df3). Ce contrôle ne certifie pas tous les fichiers du module installé. Fiches Créature de révision 3034657910, armures 937103928.

| Fiche | DEF sans ajout | DEF avec plan | PV conservés | Ajouts sur la copie |
| --- | --- | --- | --- | --- |
| Eron des Racines | indisponible | 15 | 22/31 | 9 |
| Sang-neuf Rouge | indisponible | 11 | 13/18 | 18 |
| Sang-neuf Rouge — 2 | indisponible | 11 | 7/18 | 18 |
| Sang-neuf Rouge — 3 | indisponible | 11 | 18/18 | 18 |
| Sang-neuf Rouge — 4 | 11 | 11 | 18/18 | 0 |

Les 63 entrées ajoutées sur sept pièces rétablissent la DEF dès la construction, résultat maintenu après prepareData. DEF calculée et affichée cohérentes. Aucun ajout sur les deux pièces du témoin ni lors d'un deuxième passage du planificateur. Nombre d'Items conservé, cinq sources Actor inchangées et nombre d'Actors stable. Aucune réparation persistante, aucune validation de migration ou de redémarrage par ce test.

**Limites.** Lors du second passage explicite sur les copies avec plan, le journal indique encore 7, 12, 9 et 10 propriétés non calculées respectivement pour les quatre premières fiches (L6953, 8489, 9857, 11585). Les erreurs détaillées de ces passages concernent le champ Arme_Attaque_Aff. Les listes de propriétés restent repliées et ne permettent pas d'attribuer toutes les anomalies à une même cause. Comparer les copies préparées pour les seules armures avec des copies préparées pour les deux modèles pris en charge par le planificateur. Au démarrage, le journal identifie aussi explicitement les échecs de préparation de NumberField et Sang-neuf Rouge — 5 (L113 et 4391), avec le filtre de Batterie vide.

Le périmètre validé concerne uniquement le planificateur appliqué aux armures des cinq fiches. Le correctif séparé d'agrégation DEF après F5 reste à intégrer au candidat Créature. BAC-06T et H0D-01B ouverts, aucun merge, aucune migration, aucun déploiement Forge.

## Recette comparative des deux modèles — 16/12/2026

**PASS ciblé pour l'initialisation des équipements sur les cinq copies. Deux contrôles globaux restent en échec.** Source MJ `BAC-06T-resultats-deux-modeles.json` dans le monde local h0d-test-pv-pilot, Foundry 14.368 / CSB 6.1.2. Fonction conforme à l'empreinte attendue de planEquipmentImprovementDefaults commune à TM #39 et #41. Révisions des fiches 3034657910, Armure 937103928 et Arme 2945523117.

| Fiche | Propriétés absentes A (Armure seule) | Propriétés absentes B (deux modèles) | DEF B | PV B |
| --- | ---: | ---: | ---: | ---: |
| Eron des Racines | 7 | 1 | 15 | 22/31 |
| Sang-neuf Rouge | 12 | 0 | 11 | 13/18 |
| Sang-neuf Rouge — 2 | 9 | 0 | 11 | 7/18 |
| Sang-neuf Rouge — 3 | 10 | 1 | 11 | 18/18 |
| Sang-neuf Rouge — 4 | 0 | 0 | 11 | 18/18 |

- Plan B sur 24 équipements des deux modèles. 63 entrées ajoutées à 7 armures et 108 à 12 autres équipements, soit 171 entrées sur 19 pièces. Aucun ajout pour les cinq pièces du témoin — 4. Aucune valeur existante écrasée par le plan. Deuxième passage sans nouvel ajout.
- Les 36 propriétés redevenues disponibles se répartissent en 12 occurrences de chacun des champs Arme_Attaque_Aff, Amelioration_Attaque_Total et Amelioration_Degats_Total. Les 15 lignes attendues du second modèle sont renseignées. Les cinq fiches conservent leurs PV, la DEF attendue et les identifiants d'inventaire. Sources des cinq acteurs et nombre d'acteurs inchangés.
- 28/30 contrôles valides. Seul le contrôle global de disponibilité de toutes les valeurs échoue deux fois. La même propriété acteur `H0D_Creature_DD_Effectif_Aff` manque en A et en B chez Eron et Sang-neuf — 3. La formule v1.28 dépend de DD_Capacites et Menace, à vérifier sur les sources locales avant tout traitement. Le relevé recense des valeurs absentes après préparation, pas la totalité des erreurs console.
- Portée limitée aux copies en mémoire. La persistance, les livraisons par Equipment #8, les deux erreurs de stockage et la correction séparée de la somme DEF dans le candidat #41 restent à distinguer. Aucune migration historique, intégration fonctionnelle ou publication Forge.

## Concordance des candidats et diagnostic DD — 16/12/2026

**PASS des dix fichiers contrôlés.** Export MJ `BAC-06T-controle-PR-DD.json`, monde local h0d-test-pv-pilot, Foundry 14.368 / CSB 6.1.2. Les deux modules sont actifs. Les SHA-256 des fichiers servis par Foundry correspondent aux références GitHub après normalisation CRLF vers LF. Les dix fichiers présentent des fins de ligne normalisées.

- Template Manager #41, 4696063efba790c92aaeda746d8b74439fbd2cfe, 8/8. Manifeste, scripts principaux Template Manager et Level Up, planificateur, registre JSON, modèles Créature v1.29, Armure v2.0 et Arme v3.0.
- Equipment Builder #8, 815d486d59275c3283c03f1c6f8d02389b5d09ee, 2/2. Manifeste et script principal.

Ce contrôle qualifie les fichiers échantillonnés au moment de la mesure. Il ne prouve ni l'identité intégrale des répertoires, ni la version utilisée pour chaque essai passé, ni la synchronisation des acteurs. Les cinq fiches contrôlées restent en révision 3034657910 (v1.28), le JSON candidat v1.29 porte 3034657913.

**Champ DD.** Même définition sur les cinq fiches. Chez Eron et Sang-neuf Rouge — 3, `H0D_Creature_DD_Capacites` est absent en source et en mémoire. La menace est bien disponible (4 et 2) et le DD conseillé vaut 16 et 13. Le DD effectif est absent. Les trois autres fiches portent la chaîne `"0"`, valeur par défaut du composant, et le DD utilisé vaut 13 pour la menace 2. La formule v1.29 conserve cette dépendance. Prévoir un essai isolé en mémoire qui initialise seulement les entrées absentes et vérifie aussi la priorité d'un DD personnalisé. Aucune valeur historique déduite ou écrite. Les deux PR restent en brouillon, aucun changement fonctionnel ou déploiement.

## DD effectif validé sur copies v1.28 et v1.29 — 16/12/2026

**71 contrôles sur 71 réussis** sur cinq fiches du monde local, Foundry 14.368 et CSB 6.1.2. Export MJ `BAC-06T-resultats-DD-v129.json`. Le plan des deux modèles d’équipement est identique dans les quatre groupes. Le test compare la structure actuelle et celle de la PR #41, avec et sans initialisation du DD sur des copies en mémoire.

- Sur les deux versions, Eron et Sang-neuf Rouge — 3 restent sans DD effectif tant que la clé `H0D_Creature_DD_Capacites` manque. Ajouter la valeur par défaut `"0"` uniquement si la clé est absente rétablit respectivement les DD 16 et 13. La structure v1.29 seule ne suffit donc pas sur ces copies.
- Les trois autres fiches gardent leur DD 13. Une copie supplémentaire v1.29 avec un DD personnalisé de 17 conserve cette priorité. Aucun calcul manquant relevé après initialisation dans les groupes B et D.
- PV, DEF et identifiants d’inventaire conformes aux contrôles. Les cinq sources et le nombre d’acteurs restent inchangés.

**Reprise** — Vérifier ensuite la persistance après rechargement sur doublons locaux sauvegardés. La synchronisation réelle, le traitement des sommes partielles de DEF et la validation complète des PR restent ouverts. Aucune migration des originaux ni intervention sur Forge.

## Persistance après F5 sur cinq doublons v1.29 — 18/12/2026

**PASS ciblé** dans h0d-test-pv-pilot, Foundry 14.368 et CSB 6.1.2. Export MJ `BAC-06T-persistance-F5.json`, phase lecture après rechargement. Les dix fichiers contrôlés concordent avec TM #41 (4696063e) et Equipment #8 (815d486d) après normalisation des fins de ligne.

| Doublon | PV | DEF | DD utilisé | Objets | Ajouts équipement | DD initialisé |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Eron des Racines | 22/31 | 15 | 16 | 5 | 27 | oui |
| Sang-neuf Rouge | 13/18 | 11 | 13 | 6 | 54 | non |
| Sang-neuf Rouge — 2 | 7/18 | 11 | 13 | 5 | 45 | non |
| Sang-neuf Rouge — 3 | 18/18 | 11 | 13 | 5 | 45 | oui |
| Sang-neuf Rouge — 4 | 18/18 | 11 | 13 | 5 | 0 | non |

- 50/50 contrôles à la création et 60/60 après F5, dont les comparaisons des signatures de données et des mesures. Les 171 ajouts du plan et les deux entrées DD sont conservés. Aucun calcul manquant relevé sur ce périmètre. Les cinq sources sont inchangées et seuls les cinq doublons attendus s'ajoutent à la liste des acteurs.
- Le journal transmis reprend le script saisi et une promesse en attente. Il ne couvre pas les messages de démarrage. La recette porte sur des copies préparées avant création. Elle ne qualifie ni la synchronisation en place, ni les livraisons du Builder, ni la migration historique.
- Suite prévue sur le pilote local, contrôle après arrêt complet, isolation des deux batteries sans stockage et vérification de la somme DEF avec contributions différées. Ne pas déduire le porteur historique du défaut du modèle. BAC-06T reste ouvert. Aucune intervention sur Forge.

## Relecture des doublons, stockage et erreur de DEF au premier calcul — 18/12/2026

**Sources** — `BAC-06T-relecture-stockage-DEF.json` et journal de démarrage `localhost-1797617515954.log`, 5 760 lignes. Pilote local uniquement, Foundry 14.368 / CSB 6.1.2. Les dix empreintes contrôlées correspondent à TM #41 (4696063e) et Equipment #8 (815d486d).

**Persistance confirmée à la relecture.** Les cinq doublons F5 passent 30 contrôles sur 30. Le journal rapporte trois boucles de calcul complètes sur chacun (lignes 3994 à 4844). Aucun des 13 documents sources comparés n'a changé pendant l'essai. La liste des acteurs est stable. Des calculs restent incomplets sur les originaux d'Eron et des trois premiers Sang-neuf, ainsi que sur Brok, Rat pâle contaminé, Serpent à venin rouge et Module de refroidissement. À qualifier séparément.

**Stockage manquant isolé sur deux acteurs.** Les erreurs compareText du filtre de Batterie vide précèdent les échecs de préparation de NumberField (lignes 50, 60 et 113) et Sang-neuf Rouge — 5 (3681, 3691 et 3744). Chacune des quatre variantes temporaires (deux fiches × PJ ou Monture) rétablit PV 0/18, DEF 11 et DD 13. Onze objets conservés par fiche, pile de cinq batteries incluse. Seul PJ fait apparaître la pile dans le tableau PJ. Le zéro des PV actuels est conservé. Aucune affectation historique déduite ni enregistrée. L'essai n'évalue pas une livraison réelle du Builder.

**Régression reproduite dans la formule de TM #41.** Sur des copies du témoin addScalar, la DEF se corrige au second passage. Un contrôle limité à ce second passage masquerait le défaut.

| Cas | #41 à la construction | #41 au second passage | Formule avec attente aux deux passages |
| --- | ---: | ---: | ---: |
| Bonus +2 | 11 | 13 | 13 |
| Désactivé | 11 | 11 | 11 |
| Bonus nul | 11 | 11 | 11 |
| Bonus +2 et +1 | 11 | 14 | 14 |
| Ordre inversé | 11 | 13 | 13 |

**Proposition isolée** — [TM #42](https://github.com/freeberserk/H0D-template-manager/pull/42), brouillon vers la branche de #41, tête `3ec10529da555a5f1dac9d9249d63b7e176f4836`. Le modèle diffère seulement par la formule ciblée et sa révision interne 3034657914. Test statique adapté. Vérifications locales réussies sur les 146 composants, 21 jets, registre, 18 tests Node et sept cas isolés de la garde. Le workflow du dépôt cible les PR vers main. Aucun résultat CI pour #42 à ce stade. La validation 5/5 concerne la formule isolée et doit être complétée par la recette du JSON complet. Aucune fusion, modification des branches de #41 ou #8, migration, publication ou intervention sur Forge.

## Modèle complet de TM #42 validé en mémoire — 18/12/2026

**PASS ciblé sur copies** — `BAC-06T-PR42.json`, h0d-test-pv-pilot, Foundry 14.368 et CSB 6.1.2. Le JSON Créature v1.29, révision 3034657914, a été reconstruit en mémoire depuis #41. SHA-256 normalisé `89629f6e704e9310962d8d0c87de86ee7e40ef961ab521dbda1fb76a85df76f7` conforme au fichier de la [PR #42](https://github.com/freeberserk/H0D-template-manager/pull/42) au commit `3ec10529da555a5f1dac9d9249d63b7e176f4836`. Les dix fichiers contrôlés de TM #41 et Equipment #8 restent conformes.

| Scénario | DEF initiale #41 | DEF initiale #42 | DEF au second passage des deux |
| --- | ---: | ---: | ---: |
| Bonus +2 | 11 | 13 | 13 |
| Désactivé | 11 | 11 | 11 |
| Bonus nul | 11 | 11 | 11 |
| Bonus +2 et +1 | 11 | 14 | 14 |
| Ordre inversé | 11 | 13 | 13 |
| Sans armure | 11 | 11 | 11 |

- #42 réussit 6/6 à la construction et après préparation, contre 3/6 pour #41 sur les deux passages exigés. Le témoin reste à 12/18 PV. Le retrait simulé des quatre armures laisse les huit autres objets.
- 5/5 doublons conformes. 4/4 variantes de stockage sur NumberField et Sang-neuf Rouge — 5. Chaque variante conserve 0/18 PV, DEF 11, DD 13, onze objets et cinq batteries. Aucun porteur historique déduit. Les treize sources contrôlées restent inchangées et la liste des acteurs est stable.
- Hors lot, 15 calculs manquent sur quatre documents du monde. Brok (6) et Rat pâle contaminé (6 sur 7) ont chacun deux armes avec totaux d'amélioration attaque/dégâts et affichage d'attaque absents. Rat et Serpent à venin rouge ont chacun un libellé de niveau/statut indisponible. Le Module de refroidissement a une charge totale indisponible. Les entrées responsables restent à vérifier, de même que le cas du token du Rat. Ne pas compter les quatre documents comme des régressions attribuées à #42.

Le test de #42 porte sur des copies temporaires, sans installation persistante de cette révision. La synchronisation, le rendu et les livraisons réelles restent distincts de ce résultat. Les PR sont en brouillon. Aucune fusion, migration ou publication sur Forge.

## Diagnostic des 15 calculs résiduels et du token du Rat — 21/12/2026

**Décision MJ** — Résoudre les problèmes sur le serveur local, puis vérifier le serveur de test Forge. Le serveur de jeu vient en dernier avec contrôle des sauvegardes, restauration et reprise après incident. Les anomalies locales restent dans le périmètre.

Export MJ `BAC-06T-hors-lot.json`, pilote local Foundry 14.368 / CSB 6.1.2. Cinq sources contrôlées sans modification. Les essais suivants ont eu lieu sur copies temporaires.

- **12 calculs d'équipement** — Le plan ajoute 36 valeurs d'améliorations absentes sur quatre équipements. Brok passe de 6 calculs indisponibles à 0, le Rat de 7 à 1. Résultats identiques avec la fiche actuelle et la structure de TM #42. PV, maximum, DEF, DD et nombre d'objets stables.
- **Écart de classement** — Le tablier de Brok utilise localement le modèle Arme et affiche une attaque de 6 après initialisation. La définition `tablier-plaques-forgeron-brok` dans le catalogue GitHub des équipements du conseil est une armure inactive avec bonus de DEF 3. La disparition des erreurs ne valide donc pas la classification. Vérifier la définition installée et identifier tout réglage propre à la fiche avant correction.
- **Deux libellés de profil** — Rat et Serpent sont de type Creature, sans statut ni niveau de PNJ, avec menace 1 et 2. Un libellé limité à la menace résout les deux calculs sur copies. Le token non lié du Rat a lui aussi sept calculs absents et 3/5 PV. Il est compté séparément. Tester une formule conditionnelle commune avec le profil complet de Brok comme témoin.
- **Une charge totale** — Quantité 1, charge unitaire absente sur le Module de refroidissement. La valeur par défaut du composant donne 0 sur copie. La référence `module-de-refroidissement` du catalogue GitHub consulté ne précise pas cette charge. Sa valeur métier reste à établir. Vérifier la chaîne de génération et de livraison.

Le stockage des deux piles de batteries reste à arbitrer. Aucun changement de données, fusion, publication ou déploiement. BAC-06T reste ouvert.

## Profils de créature et de PNJ sur le pilote local — 21/12/2026

**Résultat sur copies** — L’export MJ `BAC-06T-profils.json` confirme 24 contrôles sur 24, avec Foundry 14.368 et CSB 6.1.2. Les dix fichiers contrôlés concordent avec TM #41 et Equipment Builder #8. Sur la base reconstruite de #42 et avec les emplacements d’amélioration vides complétés sur copies, le libellé conditionnel supprime le dernier calcul manquant du Rat, de sa copie issue du token non lié et du Serpent. Brok conserve son statut héroïque, son niveau 4 et sa menace 4. Les deux passages conservent PV, DEF, DD et inventaire. Les cinq sources contrôlées restent identiques.

La [PR TM #43](https://github.com/freeberserk/H0D-template-manager/pull/43) est en brouillon sur #42. La formule testée et sept cas de sélection du libellé y sont isolés. Le test du libellé seul ne valide pas encore la révision complète 3034657915, sa synchronisation ni sa persistance.

**Catalogue local 0.1.37** — Le tablier du forgeron est défini comme armure inactive de bonus DEF 3. L’exemplaire de Brok utilise un modèle Arme sans clé catalogue identifiée. La définition du module de refroidissement ne précise pas la charge unitaire. Aucun reclassement ni valeur de charge déduite. Le stockage des batteries reste ouvert.

**Nouvelle piste** — Health Estimate signale des PV indéfinis pour le Watcher standard et le Rat pâle contaminé. Le Rat issu du token présente pourtant 3/5 PV. Comparer les propriétés calculées des tokens, la barre de santé et le chemin configuré dans l’extension avant de modifier un réglage commun. Ce journal ne démontre aucune perte de PV.

BAC-06T reste ouvert en local. Aucune fusion ni intervention sur Forge.

## Révision TM #43 sur copies et diagnostic Health Estimate — 28/12/2026

L’export MJ `BAC-06T-PV-tokens.json` confirme la révision 3034657915 de la [PR TM #43](https://github.com/freeberserk/H0D-template-manager/pull/43) au commit `cc7938d7`. Le modèle reconstruit correspond au fichier de la PR (SHA-256 `c6b12f342700ab21c8a26da78c4b9ad0784a5ed1678c83e8cb2d8b36de2c2cd4`). Les dix fichiers du pilote contrôlés concordent. Les 28 contrôles passent sur les quatre copies temporaires, après initialisation des emplacements d’amélioration vides sur copies. Cinq sources inchangées. Ce résultat valide les calculs testés, sans installation persistante de la PR ni synchronisation des originaux.

**Diagnostic des deux tokens non liés** — Sur le pilote, Health Estimate 35.2.0 est actif avec `core.custom.FractionHP` vide, `custom-system-builder.tempHP` vide et `core.custom.FractionMath` à 0. Les deux chemins de repli sont absents sur les deux tokens. Les valeurs de `actor.system.attributeBar.H0D_Health` concordent avec les acteurs et les tokens, soit 3/5 pour le Rat et 12/18 pour le Watcher. Aucun signe de perte des PV sur ces deux cas.

Le premier script indique `codeReconnu: false` car ses références provenaient d’une autre révision. Les empreintes normalisées des deux fonctions relevées concordent avec le [fournisseur CSB](https://github.com/mclemente/healthEstimate/blob/35.2.0/src/module/providers/custom-system-builder.js) et la [validation de base](https://github.com/mclemente/healthEstimate/blob/35.2.0/src/module/providers/templates/Base.js) de la version 35.2.0. Les calculs du fournisseur et de `getFraction` reproduits hors Foundry avec les données exportées donnent 60 % et 66,67 % via la barre commune.

**À valider sur le pilote** — Sauvegarder puis renseigner uniquement le chemin des PV de Health Estimate dans ce monde. Relire les fractions dans le module après F5 et vérifier le survol des deux tokens. La simulation ne valide ni le rendu ni la couverture de toutes les scènes. Aucune intervention sur Forge. BAC-06T reste ouvert.

## Périmètre du pilote et référence d’équipement de Brok — 28/12/2026

**Décision MJ** — Health Estimate est volontairement non configuré sur le pilote et sort des critères de validation locale. Le précontrôle a arrêté l’essai avant écriture, chemin vide avant et après. Ses deux alertes agrégées ne permettent pas d’identifier des acteurs ni de conclure à une perte de PV. Reporter la configuration au serveur concerné.

**Brok** — Le [manifeste du Conseil](https://github.com/freeberserk/h0d-faction-builder/blob/main/data/conseil-dent-ambre.json) consulté avec Faction Builder 0.6.17 classe le tablier en armure et précise `H0D_Armure_Active: true` pour Brok. Le [générateur du Conseil](https://github.com/freeberserk/h0d-faction-builder/blob/main/scripts/h0d-council-unique.js) applique ces propriétés par-dessus celles du catalogue. L’état inactif de l’armure générique et l’état prévu pour ce PNJ ont donc deux usages distincts. La référence du Conseil prévoit une DEF de base de 12, la fiche locale affiche déjà 15 au total. Vérifier la contribution des cinq équipements et les identifiants du générateur avant tout reclassement, pour éviter de compter deux fois le bonus. L’origine de l’écart local reste à établir. Aucun changement de fiche.

## Conseil — permutation des équipements confirmée sur Brok, 28/12/2026

**Diagnostic local** — L’export MJ `BAC-06T-Brok.json` et le journal associé confirment 12 de base, 0 de divers et **3 points fournis par le Kit de forge itinérant**, seul porteur du modèle Armure. Le tablier porte le modèle Arme et la hache celui d’Objet. Les cinq noms et les identifiants Faction Builder concordent avec le manifeste. La clé de catalogue du tablier est bien présente dans les métadonnées Faction Builder, alors que le contrôle précédent ne lisait que la clé Equipment Builder.

| Copie testée | Contribution du kit | Contribution du tablier | DEF |
|---|---:|---:|---:|
| Témoin après initialisation des améliorations | 3 | — | 15 |
| Tablier seul, armure inactive | 3 | 0 | 15 |
| Tablier seul, armure active | 3 | 3 | 18 |

Les trois essais terminent à 32/46 PV et cinq objets, sans calcul manquant au relevé final. Le journal contient encore des erreurs addScalar pendant les préparations. Les contrôles finaux ne suffisent donc pas à garantir un journal sans erreur ni l’identité des objets. La source de Brok et la liste des documents sont restées stables. Ne pas corriger le tablier isolément.

**Portée du constat** — Neuf lignes d’écart de modèle, soit sept couples distincts conseiller/pièce. Trois pour Brok, deux pour Kael, deux pour Eron signalés deux fois. L’export initial ne distingue pas les identifiants des fiches d’Eron. Des échanges entre objets de même modèle peuvent aussi échapper au contrôle par type.

**Lien avec BAC-06R** — L’association par position de la base de [Faction Builder #27](https://github.com/freeberserk/h0d-faction-builder/pull/27) reproduit exactement les cinq modèles observés dans l’ordre exporté, y compris les trois erreurs. Cette concordance ne prouve pas l’ordre de retour historique. La fonction `matchCouncilItems` au commit `42831e73` a été testée hors Foundry avec les identifiants exportés. Les 120 permutations de Brok passent, ainsi que l’ordre inversé des 52 équipements des neuf conseillers et quatre refus de données invalides. La PR protège la création, sans réparer les fiches existantes.

**Suite locale** — Identifier le script installé, distinguer les fiches par ID et simuler le rapprochement par type et clé sur copies, avec le catalogue local et les propriétés du Conseil. Vérifier en particulier que les 3 points viennent du seul tablier et que le total reste à 15. Ne pas écraser les adaptations de jeu. Aucune migration, fusion ni livraison Forge.

## Conseil — dix jeux de propriétés mal attribués sur trois originaux, 28/12/2026

**Résultat du pilote** — L’export MJ `BAC-06T-Conseil.json` confirme que le fichier local `h0d-council-unique.js` correspond à la [PR Faction #27](https://github.com/freeberserk/h0d-faction-builder/pull/27) au commit `42831e73`. Il associe par type et clé. Cette empreinte ne couvre pas à elle seule le module complet. Des fiches existantes conservent les permutations. La présence du correctif n’établit pas à quel moment elles ont été créées.

Sur les 21 pièces des quatre originaux présents, chaque jeu de propriétés comparées correspond exactement à une seule référence de son conseiller après application des paramètres du Conseil. Dix correspondent à la mauvaise clé. Sept de ces écarts changent de modèle et trois restent invisibles à un contrôle du seul type.

| Fiche | Écarts de modèle | Jeux mal attribués | Résultat de la simulation |
|---|---:|---:|---|
| Brok | 3 | 3 | 32/46 PV, DEF 15, DD 16. Le tablier seul fournit +3. Marteau et hache reconnus. |
| Eron des Racines | 2 | 3 | 22/31 PV, DEF 15. Le DD effectif reste absent sur la copie de l’original. La lance porte les propriétés du bâton. |
| Kael | 2 | 4 | 38/38 PV, DEF 17, DD 16. L’armure et le bouclier donnent respectivement +3 et +1. L’armure et le kit avaient aussi reçu les propriétés d’autres objets de même type. |
| Maela | 0 | 0 | Simulation interrompue au contrôle du libellé des flèches. Clé et 26 propriétés comparées concordantes. Conserver les quantités et vérifier séparément les noms du catalogue et du manifeste. |

Le second Eron est le témoin de persistance `[BAC-06T F5]`, exclu du décompte des originaux. Son DD 16 est calculé. Les quatre simulations menées à terme, témoin inclus, sont stables et préservent les propriétés de l’acteur, ses PV et la taille de l’inventaire. Les cinq sources sont inchangées. Le JSON ne permet pas de vérifier les erreurs transitoires de console.

**Suite locale** — Tester sur trois témoins distincts la réaffectation des données existantes par correspondance unique, l’initialisation des entrées d’amélioration manquantes et la valeur par défaut du DD uniquement si absente chez Eron. Contrôler la persistance après rechargement. Ni migration des originaux, ni validation complète du parcours de création du générateur, ni feu vert Forge.

## Persistance du Conseil après F5 — 28/12/2026

**Jalon validé sur trois témoins persistants du pilote local.** L’export MJ `BAC-06T-Conseil-F5.json` confirme 30 contrôles sur 30 après rechargement de Foundry 14.368 / CSB 6.1.2. Les dix réaffectations ont tenu, les trois originaux ont conservé leurs empreintes et la liste du monde ne présente que les ajouts attendus. Aucun calcul manquant au relevé final.

| Témoin | Réaffectations | PV | DEF | DD effectif |
|---|---:|---:|---:|---:|
| Brok | 3 | 32/46 | 15 | 16 |
| Eron des Racines | 3 | 22/31 | 15 | 16 |
| Kael | 4 | 38/38 | 17 | 16 |

Le tablier de Brok fournit à lui seul +3. Kael bénéficie de +3 et +1. Seule la copie d’Eron a reçu la valeur par défaut du champ DD absent. Les deux fichiers contrôlés de Faction Builder (script principal et Conseil) concordent avec la [PR #27](https://github.com/freeberserk/h0d-faction-builder/pull/27) au commit `42831e73`. Les témoins utilisent la structure reconstruite de TM #43. Le test a créé les témoins directement à partir de copies, sans appeler le parcours de création du Conseil.

**Maela, lecture seule.** La référence canonique `fleches-renforcees` donne un nom finissant par « ×10 » et une quantité de catalogue de 10. Les paramètres du Conseil imposent 20, et la fiche en contient effectivement 20, sans écart sur les propriétés comparées. L’ancien contrôle du nom était trop strict. Distinguer identité, libellé et quantité effective. Ne pas doubler ni réduire la pile.

Le JSON ne permet pas de trancher sur les éventuelles erreurs transitoires du journal. Prochaine vérification sur un conseiller absent via le générateur installé, avec relecture des objets par clé. Aucune migration des originaux, fusion ou livraison Forge.
