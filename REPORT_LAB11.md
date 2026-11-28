# ЗВІТ ДО ЛАБОРАТОРНОЇ РОБОТИ №11

## Тема: Documentation as Code: корпоративна база знань, статична генерація сайту та CI/CD-автоматизація документування (MkDocs, ADR, OpenAPI)

**Дисципліна:** Інженерія якості та супровід програмних систем  
**Проєкт:** RunTracker (FastAPI / Modular Monolith)  
**Гілка репозиторію:** `docs_lab11` (тег документації: `docs-v1.0`)  
**Власник документації:** Tetiana  
**Дата виконання:** 29.11.2026  

---

## 1. Завдання 1. DaC-скелет репозиторію та корпоративна база знань (MkDocs + Obsidian + ADR)

### 1.1. Чотирирівнева піраміда документації

Репозиторій структуровано за принципом **Single Source of Truth**, де кожен рівень відповідає на запитання своєї аудиторії:

```text
runtracker/
├── README.md                              # Рівень 1: «Що це і як запустити за 5 хв?» + таблиця DoD
├── CHANGELOG.md                           # Історія релізів і змін API/документації
├── mkdocs.yml                             # Конфігурація статичного сайту MkDocs Material
├── .github/
│   ├── CODEOWNERS                         # Обов’язкові рев’юери документації (Tetiana, Natalia, Olena, Dmytro)
│   └── workflows/docs.yml                 # CI/CD-конвеєр перевірки та публікації документації
└── docs/
    ├── index.md                           # Портал бази знань у MkDocs
    ├── developer/                         # Рівень 2: Developer Docs («Як приєднатися до розробки?»)
    │   ├── setup.md                       # Локальний запуск (Python, SQLite, MkDocs)
    │   ├── CONTRIBUTING.md                # Стандарти коду ЛР№1 та чек-лист docs-or-don't-merge
    │   ├── maintenance.md                 # Регламент перегляду (90/180 днів) та журнал інцидентів
    │   └── handover.md                    # Пакет передачі знань та план підвищення Bus Factor
    ├── api/                               # Рівень 3: API Docs («Як інтегруватися?»)
    │   ├── openapi.yaml                   # Формальний контракт OpenAPI 3.0.3 (SSoT)
    │   ├── index.md                       # Інтерактивний Swagger UI (mkdocs-swagger-ui-tag)
    │   └── code-reference.md              # Автогенерований довідник з Python docstrings
    ├── architecture/                      # Рівень 4: Architecture Docs («Чому система влаштована так?»)
    │   ├── sdd.md                         # System Design Document (C4, модулі, ER, API)
    │   ├── isd.md                         # Infrastructure Specification Document (Dev/Docker/Prod, RTO/RPO)
    │   └── adr/                           # Кущ архітектурних рішень (незмінювані записи)
    │       ├── README.md                  # Реєстр ADR-0001..0003
    │       ├── 0001-hybrid-database-strategy-sqlite-postgresql.md
    │       ├── 0002-fastapi-modular-monolith-architecture.md
    │       └── 0003-documentation-as-code-mkdocs-openapi.md
    └── archive/
        └── LAB1_GUIDE.md                  # Застарілий документ (status: deprecated -> setup.md)
```

---

### 1.2. Конфігурація `mkdocs.yml`

Налаштовано тему **Material for MkDocs** з українським інтерфейсом (`language: uk`), навігацією за 4 рівнями піраміди та плагінами:
- `search` — локальний повнотекстовий пошук;
- `git-revision-date-localized` — автоматичне відображення дати останнього оновлення кожної сторінки з історії Git;
- `mermaid2` — рендеринг C4- та ER-діаграм з SDD/ISD/Handover;
- `swagger-ui-tag` — пряме підключення `docs/api/openapi.yaml` у сайт без дублювання.

```yaml
site_name: RunTracker Knowledge Base
site_description: Корпоративна база знань та API-документація системи RunTracker (Documentation as Code)
site_url: https://tetiana-06.github.io/runtracker/
repo_url: https://github.com/Tetiana-06/runtracker
repo_name: Tetiana-06/runtracker

theme:
  name: material
  language: uk
  features:
    - navigation.tabs
    - navigation.sections
    - navigation.expand
    - navigation.top
    - search.suggest
    - search.highlight
    - content.code.copy

plugins:
  - search:
      lang: [uk, en]
  - git-revision-date-localized:
      enable_creation_date: true
      fallback_to_build_date: true
      type: date
  - mermaid2
  - swagger-ui-tag

nav:
  - Головна (Рівень 1): index.md
  - Розробникам (Рівень 2):
      - Локальне середовище: developer/setup.md
      - Правила внеску (CONTRIBUTING): developer/CONTRIBUTING.md
      - Регламент супроводу: developer/maintenance.md
      - Передача знань (Handover): developer/handover.md
  - API Документація (Рівень 3):
      - Інтерактивний Swagger UI: api/index.md
      - Довідник коду (Docstrings): api/code-reference.md
  - Архітектура (Рівень 4):
      - Системний дизайн (SDD): architecture/sdd.md
      - Специфікація інфраструктури (ISD): architecture/isd.md
      - Реєстр ADR: architecture/adr/README.md
      - "ADR-0001: Гібридна БД": architecture/adr/0001-hybrid-database-strategy-sqlite-postgresql.md
      - "ADR-0002: FastAPI моноліт": architecture/adr/0002-fastapi-modular-monolith-architecture.md
      - "ADR-0003: Documentation as Code": architecture/adr/0003-documentation-as-code-mkdocs-openapi.md
  - Архів (Deprecated):
      - Інструкція ЛР№1 (Deprecated): archive/LAB1_GUIDE.md
```

---

### 1.3. Приклади YAML front matter паспортів

Кожен Markdown-файл у `docs/` містить YAML-паспорт із полями `owner`, `status` (`draft | in-review | published | deprecated`) та `review_date`:

**1. `docs/architecture/sdd.md` (Архітектурний документ, цикл перегляду 180 днів):**
```yaml
---
owner: Tetiana
status: published
review_date: 2027-05-29
tags:
  - architecture
  - api
---
```

**2. `docs/developer/CONTRIBUTING.md` (Експлуатаційний документ розробника, цикл 90 днів):**
```yaml
---
owner: Tetiana
status: published
review_date: 2027-02-28
tags:
  - ops
  - architecture
---
```

**3. `docs/archive/LAB1_GUIDE.md` (Застарілий документ, переведений у `deprecated` із переспрямуванням):**
```yaml
---
owner: Tetiana
status: deprecated
review_date: 2026-10-01
replaced_by: docs/developer/setup.md
tags:
  - ops
---
```

---

### 1.4. Файл `.github/CODEOWNERS` та кущ ADR / Obsidian

У `.github/CODEOWNERS` закріплено обов’язкових рев’юерів для кожного рівня документації:

```text
/docs/                          @Tetiana-06 @Natalia-Kovalenko
/README.md                      @Tetiana-06 @Natalia-Kovalenko
/mkdocs.yml                     @Tetiana-06 @Olena-Melnyk
/CHANGELOG.md                   @Tetiana-06
/docs/developer/                @Tetiana-06 @Natalia-Kovalenko
/docs/api/                      @Tetiana-06 @Olena-Melnyk
/docs/architecture/             @Tetiana-06 @Dmytro-Shevchenko
/.github/workflows/             @Tetiana-06 @Dmytro-Shevchenko
/scripts/                       @Tetiana-06 @Natalia-Kovalenko
```

**Кущ ADR (`docs/architecture/adr/`):**
- `ADR-0001`: Гібридна стратегія збереження даних (SQLite для Dev/Test, PostgreSQL для Production) — **Accepted**.
- `ADR-0002`: Модульна монолітна архітектура на базі FastAPI — **Accepted**.
- `ADR-0003`: Впровадження Documentation as Code, MkDocs Material та OpenAPI-first — **Accepted** (новий запис ЛР№11).

**Граф знань Obsidian:** усі документи зв’язані через wikilinks (`[[sdd]]`, `[[isd]]`, `[[CONTRIBUTING]]`, `[[0001-...]]`, `[[0002-...]]`, `[[0003-...]]`) та теги `#architecture`, `#api`, `#ops`, тому у Vault відсутні ізольовані «острови».

---

## 2. Завдання 2. Контрактне документування API за підходом API-first

### 2.1. Формальний контракт `docs/api/openapi.yaml` (OpenAPI 3.0.3)

Специфікація описує реальні маршрути бекенду RunTracker (SemVer `1.1.0`), включаючи ендпоінт `GET /api/runs/summary/intensity`, доданий під час краш-тесту ЛР№10:

| Метод | Шлях | Призначення | Коди відповідей |
|---|---|---|---|
| `GET` | `/api/health` | Перевірка стану API (Liveness Probe) | `200`, `500` (`Error`) |
| `GET` | `/api/runners/{runner_id}/zones` | 5 пульсових зон Карвонена | `200`, `404`, `500` (`Error`) |
| `POST` | `/api/runs` | Створення тренування та оновлення пробігу взуття | `201`, `404`, `422`, `500` (`Error`) |
| `GET` | `/api/runs/summary/intensity` | Розподіл тренувань за інтенсивністю (з ЛР№10) | `200`, `422`, `500` (`Error`) |
| `GET` | `/api/shoes/{shoe_id}/status` | Статус зносу кросівок (`ok/warning/critical/replace`) | `200`, `404`, `500` (`Error`) |

У `components.schemas` визначено 8 схем (`HealthStatus`, `ZoneOut`, `RunCreate`, `RunOut`, `IntensityDistribution`, `IntensitySummary`, `ShoeStatus`, `Error`) із обов’язковими полями `required`, `enum`-обмеженнями, прикладами `example` та уніфікованим об’єктом помилки `Error` для всіх відповідей `4xx`/`5xx`.

---

### 2.2. Лінтинг контракту Spectral (`.spectral.yaml`)

Налаштовано набір правил на базі `spectral:oas` із 3 обов’язковими перевірками:
1. `operation-description`: кожна операція має непорожній `description`;
2. `schema-must-have-example`: кожна схема у `components.schemas` має `example`;
3. `error-responses-use-error-schema`: усі відповіді `4xx` та `5xx` використовують `#/components/schemas/Error`.

**Результат запуску:**
```text
$ spectral lint docs/api/openapi.yaml
No results with a severity of 'error' found!
```
*(0 помилок, 0 попереджень).*

---

### 2.3. Генерація клієнтського SDK (OpenAPI Generator)

Командою `npx @openapitools/openapi-generator-cli generate -i docs/api/openapi.yaml -g python -o sdk_client` згенеровано повноцінний Python-клієнт у каталозі `sdk_client/`:
- `sdk_client/openapi_client/api/`: `system_api.py`, `runners_api.py`, `runs_api.py`, `shoes_api.py`;
- `sdk_client/openapi_client/models/`: `health_status.py`, `zone_out.py`, `run_create.py`, `run_out.py`, `intensity_summary.py`, `shoe_status.py`, `error.py`;
- `sdk_client/test/` та `sdk_client/docs/` (автогенеровані тести й інструкції моделей).

---

### 2.4. Принцип Single Source of Truth, контроль дрейфу та довідник коду

1. **Single Source of Truth:** файл `docs/api/index.md` містить тег `<swagger-ui src="openapi.yaml"/>` (плагін `mkdocs-swagger-ui-tag`). Сторінка сайту рендериться безпосередньо з `docs/api/openapi.yaml`, тому документація фізично не може розсинхронізуватися зі специфікацією.
2. **Контроль контрактного дрейфу (`scripts/verify_api_contract.py`):** скрипт піднімає FastAPI через `TestClient` і перевіряє відповідність статусів та обов’язкових полів кожної схеми:
```text
[PASS] GET /api/health -> 200 OK, schema matches HealthStatus
[PASS] GET /api/runners/1/zones -> 200 OK, 5 zones match ZoneOut
[PASS] POST /api/runs -> 201 Created, schema matches RunOut
[PASS] GET /api/runs/summary/intensity -> 200 OK, schema matches IntensitySummary
[PASS] GET /api/shoes/1/status -> 200 OK, schema & enum match ShoeStatus
[PASS] GET /api/shoes/99999/status -> 404 Not Found, matches Error schema

CONTRACT DRIFT CHECK: 0 drift detected (6/6 checks PASSED).
```
3. **Варіативний пункт (API-проєкт):** скрипт `scripts/generate_code_docs.py` автоматично збирає docstrings та сигнатури публічних функцій із `backend/app/routers/`, `services/` та `privacy/` у сторінку `docs/api/code-reference.md`, підключену до навігації MkDocs.

---

## 3. Завдання 3. CI/CD-конвеєр документації та краш-тест «не збирається — не їде» (FAIL → PASS)

### 3.1. Конвеєр `.github/workflows/docs.yml`

Конвеєр складається з двох залежних задач (`jobs`):
1. **`docs-quality-and-build`** (запускається на `push` та `pull_request`):
   - `Checkout` з `fetch-depth: 0` (для історії дат `git-revision-date-localized`);
   - Встановлення Python 3.12 + MkDocs Material із плагінами;
   - `markdownlint-cli` — перевірка синтаксису та структури Markdown;
   - `spectral lint docs/api/openapi.yaml` — перевірка API-контракту (`0 errors`);
   - `python scripts/check_docs_freshness.py` — аудит `review_date` і статусів у front matter;
   - `mkdocs build --strict` — сувора збірка (будь-яке попередження завершується з **Exit Code 1**).
2. **`deploy-pages`** (`needs: docs-quality-and-build`):
   - Запускається **лише після успіху** першої задачі на `push`;
   - Виконує `mkdocs gh-deploy --force` для публікації статичного сайту на гілку `gh-pages`.

---

### 3.2. Протокол краш-тесту «не збирається — не їде» (FAIL → PASS)

1. **Етап FAIL (`bafa848`):** у `docs/developer/setup.md` додано контрольоване бите посилання `[Неіснуюча архітектурна схема](../architecture/nonexistent-page.md)`.
   - Коміт: `docs(ci): inject broken reference into strict build, FAIL` (`bafa848`).
   - Вивід `mkdocs build --strict`:
     ```text
     WARNING -  Doc file 'developer/setup.md' contains a link '../architecture/nonexistent-page.md', but the target 'architecture/nonexistent-page.md' is not found among documentation files.
     Aborted with 1 warnings in strict mode!
     EXIT_CODE=1
     ```
   - Результат у GitHub Actions: Job `docs-quality-and-build` впав (**failure**), задача `deploy-pages` заблокована (`https://github.com/Tetiana-06/runtracker/actions/runs/46196445373`).

2. **Етап PASS (`52a01c5`):** бите посилання видалено, повторно пройдено `markdownlint`, `spectral`, `check_docs_freshness.py` та `mkdocs build --strict`.
   - Коміт: `docs(ci): restore strict build pipeline, PASS` (`52a01c5`).
   - Локальна збірка: `Documentation built in 3.48 seconds` (**Exit Code 0**).
   - Тег релізу документації: `docs-v1.0`.
   - Результат у GitHub Actions: зелений конвеєр (**success**, обидва jobs пройшли: `https://github.com/Tetiana-06/runtracker/actions/runs/46196479883`) і автоматичний деплой у гілку `gh-pages` (`https://tetiana-06.github.io/runtracker/`).

---

### 3.3. Регламент безперервного супроводу документації (Definition of Done)

- **Чек-лист `docs-or-don't-merge`:** опубліковано в `docs/developer/CONTRIBUTING.md` (обов’язкове оновлення `openapi.yaml`, `docs/`, `CHANGELOG.md`, `review_date` та аппрув `CODEOWNERS` перед злиттям PR).
- **Таблиця Definition of Done:** додано в `README.md`.
- **Лог автоматизованого аудиту `scripts/check_docs_freshness.py`:**
  ```text
  === Documentation Freshness Audit (2026-11-29) ===
  Підсумок: прострочених (active)=0, deprecated=1, без паспорта=0

  Задепрековані документи:
    - docs/archive/LAB1_GUIDE.md (review_date=2026-10-01, replaced_by=docs/developer/setup.md)
  ```

---

## 4. Лог валідації ШІ-Техліда (Validation Protocol)

```text
================================================================================
AI TECH-LEAD QUALITY AUDIT & VALIDATION REPORT: LAB 11
================================================================================
Project: RunTracker (FastAPI / Modular Monolith)
Branch: docs_lab11 | Tag: docs-v1.0
Owner: Tetiana | CODEOWNERS: Tetiana, Natalia, Olena, Dmytro
Date: 2026-11-29

[PHASE 1: DOCS PYRAMID, MKDOCS & OBSIDIAN]
 [PASS] 4-level pyramid established: README -> developer/ -> api/ -> architecture/.
 [PASS] mkdocs.yml configured with Material theme, lang=uk, search, mermaid2, git-revision-date-localized, swagger-ui-tag.
 [PASS] YAML front matter (owner, status, review_date) verified across all 14 docs (0 missing).
 [PASS] .github/CODEOWNERS configured; ADR-0001..0003 linked via Obsidian wikilinks & tags.

[PHASE 2: API-FIRST CONTRACT, SPECTRAL, SDK & DRIFT CHECK]
 [PASS] docs/api/openapi.yaml (OpenAPI 3.0.3, v1.1.0) defines 5 real routes + unified Error schema.
 [PASS] Spectral lint: 0 errors, 0 warnings.
 [PASS] OpenAPI Generator CLI generated Python SDK in sdk_client/.
 [PASS] Live contract drift verification (scripts/verify_api_contract.py): 6/6 endpoints PASS (0 drift).
 [PASS] Code reference auto-generated from docstrings (docs/api/code-reference.md).
 [PASS] Backend regression suite: 58/58 pytest tests PASS.

[PHASE 3: CI/CD PIPELINE & CRASH-TEST (FAIL -> PASS)]
 [PASS] .github/workflows/docs.yml enforces markdownlint + spectral + freshness + mkdocs build --strict.
 [PASS] Crash-test FAIL (commit bafa848): broken link caught with Exit Code 1, GitHub Actions RED, deploy blocked.
 [PASS] Recovery PASS (commit 52a01c5): strict build Exit Code 0, tag docs-v1.0 created, GitHub Pages deployed.
 [PASS] Deprecation & audit verified: docs/archive/LAB1_GUIDE.md marked status=deprecated (review_date=2026-10-01).

FINAL VERDICT: PASS (Documentation as Code Pipeline Active)
================================================================================
```
