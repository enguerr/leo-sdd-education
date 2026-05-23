# Domaine : Santé

## Specs catalogue

`sante-alimentation`, `sante-sommeil`, `sante-vaccinations`, `sante-croissance`, `sante-hygiene`, `sante-dents`, `sante-activite-physique`, `sante-signes-alerte`

## Agents

- **Péricultrice** (0-24 mois)
- **Infirmière** (vaccins, hygiène)
- **Pédiatre** (croissance, alertes, urgences)

## Priorité IA

`model_tier: critical` pour `sante-signes-alerte` ; délégation `pediatre` + `claude-opus-4-7-thinking-xhigh` en urgence.

## Sources

[`references/sources-officielles.yaml`](../references/sources-officielles.yaml) — HAS, Ministère Santé, PMI.
