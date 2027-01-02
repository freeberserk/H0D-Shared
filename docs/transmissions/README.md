# Transmissions de chantier H0D

Journal chronologique append-only : conserver les versions successives et leurs preuves, sans remplacer rétroactivement un bilan historique. Ce dossier et les six registres dans docs/ constituent le point d'entrée de toute nouvelle conversation de développement.

| Date / chantier | Document | Limite |
|---|---|---|
| 2026-12-11 H0D-00 | [Note de récupération](2026-12-11-H0D-00.md) | Source originale incomplète |
| 2026-12-11 H0D-01A | [Synthèse des décisions attestées](2026-12-11-H0D-01A.md) | Pas de transcription intégrale |
| 2026-12-11 H0D-01B livraison initiale | [Transmission originale](https://github.com/freeberserk/H0D-Shared/blob/70d96d083dc9cff47df9000d70f6b55f0de62531/docs/TRANSMISSION.md) ; [bilan original conservé](../../H0D-01B-Bilan.md) | Historique, antérieur à import/pilote/BAC |
| 2026-12-14 H0D-01B | [Bilan actualisé et reprise BAC-06F](2026-12-14-H0D-01B.md) | Historique avant diagnostic CSB 6.1.2 |
| 2026-12-14 H0D-01B | [Stabilisation CSB et reprise BAC-06R](2026-12-14-H0D-01B-stabilisation.md) | Deux PR candidates, CI vertes, BAC restant |

| 2026-12-15 H0D-01B | [BAC-06R et correctif Conseil](2026-12-15-H0D-01B-conseil.md) | Générique réussi ; Conseil à retester |

| 2026-12-15 H0D-01B | [Bilan BAC-06R](2026-12-15-H0D-01B-BAC-06R.md) | Recette ciblée réussie ; autres consommateurs et anomalies ouverts |

| 2026-12-15 H0D-01B | [Creature et BAC-06S](2026-12-15-H0D-01B-creature.md) | PR #8 CI verte, BAC restant |

| 2026-12-15 H0D-01B | [Bilan BAC-06S et fiche v1.29](2026-12-15-H0D-01B-BAC-06S.md) | Recette Creature ciblée réussie ; candidat ergonomique à tester |

| 2026-12-15 H0D-01B | [BAC PNJ v1.29, état intermédiaire](2026-12-15-H0D-01B-BAC-PNJ-v129.md) | Ergonomie appréciée, divergence Attaques et tests restants |

| 2026-12-15 H0D-01B | [Bilan ciblé PNJ v1.29](2026-12-15-H0D-01B-BAC-PNJ-bilan.md) | Reprise Equipment ; anomalies et arbitrage Tokens ouverts |

| 2026-12-15 H0D-01B | [Equipment et BAC-06T](2026-12-15-H0D-01B-equipment.md) | PR #8 CI verte, BAC restant |

| 2026-12-15 H0D-01B | [BAC-06T diagnostic PV et stockage](2026-12-15-H0D-01B-BAC-06T-diagnostic.md) | PASS ciblés, blocage persistant PV |

| 2026-12-15 H0D-01B | [BAC-06T addScalar et agrégation DEF](2026-12-15-H0D-01B-BAC-06T-addScalar.md) | Stockage PASS ciblé ; DEF +2 non agrégée après F5, BAC ouvert |

| Date / chantier | Document | Limite |
|---|---|---|
| 2026-12-28 H0D-01B | [BAC-06T, persistance du Conseil](2026-12-28-H0D-01B-BAC-06T-conseil.md) | 30/30 sur trois témoins locaux. Création de Tarek documentée ci-dessous. Forge en attente. |
| 2026-12-28 H0D-01B | [BAC-06T, création de Tarek](2026-12-28-H0D-01B-BAC-06T-tarek.md) | 6/6 équipements après F5 avec #27. DD sur copies 18/18. Cas de création avec #28 ci-dessous. |
| 2026-12-28 H0D-01B | [BAC-06T, création de Nerys](2026-12-28-H0D-01B-BAC-06T-nerys.md) | 18/18 avec #28. DD 16 après F5. Erreurs de préparation encore présentes. |
| 2026-12-28 H0D-01B | [BAC-06T, bonus d’équipement](2026-12-28-H0D-01B-BAC-06T-bonus.md) | 10 → 0 erreurs sur deux copies. TM #44 en brouillon. 26 cas comparés en mémoire. Portée, délai et persistance à vérifier. |
| 2026-12-29 H0D-01B | [BAC-06T, portée et Eron](2026-12-29-H0D-01B-BAC-06T-portee.md) | TM #45 en brouillon. 40/40 sur le modèle complet en mémoire. Marqueur d’Eron vérifié, persistance à contrôler. |
| 2026-12-29 H0D-01B | [BAC-06T, recette sur les 26 cas](2026-12-29-H0D-01B-BAC-06T-recette.md) | 28 simulations conformes sur copies complétées. Persistance, restauration et attribution des deux piles en attente. |
| 2026-12-29 H0D-01B | [BAC-06T, persistance de TM #45 après F5](2026-12-29-H0D-01B-BAC-06T-f5-pr45.md) | Sept contrôles conformes avant et après. Deux autres fiches échouent sur le filtre de stockage. |
| 2026-12-29 H0D-01B | [BAC-06T, redémarrage et filtre des ressources](2026-12-29-H0D-01B-BAC-06T-redemarrage.md) | TM #45 conforme sur le témoin. 127 fichiers vérifiés. Ouverture de la restauration et filtre #46 à tester. |
| 2026-12-29 H0D-01B | [BAC-06T, filtre des ressources](2026-12-29-H0D-01B-BAC-06T-filtre-stockage.md) | TM #46 sur copies, 10/12. Les deux cas historiques passent. Deux écarts sur null et persistance à vérifier. |
| 2026-12-29 H0D-01B | [BAC-06T, persistance du filtre #46](2026-12-29-H0D-01B-BAC-06T-f5-pr46.md) | Écarts sur null expliqués. Huit contrôles conformes avant et après F5. Deux fiches historiques en échec. |
| 2026-12-29 H0D-01B | [BAC-06T, ouverture de la restauration](2026-12-29-H0D-01B-BAC-06T-restauration.md) | 12/12 sur la copie restaurée. Les deux échecs historiques de stockage sont reproduits. |
| 2026-12-29 H0D-01B | [BAC-06T, filtre sur restauration](2026-12-29-H0D-01B-BAC-06T-filtre-restauration.md) | Deux échecs de préparation corrigés dans la copie. Erreurs de formules restantes. Ménage décidé pour la fin des tests locaux. |
| 2027-01-02 H0D-01B | [BAC-06T, formules historiques](2027-01-02-H0D-01B-BAC-06T-formules-historiques.md) | 22/26 sur tous les critères, 26 bilans finaux conformes en mémoire. Persistance de quatre cas à tester. |
| 2027-01-02 H0D-01B | [BAC-06T, persistance de la DEF](2027-01-02-H0D-01B-BAC-06T-def-f5.md) | Quatre témoins stables après F5. Erreurs au démarrage toujours présentes sur les fiches historiques. |
| 2027-01-02 H0D-01B | [BAC-06T, essai intégré sur la restauration](2027-01-02-H0D-01B-BAC-06T-restauration-lot.md) | 25 fiches et un jeton conformes après F5. Journal à vérifier. Une charge d’objet reste à arbitrer. |
| 2027-01-02 H0D-01B | [BAC-06T, journal après correction du lot](2027-01-02-H0D-01B-BAC-06T-chargement-lot.md) | 46 mêmes documents. Les erreurs addScalar et larger passent de 195 à zéro au chargement. Charge d’un objet encore absente. |
| 2027-01-02 H0D-01B | [BAC-06T, relecture et modèle complet #46](2027-01-02-H0D-01B-BAC-06T-redemarrage-pr46.md) | 26 bilans stables et 52 préparations temporaires conformes avec #46. Fichier servi identifié comme #41. |
| 2027-01-02 H0D-01B | [BAC-06T, fichier #46 servi](2027-01-02-H0D-01B-BAC-06T-service-pr46.md) | Fichier #46 confirmé par deux lectures. Le modèle enregistré dans la restauration correspond à #41. 26 bilans inchangés. |
| 2027-01-02 H0D-01B | [BAC-06T, modèle #46 du monde](2027-01-02-H0D-01B-BAC-06T-modele-monde-pr46.md) | Persistance confirmée dans la restauration. 26 bilans stables et aucune des deux erreurs ciblées sur 46 documents. |
| 2027-01-02 H0D-01B | [BAC-06T, inventaires locaux](2027-01-02-H0D-01B-BAC-06T-inventaires-locaux.md) | 65 documents communs identiques, quatre écarts et 14 ajouts potentiels dans le pilote. Quatre jetons à préserver dans H0D Test. |

## Format pour les prochains bilans

Nom : AAAA-MM-JJ-H0D-XX[-suffixe].md. Inclure :
1. Objectif, périmètre, position dans ROADMAP et sources exactes.
2. Décisions MJ (date, preuve), arbitrages retenus, propositions et exclusions.
3. État de chaque fonctionnalité : proposé / validé MJ / implémenté / testé / validé BAC / publié ; distinguer FAIL, BLOCKED, NOT RUN.
4. Dépôts, branche, base/head SHA complets, PR, fichiers/fonctions, CI avec lien et résultats, releases/tags réellement publiés.
5. Environnement BAC, cas et résultats, preuves avant/après, limites ; sauvegarde, restauration et nettoyage.
6. Anomalies nouvelles/anciennes, risques, solutions rejetées et justification ; ne clore qu'avec preuve.
7. Travail incomplet et ordre précis de reprise, prérequis, autorisations, interdictions.

Actualiser les registres concernés dans le même commit documentaire. Uniquement des informations techniques publiques dans Shared ; ne pas joindre de sauvegardes de campagne, données personnelles ou mots de passe. Les captures restent dans les conversations de test ou un emplacement privé approuvé ; décrire leur résultat et date ici. Aucune exécution automatique de cette procédure hors intervention.
