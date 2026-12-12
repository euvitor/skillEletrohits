#!/usr/bin/env python3
"""
quick-scan.py (Somente-Leitura)
Faz uma varredura estática rápida em qualquer repositório de código (agnóstico de stack)
para acelerar a Etapa 1 da skill codebase-audit:
- Identifica arquivos mais longos (candidatos a God files)
- Estima contagem de arquivos de código vs. arquivos de teste
- Sinaliza ocorrências de prefixos de variáveis públicas suspeitas ou segredos hardcoded comuns
"""

import os
import re
import sys
from pathlib import Path

IGNORE_DIRS = {
    ".git",
    "node_modules",
    ".next",
    "dist",
    "build",
    "target",
    "out",
    ".venv",
    "venv",
    "__pycache__",
    ".gradle",
    ".idea",
    ".vscode",
    "vendor",
    "coverage",
}

CODE_EXTS = {
    ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs",
    ".py", ".java", ".kt", ".kts", ".go", ".rs",
    ".rb", ".php", ".cs", ".swift", ".dart", ".sql",
}

TEST_PATTERN = re.compile(r"(?:^|/)(?:tests?|__tests__|spec)/|(?:\.test\.|\.spec\.|_test\.|Test\.)", re.IGNORECASE)
PUBLIC_ENV_PATTERN = re.compile(r"\b(?:NEXT_PUBLIC|VITE|EXPO_PUBLIC|REACT_APP|PUBLIC)_[A-Z0-9_]+\b")
SECRET_HINT_PATTERN = re.compile(r"(?:SERVICE_ROLE|SECRET_KEY|PRIVATE_KEY|API_SECRET|sk_live_|ghp_[A-Za-z0-9]{20,})", re.IGNORECASE)


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
    if not root.is_dir():
        print(f"Erro: diretório '{root}' não encontrado.", file=sys.stderr)
        return 1

    file_sizes: list[tuple[int, str]] = []
    test_files = 0
    source_files = 0
    public_vars: set[str] = set()
    secret_hits: list[str] = []

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for fname in filenames:
            fpath = Path(dirpath) / fname
            if fpath.suffix.lower() not in CODE_EXTS and not fname.startswith(".env"):
                continue
            try:
                text = fpath.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue

            rel = str(fpath.relative_to(root))
            lines = text.splitlines()

            if fpath.suffix.lower() in CODE_EXTS:
                if TEST_PATTERN.search(rel):
                    test_files += 1
                else:
                    source_files += 1
                    file_sizes.append((len(lines), rel))

            for var in PUBLIC_ENV_PATTERN.findall(text):
                public_vars.add(var)

            if not fname.endswith(".example") and not fname.endswith(".sample"):
                for idx, line in enumerate(lines, start=1):
                    if SECRET_HINT_PATTERN.search(line) and len(secret_hits) < 25:
                        secret_hits.append(f"{rel}:{idx}")

    file_sizes.sort(reverse=True)

    print(f"# Quick Scan (Read-Only): {root.name}")
    print(f"- Arquivos de código: {source_files}")
    print(f"- Arquivos de teste detectados: {test_files}")
    print()
    print("## Top 10 Maiores Arquivos (Candidatos a God Files)")
    if file_sizes:
        for count, rel in file_sizes[:10]:
            print(f"- {count} linhas — `{rel}`")
    else:
        print("- Nenhum arquivo de código encontrado.")

    print()
    print("## Variáveis Públicas Encontradas (Triar Pública vs. Secreta)")
    if public_vars:
        for var in sorted(public_vars)[:30]:
            print(f"- `{var}`")
    else:
        print("- Nenhum prefixo público típico encontrado.")

    print()
    print("## Sinais de Chaves/Segredos para Inspeção Manual")
    if secret_hits:
        for hit in secret_hits:
            print(f"- `{hit}`")
    else:
        print("- Nenhum padrão crítico óbvio detectado na varredura rápida.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
