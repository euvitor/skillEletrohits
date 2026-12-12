#!/usr/bin/env python3
"""
update-catalog.py
Varre os álbuns e skills em skills/<album>/<skill>/SKILL.md, extrai nome, descrição
e resumo das camadas (references/, assets/, scripts/, rules/) e atualiza:
1. As tabelas agrupadas por álbum entre <!-- AUTO_SKILLS_TABLE:START --> e <!-- AUTO_SKILLS_TABLE:END -->
2. O badge de contagem de faixas e álbuns no topo do README.md.
"""

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
README_FILE = REPO_ROOT / "README.md"

START_MARKER = "<!-- AUTO_SKILLS_TABLE:START -->"
END_MARKER = "<!-- AUTO_SKILLS_TABLE:END -->"

ALBUM_TITLES = {
    "vol-1-security": "### 💿 Vol. 1 — Segurança & Integridade",
    "vol-2-engineering": "### 🏗️ Vol. 2 — Arquitetura, Qualidade & Performance",
    "vol-3-ux": "### ✨ Vol. 3 — Interface, UX & Acabamento",
    "vol-4-workflow": "### 🧭 Vol. 4 — Workflow, Decisões & Entrega",
}

HUB_SKILLS = {"codebase-audit", "ui-ux-audit"}


def format_album_title(album_slug: str) -> str:
    if album_slug in ALBUM_TITLES:
        return ALBUM_TITLES[album_slug]
    if album_slug.startswith("stack-"):
        tech = album_slug.removeprefix("stack-").replace("-", " ").title()
        return f"### 🎛️ Edição Especial — {tech}"
    return f"### 🎵 {album_slug}"


def parse_frontmatter(skill_md_path: Path):
    content = skill_md_path.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
    if not match:
        return None, None

    frontmatter = match.group(1)

    name_match = re.search(r"^name:\s*([^\n]+)", frontmatter, re.MULTILINE)
    name = (
        name_match.group(1).strip().strip("\"'")
        if name_match
        else skill_md_path.parent.name
    )

    desc_match = re.search(
        r"^description:\s*(?:>-\s*|\|\s*|\s*)(.*?)(?=\n[a-zA-Z0-9_-]+:|\Z)",
        frontmatter,
        re.DOTALL | re.MULTILINE,
    )
    if desc_match:
        desc = " ".join(
            line.strip() for line in desc_match.group(1).splitlines() if line.strip()
        ).strip("\"'")
    else:
        desc = "Sem descrição."

    return name, desc


def summarize_layers(skill_path: Path) -> str:
    parts: list[str] = []
    mapping = [
        ("references", "ref", "refs"),
        ("assets", "asset", "assets"),
        ("scripts", "script", "scripts"),
        ("rules", "rule", "rules"),
    ]
    for folder, singular, plural in mapping:
        sub = skill_path / folder
        if sub.is_dir():
            count = sum(
                1 for f in sub.iterdir() if f.is_file() and f.name != ".DS_Store"
            )
            if count > 0:
                label = singular if count == 1 else plural
                parts.append(f"{count} {label}")
    return " · ".join(parts) if parts else "SKILL.md"


def main():
    if not SKILLS_DIR.exists():
        print(f"Diretório {SKILLS_DIR} não encontrado.")
        sys.exit(1)

    sections = [START_MARKER]
    total_skills = 0
    total_albums = 0

    for album_path in sorted(SKILLS_DIR.iterdir()):
        if not album_path.is_dir() or album_path.name == ".DS_Store":
            continue

        skills = []
        for skill_path in sorted(album_path.iterdir()):
            if skill_path.is_dir():
                skill_md = skill_path / "SKILL.md"
                if skill_md.exists():
                    name, desc = parse_frontmatter(skill_md)
                    if name:
                        rel_link = f"skills/{album_path.name}/{skill_path.name}/SKILL.md"
                        layers = summarize_layers(skill_path)
                        skills.append((name, desc, layers, rel_link))

        if not skills:
            continue

        total_albums += 1
        total_skills += len(skills)

        # Manter Hubs (codebase-audit, ui-ux-audit) no topo do seu álbum e ordenar demais alfabeticamente
        skills.sort(key=lambda item: (0 if item[0] in HUB_SKILLS else 1, item[0]))

        sections.append(format_album_title(album_path.name))
        sections.append("")
        sections.append("| Skill | Descrição | Camada 3 | Arquivo |")
        sections.append("| :--- | :--- | :--- | :--- |")
        for name, desc, layers, link in skills:
            badge = "🪩 " if name in HUB_SKILLS else ""
            sections.append(
                f"| {badge}`{name}` | {desc} | `{layers}` | [`SKILL.md`]({link}) |"
            )
        sections.append("")

    sections.append(END_MARKER)
    new_catalog_str = "\n".join(sections)

    if not README_FILE.exists():
        print(f"Arquivo {README_FILE} não encontrado.")
        sys.exit(1)

    readme_content = README_FILE.read_text(encoding="utf-8")

    pattern = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        re.DOTALL,
    )

    if pattern.search(readme_content):
        updated_content = pattern.sub(new_catalog_str, readme_content)
    else:
        print("Marcadores não encontrados no README.md.")
        sys.exit(1)

    # Atualizar badge dinâmico de contagem (Skills-X%20Faixas%20%7C%20Y%20Álbuns)
    album_word = "Álbum" if total_albums == 1 else "Álbuns"
    faixa_word = "Faixa" if total_skills == 1 else "Faixas"
    badge_pattern = re.compile(
        r"https://img\.shields\.io/badge/Skills-\d+%20Faixas?%20%7C%20\d+%20%C3%81lbuns?-blueviolet\.svg|https://img\.shields\.io/badge/Skills-\d+%20Faixas?%20%7C%20\d+%20Álbuns?-blueviolet\.svg"
    )
    updated_content = badge_pattern.sub(
        f"https://img.shields.io/badge/Skills-{total_skills}%20{faixa_word}%20%7C%20{total_albums}%20{album_word}-blueviolet.svg",
        updated_content,
    )

    README_FILE.write_text(updated_content, encoding="utf-8")
    print(
        f"✔ Catálogo atualizado com {total_skills} skills em {total_albums} álbum(ns) no README.md!"
    )


if __name__ == "__main__":
    main()
