#!/usr/bin/env bash
# Grok Marketing Skills installer — Grok Build and Grok Bot.
#
#   curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash
#   curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --target grok-bot --lang en
#   ./install.sh --target grok-build --scope project --lang en
#
# Options:
#   --target  grok-build | grok-bot | all     (default: grok-build)
#   --lang    pt-BR | en                       (default: pt-BR)
#   --scope   user | project                   (grok-build only; default: user → ~/.grok/skills)
#   --link    symlink skills instead of copying (updates with `git pull`)
#   --ref     git branch or tag to install     (default: main)
#   --uninstall
#   -h, --help
#
# Environment:
#   GMS_HOME  where the repository is cloned (default: ~/.grok-marketing-skills)
#   GMS_BIN   where the grok-marketing launcher goes (default: ~/.local/bin)
set -euo pipefail

REPO_URL="https://github.com/cliquixcode/grok-marketing-skills.git"
GMS_HOME="${GMS_HOME:-$HOME/.grok-marketing-skills}"
GMS_BIN="${GMS_BIN:-$HOME/.local/bin}"
MANIFEST_NAME=".grok-marketing-skills.manifest"

TARGET="grok-build"
LANG_CODE="pt-BR"
SCOPE="user"
LINK=0
REF="main"
UNINSTALL=0

c_bold=$'\033[1m'; c_green=$'\033[32m'; c_yellow=$'\033[33m'; c_red=$'\033[31m'; c_reset=$'\033[0m'
[ -t 1 ] || { c_bold=""; c_green=""; c_yellow=""; c_red=""; c_reset=""; }
info() { printf '%s›%s %s\n' "$c_bold" "$c_reset" "$*"; }
ok()   { printf '%s✓%s %s\n' "$c_green" "$c_reset" "$*"; }
warn() { printf '%s!%s %s\n' "$c_yellow" "$c_reset" "$*" >&2; }
die()  { printf '%s✗%s %s\n' "$c_red" "$c_reset" "$*" >&2; exit 1; }

usage() { sed -n '2,22p' "${BASH_SOURCE[0]:-$0}" 2>/dev/null | sed 's/^# \{0,1\}//' || true; }

while [ $# -gt 0 ]; do
  case "$1" in
    --target)    TARGET="${2:?}"; shift 2 ;;
    --lang)      LANG_CODE="${2:?}"; shift 2 ;;
    --scope)     SCOPE="${2:?}"; shift 2 ;;
    --link)      LINK=1; shift ;;
    --ref)       REF="${2:?}"; shift 2 ;;
    --uninstall) UNINSTALL=1; shift ;;
    -h|--help)   usage; exit 0 ;;
    *)           die "unknown option: $1 (see --help)" ;;
  esac
done

case "$TARGET" in grok-build|grok-bot|all) ;; *) die "--target must be grok-build, grok-bot or all" ;; esac
case "$LANG_CODE" in pt-BR|en) ;; *) die "--lang must be pt-BR or en" ;; esac
case "$SCOPE" in user|project) ;; *) die "--scope must be user or project" ;; esac

skills_dest() {
  if [ "$SCOPE" = "project" ]; then printf '%s/.grok/skills' "$PWD"; else printf '%s/.grok/skills' "$HOME"; fi
}

# ------------------------------------------------------------------ source ---
# Use the checkout this script lives in when run locally; otherwise clone/update GMS_HOME.
resolve_source() {
  local here=""
  if [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "${BASH_SOURCE[0]}" ]; then
    here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  fi
  if [ -n "$here" ] && [ -d "$here/skills/$LANG_CODE" ] && [ -f "$here/catalog.json" ]; then
    SRC="$here"
    return
  fi
  command -v git >/dev/null 2>&1 || die "git is required (https://git-scm.com/downloads)"
  if [ -d "$GMS_HOME/.git" ]; then
    info "Updating $GMS_HOME ($REF)"
    git -C "$GMS_HOME" fetch --quiet --depth 1 origin "$REF"
    git -C "$GMS_HOME" checkout --quiet -B "$REF" FETCH_HEAD
  else
    info "Cloning $REPO_URL into $GMS_HOME"
    git clone --quiet --depth 1 --branch "$REF" "$REPO_URL" "$GMS_HOME"
  fi
  SRC="$GMS_HOME"
}

# -------------------------------------------------------------- grok build ---
remove_managed_skills() {
  local dest="$1" manifest="$1/$MANIFEST_NAME" name
  [ -f "$manifest" ] || return 0
  while IFS= read -r name; do
    [ -n "$name" ] && [ "${name#*/}" = "$name" ] && rm -rf "${dest:?}/$name"
  done < "$manifest"
  rm -f "$manifest"
}

install_grok_build() {
  local dest skill name
  dest="$(skills_dest)"
  mkdir -p "$dest"
  remove_managed_skills "$dest"
  : > "$dest/$MANIFEST_NAME"
  for skill in "$SRC/skills/$LANG_CODE"/*/; do
    name="$(basename "$skill")"
    if [ -e "$dest/$name" ]; then
      warn "skipping $name: $dest/$name already exists and is not managed by this installer"
      continue
    fi
    if [ "$LINK" -eq 1 ]; then ln -s "${skill%/}" "$dest/$name"; else cp -R "${skill%/}" "$dest/$name"; fi
    printf '%s\n' "$name" >> "$dest/$MANIFEST_NAME"
  done
  ok "Grok Build: $(wc -l < "$dest/$MANIFEST_NAME" | tr -d ' ') skills ($LANG_CODE) installed in $dest"
  info "Start Grok Build (grok) and type / to see them, e.g. /$(head -n1 "$dest/$MANIFEST_NAME")"
}

uninstall_grok_build() {
  local dest; dest="$(skills_dest)"
  remove_managed_skills "$dest"
  ok "Grok Build: skills removed from $dest"
}

# ---------------------------------------------------------------- grok bot ---
install_grok_bot() {
  command -v python3 >/dev/null 2>&1 || die "python3 3.10+ is required for Grok Bot"
  local env_file="$SRC/bot/.env"
  if [ ! -f "$env_file" ]; then
    sed "s/^GROK_SKILLS_LANG=.*/GROK_SKILLS_LANG=$LANG_CODE/" "$SRC/bot/.env.example" > "$env_file"
    chmod 600 "$env_file"
    warn "Fill in XAI_API_KEY in $env_file"
  fi
  mkdir -p "$GMS_BIN"
  cat > "$GMS_BIN/grok-marketing" <<EOF
#!/usr/bin/env bash
exec python3 "$SRC/bot/grok_bot.py" "\$@"
EOF
  chmod +x "$GMS_BIN/grok-marketing"
  ok "Grok Bot: launcher installed at $GMS_BIN/grok-marketing"
  case ":$PATH:" in *":$GMS_BIN:"*) ;; *) warn "Add $GMS_BIN to your PATH: export PATH=\"$GMS_BIN:\$PATH\"" ;; esac
  info "Try: grok-marketing --list   |   grok-marketing --auto \"10 hooks for a course ad\""
}

uninstall_grok_bot() {
  rm -f "$GMS_BIN/grok-marketing"
  ok "Grok Bot: launcher removed (repository kept at $GMS_HOME)"
}

# -------------------------------------------------------------------- main ---
if [ "$UNINSTALL" -eq 1 ]; then
  case "$TARGET" in
    grok-build) uninstall_grok_build ;;
    grok-bot)   uninstall_grok_bot ;;
    all)        uninstall_grok_build; uninstall_grok_bot ;;
  esac
  exit 0
fi

resolve_source
case "$TARGET" in
  grok-build) install_grok_build ;;
  grok-bot)   install_grok_bot ;;
  all)        install_grok_build; install_grok_bot ;;
esac
