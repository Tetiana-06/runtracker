---
owner: Tetiana
status: deprecated
review_date: 2026-10-01
replaced_by: docs/developer/setup.md
tags:
  - ops
---

> **DEPRECATED (Застарілий документ):** Ця інструкція стосувалася початкового етапу ЛР№1 і переведена у статус `deprecated`.  
> Актуальний гайд із запуску та розробки див. у [Налаштуванні локального середовища](../developer/setup.md) ([[setup]]).

# Лабораторна робота №1 — покрокова інструкція на базі RunTracker

Автоматизований контроль якості програмного проєкту. Нижче — весь маршрут від першого
сканування до захисту, з готовими командами, кодом порушень і текстами обґрунтувань для звіту.

Орієнтовний час: **1.5–2 години** (з них ~30 хв — очікування сканувань).

---

## Крок 0. Підготовка репозиторію

```bash
cd runtracker
git init
git add .
git commit -m "feat: initial RunTracker application (baseline)"
gh repo create runtracker --public --source=. --push   # або створіть репозиторій вручну
```

Перевірте, що застосунок запускається (це знадобиться на захисті):

```bash
cd backend
pip install -r requirements.txt
python seed.py
uvicorn app.main:app --reload
```

---

## Завдання 1. Інтеграція SAST та Baseline Scan (2 бали)

### Варіант А — SonarCloud (рекомендований, ~10 хвилин)

1. <https://sonarcloud.io> → **Log in with GitHub**.
2. **+ → Analyze new project** → оберіть репозиторій `runtracker`.
3. У **Administration → Analysis Method** вимкніть *Automatic Analysis* (нам потрібне
   покриття тестами з CI) і оберіть **With GitHub Actions**.
4. Скопійте `SONAR_TOKEN` і додайте його в GitHub: **Settings → Secrets and variables →
   Actions → New repository secret**.
5. Впишіть у `sonar-project.properties` свої `sonar.projectKey` та `sonar.organization`
   (їх видно на сторінці проєкту в SonarCloud).
6. Закомітьте — workflow `.github/workflows/sonar.yml` запустить тести з покриттям
   і сканування автоматично.

```bash
git add sonar-project.properties
git commit -m "ci: configure SonarCloud analysis with coverage report"
git push
```

### Варіант Б — локальний SonarQube у Docker

```bash
docker compose --profile sonar up -d          # http://localhost:9000 (admin/admin)
cd backend && pytest --cov=app --cov-report=xml:coverage.xml && cd ..
SONAR_TOKEN=<ваш токен> ./scripts/scan.sh
```

### Пункт 5 завдання — перевірка оновлення метрик

Аналізатор має реагувати на зміни коду. Зробіть мінімальну правку й повторіть сканування:

```bash
# додайте коментар у backend/app/services/pace.py, наприклад
# «# Примітка: показник RIEGEL_EXPONENT підібраний для дистанцій 5–42 км»
git commit -am "docs: add clarifying comment to pace service"
git push
```

У SonarCloud має з'явитися нова дата аналізу та оновлений розмір кодової бази — зробіть скріншот.

### Таблиця Baseline (заповніть своїми числами зі скріншотів)

| Метрика | Де дивитися в Sonar | Ваше значення |
|---|---|---|
| Bugs (Blocker / Critical / Major) | Overview → Reliability | |
| Vulnerabilities | Overview → Security | |
| Security Hotspots | Overview → Security Review | |
| Code Smells | Overview → Maintainability | |
| Technical Debt | Overview → Maintainability | |
| Duplicated Lines % | Overview → Duplications | |
| Cyclomatic Complexity | Measures → Complexity | |
| Cognitive Complexity | Measures → Complexity | |
| Coverage % | Overview → Coverage | |
| Lines of Code | Overview | |

> **Що очікувати.** У проєкті свідомо залишено технічний борг: два методи з високою
> когнітивною складністю (`generate_training_plan`, `check_equipment_status`).
> Тому в Baseline буде кілька Code Smells — це нормально й потрібно для Завдання 4.
> Дублювання на старті ≈ 0%, багів і вразливостей немає.

**Опис об'єкта дослідження для звіту (можна взяти як є):**

> Об'єктом дослідження є вебзастосунок RunTracker — сервіс трекінгу бігових тренувань
> і підготовки до забігів. Бекенд реалізовано на Python 3.12 (FastAPI, SQLAlchemy 2.0),
> сховище — PostgreSQL 16, клієнтська частина — Vue 3 без етапу збірки. Обсяг кодової бази
> становить близько 1100 рядків, з яких ~900 — Python-код бізнес-логіки та HTTP-шару.
> Проєкт має шарову архітектуру: `routers` (HTTP), `services` (бізнес-логіка),
> `models`/`schemas` (доменна модель і контракти API). Засіб статичного аналізу —
> SonarCloud (аналіз через GitHub Actions, сканер SonarSource/sonarqube-scan-action@v4),
> покриття тестами постачається у форматі `coverage.xml` від pytest-cov.

---

## Завдання 2. Кастомний Quality Gate (3 бали)

**Quality Gates → Create** → назва `Custom-Gate-Lab1` → **Add condition** ×4 →
**Projects → Select** → прив'яжіть `runtracker`.

| # | Категорія | Умова в Sonar | Поріг |
|---|---|---|---|
| 1 | On New Code | Bugs | **= 0** (is greater than 0 → fail) |
| 2 | On New Code | Security Hotspots Reviewed | **= 100%** (is less than 100%) |
| 3 | On Overall Code | Duplicated Lines (%) | **≤ 3.0%** |
| 4 | On Overall Code | Cognitive Complexity | **≤ (baseline + 15%)** — підставте своє число |

> **Важливо про критерій 4.** У Quality Gate метрика `Cognitive Complexity` рахується
> сумарно по проєкту, тому поріг береться від Baseline із запасом (наприклад, baseline 95 →
> поріг 110). А обмеження **на один метод (≤ 15)** задається не в Gate, а в
> **Quality Profiles → правило `python:S3776` "Cognitive Complexity of functions should not be
> too high" → Threshold = 15**. На захисті це варто проговорити: gate контролює систему
> загалом, правило профілю — окремий метод. Якщо у вашій версії Sonar метрики
> `Cognitive Complexity` немає серед умов, замініть критерій 4 на
> **Maintainability Rating on Overall Code = A** або **Technical Debt Ratio ≤ 5%**
> і поясніть це в звіті.

### Архітектурне обґрунтування (готові абзаци для звіту)

**1. New Bugs = 0 (Zero Bug Policy на новому коді).**
RunTracker оперує даними, на підставі яких бігун планує навантаження: помилка в розрахунку
темпу, пульсової зони чи обсягу плану транслюється безпосередньо в ризик перетренованості
або травми. Дефекти в шарі `services` не мають візуального прояву в інтерфейсі — вони просто
повертають правдоподібне, але хибне число. Тому нові баги блокуються на рівні Pull Request:
вартість їх виправлення на етапі код-рев'ю на порядок нижча, ніж після релізу.

**2. New Security Hotspots Reviewed = 100%.**
Застосунок зберігає персональні дані (вік, пульс спокою, історія травм) — це чутлива
інформація про здоров'я. Hotspot не є доведеною вразливістю, тому автоматично його
відхилити не можна, але й пропускати без огляду не можна теж: саме через неперевірені
місця (рядки підключення до БД, робота з токенами, хешування) виникає більшість витоків.
Поріг 100% робить ручний аудит безпеки обов'язковою частиною процесу, а не доброю волею
розробника.

**3. Duplicated Lines % ≤ 3% (Overall Code).**
Бізнес-логіка проєкту сконцентрована в сервісах (`pace`, `gear`, `plans`, `analytics`),
і формули в них використовуються з кількох маршрутів одночасно. Копіювання такого коду
означає, що зміна формули (наприклад, ліміту пробігу кросівок) доведеться вносити в кількох
місцях, і одне з них неминуче забудуть — класична причина розходження поведінки API та
інтерфейсу. Поріг 3% встановлено з невеликим запасом до фактичного Baseline і відповідає
принципу DRY: дозволяє дрібні технічні збіги (схожі сигнатури, boilerplate), але блокує
копіювання логічних блоків.

**4. Cognitive Complexity (≤ 15 на метод / сумарний поріг на проєкт).**
Проєкт розвиватиметься саме в генераторі планів — додаватимуться нові дистанції, фази
підготовки, типи тренувань. Метод із когнітивною складністю понад 15 неможливо безпечно
змінити без повного перечитування: розробник не утримує всі гілки в робочій пам'яті, тому
кожна правка дає високу ймовірність регресії. Обмеження складності — це прямий контроль
вартості супроводу: воно змушує декомпозувати логіку в момент написання, а не через рік.

**Скріншоти для звіту:** вікно Quality Gate з усіма 4 умовами + Overview проєкту зі статусом
**PASS** (зелений).

---

## Завдання 3. Симуляція FAIL → відновлення PASS (2.5 бали)

Історія Git має чітко показувати три стани. Baseline уже закомічено в Кроці 0.

### Крок 1. Коміт із порушеннями (стан FAIL)

**Порушення А (New Code: Bug + Vulnerability + Hotspots).**
Скопіюйте `docs/violations/01_new_code_violations.py` у `backend/app/services/notifications.py`.
Що спрацює: захардкоджені паролі й токени, ділення на нуль, MD5 без солі, `verify=False`,
невикористана змінна.

**Порушення Б (Overall Code: дублювання).**
З файлу `docs/violations/02_duplicated_block.py` створіть **два** файли з однаковим тілом
функції та різними назвами:

```bash
cd backend/app/services
# report_export_csv.py  -> функція build_csv_report
# report_export_json.py -> функція build_json_report  (тіло ідентичне)
```

Зафіксуйте:

```bash
git add .
git commit -m "chore: inject intentional quality violations for testing QG triggers"
git push
```

Дочекайтеся сканування. У Sonar має бути **FAIL** і видно, які саме умови почервоніли:
*New Bugs > 0* і *Duplicated Lines % > 3%*. **Скріншот обов'язковий** — на ньому має бути
видно обидві причини.

> Якщо дублювання не спрацювало: детектор Sonar вимагає достатньо великий однаковий блок.
> Збільште тіло функції (скопіюйте блок двічі всередині кожного файлу) або створіть третій
> файл-копію та проскануйте ще раз.

### Крок 2. Коміт із рефакторингом (повернення в PASS)

Виправляти потрібно **інженерно**, а не видаленням коду:

1. Видаліть `notifications.py` (або приберіть з нього хардкод, ділення на нуль, MD5
   і `verify=False` — у звіті це виглядає сильніше).
2. Дублювання винесіть у спільний модуль: створіть
   `backend/app/services/report_builder.py` з коду `docs/violations/03_duplication_fix.py`,
   а в обох експортерах залиште по три рядки-делегати.

```bash
pytest                       # переконайтеся, що всі 30 тестів зелені
git add .
git commit -m "refactor: resolve quality gate violations and apply clean code practices"
git push
```

Статус має повернутися в **PASS** — скріншот.

### Перевірка історії (знадобиться на захисті)

```bash
git log --oneline -n 4
# refactor: resolve quality gate violations and apply clean code practices
# chore: inject intentional quality violations for testing QG triggers
# ci: configure SonarCloud analysis with coverage report
# feat: initial RunTracker application (baseline)
```

---

## Завдання 4. Зниження Cognitive Complexity (2.5 бали)

### Дві проблемні ділянки (знайдіть їх у Sonar: Issues → Rule `python:S3776`)

| Метод | Файл | Проблема |
|---|---|---|
| `generate_training_plan()` | `backend/app/services/plans.py` | 5 рівнів вкладеності: `if runner` → `if weeks > 0` → `for week` → `for session` → `if/elif` |
| `check_equipment_status()` | `backend/app/services/gear.py` | `if/else` на 4 рівні + ланцюг `if/elif/elif/else` для порогів зносу |

У Sonar відкрийте кожен issue — він показує **точне значення складності** та **час на
виправлення** (це і є Technical Debt для ділянки, розрахований за моделлю SQALE:
аналізатор множить кількість «зайвих» пунктів складності на нормативну вартість правки).
Випишіть ці числа у звіт **до** рефакторингу.

### Рефакторинг

Готові версії «ПІСЛЯ» вже лежать у репозиторії й проходять ті самі 30 тестів без жодної
зміни в тестах — це доказ, що поведінка збереглася:

```bash
cp docs/refactoring/plans_refactored.py backend/app/services/plans.py
cp docs/refactoring/gear_refactored.py  backend/app/services/gear.py
cd backend && pytest && cd ..
git commit -am "refactor: reduce cognitive complexity with guard clauses and extract method"
git push
```

**Не копіюйте наосліп** — перед захистом прочитайте обидва файли: викладач питатиме, які
саме техніки застосовані і чому вони знижують метрику.

### Що саме змінилося (для розділу «Code Review» у звіті)

**`generate_training_plan()`:**

- **Guard Clauses** — замість `if runner is not None:` з тілом на 40 рядків тепер
  `if not runner or weeks <= 0: return []` на початку. Зник перший рівень вкладеності,
  а з ним — обов'язок читача пам'ятати, «в якій гілці ми зараз перебуваємо».
- **Extract Method** — логіка розбита на `sessions_per_week()` (скільки тренувань на
  тиждень), `week_shape()` (фаза тижня та довжина довгого бігу), `session_profile()`
  (тип тренування і його частка), `build_workout()` (складання одного дня). Кожна функція
  має одну відповідальність і зрозумілу назву.
- **Replace Nested Conditional with Lookup Table** — ланцюг `if beginner / elif
  intermediate / else` замінено словником `SESSIONS_BY_LEVEL`; додати новий рівень
  підготовки тепер означає додати рядок у словник, а не гілку в умову.
- **Магічні числа → іменовані константи** (`TAPER_FACTOR`, `RECOVERY_FACTOR`,
  `WEEKLY_PROGRESSION_KM`): код став самодокументованим.

**`check_equipment_status()`:**

- **Guard Clauses** для двох вироджених випадків (`shoe is None`, списана пара) — обидва
  повертають результат одразу, `else`-гілка на весь метод зникла.
- **Extract Method**: `mileage_limit()` (розрахунок ліміту з поправками на травми, обсяг
  і рівень) та `wear_status()` (статус за часткою зносу).
- **Таблиця порогів** `WEAR_THRESHOLDS` замість `if/elif/elif/else`: бізнес-правила зносу
  тепер лежать у даних, а не в керуючих конструкціях, і редагуються без ризику зачепити логіку.

### Доказ ефекту

Після повторного сканування зафіксуйте у звіті:

- зникнення issues за правилом `python:S3776` для обох методів;
- зменшення метрики **Cognitive Complexity** у розділі Measures;
- зменшення **Technical Debt** у хвилинах (Overview → Maintainability);
- скріншот GitHub Diff останнього коміту («До» / «Після»).

Довідково, за незалежним обчисленням (бібліотека `cognitive_complexity`) найгірші методи
дають: `generate_training_plan` — **58 → 9**, `check_equipment_status` — **29 → 4**.
Sonar рахує за власною шкалою, тому впишіть у звіт саме **його** числа, а ці наведіть як
контрольну перевірку.

---

## Фінальна порівняльна таблиця (шаблон звіту)

| Показник якості | Baseline | Failed | Fixed |
|---|---|---|---|
| Bugs (шт) | | | |
| Vulnerabilities / Hotspots (шт) | | | |
| Code Smells (шт) | | | |
| Technical Debt | | | |
| Duplicated Lines % | | | |
| Cognitive Complexity (найгірший метод) | | | |
| Coverage % | | | |
| **Quality Gate Status** | PASS | FAIL | PASS |

---

## Технічний висновок (каркас, доповніть своїми числами)

**Cognitive vs Cyclomatic Complexity.** Цикломатична складність рахує кількість незалежних
шляхів виконання і відповідає на інженерне запитання «скільки тест-кейсів потрібно, щоб
покрити всі гілки». Вона байдужа до форми коду: плаский `switch` із 10 гілками та чотири
вкладені `if` усередині циклу можуть мати однакову цикломатичну складність, хоча читаються
абсолютно по-різному. Когнітивна складність вимірює інше — зусилля людини на розуміння коду.
Вона не нараховує штраф за лінійні структури (`switch`, послідовність `elif`), зате додає
зростаючий штраф за кожен рівень вкладеності та за розриви лінійного читання (`break`,
`continue`, рекурсія, складені логічні вирази). Саме тому в нашому випадку метод
`generate_training_plan` мав прийнятну цикломатичну складність, але критичну когнітивну:
проблемою була не кількість гілок, а глибина драбинки. Для контролю супроводжуваності
когнітивна складність інформативніша, для планування тестового покриття — цикломатична;
на практиці їх використовують разом.

**Про доцільність автоматичного контролю боргу на комерційних проєктах.** Quality Gate
переводить якість із категорії домовленостей у категорію умов збирання: поки борг не
виміряний і не заблокований технічно, він накопичується непомітно — кожна окрема правка
здається дешевою. Автоматичний контроль дає три ефекти: борг фіксується в момент появи,
а не на етапі, коли команда вже «не має часу»; критерії однакові для всіх розробників і не
залежать від авторитету автора PR; вартість виправлення вимірюється в годинах і стає
аргументом у розмові з менеджментом. Обмеження теж очевидні: надто жорсткі пороги на
легасі-проєкті блокують роботу, тому розумною є саме та стратегія, яку ми застосували —
суворі вимоги до нового коду (New Code) і стримувальні ліміти на код історичний
(Overall Code), щоб система не деградувала далі.

---

## Чеклист захисту (5 хвилин)

Відкрийте **три вікна** заздалегідь:

1. **Браузер, SonarCloud/SonarQube** — фінальний **PASS**.
   Скажіть: «Налаштовано кастомний профіль `Custom-Gate-Lab1` із 4 критеріями: на новому коді —
   New Bugs = 0 і Security Hotspots Reviewed = 100%, на всьому коді — Duplicated Lines ≤ 3%
   і обмеження когнітивної складності; поріг на метод ≤ 15 заданий правилом S3776 у профілі».
2. **Термінал** — `git log --oneline -n 4`: baseline → intentional fail → refactoring pass
   (+ коміт із рефакторингом складності).
3. **IDE** — diff `plans.py` і `gear.py`. Скажіть: «Метод мав 5 рівнів вкладеності. Застосували
   Guard Clauses для ранніх виходів, Extract Method для чотирьох самостійних операцій і таблицю
   пошуку замість ланцюга умов. Когнітивна складність упала з N до M, технічний борг зменшився
   на X хвилин».

Плюс тримайте відкритим сам застосунок (`uvicorn app.main:app`) — питання «а що взагалі
робить проєкт?» на захисті ставлять майже завжди.

**Два штрафи, яких легко уникнути:**

- **–2 бали** за незнання різниці між цикломатичною і когнітивною складністю — вивчіть абзац
  із технічного висновку вище.
- **–3 бали** за legacy-код з інтернету без розуміння — тому перед захистом обов'язково
  прочитайте `services/plans.py` і `services/gear.py` та вмійте пояснити, як працює
  генератор плану й розрахунок ліміту пробігу кросівок.
