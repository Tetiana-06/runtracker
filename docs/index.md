---
owner: Tetiana
status: published
review_date: 2027-02-28
tags:
  - architecture
  - api
  - ops
---

# База знань RunTracker

Ласкаво просимо до корпоративної бази знань системи **RunTracker** — вебзастосунку для планування бігових тренувань, аналізу темпу, контролю зносу взуття та захисту персональних даних (GDPR Privacy by Design).

## Чотирирівнева піраміда документації

Документація побудована за принципом **Single Source of Truth** і поділена на 4 рівні за цільовою аудиторією:

| Рівень | Розділ | Питання аудиторії | Ключові артефакти |
|---|---|---|---|
| **Рівень 1** | Кореневий огляд | *Що це і як запустити за 5 хв?* | `README.md`, [[index]] |
| **Рівень 2** | Developer Docs | *Як приєднатися до розробки?* | [[setup]], [[CONTRIBUTING]], [[maintenance]], [[handover]] |
| **Рівень 3** | API Docs | *Як інтегруватися з API?* | [Swagger UI (OpenAPI)](api/index.md), [Довідник коду](api/code-reference.md) |
| **Рівень 4** | Architecture Docs | *Чому система влаштована саме так?* | [[sdd]], [[isd]], [Реєстр ADR](architecture/adr/README.md) |

## Швидкі посилання

- **Розробнику:** [Налаштування локального середовища](developer/setup.md) та [Правила внеску (CONTRIBUTING)](developer/CONTRIBUTING.md)
- **Інтегратору / QA:** [Інтерактивний API-контракт (Swagger UI)](api/index.md) та [Довідник функцій з docstrings](api/code-reference.md)
- **Архітектору / DevOps:** [System Design Document (SDD)](architecture/sdd.md), [Infrastructure Spec (ISD)](architecture/isd.md) та [ADR-рішення](architecture/adr/README.md)

**Теги:** #architecture #api #ops
