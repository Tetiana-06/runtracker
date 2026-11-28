# Changelog

Усі значущі зміни коду, API-контрактів та документації проєкту **RunTracker** фіксуються в цьому файлі згідно з правилом `docs-or-don't-merge`.

## [1.1.0] - 2026-11-29 (Documentation as Code & API-First)

### Додано
- Чотирирівнева піраміда документації: `README.md` → `docs/developer/` → `docs/api/` → `docs/architecture/`.
- Сайт бази знань на **MkDocs Material** (`mkdocs.yml`) із плагінами `search`, `mermaid2`, `git-revision-date-localized`, `swagger-ui-tag`.
- YAML front matter паспорти (`owner`, `status`, `review_date`) для всіх документів і файл `.github/CODEOWNERS`.
- Формальний API-контракт `docs/api/openapi.yaml` (OpenAPI 3.0.3), лінтинг `.spectral.yaml` та автогенерація довідника коду з docstrings.
- `ADR-0003`: перехід на підхід Documentation as Code та OpenAPI-first.
- CI/CD-конвеєр `.github/workflows/docs.yml` (`markdownlint`, `spectral`, аудит `review_date`, `mkdocs build --strict`, деплой на GitHub Pages).

### Змінено
- Мігровано `sdd.md` та `isd.md` до `docs/architecture/`, `maintenance.md` та `handover.md` до `docs/developer/`.
- Застарілу інструкцію `docs/archive/LAB1_GUIDE.md` переведено у статус `deprecated`.

## [1.0.0] - 2026-11-15 (Architectural Passport)

### Додано
- Архітектурний паспорт системи (`SDD`, `ISD`, `ADR-0001`, `ADR-0002`, `maintenance.md`, `handover.md`).
- Новий аналітичний ендпоінт `GET /api/runs/summary/intensity`.
