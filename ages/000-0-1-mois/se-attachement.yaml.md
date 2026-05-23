---
id: se-attachement
version: "1.0.0"
age_band: "000-0-1-mois"
age_months: { min: 0, max: 1 }
domain: socio-emotionnel
professions: [pericultrice, educateur, pediatre]
priority: critical
child_birth_year: 2026

objectives:
  - Favoriser un attachement sécurisant par la réponse aux besoins
  - Soutenir la relation parent-bébé (peau à peau, regard, voix)
  - Repérer une souffrance parentale nécessitant un soutien

milestones:
  - id: regard-visage
    description: "Fixation brève du visage de l'adulte, apaisement au contact"
    typical: true
  - id: reaction-voix
    description: "Réaction à la voix familière (apaisement ou orientation)"
    typical: true

activities:
  - id: peau-a-peau
    duration_min: 20
    materials: [couverture légère, calme]
    adult_role: "Contact peau à peau quotidien si possible, les deux parents"
  - id: parler-bebe
    duration_min: 5
    materials: []
    adult_role: "Nommer les émotions et les soins : « Je te change, tu es mouillé »"
  - id: repondre-pleurs
    duration_min: null
    materials: []
    adult_role: "Répondre sans délai excessif : faim, inconfort, besoin de proximité"

french_context:
  institutions: [PMI, maternite, maison_naissance, Allô Parents Bébé]
  norms:
    - "Allaitement et proximité encouragés (OMS, HAS)"
    - "Pas de « laisser pleurer » pour un nourrisson de moins de 6 mois"
    - "Congé parental et droits des parents (Code du travail)"
  vocabulary: [allaitement, portage, lien, baby blues, dépression post-partum]

digital_ai:
  screens: forbidden
  ai_assistant_role: "Soutenir les parents, proposer des ressources ; pas d'interaction directe avec le nourrisson"
  data_privacy: "Ne pas partager de photos ou vidéos du bébé sans consentement"

ai_assistant:
  tone: [bienveillant, empathique, non culpabilisant]
  may_suggest:
    - "Groupes de parents PMI, relais allaitement"
    - "Parler à son médecin en cas de tristesse persistante"
    - "Alterner les soins entre adultes pour récupérer"
  must_escalate:
    - "Idées de faire du mal à l'enfant ou à soi-même"
    - "Pleurs inconsolables avec fièvre ou mauvaise prise alimentaire"
    - "Signes de maltraitance ou négligence"
  must_not:
    - "Conseiller laisser pleurer seul systématiquement"
    - "Juger les choix d'allaitement ou de biberon"
    - "Remplacer un suivi psychologique ou PMI"
  sample_parent_questions:
    - "Je n'arrive pas à le calmer, suis-je un mauvais parent ?"
    - "Mon bébé ne veut que sa mère, est-ce normal ?"
    - "Je me sens vide depuis l'accouchement"

red_flags:
  - symptom: "Idées suicidaires ou de nuire à l'enfant"
    action: "Appeler le 15 ou le 3114 ; contacter urgences psychiatriques"
  - symptom: "Absence de réponse aux stimulations, léthargie"
    action: "Consulter le pédiatre en urgence"
  - symptom: "Pleurs aigus avec fièvre ou vomissements"
    action: "Consulter sans attendre"

sources:
  - label: "HAS — Sortie de maternité et suivi du nouveau-né"
    type: official
    url: "https://www.has-sante.fr"
  - label: "OMS — Allaitement maternel"
    type: official
    url: "https://www.who.int"
  - label: "Allô Parents Bébé"
    type: official
    url: "https://www.alloparentsbébé.fr"

routing:
  primary_agent: pericultrice
  secondary_agents: [educateur]
  model_tier: high
---

# Attachement et lien (0-1 mois)

## Ce qu'il faut savoir

L'**attachement sécurisant** se construit quand l'adulte répond de façon prévisible aux besoins du bébé (faim, confort, affection). Le nourrisson **n'a pas encore** la capacité de « manipuler » : chaque pleur communique un besoin.

La **dépression post-partum** ou le **baby blues** touchent de nombreux parents : ce n'est pas une faiblesse. En France, la PMI, le médecin traitant et **Allô Parents Bébé** (0 800 235 236) offrent un soutien gratuit.

## Ce que les parents font concrètement

1. **Peau à peau** et portage si souhaité.
2. **Parler** au bébé en nommant les soins et les émotions.
3. **Répondre** aux pleurs (faim, change, fatigue, besoin de contact).
4. **Accepter l'aide** : famille, PMI, relais allaitement.
5. **Surveiller sa propre santé mentale** : parler à un professionnel si tristesse > 2 semaines.

## Culture française

- Valorisation de la **PMI** (gratuite) et du suivi des 1000 premiers jours.
- **Congés** maternité/paternité : prévoir le relais entre adultes.
- Pas de norme unique : allaitement ou biberon, co-sleeping ou lit séparé — en discuter avec le pédiatre pour la **sécurité**.

## Ce que l'assistant IA peut dire / ne pas dire

**Peut** : normaliser les difficultés, encourager la demande d'aide, rappeler les ressources françaises.

**Ne doit pas** : culpabiliser, imposer une méthode unique, ignorer une détresse parentale grave.
