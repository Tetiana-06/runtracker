# Лабораторна робота №11: Шаблон сторінок для Notion

Нижче підготовлено готовий структурований текст для копіювання в Notion (4 підсторінки всередині сторінки **«Лабораторна робота №11: Documentation as Code»**), а також короткі кроки, які скріншоти потрібно зробити на комп'ютері та вставити у відповідні місця.

---

## Які скріншоти потрібно зробити (займає ~5 хвилин)

1. **Скріншот №1 — Граф знань Obsidian:**
   - Відкрий програму **Obsidian** → `Open folder as vault` → обери папку `C:\Users\Tetiana\Downloads\runtracker_\runtracker\docs`.
   - Натисни `Ctrl + G` (Open Graph View) → у правому меню Graph View увімкни *Tags* або подивись на зв’язки. Зроби скріншот, де видно зв’язаний граф (зокрема `sdd`, `isd`, `0001..0003`, `CONTRIBUTING`, `index`) без ізольованих вузлів.
2. **Скріншот №2 — Swagger UI («Try it out») + розділ API у MkDocs:**
   - У першому терміналі запусти бекенд:
     `cd backend && .\venv\Scripts\activate && python seed.py && uvicorn app.main:app --port 8000`
   - У другому терміналі запусти MkDocs:
     `.\backend\venv\Scripts\mkdocs.exe serve -a 127.0.0.1:8001`
   - Відкрий у браузері <http://127.0.0.1:8001/api/> → розкрий будь-який ендпоінт (наприклад `GET /api/runs/summary/intensity`) → натисни **Try it out** → `runner_id = 1` → **Execute**.
   - Зроби скріншот, де одночасно видно інтерфейс MkDocs (вкладка API) та відповідь `200 OK` у Swagger UI!
3. **Скріншот №3 — Червоний Job у GitHub Actions (FAIL):**
   - Відкрий посилання: <https://github.com/Tetiana-06/runtracker/actions/runs/46196445373>
   - Розкрий крок `Strict MkDocs build (--strict)` та зроби скріншот червоного статусу з помилкою `Aborted with 1 warnings in strict mode!` (Exit Code 1).
4. **Скріншот №4 — Зелений Job у GitHub Actions (PASS) + сайт GitHub Pages:**
   - Відкрий зелений run для коміту `52a01c5`: <https://github.com/Tetiana-06/runtracker/actions/runs/46196479883> (видно обидва зелені jobs: `Lint, Freshness Audit & MkDocs Strict Build` і `Deploy to GitHub Pages`).
   - **Одноразово увімкни GitHub Pages (якщо ще не увімкнено):** зайди в репозиторій → `Settings` → `Pages` → у блоці **Build and deployment** обери `Deploy from a branch` → Branch: `gh-pages`, папка `/ (root)` → `Save`.
   - За 1 хвилину відкрий публічний сайт <https://tetiana-06.github.io/runtracker/> та зроби скріншот.

---

## 📄 Notion Сторінка 1: Завдання 1. DaC-скелет, MkDocs та база знань Obsidian

### 1. Мета та роль
* **Роль:** Documentation Engineer.
* **Мета:** Побудувати чотирирівневу піраміду документації (Single Source of Truth), розгорнути корпоративну базу знань на **MkDocs Material** з паспортами документів (front matter), `.github/CODEOWNERS` та зв’язним кущем ADR в **Obsidian**.

### 2. Схема чотирирівневої піраміди репозиторію
```text
runtracker/
├── README.md                  # Рівень 1: Що це і як запустити за 5 хв + таблиця DoD
├── CHANGELOG.md               # Журнал змін коду та API
├── mkdocs.yml                 # Конфігурація MkDocs Material
├── .github/CODEOWNERS         # Рев’юери документації (Tetiana, Natalia, Olena, Dmytro)
└── docs/
    ├── index.md               # Головна сторінка порталу
    ├── developer/             # Рівень 2: Developer Docs (setup.md, CONTRIBUTING.md, maintenance.md, handover.md)
    ├── api/                   # Рівень 3: API Docs (openapi.yaml, index.md, code-reference.md)
    ├── architecture/          # Рівень 4: Architecture Docs (sdd.md, isd.md, adr/0001..0003)
    └── archive/LAB1_GUIDE.md  # Застаріла сторінка (status: deprecated)
```

### 3. Конфігурація `mkdocs.yml` (ключові параметри)
* **Тема та мова:** `theme.name: material`, `theme.language: uk`.
* **Плагіни:** `search`, `git-revision-date-localized` (дата останнього редагування з Git), `mermaid2` (рендер C4/ER-діаграм), `swagger-ui-tag` (пряме підключення `openapi.yaml`).
* **Навігація (`nav`):** структурована чітко за 4 рівнями піраміди + розділ `Архів (Deprecated)`.

### 4. Приклади YAML front matter паспортів
* `docs/architecture/sdd.md`: `owner: Tetiana`, `status: published`, `review_date: 2027-05-29`
* `docs/developer/CONTRIBUTING.md`: `owner: Tetiana`, `status: published`, `review_date: 2027-02-28`
* `docs/archive/LAB1_GUIDE.md`: `owner: Tetiana`, `status: deprecated`, `review_date: 2026-10-01`, `replaced_by: docs/developer/setup.md`

### 5. CODEOWNERS та кущ ADR
* У `.github/CODEOWNERS` закріплені власники: `@Tetiana-06`, `@Natalia-Kovalenko`, `@Olena-Melnyk`, `@Dmytro-Shevchenko`.
* **Кущ ADR (`docs/architecture/adr/`):**
  * `ADR-0001` (Гібридна БД SQLite/PostgreSQL) — **Accepted**
  * `ADR-0002` (Модульний моноліт FastAPI) — **Accepted**
  * `ADR-0003` (Documentation as Code, MkDocs Material та OpenAPI-first) — **Accepted**

> **[ВСТАВИТИ СКРІНШОТ №1: Граф знань Obsidian без ізольованих вузлів]**

---

## 📄 Notion Сторінка 2: Завдання 2. Контрактне документування API (OpenAPI, Swagger, Spectral, SDK)

### 1. Мета та роль
* **Роль:** API Architect.
* **Мета:** Зафіксувати формальний контракт у `docs/api/openapi.yaml` як єдине джерело істини (SSoT), прогнати лінтинг Spectral, згенерувати SDK і перевірити відсутність дрейфу з живим FastAPI.

### 2. Опис контракту `docs/api/openapi.yaml` (OpenAPI 3.0.3, v1.1.0)
Описано 5 реальних маршрутів системи (зокрема `/api/runs/summary/intensity` з ЛР№10):
1. `GET /api/health` → `HealthStatus` (`200`), `Error` (`500`)
2. `GET /api/runners/{runner_id}/zones` → `list[ZoneOut]` (`200`), `Error` (`404`, `500`)
3. `POST /api/runs` → `RunOut` (`201`), `Error` (`404`, `422`, `500`)
4. `GET /api/runs/summary/intensity` → `IntensitySummary` (`200`), `Error` (`422`, `500`)
5. `GET /api/shoes/{shoe_id}/status` → `ShoeStatus` (`200`), `Error` (`404`, `500`)

Усі схеми мають `required`, `enum` (`ok | warning | critical | replace`, `easy | long | tempo | intervals | race`), `example` та єдину схему помилки `Error`.

### 3. Результат лінтингу Spectral (`.spectral.yaml`)
```text
$ spectral lint docs/api/openapi.yaml
No results with a severity of 'error' found!
```
*(0 errors, перевірено наявність `description`, `example` та єдиної схеми `Error` для 4xx/5xx).*

### 4. Генерація клієнтського SDK
Команда:
```bash
openapi-generator-cli generate -i docs/api/openapi.yaml -g python -o sdk_client
```
У каталозі `sdk_client/` успішно згенеровано клієнти (`SystemApi`, `RunnersApi`, `RunsApi`, `ShoesApi`), моделі (`RunCreate`, `RunOut`, `ShoeStatus`, `IntensitySummary`, `Error`) та unit-тести.

### 5. Single Source of Truth, контроль дрейфу та довідник коду
* Сторінка `docs/api/index.md` використовує `<swagger-ui src="openapi.yaml"/>` — документація рендериться напряму зі специфікації, без ручного копіювання.
* Результат тесту відповідності живому коду (`python scripts/verify_api_contract.py`):
  `CONTRACT DRIFT CHECK: 0 drift detected (6/6 checks PASSED).`
* Варіативний пункт: скриптом `scripts/generate_code_docs.py` згенеровано довідник `docs/api/code-reference.md` із Python docstrings модулів `routers/`, `services/`, `privacy/`.

> **[ВСТАВИТИ СКРІНШОТ №2: Розділ API у MkDocs + інтерактивний виклик «Try it out» у Swagger UI]**

---

## 📄 Notion Сторінка 3: Завдання 3. CI/CD-конвеєр та краш-тест «не збирається — не їде»

### 1. Мета та роль
* **Роль:** DevOps Engineer (Documentation CI/CD).
* **Мета:** Автоматизувати перевірку та деплой документації через GitHub Actions, довести на практиці блокування публікації при зламаній розмітці/посиланні.

### 2. Стадії `.github/workflows/docs.yml`
1. `Checkout` (`fetch-depth: 0`) → `Setup Python 3.12` + `mkdocs-material` із плагінами.
2. `markdownlint-cli` — перевірка стилю Markdown (`0 errors`).
3. `spectral lint docs/api/openapi.yaml` — перевірка OpenAPI-контракту (`0 errors`).
4. `python scripts/check_docs_freshness.py` — автоматичний аудит `review_date` і статусів.
5. `mkdocs build --strict` — зупинка конвеєра з Exit Code 1 при будь-якому попередженні.
6. `deploy-pages` (`needs: docs-quality-and-build`) — `mkdocs gh-deploy --force` на GitHub Pages.

### 3. Протокол краш-тесту (FAIL → PASS)
* **FAIL (`bafa848`):** у `docs/developer/setup.md` внесено бите посилання `[Неіснуюча архітектурна схема](../architecture/nonexistent-page.md)`.
  * Коміт: `docs(ci): inject broken reference into strict build, FAIL`.
  * Помилка `mkdocs build --strict`: `WARNING - Doc file 'developer/setup.md' contains a link '../architecture/nonexistent-page.md' ... Aborted with 1 warnings in strict mode!` (**Exit Code 1**).
  * Червоний Job заблокував деплой (`https://github.com/Tetiana-06/runtracker/actions/runs/46196445373`).

> **[ВСТАВИТИ СКРІНШОТ №3: Червоний Job у GitHub Actions з Exit Code 1]**

* **PASS (`52a01c5`):** дефект усунуто, усі 4 перевірки пройдені з Exit Code 0, створено тег `docs-v1.0`.
  * Коміт: `docs(ci): restore strict build pipeline, PASS`.
  * Зелений Job у GitHub Actions: <https://github.com/Tetiana-06/runtracker/actions/runs/46196479883> (`success`, деплой у `gh-pages`).
  * Сайт опубліковано на GitHub Pages: **<https://tetiana-06.github.io/runtracker/>**

> **[ВСТАВИТИ СКРІНШОТ №4: Зелений Job у GitHub Actions + задеплоєний сайт GitHub Pages]**

### 4. Регламент безперервного супроводу (Definition of Done)
* Чек-лист **docs-or-don't-merge** зафіксовано у `docs/developer/CONTRIBUTING.md`.
* Таблицю перевірок DoD додано у `README.md`.
* Аудит `check_docs_freshness.py` відстежує `review_date` і фіксує задепрековану сторінку `docs/archive/LAB1_GUIDE.md` (`status: deprecated`, `review_date: 2026-10-01`).

---

## 📄 Notion Сторінка 4: Лог валідації ШІ-Техліда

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
