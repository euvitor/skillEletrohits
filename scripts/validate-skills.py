#!/usr/bin/env python3
"""
validate-skills.py
Valida todas as skills organizadas por álbuns em skills/<album>/<skill>/SKILL.md garantindo:
- Nomes de álbuns no padrão vol-N-<tema> ou stack-<tecnologia>
- Existência de SKILL.md com conteúdo não vazio e frontmatter YAML válido ('name' e 'description')
- 'name' em formato slug (a-z, 0-9, hifens) e idêntico ao nome da pasta da skill
- 'description' entre 10 e 1024 caracteres (spec agentskills.io)
- Ausência de nomes duplicados entre todos os álbuns (case-insensitive)
- Orçamento de linhas do SKILL.md (aviso > 150 linhas, erro > 200 linhas)
- Estrutura em camadas: apenas diretórios permitidos (references, assets, scripts, rules),
  profundidade máxima de 1 nível, zero links quebrados e zero arquivos órfãos.
"""

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"

SLUG_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ALBUM_PATTERN = re.compile(r"^(?:vol-[0-9]+-[a-z0-9]+(?:-[a-z0-9]+)*|stack-[a-z0-9]+(?:-[a-z0-9]+)*)$")
LAYER_DIRS = {"references", "assets", "scripts", "rules"}
ALLOWED_ROOT_FILES = {"SKILL.md", "README.md"}

REL_REF_PATTERN = re.compile(
    r"(?<![a-zA-Z0-9_/-])(?:\./)?((?:references|assets|scripts|rules)/[a-zA-Z0-9._-]+)"
)

MAX_SKILL_LINES_ERROR = 200
MAX_SKILL_LINES_WARN = 150
MAX_DESC_CHARS = 1024


def validate_skill_dir(
    album_name: str, skill_dir: Path, seen_names: dict[str, str]
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    folder_name = skill_dir.name
    label = f"{album_name}/{folder_name}"
    skill_md = skill_dir / "SKILL.md"

    if not SLUG_PATTERN.match(folder_name):
        errors.append(
            f"[{label}] Nome da pasta inválido. Use apenas letras minúsculas, números e hifens (ex: minha-skill)."
        )

    if not skill_md.exists():
        errors.append(f"[{label}] Arquivo obrigatório 'SKILL.md' não encontrado.")
        return errors, warnings

    content = skill_md.read_text(encoding="utf-8")
    if not content.strip():
        errors.append(f"[{label}] 'SKILL.md' está vazio.")
        return errors, warnings

    line_count = len(content.splitlines())
    if line_count > MAX_SKILL_LINES_ERROR:
        errors.append(
            f"[{label}] 'SKILL.md' excedeu o teto de {MAX_SKILL_LINES_ERROR} linhas ({line_count} linhas). Mova detalhes para references/ ou assets/."
        )
    elif line_count > MAX_SKILL_LINES_WARN:
        warnings.append(
            f"[{label}] 'SKILL.md' está com {line_count} linhas (recomendado <= {MAX_SKILL_LINES_WARN})."
        )

    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", content, re.DOTALL)
    if not match:
        errors.append(
            f"[{label}] Frontmatter YAML ausente ou malformado (deve começar com '---' e fechar com '---')."
        )
        return errors, warnings

    frontmatter, body = match.group(1), match.group(2)

    name_match = re.search(r"^name:\s*([^\n]+)", frontmatter, re.MULTILINE)
    if not name_match or not name_match.group(1).strip():
        errors.append(f"[{label}] Campo obrigatório 'name' ausente no frontmatter.")
    else:
        skill_name = name_match.group(1).strip().strip("\"'")
        if not SLUG_PATTERN.match(skill_name):
            errors.append(
                f"[{label}] Campo 'name' ('{skill_name}') deve estar em formato slug (a-z, 0-9, hifens)."
            )
        if skill_name != folder_name:
            errors.append(
                f"[{label}] Campo 'name' ('{skill_name}') deve ser idêntico ao nome da pasta ('{folder_name}')."
            )
        lowered = skill_name.lower()
        if lowered in seen_names:
            errors.append(
                f"[{label}] Nome duplicado '{skill_name}' (já declarado em '{seen_names[lowered]}')."
            )
        else:
            seen_names[lowered] = label

    desc_match = re.search(
        r"^description:\s*(?:>-\s*|\|\s*|\s*)(.*?)(?=\n[a-zA-Z0-9_-]+:|\Z)",
        frontmatter,
        re.DOTALL | re.MULTILINE,
    )
    if not desc_match:
        errors.append(
            f"[{label}] Campo obrigatório 'description' ausente no frontmatter."
        )
    else:
        desc = " ".join(
            line.strip() for line in desc_match.group(1).splitlines() if line.strip()
        ).strip("\"'")
        if len(desc) < 10:
            errors.append(
                f"[{label}] Campo 'description' muito curto ou vazio (mínimo 10 caracteres)."
            )
        elif len(desc) > MAX_DESC_CHARS:
            errors.append(
                f"[{label}] Campo 'description' excede {MAX_DESC_CHARS} caracteres ({len(desc)})."
            )

    if not body.strip():
        errors.append(f"[{label}] O corpo Markdown após o frontmatter está vazio.")
        return errors, warnings

    # Validar estrutura da Camada 3 (profundidade máxima = 1 nível, sem diretórios desconhecidos)
    existing_layer_files: set[str] = set()
    for item in sorted(skill_dir.iterdir()):
        if item.name == ".DS_Store":
            continue
        if item.is_file():
            if item.name not in ALLOWED_ROOT_FILES:
                errors.append(
                    f"[{label}] Arquivo inesperado na raiz da skill: '{item.name}'. Coloque materiais em references/, assets/ ou scripts/."
                )
        elif item.is_dir():
            if item.name not in LAYER_DIRS:
                errors.append(
                    f"[{label}] Subdiretório não permitido: '{item.name}/'. Permitidos: {', '.join(sorted(LAYER_DIRS))}."
                )
                continue
            for sub in sorted(item.iterdir()):
                if sub.name == ".DS_Store" or sub.name == "__pycache__":
                    continue
                if sub.is_dir():
                    errors.append(
                        f"[{label}] Subdiretório aninhado não permitido em '{item.name}/{sub.name}/' (profundidade máxima: 1 nível)."
                    )
                    continue
                rel_path = f"{item.name}/{sub.name}"
                existing_layer_files.add(rel_path)
                if sub.stat().st_size == 0:
                    errors.append(f"[{label}] Arquivo da Camada 3 está vazio: '{rel_path}'.")

    # Validar integridade de links relativos entre SKILL.md e Camada 3
    referenced_paths = set(REL_REF_PATTERN.findall(body))

    for ref in sorted(referenced_paths):
        target = skill_dir / ref
        if not target.is_file():
            errors.append(
                f"[{label}] Referência quebrada em SKILL.md: '{ref}' não existe."
            )

    orphan_files = existing_layer_files - referenced_paths
    for orphan in sorted(orphan_files):
        errors.append(
            f"[{label}] Arquivo órfão na Camada 3 (não referenciado em SKILL.md): '{orphan}'."
        )

    return errors, warnings


def main() -> int:
    if not SKILLS_DIR.exists():
        print(f"❌ Diretório {SKILLS_DIR} não encontrado.")
        return 1

    all_errors: list[str] = []
    all_warnings: list[str] = []
    seen_names: dict[str, str] = {}
    album_count = 0
    skill_count = 0
    layer_file_count = 0

    for album_entry in sorted(SKILLS_DIR.iterdir()):
        if album_entry.name == ".DS_Store":
            continue
        if not album_entry.is_dir():
            all_errors.append(
                f"[{album_entry.name}] Item inesperado na raiz de 'skills/' (esperado apenas diretórios de álbuns, ex: vol-1-security)."
            )
            continue

        if not ALBUM_PATTERN.match(album_entry.name):
            all_errors.append(
                f"[{album_entry.name}] Nome de álbum inválido. Use o padrão 'vol-N-<tema>' ou 'stack-<tecnologia>'."
            )

        album_count += 1
        album_skills = 0
        for skill_entry in sorted(album_entry.iterdir()):
            if skill_entry.name == ".DS_Store":
                continue
            if not skill_entry.is_dir():
                all_errors.append(
                    f"[{album_entry.name}/{skill_entry.name}] Item inesperado dentro do álbum (esperado apenas pastas de skills)."
                )
                continue

            album_skills += 1
            skill_count += 1
            errs, warns = validate_skill_dir(album_entry.name, skill_entry, seen_names)
            all_errors.extend(errs)
            all_warnings.extend(warns)

            for layer in LAYER_DIRS:
                layer_path = skill_entry / layer
                if layer_path.is_dir():
                    layer_file_count += sum(
                        1
                        for f in layer_path.iterdir()
                        if f.is_file() and f.name != ".DS_Store"
                    )

        if album_skills == 0:
            all_errors.append(
                f"[{album_entry.name}] Álbum vazio (nenhuma skill encontrada)."
            )

    if skill_count == 0:
        print("❌ Nenhuma skill encontrada em 'skills/<album>/<skill>/'.")
        return 1

    if all_warnings:
        print(f"⚠️  Avisos ({len(all_warnings)}):")
        for warn in all_warnings:
            print(f"  - {warn}")
        print()

    if all_errors:
        print(f"❌ Falha na validação ({len(all_errors)} erro(s) encontrado(s)):\n")
        for err in all_errors:
            print(f"  - {err}")
        return 1

    print(
        f"✔ {skill_count} skills em {album_count} álbum(ns) ({layer_file_count} arquivos de Camada 3) validadas com sucesso! Nenhum conflito, link quebrado ou órfão encontrado."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
