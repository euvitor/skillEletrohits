#!/usr/bin/env bash
# ==============================================================================
# sync.sh - Sincronizador de Skills Multi-IA (por Álbuns, com suporte a Camadas)
# Vincula suas skills ao Antigravity, Android Studio, IntelliJ, Claude Code, Cursor e Junie.
# ==============================================================================

set -e

SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_PROJECT=""
ALBUM_FILTERS=()

# Parse de argumentos
while [[ $# -gt 0 ]]; do
  case $1 in
    --project|-p)
      TARGET_PROJECT="$2"
      shift 2
      ;;
    --album|-a)
      IFS=',' read -ra PARTS <<< "$2"
      for part in "${PARTS[@]}"; do
        [ -n "$part" ] && ALBUM_FILTERS+=("$part")
      done
      shift 2
      ;;
    --help|-h)
      echo "Uso: ./sync.sh [OPÇÕES]"
      echo ""
      echo "Opções:"
      echo "  (sem argumentos)      Sincroniza todos os álbuns globalmente (~/.gemini, ~/.android-studio, ~/.agents, IntelliJ, ~/.junie, ~/.claude, ~/.cursor/skills)"
      echo "  --album, -a <ALBUM>   Sincroniza um ou mais álbuns (ex: --album vol-1 ou --album vol-1,vol-3)"
      echo "  --project, -p <PATH>  Sincroniza dentro de um projeto específico (.agents/skills, .android-studio/skills, .junie/skills, .cursor/skills)"
      echo "  --help, -h            Exibe esta mensagem de ajuda"
      exit 0
      ;;
    *)
      echo "Opção desconhecida: $1"
      exit 1
      ;;
  esac
done

# Resolver álbuns selecionados
shopt -s nullglob
ALBUM_DIRS=()
for album_path in "$SOURCE_DIR"/skills/*/; do
  album_name=$(basename "$album_path")
  if [ ${#ALBUM_FILTERS[@]} -eq 0 ]; then
    ALBUM_DIRS+=("$album_path")
  else
    matched=0
    for flt in "${ALBUM_FILTERS[@]}"; do
      if [ "$album_name" = "$flt" ] || [[ "$album_name" == "$flt"-* ]]; then
        matched=1
        break
      fi
    done
    if [ $matched -eq 1 ]; then
      ALBUM_DIRS+=("$album_path")
    fi
  fi
done
shopt -u nullglob

if [ ${#ALBUM_DIRS[@]} -eq 0 ]; then
  echo "❌ Erro: Nenhum álbum encontrado para o filtro '${ALBUM_FILTERS[*]}'."
  exit 1
fi

echo "🔗 Sincronizando biblioteca de skills (v3 — Progressive Disclosure)..."
echo "📂 Origem: $SOURCE_DIR/skills"
if [ ${#ALBUM_FILTERS[@]} -gt 0 ]; then
  echo "💿 Álbum(ns) filtrado(s): ${ALBUM_FILTERS[*]}"
fi

# Limpa symlinks mortos/órfãos
cleanup_broken_symlinks() {
  local target_dir="$1"
  if [ -d "$target_dir" ]; then
    shopt -s nullglob
    for link in "$target_dir"/*; do
      if [ -L "$link" ] && [ ! -e "$link" ]; then
        rm "$link"
      fi
    done
    shopt -u nullglob
  fi
}

# Remove symlinks legados .cursor/rules/*.mdc criados por versões antigas do skillEletrohits
cleanup_legacy_cursor_rules() {
  local legacy_dir="$1"
  if [ -d "$legacy_dir" ]; then
    shopt -s nullglob
    for link in "$legacy_dir"/*.mdc; do
      if [ -L "$link" ]; then
        target=$(readlink "$link" || true)
        if [[ "$target" == "$SOURCE_DIR/skills/"* ]] || [ ! -e "$link" ]; then
          rm "$link"
        fi
      fi
    done
    shopt -u nullglob
  fi
}

# Cria symlinks planos das pastas completas das skills (incluindo references/, assets/, scripts/)
sync_skills_to() {
  local target_dir="$1"
  mkdir -p "$target_dir"
  shopt -s nullglob
  for album_dir in "${ALBUM_DIRS[@]}"; do
    for skill_dir in "$album_dir"*/; do
      if [ -f "$skill_dir/SKILL.md" ]; then
        skill_name=$(basename "$skill_dir")
        ln -sfn "${skill_dir%/}" "$target_dir/$skill_name"
      fi
    done
  done
  shopt -u nullglob
  cleanup_broken_symlinks "$target_dir"
}

# ------------------------------------------------------------------------------
# 1. Modo Projeto Específico (quando passado --project <path>)
# ------------------------------------------------------------------------------
if [ -n "$TARGET_PROJECT" ]; then
  if [ ! -d "$TARGET_PROJECT" ]; then
    echo "❌ Erro: Diretório do projeto '$TARGET_PROJECT' não encontrado."
    exit 1
  fi

  echo "🎯 Configurando para o projeto: $TARGET_PROJECT"

  sync_skills_to "$TARGET_PROJECT/.agents/skills"
  echo "  ✔ Workspace (.agents/skills/) configurado."

  sync_skills_to "$TARGET_PROJECT/.android-studio/skills"
  echo "  ✔ Android Studio Workspace (.android-studio/skills/) configurado."

  sync_skills_to "$TARGET_PROJECT/.junie/skills"
  echo "  ✔ IntelliJ / JetBrains (.junie/skills/) configurado."

  sync_skills_to "$TARGET_PROJECT/.cursor/skills"
  cleanup_legacy_cursor_rules "$TARGET_PROJECT/.cursor/rules"
  echo "  ✔ Cursor (.cursor/skills/) configurado."

  echo "🎉 Concluído com sucesso no projeto!"
  exit 0
fi

# ------------------------------------------------------------------------------
# 2. Modo Global (na máquina do desenvolvedor)
# ------------------------------------------------------------------------------

AGY_GLOBAL="$HOME/.gemini/config/skills"
sync_skills_to "$AGY_GLOBAL"
echo "  ✔ Antigravity Global ($AGY_GLOBAL) configurado."

ANDROID_STUDIO_GLOBAL="$HOME/.android-studio/skills"
sync_skills_to "$ANDROID_STUDIO_GLOBAL"
echo "  ✔ Android Studio Global ($ANDROID_STUDIO_GLOBAL) configurado."

AGENTS_GLOBAL="$HOME/.agents/skills"
sync_skills_to "$AGENTS_GLOBAL"
echo "  ✔ Agentes Multi-IDE Global ($AGENTS_GLOBAL) configurado."

# IntelliJ IDEA / JetBrains (Extensão Oficial Antigravity & AI Assistant)
shopt -s nullglob
JB_DIRS=(
  "$HOME/Library/Caches/JetBrains"/*/aia/agents
  "$HOME/.cache/JetBrains"/*/aia/agents
)
shopt -u nullglob

for jb_agents in "${JB_DIRS[@]}"; do
  if [ -d "$jb_agents" ]; then
    ide_label=$(basename "$(dirname "$(dirname "$jb_agents")")")
    sync_skills_to "$jb_agents/.agents/skills"
    sync_skills_to "$jb_agents/views/other/.agents/skills"
    echo "  ✔ IntelliJ IDEA / JetBrains ($ide_label) configurado."
  fi
done

INTELLIJ_GLOBAL="$HOME/.junie/skills"
sync_skills_to "$INTELLIJ_GLOBAL"
echo "  ✔ IntelliJ / JetBrains Junie ($INTELLIJ_GLOBAL) configurado."

CLAUDE_GLOBAL="$HOME/.claude/skills"
sync_skills_to "$CLAUDE_GLOBAL"
echo "  ✔ Claude Code ($CLAUDE_GLOBAL) configurado."

CURSOR_GLOBAL="$HOME/.cursor/skills"
sync_skills_to "$CURSOR_GLOBAL"
cleanup_legacy_cursor_rules "$HOME/.cursor/rules"
echo "  ✔ Cursor Global ($CURSOR_GLOBAL) configurado."

# ------------------------------------------------------------------------------
# 3. Atualizar Catálogo Dinâmico no README.md
# ------------------------------------------------------------------------------
if [ -f "$SOURCE_DIR/scripts/update-catalog.py" ]; then
  python3 "$SOURCE_DIR/scripts/update-catalog.py"
fi

echo ""
echo "🎉 Pronto! Todas as skills foram vinculadas com suporte completo a camadas."
