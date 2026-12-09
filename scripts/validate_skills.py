#!/usr/bin/env python3
"""Validate every skill and (re)generate catalog.json.

Usage:
    python scripts/validate_skills.py                  # validate
    python scripts/validate_skills.py --catalog        # validate and rewrite catalog.json
    python scripts/validate_skills.py --check-catalog  # fail if catalog.json is stale

Checks, per skill:
  * frontmatter present and parseable, required fields set
  * `name` matches the folder, kebab-case, unique per language
  * `language` matches the parent folder (skills/<language>/<name>)
  * semver `version`, valid `priority` for the language
  * required sections present (localized headings)
  * every `references/…`, `examples/…` or `templates/…` file cited exists
  * `translation` points to an existing skill in the other language, and back

Standard library only.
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
REPOSITORY = "cliquixcode/grok-marketing-skills"

LANGUAGES: dict[str, dict] = {
    "pt-BR": {
        "sections": ("Quando usar", "Entradas", "Processo", "Formato de saída", "Regras", "Checklist de qualidade"),
        "priorities": ("alta", "media", "baixa"),
    },
    "en": {
        "sections": ("When to use", "Inputs", "Process", "Output format", "Rules", "Quality checklist"),
        "priorities": ("high", "medium", "low"),
    },
}
PRIORITY_RANK = {"alta": 0, "high": 0, "media": 1, "medium": 1, "baixa": 2, "low": 2}
REQUIRED_FIELDS = (
    "name", "description", "version", "language", "category",
    "priority", "tags", "compatible", "translation", "metadata",
)
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
FILE_REF_RE = re.compile(r"`((?:references|examples|templates)/[^`]+\.md)`")
HEADING_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
MAX_DESCRIPTION = 300


@dataclass
class Skill:
    path: Path
    language: str
    meta: dict = field(default_factory=dict)
    body: str = ""
    errors: list[str] = field(default_factory=list)

    @property
    def id(self) -> str:
        return f"{self.language}/{self.path.name}"


# --------------------------------------------------------------- parsing ---

def _scalar(raw: str):
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        return [item.strip().strip("'\"") for item in raw[1:-1].split(",") if item.strip()]
    return raw.strip('"').strip("'")


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Parse the YAML subset used by the skills: scalars, flow lists and one level of nested maps."""
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with a '---' frontmatter block")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("frontmatter is not closed with '---'")
    meta: dict = {}
    parent: str | None = None
    for line_no, line in enumerate(text[4:end].splitlines(), start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"frontmatter line {line_no} is invalid: {line!r}")
        key, value = line.split(":", 1)
        if line.startswith((" ", "\t")):
            if parent is None:
                raise ValueError(f"frontmatter line {line_no} is indented without a parent key")
            meta[parent][key.strip()] = _scalar(value)
            continue
        key = key.strip()
        if value.strip() == "":
            meta[key], parent = {}, key
        else:
            meta[key], parent = _scalar(value), None
    return meta, text[end + 4 :].lstrip("\n")


def load_skills() -> list[Skill]:
    skills: list[Skill] = []
    for lang_dir in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        if lang_dir.name not in LANGUAGES:
            skills.append(Skill(lang_dir, lang_dir.name, errors=[f"{lang_dir.name}: unknown language folder"]))
            continue
        for skill_dir in sorted(p for p in lang_dir.iterdir() if p.is_dir()):
            skill = Skill(skill_dir, lang_dir.name)
            skill_file = skill_dir / "SKILL.md"
            if not skill_file.is_file():
                skill.errors.append(f"{skill.id}: SKILL.md not found")
            else:
                try:
                    skill.meta, skill.body = parse_frontmatter(skill_file.read_text(encoding="utf-8"))
                except ValueError as exc:
                    skill.errors.append(f"{skill.id}: {exc}")
            skills.append(skill)
    return skills


# ------------------------------------------------------------ validation ---

def validate_skill(skill: Skill) -> None:
    if skill.errors:
        return
    meta, sid, rules = skill.meta, skill.id, LANGUAGES[skill.language]
    for key in REQUIRED_FIELDS:
        if key not in meta or meta[key] in ("", [], {}):
            skill.errors.append(f"{sid}: missing required field '{key}'")
    if meta.get("name") != skill.path.name:
        skill.errors.append(f"{sid}: 'name' ({meta.get('name')}) must match the folder name")
    if not NAME_RE.match(skill.path.name):
        skill.errors.append(f"{sid}: folder name must be kebab-case")
    if meta.get("language") != skill.language:
        skill.errors.append(f"{sid}: 'language' ({meta.get('language')}) must match the parent folder")
    if meta.get("version") and not SEMVER_RE.match(str(meta["version"])):
        skill.errors.append(f"{sid}: 'version' must be semver (e.g. 1.0.0)")
    if meta.get("priority") and meta["priority"] not in rules["priorities"]:
        skill.errors.append(f"{sid}: 'priority' must be one of {list(rules['priorities'])}")
    if len(str(meta.get("description", ""))) > MAX_DESCRIPTION:
        skill.errors.append(f"{sid}: 'description' exceeds {MAX_DESCRIPTION} characters")
    for key in ("tags", "compatible"):
        if key in meta and not isinstance(meta[key], list):
            skill.errors.append(f"{sid}: '{key}' must be a flow list like [a, b]")
    if isinstance(meta.get("metadata"), dict):
        for key in ("author", "short-description"):
            if not meta["metadata"].get(key):
                skill.errors.append(f"{sid}: 'metadata.{key}' is required")
    headings = set(HEADING_RE.findall(skill.body))
    for section in rules["sections"]:
        if section not in headings:
            skill.errors.append(f"{sid}: missing section '## {section}'")
    for ref in FILE_REF_RE.findall(skill.body):
        if not (skill.path / ref).is_file():
            skill.errors.append(f"{sid}: referenced file does not exist: {ref}")


def validate_translations(skills: list[Skill]) -> list[str]:
    errors: list[str] = []
    index = {(s.language, s.meta.get("name")): s for s in skills if not s.errors}
    for skill in index.values():
        others = [lang for lang in LANGUAGES if lang != skill.language]
        target = skill.meta.get("translation")
        matches = [index[(lang, target)] for lang in others if (lang, target) in index]
        if not matches:
            errors.append(f"{skill.id}: translation '{target}' not found in {others}")
            continue
        for match in matches:
            if match.meta.get("translation") != skill.meta["name"]:
                errors.append(f"{skill.id}: translation is not reciprocal with {match.id}")
    return errors


# --------------------------------------------------------------- catalog ---

def build_catalog(skills: list[Skill]) -> dict:
    ordered = sorted(
        skills,
        key=lambda s: (s.language != "pt-BR", PRIORITY_RANK.get(s.meta["priority"], 9), s.meta["name"]),
    )
    return {
        "schema": 2,
        "repository": REPOSITORY,
        "languages": list(LANGUAGES),
        "skills": [
            {
                "id": s.id,
                "name": s.meta["name"],
                "language": s.language,
                "description": s.meta["description"],
                "version": s.meta["version"],
                "category": s.meta["category"],
                "priority": s.meta["priority"],
                "tags": s.meta["tags"],
                "compatible": s.meta["compatible"],
                "translation": s.meta["translation"],
                "path": f"skills/{s.id}/SKILL.md",
                "files": sorted(
                    p.relative_to(s.path).as_posix() for p in s.path.rglob("*.md") if p.name != "SKILL.md"
                ),
            }
            for s in ordered
        ],
    }


def render_catalog(skills: list[Skill]) -> str:
    return json.dumps(build_catalog(skills), ensure_ascii=False, indent=2) + "\n"


def run() -> tuple[list[Skill], list[str]]:
    skills = load_skills()
    for skill in skills:
        validate_skill(skill)
    errors = [e for s in skills for e in s.errors]
    if not errors:
        errors += validate_translations(skills)
    return skills, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--catalog", action="store_true", help="rewrite catalog.json")
    parser.add_argument("--check-catalog", action="store_true", help="fail if catalog.json is stale")
    args = parser.parse_args()

    skills, errors = run()
    if errors:
        print(f"✗ {len(errors)} problem(s) found:")
        for error in errors:
            print(f"  - {error}")
        return 1
    per_lang = ", ".join(f"{lang}: {sum(s.language == lang for s in skills)}" for lang in LANGUAGES)
    print(f"✓ {len(skills)} valid skills ({per_lang})")

    catalog = render_catalog(skills)
    if args.catalog:
        CATALOG_PATH.write_text(catalog, encoding="utf-8")
        print("✓ catalog.json written")
    if args.check_catalog:
        current = CATALOG_PATH.read_text(encoding="utf-8") if CATALOG_PATH.exists() else ""
        if current != catalog:
            print("✗ catalog.json is stale. Run: python scripts/validate_skills.py --catalog")
            return 1
        print("✓ catalog.json is up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
