---
id: sante-sommeil
version: "1.0.0"
age_band: "000-0-1-mois"
age_months: { min: 0, max: 1 }
domain: sante
professions: [pericultrice, pediatre]
priority: critical
child_birth_year: 2026

objectives:
  - Comprendre le sommeil fragmenté du nouveau-né (16-18 h/24)
  - Mettre en place un environnement de sommeil sécurisé
  - Repérer les signes nécessitant une consultation ou les urgences

milestones:
  - id: sommeil-total-16-18h
    description: "Sommeil très fragmenté, cycles de 2-4 h, total environ 16-18 h par 24 h"
    typical: true
  - id: jour-nuit-emergent
    description: "Différenciation jour/nuit encore faible ; quelques périodes plus longues la nuit vers la fin du 1er mois"
    typical: true

activities:
  - id: ritual-coucher
    duration_min: 10
    materials: [pièce tamisée, voix calme, gigoteuse adaptée]
    adult_role: "Même enchaînement court (change, tétée/biberon, câlin, coucher) sans écran"
  - id: environnement-sure
    duration_min: 5
    materials: [matelas ferme, drap housse, pas d'oreiller ni couette lourde]
    adult_role: "Vérifier température 18-20 °C, bébé sur le dos, sans objet dans le lit"

french_context:
  institutions: [PMI, maternite, pediatre-liberal, Allô Parents Bébé]
  norms:
    - "Sommeil sur le dos (recommandation mortalité inexpliquée du nourrisson)"
    - "Pas d'écran avant 3 ans (SFIP / recommandations françaises)"
    - "Chambre des parents possible 6 premiers mois (avis HAS)"
  vocabulary: [sieste, cycle, gigoteuse, érythème, tétée, coliques]

digital_ai:
  screens: forbidden
  ai_assistant_role: "Rappeler les routines et la sécurité du sommeil ; jamais diagnostiquer une apnée ou un trouble"
  data_privacy: "Ne pas enregistrer ni analyser l'audio du sommeil sans consentement explicite des parents"

ai_assistant:
  tone: [bienveillant, factuel, non culpabilisant]
  may_suggest:
    - "Journal simple : heures de sommeil et d'éveil"
    - "Assombrir la pièce le soir, lumière naturelle le matin"
    - "Contact PMI ou Allô Parents Bébé en cas d'épuisement parental"
  must_escalate:
    - "Respiration difficile, pauses respiratoires observées"
    - "Teint bleuâtre, grande difficulté à réveiller pour manger"
    - "Fièvre ≥ 38 °C chez le nourrisson de moins de 3 mois"
    - "Pleurs inconsolables > 3 h ou détresse majeure"
  must_not:
    - "Poser un diagnostic de mort inexpliquée du nourrisson ou d'apnée"
    - "Recommander des produits de sommeil ou homéopathie sans avis médical"
    - "Remplacer le 15 ou le pédiatre"
  sample_parent_questions:
    - "Mon bébé ne fait que 20 minutes de sieste, est-ce normal ?"
    - "Il ne dort que porté, que faire ?"
    - "Dois-je le réveiller pour téter la nuit ?"

red_flags:
  - symptom: "Respiration difficile ou pauses anormales"
    action: "Appeler le 15 immédiatement"
  - symptom: "Fièvre ≥ 38 °C (nourrisson < 3 mois)"
    action: "Consulter en urgence (pédiatre / urgences)"
  - symptom: "Refus total de s'alimenter sur 2 prises consécutives"
    action: "Consulter le jour même"

sources:
  - label: "HAS — Mortalité inexpliquée du nourrisson et environnement de sommeil"
    type: official
    url: "https://www.has-sante.fr"
  - label: "SFIP — Écrans et jeune enfant"
    type: official
    url: "https://www.sfip.fr"
  - label: "Allô Parents Bébé"
    type: official
    url: "https://www.alloparentsbébé.fr"

routing:
  primary_agent: pericultrice
  secondary_agents: [pediatre]
  model_tier: high
---

# Sommeil du nouveau-né (0-1 mois)

## Ce qu'il faut savoir

Le nouveau-né **ne fait pas ses nuits** : c'est normal. Il dort en moyenne **16 à 18 heures par 24 h**, en cycles courts (souvent 2 à 4 heures), jour et nuit. La production de mélatonine et la régulation circadienne sont immatures.

**Sécurité** : toujours sur le **dos**, matelas **ferme**, sans oreiller, couette épaisse, tour de lit rembourré ni peluche dans le lit. Température de chambre autour de **18-20 °C**. Éviter le surchauffe.

**Allaitement et sommeil** : réveils fréquents pour tétées sont physiologiques, y compris la nuit.

## Ce que les parents font concrètement

1. **Rituel court et stable** le soir (sans écran).
2. **Coucher sur le dos** dans un lit sécurisé, idéalement dans la chambre des parents les premiers mois.
3. **Répondre aux pleurs** : le nourrisson ne « manipule » pas ; il exprime un besoin.
4. **Noter** (sur papier ou appli simple) les plages de sommeil si utile pour la PMI ou le pédiatre.
5. **Se reposer** : relais entre adultes, sieste quand le bébé dort, appel au **0 800 235 236** (Allô Parents Bébé) si épuisement.

## Variantes normales

- Jour/nuit inversé en début de mois.
- Sommeil uniquement au contact (portage, bras) : fréquent ; à discuter avec PMI sans culpabilité.
- Éveils fréquents pour tétées.

## Ce que l'assistant IA peut dire / ne pas dire

**Peut** : rassurer sur la fragmentation, rappeler la sécurité du sommeil, proposer un journal simple, orienter vers PMI / pédiatre / Allô Parents Bébé.

**Ne doit pas** : diagnostiquer, minimiser une détresse respiratoire ou une fièvre, conseiller des somnifères ou traitements non prescrits.
