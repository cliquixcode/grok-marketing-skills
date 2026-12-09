#!/usr/bin/env python3
"""Grok Bot — run the skills in this repository through the Grok API (xAI).

Works as a CLI and as a library inside your own bot (Telegram, WhatsApp,
Discord, n8n, a custom backend, ...).

Examples:
    grok-marketing --list
    grok-marketing --lang en --skill anti-slop-carousel --file draft.txt
    grok-marketing --auto "30s script to sell meal-prep boxes"
    grok-marketing --lang pt-BR --skill copy-master-blaster --interactive
    grok-marketing --skill persuasive-script-5 --dry-run "topic: freelancers"

Environment (or bot/.env):
    XAI_API_KEY        API key (required, except with --dry-run / --list)
    GROK_MODEL         model id (default: grok-4.7 — check docs.x.ai for the current list)
    XAI_BASE_URL       default: https://api.x.ai/v1
    GROK_SKILLS_LANG   default skill language: pt-BR or en (default: pt-BR)

Standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

__version__ = "2.0.0"

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "catalog.json"
ENV_PATH = ROOT / "bot" / ".env"

DEFAULT_MODEL = "grok-4.7"
DEFAULT_BASE_URL = "https://api.x.ai/v1"
DEFAULT_LANG = "pt-BR"
TIMEOUT_SECONDS = 180

BASE_SYSTEM = {
    "pt-BR": (
        "Você é o Grok Bot de marketing da cliquixcode. Responda sempre em português do Brasil. "
        "Siga à risca a skill abaixo: processo, formato de saída, regras e checklist. "
        "Nunca invente dados, depoimentos, estudos ou credenciais; use placeholders quando faltar informação. "
        "Se faltar uma entrada obrigatória, faça a suposição mais razoável e declare-a em uma linha no início."
    ),
    "en": (
        "You are the cliquixcode marketing Grok Bot. Always answer in English unless the skill says otherwise. "
        "Follow the skill below exactly: process, output format, rules and checklist. "
        "Never invent data, testimonials, studies or credentials; use placeholders when information is missing. "
        "If a required input is missing, make the most reasonable assumption and state it in one line at the top."
    ),
}


class SkillNotFound(LookupError):
    pass


# --------------------------------------------------------------- config ---

def load_env_file(path: Path = ENV_PATH) -> None:
    """Load KEY=VALUE pairs from bot/.env without overriding variables already set."""
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def default_lang() -> str:
    return os.environ.get("GROK_SKILLS_LANG", DEFAULT_LANG)


# --------------------------------------------------------------- catalog ---

def load_catalog(lang: str | None = None) -> list[dict]:
    if not CATALOG_PATH.is_file():
        raise FileNotFoundError("catalog.json not found. Run: python scripts/validate_skills.py --catalog")
    skills = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))["skills"]
    return [s for s in skills if lang is None or s["language"] == lang]


def get_skill(name: str, lang: str | None = None) -> dict:
    """Find a skill by name. Names are unique per language; `lang` breaks ties for shared names."""
    lang = lang or default_lang()
    matches = [s for s in load_catalog() if s["name"] == name]
    if not matches:
        available = ", ".join(sorted({s["name"] for s in load_catalog()}))
        raise SkillNotFound(f"Skill '{name}' does not exist. Available: {available}")
    for skill in matches:
        if skill["language"] == lang:
            return skill
    return matches[0]


def strip_frontmatter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            return text[end + 4 :].lstrip("\n")
    return text


def build_system_prompt(skill: dict, with_references: bool = True) -> str:
    """Base instructions + SKILL.md body + supporting files."""
    skill_dir = ROOT / Path(skill["path"]).parent
    body = strip_frontmatter((ROOT / skill["path"]).read_text(encoding="utf-8"))
    parts = [BASE_SYSTEM.get(skill["language"], BASE_SYSTEM["en"]), "", "=== SKILL ===", body]
    if with_references:
        for rel in skill.get("files", []):
            parts += ["", f"=== FILE: {rel} ===", (skill_dir / rel).read_text(encoding="utf-8")]
    return "\n".join(parts)


# ---------------------------------------------------------------- router ---

_WORD_RE = re.compile(r"[a-z0-9]+")


def _tokens(text: str) -> set[str]:
    plain = unicodedata.normalize("NFKD", text.lower()).encode("ascii", "ignore").decode("ascii")
    # naive singularization so "hooks" matches "hook" and "ganchos" matches "gancho"
    return {w[:-1] if len(w) > 3 and w.endswith("s") else w for w in _WORD_RE.findall(plain)}


def route(brief: str, lang: str | None = None) -> dict:
    """Pick the most likely skill for a free-form request (keyword scoring)."""
    words = _tokens(brief)
    best, best_score = None, -1.0
    for skill in load_catalog(lang or default_lang()):
        keys = _tokens(skill["name"].replace("-", " ") + " " + " ".join(skill["tags"]).replace("-", " "))
        desc = _tokens(skill["description"])
        score = 3 * len(words & keys) + len(words & desc) + (0.5 if skill["priority"] in ("alta", "high") else 0)
        if score > best_score:
            best, best_score = skill, score
    return best


# ------------------------------------------------------------------- API ---

def chat(messages: list[dict], model: str | None = None, temperature: float = 0.7) -> str:
    api_key = os.environ.get("XAI_API_KEY")
    if not api_key:
        raise RuntimeError("XAI_API_KEY is not set (create bot/.env from bot/.env.example).")
    base_url = os.environ.get("XAI_BASE_URL", DEFAULT_BASE_URL).rstrip("/")
    payload = {
        "model": model or os.environ.get("GROK_MODEL", DEFAULT_MODEL),
        "messages": messages,
        "temperature": temperature,
    }
    request = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"API error {exc.code}: {exc.read().decode('utf-8', errors='replace')}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Connection failed: {exc.reason}") from exc
    return data["choices"][0]["message"]["content"]


def run_skill(name: str, brief: str, lang: str | None = None, with_references: bool = True,
              model: str | None = None) -> str:
    """Library entry point: skill name + briefing in, model answer out."""
    skill = get_skill(name, lang)
    messages = [
        {"role": "system", "content": build_system_prompt(skill, with_references)},
        {"role": "user", "content": brief},
    ]
    return chat(messages, model=model)


# ------------------------------------------------------------------- CLI ---

def _read_brief(args: argparse.Namespace) -> str:
    if args.file:
        return Path(args.file).read_text(encoding="utf-8")
    if args.brief:
        return " ".join(args.brief)
    if not sys.stdin.isatty():
        return sys.stdin.read()
    return ""


def _interactive(skill: dict, with_references: bool, model: str | None) -> None:
    messages = [{"role": "system", "content": build_system_prompt(skill, with_references)}]
    print(f"Grok Bot · {skill['id']}  (Ctrl+C or 'exit' to quit)\n")
    while True:
        try:
            user = input("you › ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if user.lower() in {"exit", "quit", "sair"}:
            return
        if not user:
            continue
        messages.append({"role": "user", "content": user})
        answer = chat(messages, model=model)
        messages.append({"role": "assistant", "content": answer})
        print(f"\ngrok › {answer}\n")


def main(argv: list[str] | None = None) -> int:
    load_env_file()
    parser = argparse.ArgumentParser(prog="grok-marketing", description="Grok Bot — marketing skills via the Grok API")
    parser.add_argument("brief", nargs="*", help="briefing / request (or use --file / stdin)")
    parser.add_argument("--list", action="store_true", help="list available skills")
    parser.add_argument("--lang", choices=["pt-BR", "en"], help="skill language (default: GROK_SKILLS_LANG or pt-BR)")
    parser.add_argument("--skill", help="skill name")
    parser.add_argument("--auto", action="store_true", help="pick the skill automatically from the briefing")
    parser.add_argument("--file", help="read the briefing from a file")
    parser.add_argument("--interactive", action="store_true", help="chat mode with the skill loaded")
    parser.add_argument("--no-references", action="store_true", help="do not attach supporting files")
    parser.add_argument("--model", help="override GROK_MODEL")
    parser.add_argument("--dry-run", action="store_true", help="show the resolved skill and prompt size; no API call")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args(argv)
    lang = args.lang or default_lang()

    try:
        if args.list:
            for s in load_catalog(lang):
                print(f"{s['name']:<32} [{s['priority']}] {s['description']}")
            return 0

        brief = _read_brief(args)
        if args.skill:
            skill = get_skill(args.skill, lang)
        elif args.auto and brief:
            skill = route(brief, lang)
            print(f"→ skill: {skill['id']}", file=sys.stderr)
        else:
            parser.error("pass --skill NAME, or --auto with a briefing")

        with_refs = not args.no_references
        if args.dry_run:
            system = build_system_prompt(skill, with_refs)
            print(f"skill: {skill['id']}\nmodel: {args.model or os.environ.get('GROK_MODEL', DEFAULT_MODEL)}")
            print(f"system prompt: {len(system)} chars\nbriefing: {brief[:200]!r}")
            return 0
        if args.interactive:
            _interactive(skill, with_refs, args.model)
            return 0
        if not brief:
            parser.error("empty briefing")
        print(run_skill(skill["name"], brief, skill["language"], with_refs, args.model))
        return 0
    except (SkillNotFound, FileNotFoundError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
