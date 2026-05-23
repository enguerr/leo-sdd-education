#!/usr/bin/env python3
"""Génère les specs *.yaml.md pour toutes les tranches d'âge."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGES = ROOT / "ages"

SPEC_META: dict[str, dict] = {
    "sante-alimentation": {
        "domain": "sante",
        "professions": ["pericultrice", "pediatre"],
        "priority": "critical",
        "primary_agent": "pericultrice",
        "model_tier": "high",
        "title": "Alimentation",
    },
    "sante-sommeil": {
        "domain": "sante",
        "professions": ["pericultrice", "pediatre"],
        "priority": "critical",
        "primary_agent": "pericultrice",
        "model_tier": "high",
        "title": "Sommeil",
    },
    "sante-vaccinations": {
        "domain": "sante",
        "professions": ["infirmiere", "pediatre"],
        "priority": "high",
        "primary_agent": "infirmiere",
        "model_tier": "high",
        "title": "Vaccinations",
    },
    "sante-croissance": {
        "domain": "sante",
        "professions": ["pediatre"],
        "priority": "high",
        "primary_agent": "pediatre",
        "model_tier": "high",
        "title": "Croissance et développement",
    },
    "sante-hygiene": {
        "domain": "sante",
        "professions": ["infirmiere", "pericultrice"],
        "priority": "medium",
        "primary_agent": "infirmiere",
        "model_tier": "medium",
        "title": "Hygiène",
    },
    "sante-dents": {
        "domain": "sante",
        "professions": ["pediatre"],
        "priority": "medium",
        "primary_agent": "pediatre",
        "model_tier": "medium",
        "title": "Santé bucco-dentaire",
    },
    "sante-activite-physique": {
        "domain": "sante",
        "professions": ["pediatre", "educateur"],
        "priority": "medium",
        "primary_agent": "pediatre",
        "model_tier": "medium",
        "title": "Activité physique",
    },
    "sante-signes-alerte": {
        "domain": "sante",
        "professions": ["pediatre", "infirmiere"],
        "priority": "critical",
        "primary_agent": "pediatre",
        "model_tier": "critical",
        "title": "Signes d'alerte",
    },
    "dev-psychomoteur": {
        "domain": "developpement",
        "professions": ["pediatre", "educateur"],
        "priority": "high",
        "primary_agent": "educateur",
        "model_tier": "medium",
        "title": "Développement psychomoteur",
    },
    "dev-sensoriel": {
        "domain": "developpement",
        "professions": ["educateur"],
        "priority": "medium",
        "primary_agent": "educateur",
        "model_tier": "medium",
        "title": "Développement sensoriel",
    },
    "dev-langage": {
        "domain": "developpement",
        "professions": ["educateur", "pediatre"],
        "priority": "high",
        "primary_agent": "educateur",
        "model_tier": "medium",
        "title": "Langage et communication",
    },
    "dev-cognition-jeu": {
        "domain": "developpement",
        "professions": ["educateur"],
        "priority": "medium",
        "primary_agent": "educateur",
        "model_tier": "medium",
        "title": "Cognition et jeu",
    },
    "se-attachement": {
        "domain": "socio-emotionnel",
        "professions": ["pericultrice", "educateur"],
        "priority": "critical",
        "primary_agent": "pericultrice",
        "model_tier": "high",
        "title": "Attachement et lien",
    },
    "se-limites": {
        "domain": "socio-emotionnel",
        "professions": ["educateur"],
        "priority": "high",
        "primary_agent": "educateur",
        "model_tier": "medium",
        "title": "Limites et cadre",
    },
    "se-emotions": {
        "domain": "socio-emotionnel",
        "professions": ["educateur"],
        "priority": "high",
        "primary_agent": "educateur",
        "model_tier": "medium",
        "title": "Émotions",
    },
    "se-confiance-soi": {
        "domain": "socio-emotionnel",
        "professions": ["educateur"],
        "priority": "medium",
        "primary_agent": "educateur",
        "model_tier": "medium",
        "title": "Confiance en soi",
    },
    "se-relations-pairs": {
        "domain": "socio-emotionnel",
        "professions": ["educateur"],
        "priority": "high",
        "primary_agent": "educateur",
        "model_tier": "medium",
        "title": "Relations avec les pairs",
    },
    "scol-readiness": {
        "domain": "scolarite",
        "professions": ["maitre-ecole"],
        "priority": "high",
        "primary_agent": "maitre-ecole",
        "model_tier": "medium",
        "title": "Préparation à la scolarité",
    },
    "scol-programme-cycle": {
        "domain": "scolarite",
        "professions": ["maitre-ecole"],
        "priority": "high",
        "primary_agent": "maitre-ecole",
        "model_tier": "medium",
        "title": "Programme du cycle",
    },
    "scol-devoirs": {
        "domain": "scolarite",
        "professions": ["maitre-ecole"],
        "priority": "medium",
        "primary_agent": "maitre-ecole",
        "model_tier": "medium",
        "title": "Devoirs et organisation",
    },
    "scol-relation-ecole": {
        "domain": "scolarite",
        "professions": ["maitre-ecole"],
        "priority": "high",
        "primary_agent": "maitre-ecole",
        "model_tier": "medium",
        "title": "Relation école-famille",
    },
    "scol-orientation": {
        "domain": "scolarite",
        "professions": ["maitre-ecole"],
        "priority": "high",
        "primary_agent": "maitre-ecole",
        "model_tier": "high",
        "title": "Orientation et poursuite d'études",
    },
    "cult-politesse": {
        "domain": "culture",
        "professions": ["culture-fr"],
        "priority": "medium",
        "primary_agent": "culture-fr",
        "model_tier": "medium",
        "title": "Politesse et savoir-vivre",
    },
    "cult-vivre-ensemble": {
        "domain": "culture",
        "professions": ["culture-fr"],
        "priority": "medium",
        "primary_agent": "culture-fr",
        "model_tier": "medium",
        "title": "Vivre-ensemble",
    },
    "cult-laicite": {
        "domain": "culture",
        "professions": ["culture-fr"],
        "priority": "high",
        "primary_agent": "culture-fr",
        "model_tier": "medium",
        "title": "Laïcité à l'école",
    },
    "cult-medias-information": {
        "domain": "culture",
        "professions": ["culture-fr", "numerique-ia"],
        "priority": "high",
        "primary_agent": "culture-fr",
        "model_tier": "high",
        "title": "Médias et information",
    },
    "cult-patrimoine-local": {
        "domain": "culture",
        "professions": ["culture-fr"],
        "priority": "low",
        "primary_agent": "culture-fr",
        "model_tier": "low",
        "title": "Patrimoine et territoire",
    },
    "num-temps-ecran": {
        "domain": "numerique",
        "professions": ["numerique-ia"],
        "priority": "high",
        "primary_agent": "numerique-ia",
        "model_tier": "high",
        "title": "Temps d'écran",
    },
    "num-vie-privee": {
        "domain": "numerique",
        "professions": ["numerique-ia"],
        "priority": "high",
        "primary_agent": "numerique-ia",
        "model_tier": "high",
        "title": "Vie privée et données",
    },
    "num-cyber-securite": {
        "domain": "numerique",
        "professions": ["numerique-ia"],
        "priority": "high",
        "primary_agent": "numerique-ia",
        "model_tier": "high",
        "title": "Cybersécurité",
    },
    "num-esprit-critique": {
        "domain": "numerique",
        "professions": ["numerique-ia"],
        "priority": "high",
        "primary_agent": "numerique-ia",
        "model_tier": "high",
        "title": "Esprit critique face au numérique",
    },
    "num-ia-assistee": {
        "domain": "numerique",
        "professions": ["numerique-ia"],
        "priority": "high",
        "primary_agent": "numerique-ia",
        "model_tier": "high",
        "title": "Usage assisté de l'IA",
    },
    "num-citoyennete": {
        "domain": "numerique",
        "professions": ["numerique-ia"],
        "priority": "medium",
        "primary_agent": "numerique-ia",
        "model_tier": "medium",
        "title": "Citoyenneté numérique",
    },
    "par-support-parental": {
        "domain": "parents",
        "professions": ["pericultrice", "educateur"],
        "priority": "high",
        "primary_agent": "educateur",
        "model_tier": "medium",
        "title": "Soutien parental",
    },
    "par-equilibre-vie-pro": {
        "domain": "parents",
        "professions": ["educateur"],
        "priority": "medium",
        "primary_agent": "educateur",
        "model_tier": "medium",
        "title": "Équilibre vie pro / famille",
    },
    "par-fratrie": {
        "domain": "parents",
        "professions": ["educateur"],
        "priority": "medium",
        "primary_agent": "educateur",
        "model_tier": "medium",
        "title": "Fratrie et famille",
    },
    "sec-domestique": {
        "domain": "securite",
        "professions": ["educateur", "infirmiere"],
        "priority": "high",
        "primary_agent": "educateur",
        "model_tier": "medium",
        "title": "Sécurité domestique",
    },
}


def screen_level(months_max: int) -> str:
    if months_max <= 36:
        return "forbidden"
    if months_max <= 72:
        return "very_limited"
    if months_max <= 132:
        return "family_rules"
    if months_max <= 180:
        return "supervised"
    return "autonomous"


def specs_for_band(band_id: str, months_min: int, months_max: int) -> list[str]:
    base_infant = [
        "sante-alimentation",
        "sante-sommeil",
        "sante-vaccinations",
        "sante-croissance",
        "sante-hygiene",
        "dev-psychomoteur",
        "dev-langage",
        "se-attachement",
        "sante-signes-alerte",
        "par-support-parental",
        "num-temps-ecran",
    ]
    if months_max <= 12:
        return base_infant
    toddler = base_infant + [
        "se-limites",
        "dev-cognition-jeu",
        "sec-domestique",
        "dev-sensoriel",
    ]
    if months_max <= 36:
        return [s for s in toddler if s not in ("sante-vaccinations",) or months_min >= 12] + (
            ["sante-vaccinations"] if months_min >= 12 or months_max > 12 else []
        )

    specs: list[str] = [
        "sante-croissance",
        "sante-hygiene",
        "sante-activite-physique",
        "sante-signes-alerte",
        "dev-psychomoteur",
        "dev-langage",
        "dev-cognition-jeu",
        "se-emotions",
        "se-limites",
        "par-support-parental",
        "num-temps-ecran",
        "cult-politesse",
        "sec-domestique",
    ]
    if months_max <= 72:
        specs += ["scol-readiness", "se-confiance-soi", "dev-sensoriel"]
    if months_min >= 60:
        specs += ["sante-dents"]
    if months_min >= 72:
        specs += [
            "scol-programme-cycle",
            "scol-relation-ecole",
            "scol-devoirs",
            "cult-vivre-ensemble",
            "num-esprit-critique",
        ]
    if months_min >= 108:
        specs += ["se-relations-pairs", "num-vie-privee", "num-cyber-securite"]
    if months_min >= 132:
        specs += [
            "cult-laicite",
            "cult-medias-information",
            "num-ia-assistee",
            "par-equilibre-vie-pro",
        ]
    if months_min >= 168:
        specs += ["scol-orientation", "num-citoyennete", "cult-patrimoine-local"]
    if months_min >= 180:
        specs += ["par-fratrie"]

    # dédupliquer en gardant l'ordre
    seen: set[str] = set()
    out: list[str] = []
    for s in specs:
        if s not in seen and s in SPEC_META:
            seen.add(s)
            out.append(s)
    return out


def yaml_quote(s: str) -> str:
    return '"' + s.replace('"', '\\"') + '"'


def generate_spec(
    spec_id: str,
    band_id: str,
    label: str,
    months_min: int,
    months_max: int,
) -> str:
    meta = SPEC_META[spec_id]
    title = meta["title"]
    screens = screen_level(months_max)
    profs = meta["professions"]
    must_escalate = (
        [
            "Symptômes inquiétants décrits par les parents",
            "Détresse majeure ou idées de nuire",
        ]
        if meta["domain"] == "sante"
        else ["Situation de danger pour l'enfant", "Harcèlement grave"]
    )
    red_flags = (
        [
            {"symptom": "Détresse respiratoire ou perte de connaissance", "action": "Appeler le 15"},
            {"symptom": "Fièvre élevée prolongée chez le jeune enfant", "action": "Consulter en urgence"},
        ]
        if meta["domain"] == "sante"
        else []
    )
    if meta["domain"] == "numerique" and months_max >= 132:
        red_flags.append(
            {"symptom": "Cyberharcèlement ou contenu choquant", "action": "3018, 119 si danger"}
        )

    prof_yaml = "[" + ", ".join(profs) + "]"
    objectives = [
        f"Accompagner {title.lower()} à l'âge {label}",
        "Respecter le cadre culturel et réglementaire français",
        "Adapter les conseils à l'ère de l'IA (co-régulation)",
    ]
    milestones = [
        {
            "id": f"{spec_id}-jalon-1",
            "description": f"Repères typiques pour {label} — voir PMI / EN / pédiatre",
            "typical": True,
        }
    ]
    activities = [
        {
            "id": f"{spec_id}-activite-1",
            "duration_min": 15,
            "materials": ["temps calme", "adulte disponible"],
            "adult_role": f"Pratiquer une activité adaptée à {title.lower()}",
        }
    ]

    lines = [
        "---",
        f"id: {spec_id}",
        'version: "1.0.0"',
        f"age_band: {yaml_quote(band_id)}",
        f"age_months: {{ min: {months_min}, max: {months_max} }}",
        f"domain: {meta['domain']}",
        f"professions: {prof_yaml}",
        f"priority: {meta['priority']}",
        "child_birth_year: 2026",
        "",
        "objectives:",
    ]
    for o in objectives:
        lines.append(f"  - {yaml_quote(o)}")
    lines.append("milestones:")
    for m in milestones:
        lines.append(f"  - id: {m['id']}")
        lines.append(f"    description: {yaml_quote(m['description'])}")
        lines.append(f"    typical: {str(m['typical']).lower()}")
    lines.append("activities:")
    for a in activities:
        lines.append(f"  - id: {a['id']}")
        if a.get("duration_min"):
            lines.append(f"    duration_min: {a['duration_min']}")
        lines.append("    materials:")
        for mat in a["materials"]:
            lines.append(f"      - {yaml_quote(mat)}")
        lines.append(f"    adult_role: {yaml_quote(a['adult_role'])}")
    lines += [
        "french_context:",
        "  institutions: [PMI, Education nationale, pediatre, CAF]",
        '  norms: ["Cadre français des 1000 premiers jours", "Laïcité à l\'école", "RGPD mineurs"]',
        f"  vocabulary: [{yaml_quote(label)}]",
        "",
        "digital_ai:",
        f"  screens: {screens}",
        f"  ai_assistant_role: {yaml_quote(f'Conseiller les parents sur {title.lower()} ; pas de diagnostic')}",
        '  data_privacy: "Minimiser les données ; consentement parental"',
        "",
        "ai_assistant:",
        "  tone: [bienveillant, factuel, non culpabilisant]",
        "  may_suggest:",
        f"    - {yaml_quote(f'Activités adaptées à {label}')}",
        "    - \"Consulter PMI, école ou pédiatre selon le sujet\"",
        "  must_escalate:",
    ]
    for e in must_escalate:
        lines.append(f"    - {yaml_quote(e)}")
    lines.append("  must_not:")
    lines.append('    - "Remplacer un professionnel"')
    lines.append('    - "Diagnostic médical à distance"')
    lines.append("  sample_parent_questions:")
    lines.append(f'    - {yaml_quote(f"Question courante sur {title.lower()} à {label}")}')
    lines.append("red_flags:")
    if red_flags:
        for rf in red_flags:
            lines.append(f"  - symptom: {yaml_quote(rf['symptom'])}")
            lines.append(f"    action: {yaml_quote(rf['action'])}")
    else:
        lines.append("  []")
    lines += [
        "sources:",
        "  - label: \"HAS / Éducation nationale / CNIL\"",
        "    type: official",
        "    url: \"https://www.has-sante.fr\"",
        "",
        "routing:",
        f"  primary_agent: {meta['primary_agent']}",
        f"  secondary_agents: [{profs[1] if len(profs) > 1 else 'educateur'}]",
        f"  model_tier: {meta['model_tier']}",
        "---",
        "",
        f"# {title} — {label}",
        "",
        "## Ce qu'il faut savoir",
        "",
        f"À **{label}**, cette compétence s'inscrit dans le développement d'un enfant né en **2026**, ",
        f"dans le contexte **français** (PMI, école, repères officiels). ",
        f"Voir aussi [`numerique-ia/progression-0-18.md`](../../numerique-ia/progression-0-18.md) pour les écrans et l'IA.",
        "",
        "## Ce que les parents font concrètement",
        "",
        f"1. Observer les repères de **{title.lower()}** pour l'âge.",
        "2. Adapter selon le tempérament de l'enfant (pas de comparaison culpabilisante).",
        "3. En cas de doute médical : contacter le **pédiatre** ou le **15** si urgence.",
        "4. Utiliser l'assistant IA comme **soutien**, pas comme substitut aux professionnels.",
        "",
        "## Ce que l'assistant IA peut dire / ne pas dire",
        "",
        "**Peut** : proposer des activités, citer cette spec, orienter vers les services français.",
        "",
        "**Ne doit pas** : diagnostiquer, culpabiliser, encourager un usage d'écran non adapté à l'âge.",
        "",
    ]
    return "\n".join(lines)


def load_bands() -> list[dict]:
    import yaml

    with open(ROOT / "schema" / "age-bands.yaml") as f:
        data = yaml.safe_load(f)
    return data["bands"]


def band_readme(band_id: str, label: str, spec_ids: list[str]) -> str:
    rows = "\n".join(
        f"| {sid} | {SPEC_META[sid]['domain']} | {SPEC_META[sid]['priority']} |"
        for sid in spec_ids
    )
    return f"""# Tranche {label}

**Bande** : `{band_id}` — enfant né en 2026.

## Specs

| Spec | Domaine | Priorité |
|------|---------|----------|
{rows}
"""


def main() -> None:
    try:
        import yaml
    except ImportError:
        raise SystemExit("pip install pyyaml") from None

    bands = load_bands()
    skip_manual = {("000-0-1-mois", "sante-sommeil"), ("000-0-1-mois", "se-attachement")}
    count = 0

    for band in bands:
        band_id = band["id"]
        label = band["label"]
        months_min = band["months"]["min"]
        months_max = band["months"]["max"]
        band_dir = AGES / band_id
        band_dir.mkdir(parents=True, exist_ok=True)

        spec_ids = specs_for_band(band_id, months_min, months_max)
        for spec_id in spec_ids:
            if (band_id, spec_id) in skip_manual:
                continue
            path = band_dir / f"{spec_id}.yaml.md"
            path.write_text(
                generate_spec(spec_id, band_id, label, months_min, months_max),
                encoding="utf-8",
            )
            count += 1

        readme_path = band_dir / "README.md"
        if band_id != "000-0-1-mois":
            readme_path.write_text(band_readme(band_id, label, spec_ids), encoding="utf-8")

    print(f"Generated {count} spec files across {len(bands)} age bands.")


if __name__ == "__main__":
    main()
