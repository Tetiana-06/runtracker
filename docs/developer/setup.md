---
owner: Tetiana
status: published
review_date: 2027-02-28
tags:
  - ops
  - api
---

# Налаштування локального середовища

Ця інструкція дозволяє розгорнути **RunTracker** і локальний сервер документації **MkDocs** за 5 хвилин.

Пов’язані документи: [[CONTRIBUTING]], [[handover]], [[sdd]], [[isd]].

## 1. Запуск бекенду (FastAPI + SQLite)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate       # Linux / macOS
# .venv\Scripts\activate        # Windows PowerShell

pip install -r requirements.txt
python seed.py
uvicorn app.main:app --reload --port 8000
```

Після запуску доступні:

- Вебінтерфейс: <http://127.0.0.1:8000>
- Вбудований Swagger FastAPI: <http://127.0.0.1:8000/docs>

## 2. Запуск тестів

```bash
cd backend
pytest --cov=app --cov-report=term-missing
radon cc -s -n C app/
```

## 3. Локальний запуск бази знань (MkDocs Material)

```bash
pip install mkdocs-material mkdocs-mermaid2-plugin mkdocs-git-revision-date-localized-plugin mkdocs-swagger-ui-tag
mkdocs serve -a 127.0.0.1:8001
```

Після запуску сайт документації відкривається за адресою <http://127.0.0.1:8001>.

Для суворої перевірки збірки перед комітом виконайте:

```bash
mkdocs build --strict
```

Для додаткових деталей див. [Неіснуюча архітектурна схема](../architecture/nonexistent-page.md).

**Теги:** #ops #api
