# H0D-01B · BAC-06T · Ressources sans porteur dans le pilote local

Le 29 décembre 2026, sur Foundry 14.368 et CSB 6.1.2, le filtre proposé pour la fiche Créature passe les deux cas historiques où le champ de stockage manque. Le verdict strict de l’export privé `BAC-06T-Filtre-Stockage.json` reste négatif, avec 10 scénarios sur 12 et 94 contrôles sur 96. La persistance n’a pas été testée dans cette série.

## Périmètre

[TM #46](https://github.com/freeberserk/H0D-template-manager/pull/46) en brouillon, branche `h0d-01b/bac-06t-filtre-stockage-ressources` à `30c8efe62f4a74eadb2fbce79b07287cf443f478`, sur la branche `h0d-01b/bac-06t-portee-delai` de #45 à `300a9bb9a973fb510fbd0661645ea87e2a76e602`. Le fichier `data/templates/H0D_Actor-template-creature-v1.29.json` correspond à la révision 3034657918 testée en mémoire, SHA-256 `ae9a199a79e949c34d083038a7e4063ba419c47233c01b110a19a6db7a3e162b`. Aucun changement de code pendant ce relevé. Aucune exécution [Actions](https://github.com/freeberserk/H0D-template-manager/actions) trouvée sur le SHA de #46 pour push ou pull_request au relevé.

Les deux sources et leurs piles sont celles du [contrôle à froid](2026-12-29-H0D-01B-BAC-06T-redemarrage.md). Chaque variante est construite puis préparée une seconde fois. Aucun message d’erreur ciblé intercepté pendant ces 24 passages, aucun calcul manquant dans les mesures et aucune différence des statistiques par rapport aux références. Ce relevé porte sur les phases instrumentées. Aucun journal global supplémentaire n’accompagne cet export.

## Résultats sur deux fiches

| Variante par fiche | Dans le conteneur PJ calculé | Verdict strict |
|---|---|---|
| Champ absent, cas historique | Pile exclue | 2/2 |
| Valeur null injectée | Pile exclue | 0/2 sur la présence du champ |
| Chaîne vide | Pile exclue | 2/2 |
| PJ | Pile incluse | 2/2 |
| Monture | Pile exclue | 2/2 |
| Mixte, trois piles | Seule la pile PJ est incluse | 2/2 |

Les quantités restent de cinq par pile. Les deux fiches restent à 0/18 PV, DEF 11 et DD 13. Le test ne reconstitue pas de PV perdus. Les empreintes des sources et la liste des documents sont inchangées.

Dans les deux cas null, le script attendait que la propriété reste présente dans les valeurs préparées. La lecture via getItems indique une propriété absente, aux deux passages. La comparaison des entrées sérialisées de la copie via toObject avec les données injectées réussit. La différence ne concerne ni la quantité ni le résultat du filtre. La couche qui produit cette différence n’est pas identifiée. Aucun porteur n’a été attribué.

## Reprise

Tracer séparément le champ injecté, les données sérialisées et la valeur préparée dans les deux cas null. Conserver le résultat initial. Contrôler la persistance du champ historiquement absent sur un seul témoin isolé après F5, en vérifiant les sources. L’ouverture de la restauration et la qualification des autres anomalies restent en attente. Aucun changement de décision MJ, réparation historique, suppression, fusion, publication ou déploiement Forge.
