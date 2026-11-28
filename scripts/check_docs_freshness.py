"""Автоматичний аудит актуальності документації за YAML front matter (review_date та status)."""

from datetime import date
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"
IGNORED_PARTS = {"lab6", "lab7", "lab8", "lab9", "refactoring", "violations"}


def parse_front_matter(md_file: Path) -> dict | None:
    """Зчитує YAML front matter зі вказаного Markdown-файлу."""
    text = md_file.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    return (yaml.safe_load(parts[1]) or {}) if len(parts) >= 3 else None


def classify_document(meta: dict, today: date) -> tuple[str, str]:
    """Визначає статус актуальності документа та категорію (ok / overdue / deprecated)."""
    status = str(meta.get("status", "-"))
    raw_date = meta.get("review_date")
    if status == "deprecated":
        return "deprecated", f"DEPRECATED -> {meta.get('replaced_by', '-')}"
    if raw_date and date.fromisoformat(str(raw_date)) < today:
        return "overdue", "OVERDUE (потрібен перегляд)"
    return "ok", "OK"


def print_summary(overdue: list, deprecated: list, missing: list) -> None:
    """Друкує підсумок аудиту прострочених та задепрекованих документів."""
    print("-" * 110)
    print(f"Підсумок: прострочених (active)={len(overdue)}, deprecated={len(deprecated)}, без паспорта={len(missing)}")
    for label, items in [("Перелік прострочених документів", overdue), ("Задепрековані документи", deprecated)]:
        if items:
            print(f"\n{label}:")
            for item in items:
                print(f"  - {item}")


def main() -> None:
    today = date.today()
    overdue, deprecated, missing = [], [], []

    print(f"=== Documentation Freshness Audit ({today.isoformat()}) ===")
    print(f"{'Файл':<58} | {'Owner':<10} | {'Status':<10} | {'Review Date':<12} | Стан")
    print("-" * 110)

    for md_file in sorted(DOCS_DIR.rglob("*.md")):
        if any(part in IGNORED_PARTS for part in md_file.parts):
            continue
        rel = md_file.relative_to(ROOT).as_posix()
        meta = parse_front_matter(md_file)
        if not meta:
            missing.append(rel)
            print(f"{rel:<58} | {'-':<10} | {'MISSING':<10} | {'-':<12} | NO FRONT MATTER")
            continue

        owner = str(meta.get("owner", "-"))
        status = str(meta.get("status", "-"))
        rdate = str(meta.get("review_date") or "-")
        kind, label = classify_document(meta, today)
        print(f"{rel:<58} | {owner:<10} | {status:<10} | {rdate:<12} | {label}")

        if kind == "overdue":
            overdue.append(f"{rel} (owner={owner}, review_date={rdate})")
        elif kind == "deprecated":
            deprecated.append(f"{rel} (review_date={rdate}, replaced_by={meta.get('replaced_by', '-')})")

    print_summary(overdue, deprecated, missing)
    if missing:
        raise SystemExit(f"ERROR: знайдено файли без front matter: {missing}")


if __name__ == "__main__":
    main()
