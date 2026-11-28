---
owner: Tetiana
status: published
review_date: 2027-05-29
tags:
  - architecture
---

# Реєстр архітектурних рішень (Architecture Decision Records — ADR)

Цей каталог містить формальні записи ключових архітектурних рішень системи **RunTracker**, оформлені за стандартом Лекції 9.

Пов’язані документи: [[sdd]], [[isd]], [[CONTRIBUTING]].

## Правило незмінності історії (Immutability Policy)
>
> Записи ADR фіксують стан та аргументацію на момент ухвалення рішення і **ніколи не переписуються заднім числом**.  
> Якщо ухвалене раніше рішення втрачає актуальність через зміну бізнес-вимог чи технологічного стеку, створюється новий ADR із новим номером, а попередній позначається статусом `Superseded` із прямим посиланням на наступника.

## Реєстр рішень

| Номер ADR | Назва архітектурного рішення | Статус | Дата | Автор |
|---|---|---|---|---|
| [ADR-0001](0001-hybrid-database-strategy-sqlite-postgresql.md) | Гібридна стратегія збереження даних (SQLite для Dev/Test та PostgreSQL для Production) | **Accepted** | 2026-09-13 | System Architect |
| [ADR-0002](0002-fastapi-modular-monolith-architecture.md) | Модульна монолітна архітектура на базі фреймворку FastAPI | **Accepted** | 2026-09-13 | System Architect |
| [ADR-0003](0003-documentation-as-code-mkdocs-openapi.md) | Впровадження Documentation as Code, MkDocs Material та OpenAPI-first | **Accepted** | 2026-11-29 | Tetiana |

**Теги:** #architecture
