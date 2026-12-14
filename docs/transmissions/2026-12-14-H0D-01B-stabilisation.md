# H0D-01B — Stabilisation CSB, lots Template Manager et Faction

Bilan du 14/12/2026 (suite de [la transmission précédente](2026-12-14-H0D-01B.md)). **Chantier ouvert ; prochaine étape BAC-06R, validation du correctif candidat TM + Faction.** Aucun H0D-02 ou H0D-03 complet lancé. Aucun merge fonctionnel, aucune release de production, aucun changement Forge. Le MJ a validé explicitement les principes de stabilisation par « c'est tout bon de mon coté » après leur présentation. La restauration du +10 expérimental à +2 est demandée ; confirmation globale du MJ, pas de capture de la valeur. Vérifier si nécessaire sans écraser.

## Résultats réellement observés

Environnement BAC local h0d-test, Foundry 14.368 ; MJ confirme mise à jour CSB 6.1.2. Les sept modules historiques aux SHA de la transmission précédente. La sauvegarde avant mise à jour a été demandée, pas de preuve de son exécution. Ne pas l'assimiler à une sauvegarde validée.

| Test | Observation / limite |
|---|---|
| 06F | Brok DEF base 12, armure calculée 3, total 15 ; Rat 9 + 0 = 9 ; Eron et trois Sang-neuf : armure et DEF totales ABSENT ; sept équipements non réparés sans total amélioration. addScalar persiste. Affichage Brok Armure0 malgré DEF15. |
| 06G | Sang-neuf Rouge — 4 généré avec 18 PV et visuel, erreurs CSB de défense reproduites ; pas limité aux anciennes fiches. |
| 06H | Armure native : neuf inputs initialisés (false, Aucun, '0'), total 0 ; template system.props et armure Builder : dix valeurs absentes. |
| 06I | Ouvrir la fiche de l'armure embarquée initialise les cases false en calculé, ni type ni valeur ni total. Ne résout pas la génération. |
| 06J | Ajout des 45 inputs absents (9 × 5 Items : 3 armes, 2 armures) sur un seul Actor jetable. PV, portrait et IDs Items conservés. Affichage attaque 4 ; lame 1d6+1, autres 1d4+1 ; armures 0. Erreurs intermédiaires non attribuées. |
| 06K | Reload : les cinq Items ont tous leurs slots persistés, totaux amélioration = 0, DEF 11 ; 116 erreurs au démarrage global (autres documents ou calculs transitoires, origine non établie). |
| 06L | Bonus expérimental +2 DEF et +2 Attaque : DEF13, lame 6, autres attaques 4, PV18 et dégâts de base inchangés. Champ Armure0 incohérent. |
| 06M | Désactivation : DEF11, attaque lame4, autres attaques4, PV18. |
| 06N/O | Slot 2 Degats=2 actif ; total dégâts=2, attaque=0, base 1d6+1. Script avait contrôlé conservation type/valeur des slots 1 désactivés avant installation. Colonne dégâts de base inchangée. Jet indépendant 9, détails +2, compatible avec 1d6+3 (maximum). Contraste chat faible. |
| 06P | Jet combiné d20=11, bonus4, résultat15, dégâts5 : exécution correcte mais plage chevauchante. Sans cible, aucun verdict testé. Carte étroite et HTML brut dans infobulle. |
| 06Q | Valeur expérimentale +10 ; jet normal combiné d20=4, total8, dégâts13 (plage 12–17, contre 2–7 sans bonus). Application du bonus démontrée. Restaurer +2 (pas règle canonique). |

Les trois types d'améliorations testés DEF, Attaque, Degats et leurs jets fonctionnent avec les inputs initialisés sur le PNJ test. Aucune extrapolation à toutes les compétences, aux PJ, aux machines, aux autres variantes ou à l'intégralité des macros. La mise à jour seule est insuffisante. Défaut d'intégration confirmé, cause exacte dans CSB et toutes les étapes de persistance non isolée. Les valeurs 2 et 10 sont uniquement des fixtures de test. L'armure native et les Actors jetables restent nécessaires à la recette.

## Arbitrage de stabilisation validé par le MJ

Template Manager responsable de l'initialisation structurelle ; consommateurs utilisent son API commune quand nécessaire. Réparation des fiches existantes additive, prévisualisée, sauvegardée et vérifiée, sans recréation. Préserver toutes améliorations, personnalisations et valeurs canoniques ; aucune modification mécanique. Affichage des dégâts effectifs avec modificateurs, lisibilité du chat sombre/doré, suppression des infobulles HTML parasites. Voir [DECISIONS](../DECISIONS.md). Aucun changement de la convention flags.h0d ni autorisation de release implicite.

## Développement réellement réalisé (première tranche)

| Dépôt / PR | Branche / SHA | État |
|---|---|---|
| [Template Manager #39](https://github.com/freeberserk/H0D-template-manager/pull/39) | h0d-01b/csb-equipment-defaults ; base 558fffa978033648052499599f40c3bb1ab48c5c ; head c39646baf7c592b8dc9544c348ef5934c9363bf6 | Draft ouverte, non fusionnée ; [CI 49403764690](https://github.com/freeberserk/H0D-template-manager/actions/runs/49403764690) success, publication skipped |
| [Faction #27](https://github.com/freeberserk/h0d-faction-builder/pull/27) | h0d-01b/csb-equipment-defaults ; parent P0 exact 0e3e67f41ce4cd06d5167885978bacd7ea33f5ad ; head 65963920248ced338e67d658a331296cd50b8213 ; base PR main 492ce87a1bc943c7c841db85d73829460c193588 | Draft ouverte, non fusionnée ; [CI 49404105696](https://github.com/freeberserk/h0d-faction-builder/actions/runs/49404105696) success, publication skipped |

TM : scripts/h0d-equipment-defaults.js (nouveau planificateur pur, planEquipmentImprovementDefaults et prepareEquipmentImprovementProps) ; scripts/h0d-template-manager.js (exports dans API historique et module.api) ; tests/equipment-improvement-defaults.mjs (13 cas, JSON réels : slots vides, types, idempotence, conservation, blocage incomplet/incompatible) ; workflow foundry-release.yml, docs/H0D-01B-equipment-defaults.md. Lecture des composants Arme/Armure identifiés, defaults structuraux validés uniquement ; pas de valeur calculée ajoutée, pas d'écriture. API non applicable aux autres templates. Slot partiellement renseigné avec valeur autre que défaut vide : rejet et arbitrage. Aucun template, version ou mécanique modifié.

Faction : scripts/h0d-faction-builder.js (prepareGeneratedEquipmentProps, itemData, forceTemplateAndProps, buildFactionActor : préflight des équipements avant dossier/Actor, réinjection après copie du template, refus fournisseur absent, P0 skip/replace inchangés) ; scripts/h0d-council-unique.js (préflight canon + runtime avant création du Conseil, même préparation lors de réinjection ; adoption inchangée) ; tests/equipment-improvement-integration.mjs (VM, provider mock, réinitialisation CSB simulée, aucune écriture si provider absent, préflight, P0) ; workflow, docs. PR #27 cumulative volontairement basée sur le head #26 pour tester les deux sans retirer la protection. #26 reste intacte ; ne pas fusionner les deux comme deux versions indépendantes, arbitrer le chemin final après BAC. CI confirme étapes de validation, pas une preuve d'exécution Foundry. Les tests de la PR #39 et les historiques figurent dans les logs GitHub ; le job #27 a passé ses validations de sources et UI.

Les deux manifestes restent 1.7.47 et 0.6.17 ; la capacité fournisseur est requise à l'exécution pour une création d'arme/armure dans #27 ; pas de fallback silencieux. Le minimum de version publié sera à définir avant release, pas anticipé. Les autres PR P0 et pilote restent inchangées. Aucun autre consommateur modifié. Pas de réparation historique automatique ou d'interface de maintenance. Pas de correctif des 41 formules, des affichages ou du Catalogue. Code de Shared inchangé. Aucun test local Node indépendant des CI dans cette intervention (clone réseau indisponible dans le conteneur). 

## BAC-06R — prochain test, non exécuté

1. Fermer Foundry local ; sauvegarde exploitable de h0d-test et des deux dossiers modules actuels hors dossier modules. Ne pas utiliser Update All. Conserver CSB 6.1.2 et Foundry 14.368, autres modules aux SHA du premier BAC.
2. Préparer les deux candidats à partir des SHA complets ci-dessus (clone/fetch + git archive dans un dossier de préparation, vérifier git rev-parse HEAD après checkout). Remplacer seulement les deux dossiers modules locaux avec les fichiers du commit, jamais sur Forge. Conserver les anciens dossiers pour rollback. Les versions affichées restent identiques ; vérifier la présence de scripts/h0d-equipment-defaults.js et l'API à l'exécution.
3. Relancer h0d-test en MJ. Ouvrir F12 ; ne pas déclencher de migration. Contrôler version, API, plan pur sur les templates, puis créer un nouvel Actor indépendant.
4. Exécuter le script BAC ci-dessous : cinq Items attendus, neuf propriétés persistées par Item, totaux vides=0, DEF=11 et PV18 pour ce profil. Les contrôles sont délibérément effectués après reload : les valeurs calculées peuvent être transitoires. Les anciens Actors et Tokens restent intacts. Observer les erreurs spécifiques au nouvel Actor, pas le seul compteur global.
5. Contrôler la création d'un conseiller encore absent (sans toucher à Brok/Eron) avec ses références canoniques ; si cas inattendu, arrêter sans contourner les garde-fous. Tester les refus P0 sur Actor existant, absence fournisseur et données incomplètes ; refaire les tests pertinents sous CSB 6.1.2. Ne pas supprimer les documents historiques ni activer les écritures transversales Shared.
6. Si le pilote réussit : examiner Creature et Equipment, intégrer la même API avec tests ciblés ; Machine utilise surtout templates arme machine et pièce, vérifier si le cas humain s'applique avant modification. Puis réparation historique avec snapshot source, plan exact, confirmations, relecture et restauration, aucun remplacement. Traiter ensuite visibilité, affichages, chat, warnings et libellé Adapter. Aucun de ces lots n'est actuellement implémenté.
7. Actualiser le dossier, arbitrages restants, BAC et autorisations explicites de fusion/release. Ne pas démarrer H0D-02.

### Script A : vérification et création jetable (non exécuté)

```javascript
await (async()=>{
  if(game.world.id!=="h0d-test"||!game.user.isGM||game.system.version!=="6.1.2")
    throw Error("BAC local CSB 6.1.2 uniquement");
  const tm=game.h0dTemplateManager, fb=game.h0dFactionBuilder;
  if(typeof tm?.planEquipmentImprovementDefaults!=="function" ||
     typeof tm?.prepareEquipmentImprovementProps!=="function")
    throw Error("Candidat Template Manager absent");
  for(const key of ["item-arme","item-armure"]){
    const plan=tm.planEquipmentImprovementDefaults(tm.getTemplate(key),{});
    if(!plan.applicable||Object.keys(plan.additions).length!==9)
      throw Error("Plan vide non conforme : "+key);
  }
  const ns="h0d-faction-builder", key="sang-neuf-rouge";
  const old=game.actors.filter(a=>a.getFlag(ns,"archetypeKey")===key);
  const snapshot=new Map(old.map(a=>[a.id,JSON.stringify(a.toObject())]));
  const actor=await fb.buildFactionActor(key,{mode:"create",
    loadoutKey:fb.archetypes.get(key).defaultLoadout});
  console.warn("Nouvel UUID BAC (à conserver pour script B)",actor.uuid);
  console.table([{Test:"Instance indépendante",OK:!snapshot.has(actor.id)},
    {Test:"Actors antérieurs intacts",OK:old.every(a=>JSON.stringify(game.actors.get(a.id)?.toObject())===snapshot.get(a.id))},
    {Test:"Cinq Items",OK:actor.items.size===5}]);
  actor.sheet.render(true);
})();
```

### Script B : après F5, remplacer UUID par la valeur affichée (consultatif, non exécuté)

```javascript
await (async()=>{
  if(game.world.id!=="h0d-test"||!game.user.isGM||game.system.version!=="6.1.2")throw Error("BAC uniquement");
  const actor=await fromUuid("Actor.REMPLACER");
  if(!actor||actor.getFlag("h0d-faction-builder","archetypeKey")!=="sang-neuf-rouge")
    throw Error("Actor de test attendu");
  const ns="h0d-faction-builder";
  const ok0=v=>v===0||v==="0";
  const rows=actor.items.filter(i=>["armor","weapon"].includes(i.getFlag(ns,"kind"))).map(i=>{
    const kind=i.getFlag(ns,"kind"),prefix=kind==="armor"?"H0D_Armure":"H0D_Arme";
    const raw=i.toObject().system.props??{},p=i.system.props??{};
    const slots=[1,2,3].every(n=>{
      const k=prefix+"_Amelioration_"+n+"_";
      return raw[k+"Installee"]===false&&raw[k+"Type"]==="Aucun"&&ok0(raw[k+"Valeur"]);
    });
    return {Item:i.name,Type:kind,Slots:slots,Total:ok0(p[prefix+"_Amelioration_"+(kind==="armor"?"Defense":"Attaque")+"_Total"]),
      Degats:kind==="weapon"?ok0(p.H0D_Arme_Amelioration_Degats_Total):"N/A"};
  });
  const a=actor.system.props;
  console.table(rows);
  console.table([{Test:"Cinq équipements",OK:rows.length===5},
    {Test:"DEF 11",OK:[11,"11"].includes(a.H0D_Creature_DEF_Total_Calc)},
    {Test:"PV 18",OK:[18,"18"].includes(a.H0D_Creature_PV_Actuels)},
    {Test:"Slots et totaux corrects",OK:rows.every(r=>r.Slots&&r.Total&&r.Degats!==false)}]);
})();
```

Ne pas relancer Script A si création partielle ou résultat inattendu : relever UUID et état réel avant reprise. Les scripts ne prouvent pas tous les calculs, les variantes et la conservation des Tokens ; compléter la recette. 
