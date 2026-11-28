---
owner: Tetiana
status: published
review_date: 2027-05-29
tags:
  - architecture
  - api
  - ops
---

# ADR 0003: Впровадження Documentation as Code, MkDocs Material та OpenAPI-first

- **Номер рішення:** ADR-0003
- **Дата ухвалення:** 2026-11-29
- **Статус:** Прийнято (Accepted)
- **Автор:** Tetiana (Documentation Engineer)
- **Сфера застосування:** Documentation Contour, API Contracts, CI/CD

Пов’язані рішення: [[0001-hybrid-database-strategy-sqlite-postgresql]], [[0002-fastapi-modular-monolith-architecture]], [[sdd]], [[CONTRIBUTING]].

---

## 1. Контекст та постановка проблеми

Після аудиту ЛР№10 виявлено, що документація без автоматизованого контролю швидко дрейфує від коду (*Documentation Decay*), а ручне дублювання описів API у Markdown створює розбіжності з реальними маршрутами FastAPI.

---

## 2. Розглянуті альтернативи

1. **Зберігати документацію в зовнішніх Word/Google Docs файлах:** відсутній Git-контроль версій, неможливий code review та CI-перевірка.
2. **Використовувати Docusaurus / Sphinx:** вищий поріг налаштування (окремий Node-фронтенд або важка конфігурація reStructuredText).
3. **MkDocs Material + OpenAPI 3.x + GitHub Actions (Обрано):** легка Markdown-база, сумісність з графом знань Obsidian, нативний рендер Mermaid C4-діаграм і Swagger UI з єдиного файлу `openapi.yaml`.

---

## 3. Прийняте рішення

Ухвалити стек **Documentation as Code (DaC)**:

- Структурувати знання у 4 рівні: `README.md` → `docs/developer/` → `docs/api/` → `docs/architecture/`.
- Розгорнути статичний генератор **MkDocs Material** з плагінами `search`, `mermaid2`, `git-revision-date-localized`, `swagger-ui-tag`.
- Запровадити YAML front matter (`owner`, `status`, `review_date`) та `.github/CODEOWNERS`.
- Описувати API за підходом **API-first** у `docs/api/openapi.yaml` з обов’язковим лінтингом Spectral (`0 errors`).
- Блокувати публікацію в CI при будь-якій помилці через `mkdocs build --strict` («не збирається — не їде»).

---

## 4. Наслідки

- **Позитивні:** єдине джерело істини (SSoT) для API і архітектури, автоматична публікація на GitHub Pages, неможливість злиття битих посилань.
- **Негативні / Витрати:** необхідність підтримувати `openapi.yaml` і `review_date` при змінах API (регламентується правилом `docs-or-don't-merge`).

**Теги:** #architecture #api #ops
