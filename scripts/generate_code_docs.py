"""Генератор статичного довідника Python-коду з docstrings для бази знань MkDocs."""

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP_DIR = ROOT / "backend" / "app"
OUT_FILE = ROOT / "docs" / "api" / "code-reference.md"

TARGET_DIRS = ["routers", "services", "privacy"]


def format_signature(node: ast.FunctionDef) -> str:
    """Формує короткий текстовий підпис функції."""
    args = [arg.arg for arg in node.args.args]
    return f"{node.name}({', '.join(args)})"


def extract_module_docs(py_file: Path) -> tuple[str, list[tuple[str, str]]]:
    """Витягує docstring модуля та публічних функцій за допомогою AST."""
    tree = ast.parse(py_file.read_text(encoding="utf-8"))
    module_doc = ast.get_docstring(tree) or "Опис модуля відсутній."
    functions: list[tuple[str, str]] = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and not node.name.startswith("_"):
            doc = ast.get_docstring(node) or "Без додаткового опису."
            functions.append((format_signature(node), doc.splitlines()[0]))
    return module_doc.splitlines()[0], functions


def main() -> None:
    lines = [
        "---",
        "owner: Tetiana",
        "status: published",
        "review_date: 2027-02-28",
        "tags:",
        "  - api",
        "---",
        "",
        "# Довідник коду (Автогенерація з Python Docstrings)",
        "",
        "Цей розділ автоматично згенеровано скриптом `scripts/generate_code_docs.py` на основі docstrings модулів `backend/app/`.",
        "",
        "Пов’язані документи: [[index]], [[sdd]], [[setup]].",
        "",
    ]

    for subdir in TARGET_DIRS:
        folder = APP_DIR / subdir
        if not folder.exists():
            continue
        lines.append(f"## Пакет `app.{subdir}`")
        lines.append("")
        for py_file in sorted(folder.glob("*.py")):
            if py_file.name == "__init__.py":
                continue
            mod_doc, funcs = extract_module_docs(py_file)
            lines.append(f"### `{subdir}/{py_file.name}`")
            lines.append("")
            lines.append(f"{mod_doc}")
            lines.append("")
            if funcs:
                lines.append("| Функція | Призначення |")
                lines.append("|---|---|")
                for sig, doc in funcs:
                    lines.append(f"| `{sig}` | {doc} |")
                lines.append("")

    lines.append("**Теги:** #api")
    OUT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated {OUT_FILE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
