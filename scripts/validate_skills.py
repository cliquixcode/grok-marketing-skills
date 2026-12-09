#!/usr/bin/env python3
"""Valida a estrutura das skills e gera o catalog.json.

Uso:
    python scripts/validate_skills.py            # valida
    python scripts/validate_skills.py --catalog  # valida e regrava catalog.json
    python scripts/validate_skills.py --check-catalog  # falha se catalog.json estiver desatualizado

Sem dependências externas (somente biblioteca padrão).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
CATALOG_PATH = ROOT / "catalog.json"

REQUIRED_FIELDS = ("name", "description", "version", "language", "category", "priority", "tags", "compatible")
REQUIRED_SECTIONS = (
    "Quando usar",
    "Entradas",
    "Processo",
    "Formato de saída",
    "Regras",
    "Checklist de qualidade",
)
ALLOWED_PRIORITIES = {"alta", "media", "baixa"}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
LINK_RE = re.compile(r"`((?:references|examples|templates)/[^`]+\.md)`")
MAX_DESCRIPTION = 300


@dataclass
class Skill:
    path: Path
    meta: dict
    body: str
    errors: list[str] = field(default_factory=list)


def parse_value(raw: str):
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        return [item.strip() for item in raw[1:-1].split(",") if item.strip()]
    return raw.strip('"').strip("'")


def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md precisa começar com frontmatter '---'")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("frontmatter sem fechamento '---'")
    meta: dict = {}
    for line_no, line in enumerate(text[4:end].splitlines(), start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"linha {line_no} do frontmatter inválida: {line!r}")
        key, value = line.split(":", 1)
        meta[key.strip()] = parse_value(value)
    body = text[end + 4 :].lstrip("\n")
    return meta, body


def load_skill(skill_dir: Path) -> Skill:
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return Skill(skill_dir, {}, "", [f"{skill_dir.name}: SKILL.md não encontrado"])
    try:
        meta, body = parse_frontmatter(skill_file.read_text(encoding="utf-8"))
    except ValueError as exc:
        return Skill(skill_dir, {}, "", [f"{skill_dir.name}: {exc}"])
    return Skill(skill_dir, meta, body)


def validate(skill: Skill) -> None:
    name = skill.path.name
    meta = skill.meta
    if skill.errors:
        return
    for key in REQUIRED_FIELDS:
        if key not in meta or meta[key] in ("", []):
            skill.errors.append(f"{name}: campo obrigatório ausente: {key}")
    if meta.get("name") != name:
        skill.errors.append(f"{name}: 'name' ({meta.get('name')}) deve ser igual ao nome da pasta")
    if not NAME_RE.match(name):
        skill.errors.append(f"{name}: nome da pasta deve ser kebab-case")
    if meta.get("version") and not SEMVER_RE.match(str(meta["version"])):
        skill.errors.append(f"{name}: 'version' deve seguir semver (ex.: 1.0.0)")
    if meta.get("priority") and meta["priority"] not in ALLOWED_PRIORITIES:
        skill.errors.append(f"{name}: 'priority' deve ser um de {sorted(ALLOWED_PRIORITIES)}")
    if len(str(meta.get("description", ""))) > MAX_DESCRIPTION:
        skill.errors.append(f"{name}: 'description' passa de {MAX_DESCRIPTION} caracteres")
    for key in ("tags", "compatible"):
        if key in meta and not isinstance(meta[key], list):
            skill.errors.append(f"{name}: '{key}' deve ser uma lista [a, b]")
    headings = {h.strip() for h in re.findall(r"^##\s+(.+)$", skill.body, flags=re.MULTILINE)}
    for section in REQUIRED_SECTIONS:
        if section not in headings:
            skill.errors.append(f"{name}: seção obrigatória ausente: '## {section}'")
    for ref in LINK_RE.findall(skill.body):
        if not (skill.path / ref).is_file():
            skill.errors.append(f"{name}: arquivo referenciado não existe: {ref}")


def build_catalog(skills: list[Skill]) -> dict:
    items = []
    for s in sorted(skills, key=lambda s: (s.meta["priority"] != "alta", s.meta["name"])):
        extra = sorted(
            str(p.relative_to(s.path)).replace("\\", "/")
            for p in s.path.rglob("*.md")
            if p.name != "SKILL.md"
        )
        items.append(
            {
                "name": s.meta["name"],
                "description": s.meta["description"],
                "version": s.meta["version"],
                "category": s.meta["category"],
                "priority": s.meta["priority"],
                "tags": s.meta["tags"],
                "compatible": s.meta["compatible"],
                "path": f"skills/{s.meta['name']}/SKILL.md",
                "files": extra,
            }
        )
    return {"schema": 1, "repository": "cliquixcode/grok-marketing-skills", "skills": items}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--catalog", action="store_true", help="regrava catalog.json")
    parser.add_argument("--check-catalog", action="store_true", help="falha se catalog.json estiver desatualizado")
    args = parser.parse_args()

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    skills = [load_skill(d) for d in skill_dirs]
    for s in skills:
        validate(s)

    errors = [e for s in skills for e in s.errors]
    if errors:
        print(f"✗ {len(errors)} problema(s) encontrado(s):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"✓ {len(skills)} skills válidas")

    catalog = json.dumps(build_catalog(skills), ensure_ascii=False, indent=2) + "\n"
    if args.catalog:
        CATALOG_PATH.write_text(catalog, encoding="utf-8")
        print(f"✓ catalog.json atualizado")
    if args.check_catalog:
        current = CATALOG_PATH.read_text(encoding="utf-8") if CATALOG_PATH.exists() else ""
        if current != catalog:
            print("✗ catalog.json desatualizado. Rode: python scripts/validate_skills.py --catalog")
            return 1
        print("✓ catalog.json em dia")
    return 0


if __name__ == "__main__":
    sys.exit(main())
