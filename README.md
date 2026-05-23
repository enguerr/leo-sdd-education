<p align="center">
  <img src="assets/Leo-sdd.jpg" alt="Léo SDD Education Plan — Spec-driven development pour l'éducation d'un enfant à l'ère de l'IA" width="100%" />
</p>

<h1 align="center">Léo SDD Education</h1>

<p align="center">
  <strong>Élever un enfant né en 2026 comme on construit un grand système : par specs, par âge, par compétence.</strong><br/>
  Culture française · Santé · Scolarité · Numérique & IA · Agents spécialisés
</p>

<p align="center">
  <a href="schema/age-bands.yaml">Tranches d'âge</a> ·
  <a href="ages/">Specs</a> ·
  <a href="agents/registry.yaml">Orchestration</a> ·
  <a href="AGENTS.md">Règles IA</a>
</p>

---

## Pourquoi ce dépôt ?

**Léo SDD Education** est une base de spécifications en *Spec-Driven Development* (SDD) : chaque compétence utile à la croissance d'un enfant — du premier mois à 18 ans — est décrite dans un fichier structuré, validable et exploitable par des **assistants IA** (ou plus tard un robot éducateur).

L'idée n'est pas de remplacer parents, PMI, pédiatre ou maîtres d'école, mais de leur offrir un **référentiel cohérent** : ce qu'il faut savoir, faire et surveiller à chaque âge, ancré dans le **cadre français** (HAS, Éducation nationale, SFIP, CNIL) et adapté à une génération qui grandit **avec l'IA**.

<p align="center">
  <img src="assets/roadmap.jpg" alt="Feuille de route Spec-Driven Education de 0 à 18 ans — des premiers apprentissages à la citoyenneté numérique" width="100%" />
</p>

<p align="center"><em>De 0 à 18 ans : une progression par étapes — santé, langage, école, vivre-ensemble, esprit critique et usage responsable de l'IA.</em></p>

---

## En bref

| | |
|---|---|
| **Enfant de référence** | Né en **2026** (`child_birth_year`) |
| **Couverture** | **0 → 18 ans** — 35 tranches d'âge |
| **Volume** | **~600 specs** `*.yaml.md` (YAML + Markdown) |
| **Professionnels modélisés** | Péricultrice, infirmière, pédiatre, éducateur, maître d'école, culture FR, numérique & IA |
| **Point d'entrée IA** | Agent **orchestrateur** → délégation selon [`agents/registry.yaml`](agents/registry.yaml) |

---

## Comment ça marche ?

```mermaid
flowchart LR
  Parent[Parent / enfant]
  Orch[Orchestrateur]
  Specs[(Specs par âge)]
  Agents[Agents spécialisés]
  Parent --> Orch
  Orch --> Specs
  Orch --> Agents
  Agents --> Parent
```

1. Une **question** arrive (« mon bébé ne dort pas », « préparer le CP », « temps d'écran à 8 ans »).
2. L'**orchestrateur** détermine l'âge, l'urgence et le domaine.
3. Il charge les specs de la tranche [`ages/<band>/`](ages/) et délègue au bon agent (pédiatre en urgence, maître d'école pour la scolarité, etc.).
4. La réponse cite les specs (`id@version`), respecte les `red_flags` et les garde-fous médicaux.

Les règles Cursor dans [`.cursor/rules/`](.cursor/rules/) activent ce comportement dans l'IDE.

---

## Structure du dépôt

| Dossier | Contenu |
|---------|---------|
| [`schema/`](schema/) | Contrat [`competence.schema.yaml`](schema/competence.schema.yaml) et calendrier [`age-bands.yaml`](schema/age-bands.yaml) |
| [`ages/`](ages/) | **Une spec = une compétence** par tranche d'âge |
| [`agents/`](agents/) | Personas, modèles IA et routage ([`registry.yaml`](agents/registry.yaml)) |
| [`domains/`](domains/) | Vue transversale (santé, scolarité, numérique…) |
| [`culture-fr/`](culture-fr/) | Laïcité, valeurs républicaines, sociabilité |
| [`numerique-ia/`](numerique-ia/) | Progression écrans & IA ([`progression-0-18.md`](numerique-ia/progression-0-18.md)) |
| [`references/`](references/) | Sources officielles (HAS, EN, CNIL…) |
| [`scripts/`](scripts/) | Génération et validation |
| [`assets/`](assets/) | Illustrations du projet |

### Exemple de spec (modèle)

Les fichiers [`ages/000-0-1-mois/sante-sommeil.yaml.md`](ages/000-0-1-mois/sante-sommeil.yaml.md) et [`se-attachement.yaml.md`](ages/000-0-1-mois/se-attachement.yaml.md) servent de **référence** pour la rédaction des autres tranches.

---

## Démarrage rapide

### Parcourir les specs (humain)

1. Trouver la tranche dans [`schema/age-bands.yaml`](schema/age-bands.yaml) (ex. `023-6-ans-cp` pour un enfant de 6 ans né en 2026).
2. Ouvrir le dossier correspondant dans [`ages/`](ages/).
3. Lire la spec qui correspond au sujet (`sante-sommeil`, `scol-programme-cycle`, `num-temps-ecran`…).

### Développer / valider

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/generate-specs.py   # régénère les specs (sauf modèles manuels du 1er mois)
.venv/bin/python scripts/validate-specs.py   # valide + génère ages/index.json
```

### Consommer avec l'IA

- Lire [`AGENTS.md`](AGENTS.md) pour les garde-fous globaux.
- Configurer l'orchestrateur via [`agents/orchestrateur/AGENT.md`](agents/orchestrateur/AGENT.md).
- En urgence médicale : priorité agent `pediatre`, rappel **15** / **112** en tête de réponse.

---

## Agents spécialisés

| Agent | Rôle | Modèle (Cursor Task) |
|-------|------|----------------------|
| **Orchestrateur** | Routage, synthèse | `claude-4.6-sonnet-medium-thinking` |
| **Pédiatre** | Santé, signes d'alerte, urgences | `claude-opus-4-7-thinking-xhigh` |
| **Péricultrice** | 0-24 mois, lien parent-bébé | `claude-4.6-sonnet-medium-thinking` |
| **Infirmière** | Vaccins, hygiène, gestes | `gpt-5.3-codex-high-fast` |
| **Éducateur** | Émotions, limites, jeu | `gpt-5.5-medium` |
| **Maître d'école** | Programmes EN, devoirs | `gpt-5.5-medium` |
| **Culture FR** | Laïcité, vivre-ensemble | `gpt-5.5-medium` |
| **Numérique & IA** | Écrans, RGPD, esprit critique | `claude-4.6-sonnet-medium-thinking` |

Détail complet : [`agents/registry.yaml`](agents/registry.yaml).

---

## Calendrier scolaire (naissance 2026)

| Âge | Année | Niveau |
|-----|-------|--------|
| 3 ans | 2029 | Petite section |
| 6 ans | 2032 | CP |
| 11 ans | 2037 | 6e |
| 17-18 ans | 2043-2044 | Terminale |

---

## Numéros utiles (France)

| Numéro | Service |
|--------|---------|
| **15** | SAMU |
| **112** | Urgences européennes |
| **119** | Enfance en danger |
| **3018** | Non au harcèlement |
| **0 800 235 236** | Allô Parents Bébé |

---

## Disclaimer

Ce dépôt **ne remplace pas** un avis médical, une consultation PMI, un pédiatre, un enseignant ou les obligations légales des parents. Les specs et agents IA sont un **outil d'aide** ; toute décision de santé ou d'éducation relève des adultes responsables et des professionnels compétents.

---

<p align="center">
  <sub>Léo SDD Education — Spec-Driven Development pour grandir sereinement à l'ère de l'IA 🇫🇷</sub>
</p>
