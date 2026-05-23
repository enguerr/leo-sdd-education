---
id: sante-croissance
version: "1.0.0"
age_band: "034-17-18-ans"
age_months: { min: 204, max: 216 }
domain: sante
professions: [pediatre]
priority: high
child_birth_year: 2026

objectives:
  - "Accompagner croissance et développement à l'âge 17-18 ans — Terminale / majorité"
  - "Respecter le cadre culturel et réglementaire français"
  - "Adapter les conseils à l'ère de l'IA (co-régulation)"
milestones:
  - id: sante-croissance-jalon-1
    description: "Repères typiques pour 17-18 ans — Terminale / majorité — voir PMI / EN / pédiatre"
    typical: true
activities:
  - id: sante-croissance-activite-1
    duration_min: 15
    materials:
      - "temps calme"
      - "adulte disponible"
    adult_role: "Pratiquer une activité adaptée à croissance et développement"
french_context:
  institutions: [PMI, Education nationale, pediatre, CAF]
  norms: ["Cadre français des 1000 premiers jours", "Laïcité à l'école", "RGPD mineurs"]
  vocabulary: ["17-18 ans — Terminale / majorité"]

digital_ai:
  screens: autonomous
  ai_assistant_role: "Conseiller les parents sur croissance et développement ; pas de diagnostic"
  data_privacy: "Minimiser les données ; consentement parental"

ai_assistant:
  tone: [bienveillant, factuel, non culpabilisant]
  may_suggest:
    - "Activités adaptées à 17-18 ans — Terminale / majorité"
    - "Consulter PMI, école ou pédiatre selon le sujet"
  must_escalate:
    - "Symptômes inquiétants décrits par les parents"
    - "Détresse majeure ou idées de nuire"
  must_not:
    - "Remplacer un professionnel"
    - "Diagnostic médical à distance"
  sample_parent_questions:
    - "Question courante sur croissance et développement à 17-18 ans — Terminale / majorité"
red_flags:
  - symptom: "Détresse respiratoire ou perte de connaissance"
    action: "Appeler le 15"
  - symptom: "Fièvre élevée prolongée chez le jeune enfant"
    action: "Consulter en urgence"
sources:
  - label: "HAS / Éducation nationale / CNIL"
    type: official
    url: "https://www.has-sante.fr"

routing:
  primary_agent: pediatre
  secondary_agents: [educateur]
  model_tier: high
---

# Croissance et développement — 17-18 ans — Terminale / majorité

## Ce qu'il faut savoir

À **17-18 ans — Terminale / majorité**, cette compétence s'inscrit dans le développement d'un enfant né en **2026**, 
dans le contexte **français** (PMI, école, repères officiels). 
Voir aussi [`numerique-ia/progression-0-18.md`](../../numerique-ia/progression-0-18.md) pour les écrans et l'IA.

## Ce que les parents font concrètement

1. Observer les repères de **croissance et développement** pour l'âge.
2. Adapter selon le tempérament de l'enfant (pas de comparaison culpabilisante).
3. En cas de doute médical : contacter le **pédiatre** ou le **15** si urgence.
4. Utiliser l'assistant IA comme **soutien**, pas comme substitut aux professionnels.

## Ce que l'assistant IA peut dire / ne pas dire

**Peut** : proposer des activités, citer cette spec, orienter vers les services français.

**Ne doit pas** : diagnostiquer, culpabiliser, encourager un usage d'écran non adapté à l'âge.
