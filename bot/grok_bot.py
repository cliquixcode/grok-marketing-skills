#!/usr/bin/env python3
"""Grok Bot — executa as skills deste repositório via API do Grok (xAI).

Funciona como CLI e como biblioteca para o seu próprio bot (Telegram, WhatsApp,
Discord, n8n, backend próprio etc.).

Exemplos:
    python bot/grok_bot.py --list
    python bot/grok_bot.py --skill anti-slop-carrossel --file rascunho.txt
    python bot/grok_bot.py --auto "roteiro de 30s para vender marmita fit"
    python bot/grok_bot.py --skill copy-master-blaster --interactive
    python bot/grok_bot.py --skill roteiro-persuasivo-5 --dry-run "tema: MEI"

Variáveis de ambiente:
    XAI_API_KEY    chave da API (obrigatória, exceto em --dry-run)
    GROK_MODEL     modelo (padrão: grok-4.7 — confira a lista atual em docs.x.ai)
    XAI_BASE_URL   padrão: https://api.x.ai/v1

Sem dependências externas (somente biblioteca padrão).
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

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "catalog.json"

DEFAULT_MODEL = "grok-4.7"
DEFAULT_BASE_URL = "https://api.x.ai/v1"
TIMEOUT_SECONDS = 180

BASE_SYSTEM = (
    "Você é o Grok Bot de marketing da cliquixcode. Responda sempre em português do Brasil. "
    "Siga à risca a skill abaixo: processo, formato de saída, regras e checklist. "
    "Nunca invente dados, depoimentos, estudos ou credenciais; use placeholders quando faltar informação. "
    "Se faltar uma entrada obrigatória, faça a suposição mais razoável e declare-a em uma linha no início."
)


# ---------------------------------------------------------------- catálogo ---

def load_env_file(path: Path = ROOT / "bot" / ".env") -> None:
    """Carrega bot/.env (KEY=VALUE) sem sobrescrever variáveis já definidas."""
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def load_catalog() -> list[dict]:
    if not CATALOG_PATH.is_file():
        sys.exit("catalog.json não encontrado. Rode: python scripts/validate_skills.py --catalog")
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))["skills"]


def get_skill(name: str) -> dict:
    for skill in load_catalog():
        if skill["name"] == name:
            return skill
    names = ", ".join(s["name"] for s in load_catalog())
    sys.exit(f"Skill '{name}' não existe. Disponíveis: {names}")


def strip_frontmatter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            return text[end + 4 :].lstrip("\n")
    return text


def build_system_prompt(skill: dict, with_references: bool = True) -> str:
    """Monta o prompt de sistema: instruções base + SKILL.md + arquivos de apoio."""
    skill_dir = ROOT / Path(skill["path"]).parent
    parts = [BASE_SYSTEM, "", "=== SKILL ===", strip_frontmatter((ROOT / skill["path"]).read_text(encoding="utf-8"))]
    if with_references:
        for rel in skill.get("files", []):
            content = (skill_dir / rel).read_text(encoding="utf-8")
            parts += ["", f"=== ARQUIVO DE APOIO: {rel} ===", content]
    return "\n".join(parts)


# --------------------------------------------------------------- roteador ---

_WORD_RE = re.compile(r"[a-z0-9]+")


def _normalize(word: str) -> str:
    """Remove plural simples para casar 'ganchos' com 'gancho', 'anuncios' com 'anuncio'."""
    return word[:-1] if len(word) > 3 and word.endswith("s") else word


def _tokens(text: str) -> set[str]:
    plain = unicodedata.normalize("NFKD", text.lower()).encode("ascii", "ignore").decode("ascii")
    return {_normalize(w) for w in _WORD_RE.findall(plain)}


def route(brief: str) -> dict:
    """Escolhe a skill mais provável para um pedido livre (roteamento por palavras-chave)."""
    words = _tokens(brief)
    best, best_score = None, -1.0
    for skill in load_catalog():
        keys = _tokens(" ".join([skill["name"].replace("-", " "), " ".join(skill["tags"]).replace("-", " ")]))
        desc = _tokens(skill["description"])
        score = 3 * len(words & keys) + len(words & desc) + (0.5 if skill["priority"] == "alta" else 0)
        if score > best_score:
            best, best_score = skill, score
    return best


# ------------------------------------------------------------------ API ---

def chat(messages: list[dict], model: str | None = None, temperature: float = 0.7) -> str:
    api_key = os.environ.get("XAI_API_KEY")
    if not api_key:
        sys.exit("Defina XAI_API_KEY (ou crie bot/.env a partir de bot/.env.example).")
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
        detail = exc.read().decode("utf-8", errors="replace")
        sys.exit(f"Erro da API ({exc.code}): {detail}")
    except urllib.error.URLError as exc:
        sys.exit(f"Falha de conexão: {exc.reason}")
    return data["choices"][0]["message"]["content"]


def run_skill(name: str, brief: str, with_references: bool = True, model: str | None = None) -> str:
    """Função principal para integrar em outro bot: recebe o nome da skill e o briefing, devolve a resposta."""
    skill = get_skill(name)
    messages = [
        {"role": "system", "content": build_system_prompt(skill, with_references)},
        {"role": "user", "content": brief},
    ]
    return chat(messages, model=model)


# ------------------------------------------------------------------ CLI ---

def read_brief(args: argparse.Namespace) -> str:
    if args.file:
        return Path(args.file).read_text(encoding="utf-8")
    if args.brief:
        return " ".join(args.brief)
    if not sys.stdin.isatty():
        return sys.stdin.read()
    return ""


def interactive(skill: dict, with_references: bool, model: str | None) -> None:
    messages = [{"role": "system", "content": build_system_prompt(skill, with_references)}]
    print(f"Grok Bot · skill: {skill['name']}  (Ctrl+C ou 'sair' para encerrar)\n")
    while True:
        try:
            user = input("você › ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if user.lower() in {"sair", "exit", "quit"}:
            return
        if not user:
            continue
        messages.append({"role": "user", "content": user})
        answer = chat(messages, model=model)
        messages.append({"role": "assistant", "content": answer})
        print(f"\ngrok › {answer}\n")


def main() -> None:
    load_env_file()
    parser = argparse.ArgumentParser(description="Grok Bot — skills de marketing via API do Grok")
    parser.add_argument("brief", nargs="*", help="briefing/pedido (ou use --file / stdin)")
    parser.add_argument("--list", action="store_true", help="lista as skills disponíveis")
    parser.add_argument("--skill", help="nome da skill a usar")
    parser.add_argument("--auto", action="store_true", help="escolhe a skill automaticamente pelo briefing")
    parser.add_argument("--file", help="lê o briefing de um arquivo")
    parser.add_argument("--interactive", action="store_true", help="modo conversa com a skill carregada")
    parser.add_argument("--no-references", action="store_true", help="não anexa os arquivos de apoio")
    parser.add_argument("--model", help="sobrescreve GROK_MODEL")
    parser.add_argument("--dry-run", action="store_true", help="mostra a skill escolhida e o tamanho do prompt, sem chamar a API")
    args = parser.parse_args()

    if args.list:
        for s in load_catalog():
            print(f"{s['name']:<32} [{s['priority']}] {s['description']}")
        return

    brief = read_brief(args)
    if args.skill:
        skill = get_skill(args.skill)
    elif args.auto and brief:
        skill = route(brief)
        print(f"→ skill escolhida: {skill['name']}", file=sys.stderr)
    else:
        parser.error("informe --skill NOME ou --auto com um briefing")

    with_refs = not args.no_references
    if args.dry_run:
        system = build_system_prompt(skill, with_refs)
        print(f"skill: {skill['name']}\nmodelo: {args.model or os.environ.get('GROK_MODEL', DEFAULT_MODEL)}")
        print(f"prompt de sistema: {len(system)} caracteres\nbriefing: {brief[:200]!r}")
        return
    if args.interactive:
        interactive(skill, with_refs, args.model)
        return
    if not brief:
        parser.error("briefing vazio")
    print(run_skill(skill["name"], brief, with_refs, args.model))


if __name__ == "__main__":
    main()
