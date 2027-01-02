# H0D-01B · BAC-06T · Journal de la restauration après correction du lot

## Résultat du 2 janvier 2027

**PASS pour le chargement après F5 des calculs ciblés.** Monde de restauration local, Foundry 14.368 et CSB 6.1.2. Ce relevé complète [l’essai intégré](2027-01-02-H0D-01B-BAC-06T-restauration-lot.md). Le nouveau rapport JSON est identique au précédent. Il confirme les mêmes 26 bilans. Le journal complet apporte la preuve du chargement, distincte du relevé des résultats finaux.

Les deux journaux privés ont été comparés sur la période de chargement de Foundry, hors code collé dans la console. L’ensemble des identifiants des 46 documents préparés est identique dans les deux relevés, avec 33 acteurs, dix objets du monde et trois acteurs de scène.

| Indicateur | Avant correction du lot | Après F5 |
| --- | ---: | ---: |
| Préparations terminées | 46 | 46 |
| Erreurs CSB addScalar | 190 | 0 |
| Erreurs CSB larger | 5 | 0 |
| Avertissements de calcul incomplet | 10 | 1 |

La charge totale d’un objet du monde est le seul calcul signalé incomplet. Les diagnostics Foundry sur les API de compatibilité CanvasLayer et KeyboardManager ainsi que la taille de fenêtre sont hors de ce compteur. Les journaux bruts restent privés.

## Portée de la validation

Les références de TM #42 à #46 sont inchangées depuis le [relevé des formules historiques](2027-01-02-H0D-01B-BAC-06T-formules-historiques.md). Les six PR #41 à #46 sont ouvertes en brouillon. Le module affiche la version 1.7.47 sur les six branches. Le résultat établit le comportement des fiches corrigées dans la restauration. Il ne prouve pas l’installation de la branche #46. Les contrôles locaux du modèle et du registre et les 18 tests des champs numériques et valeurs par défaut passent sur le candidat #46. Aucune modification du code des PR.

## Suite

Après relance complète du serveur local, contrôler en lecture seule les 25 acteurs et le jeton non lié sur la restauration, identifier le fichier v1.29 servi par son empreinte et évaluer le modèle complet de TM #46 sur copies temporaires. Ne pas relancer le script de réparation. Sauvegarde et pilote conservés. Aucun changement de statut des PR, transfert vers H0D Test, nettoyage ou déploiement Forge.
