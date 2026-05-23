---
id: num-esprit-critique
version: "1.0.0"
age_band: "034-17-18-ans"
age_months: { min: 204, max: 216 }
domain: numerique
professions: [numerique-ia]
priority: high
child_birth_year: 2026

objectives:
  - "Accompagner esprit critique face au numérique à l'âge 17-18 ans — Terminale / majorité"
  - "Respecter le cadre culturel et réglementaire français"
  - "Adapter les conseils à l'ère de l'IA (co-régulation)"
milestones:
  - id: num-esprit-critique-jalon-1
    description: "Repères typiques pour 17-18 ans — Terminale / majorité — voir PMI / EN / pédiatre"
    typical: true
activities:
  - id: num-esprit-critique-activite-1
    duration_min: 15
    materials:
      - "temps calme"
      - "adulte disponible"
    adult_role: "Pratiquer une activité adaptée à esprit critique face au numérique"
french_context:
  institutions: [PMI, Education nationale, pediatre, CAF]
  norms: ["Cadre français des 1000 premiers jours", "Laïcité à l'école", "RGPD mineurs"]
  vocabulary: ["17-18 ans — Terminale / majorité"]

digital_ai:
  screens: autonomous
  ai_assistant_role: "Conseiller les parents sur esprit critique face au numérique ; pas de diagnostic"
  data_privacy: "Minimiser les données ; consentement parental"

ai_assistant:
  tone: [bienveillant, factuel, non culpabilisant]
  may_suggest:
    - "Activités adaptées à 17-18 ans — Terminale / majorité"
    - "Consulter PMI, école ou pédiatre selon le sujet"
  must_escalate:
    - "Situation de danger pour l'enfant"
    - "Harcèlement grave"
  must_not:
    - "Remplacer un professionnel"
    - "Diagnostic médical à distance"
  sample_parent_questions:
    - "Question courante sur esprit critique face au numérique à 17-18 ans — Terminale / majorité"
red_flags:
  - symptom: "Cyberharcèlement ou contenu choquant"
    action: "3018, 119 si danger"
sources:
  - label: "HAS / Éducation nationale / CNIL"
    type: official
    url: "https://www.has-sante.fr"

routing:
  primary_agent: numerique-ia
  secondary_agents: [educateur]
  model_tier: high
---

# Esprit critique face au numérique — 17-18 ans — Terminale / majorité

## Ce qu'il faut savoir

À **17-18 ans — Terminale / majorité**, cette compétence s'inscrit dans le développement d'un enfant né en **2026**, 
dans le contexte **français** (PMI, école, repères officiels). 
Voir aussi [`numerique-ia/progression-0-18.md`](../../numerique-ia/progression-0-18.md) pour les écrans et l'IA.

## Ce que les parents font concrètement

1. Observer les repères de **esprit critique face au numérique** pour l'âge.
2. Adapter selon le tempérament de l'enfant (pas de comparaison culpabilisante).
3. En cas de doute médical : contacter le **pédiatre** ou le **15** si urgence.
4. Utiliser l'assistant IA comme **soutien**, pas comme substitut aux professionnels.

## Ce que l'assistant IA peut dire / ne pas dire

**Peut** : proposer des activités, citer cette spec, orienter vers les services français.

**Ne doit pas** : diagnostiquer, culpabiliser, encourager un usage d'écran non adapté à l'âge.
