---
owner: Tetiana
status: published
review_date: 2027-02-28
tags:
  - api
---

# Інтерактивна API-документація (Single Source of Truth)

Ця сторінка рендериться **безпосередньо з формального контракту** `docs/api/openapi.yaml` за допомогою плагіна `mkdocs-swagger-ui-tag`.  
Версія API, параметри запитів, схеми та приклади відповідей **не дублюються** вручну в Markdown — єдиним джерелом істини (Single Source of Truth) виступає сам файл специфікації OpenAPI 3.0.3.

Пов’язані документи: [[code-reference]], [[sdd]], [[setup]], [[0003-documentation-as-code-mkdocs-openapi]].

## Інтерактивна довідка Swagger UI

<swagger-ui src="openapi.yaml"/>

**Теги:** #api
