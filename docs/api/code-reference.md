---
owner: Tetiana
status: published
review_date: 2027-02-28
tags:
  - api
---

# Довідник коду (Автогенерація з Python Docstrings)

Цей розділ автоматично згенеровано скриптом `scripts/generate_code_docs.py` на основі docstrings модулів `backend/app/`.

Пов’язані документи: [[index]], [[sdd]], [[setup]].

## Пакет `app.routers`

### `routers/plans.py`

Маршрути генерації планів підготовки до забігу.

| Функція | Призначення |
|---|---|
| `create_plan(payload, db)` | Без додаткового опису. |
| `latest_plan(runner_id, db)` | Без додаткового опису. |
| `total_volume(runner_id, db)` | Без додаткового опису. |
| `race_forecast(known_distance_km, known_time_sec, race)` | Без додаткового опису. |
| `get_weather_adjusted_plan()` | Отримання погодних умов із гарантованою відмовостійкістю. |

### `routers/privacy.py`

- API-маршрути Privacy Engineering та вимог GDPR (Articles 7, 15, 17).

| Функція | Призначення |
|---|---|
| `get_personal_data_export(subject_id, request, db, principal)` | Формує авторизований structured export персональних даних суб'єкта. |
| `anonymize_user(subject_id, request, db, principal)` | Виконує транзакційний та ідемпотентний workflow незворотної анонімізації суб'єкта. |
| `list_consents(subject_id, db, principal)` | Повертає список актуальних згод користувача. |
| `handle_grant_consent(subject_id, payload, db, principal)` | Реєструє надання згоди для конкретної мети обробки. |
| `handle_revoke_consent(subject_id, payload, db, principal)` | Негайно відкликає надану згоду (Zero Delay Revocation). |
| `get_history(subject_id, db, principal)` | Повертає історію аудиту змін згод (Accountability). |
| `send_marketing_digest(subject_id, db, principal)` | Маркетингова операція: виконується ТІЛЬКИ за наявності активної згоди MARKETING_EMAIL. |
| `track_optional_analytics(subject_id, db, principal)` | Збір розширеної аналітики: виконується ТІЛЬКИ за згоди OPTIONAL_ANALYTICS (ізоляція цілей). |

### `routers/runners.py`

Маршрути профілю бігуна та пульсових зон.

| Функція | Призначення |
|---|---|
| `get_runner_or_404(db, runner_id)` | Без додаткового опису. |
| `create_runner(payload, db)` | Без додаткового опису. |
| `list_runners(db)` | Без додаткового опису. |
| `get_runner(runner_id, db)` | Без додаткового опису. |
| `get_zones(runner_id, db)` | Без додаткового опису. |

### `routers/runs.py`

Маршрути тренувань: додавання, перелік, аналітика.

| Функція | Призначення |
|---|---|
| `serialize(run)` | Без додаткового опису. |
| `create_run(payload, db)` | Без додаткового опису. |
| `list_runs(runner_id, db)` | Без додаткового опису. |
| `run_details(run_id, db)` | Без додаткового опису. |
| `weekly(runner_id, db)` | Без додаткового опису. |
| `insights(runner_id, db)` | Без додаткового опису. |
| `intensity_breakdown(runner_id, db)` | Без додаткового опису. |

### `routers/shoes.py`

Маршрути обліку бігового взуття.

| Функція | Призначення |
|---|---|
| `to_dict(shoe)` | Без додаткового опису. |
| `runner_to_dict(runner)` | Без додаткового опису. |
| `create_shoe(payload, db)` | Без додаткового опису. |
| `list_shoes(runner_id, db)` | Без додаткового опису. |
| `shoe_status(shoe_id, db)` | Без додаткового опису. |
| `overview(runner_id, db)` | Без додаткового опису. |
| `retire_shoe(shoe_id, db)` | Без додаткового опису. |

## Пакет `app.services`

### `services/analytics.py`

Агрегована аналітика тренувань: тижневі зведення та тренувальне навантаження.

| Функція | Призначення |
|---|---|
| `week_start(day)` | Понеділок того тижня, до якого належить дата. |
| `session_load(distance_km, workout_type)` | Умовне навантаження однієї сесії: кілометри з коефіцієнтом інтенсивності. |
| `weekly_summaries(runs, limit)` | Групує тренування по тижнях і рахує ключові показники. |
| `volume_trend(summaries)` | Порівнює обсяг останнього тижня з попереднім. |
| `personal_bests(runs)` | Найшвидший темп на типових дистанціях серед усіх тренувань. |

### `services/gear.py`

Облік зносу бігового взуття та попередження про заміну.

| Функція | Призначення |
|---|---|
| `wear_percent(mileage_km, limit_km)` | Відсоток виробленого ресурсу пари. |
| `remaining_km(mileage_km, limit_km)` | Скільки кілометрів ще можна пробігти до рекомендованої заміни. |
| `mileage_limit(shoe, runner)` | Ліміт пробігу пари з поправкою на профіль бігуна. |
| `wear_status(ratio)` | Статус і рекомендація за часткою виробленого ресурсу. |
| `unknown_shoe_status()` | Без додаткового опису. |
| `retired_shoe_status(shoe)` | Без додаткового опису. |
| `check_equipment_status(shoe, runner)` | Повертає статус пари кросівок з урахуванням профілю бігуна. |
| `fleet_overview(shoes, runner)` | Зведення по всьому взуттю бігуна. |

### `services/heart_rate.py`

Пульсові зони: оцінка максимального пульсу та розрахунок зон за Карвоненом.

| Функція | Призначення |
|---|---|
| `estimate_max_hr(age)` | Оцінка максимального пульсу за формулою Танаки: 208 - 0.7 * вік. |
| `karvonen_zones(age, resting_hr)` | Пульсові зони за резервом серця (метод Карвонена). |
| `classify_hr(avg_hr, zones)` | Визначає номер зони для середнього пульсу тренування. |
| `zone_distribution(runs, zones)` | Розподіл часу тренувань за зонами у відсотках. |

### `services/pace.py`

Розрахунки темпу, спліт-таблиць та прогнозу результату на дистанції.

| Функція | Призначення |
|---|---|
| `pace_seconds_per_km(distance_km, duration_sec)` | Середній темп у секундах на кілометр. |
| `format_pace(seconds_per_km)` | Форматує темп у вигляді 5:24 /км. |
| `format_duration(duration_sec)` | Форматує тривалість у вигляді 1:23:45 або 23:45. |
| `speed_kmh(distance_km, duration_sec)` | Середня швидкість у км/год. |
| `predict_race_time(known_distance_km, known_time_sec, target_distance_km)` | Прогноз часу на цільовій дистанції за формулою Рігеля. |
| `split_table(target_distance_km, target_time_sec)` | Рівномірна розкладка по кілометрах для цільового часу. |
| `training_paces(threshold_pace_sec)` | Похідні тренувальні темпи від порогового (за логікою Деніелса, спрощено). |

### `services/plans.py`

Генератор індивідуальних планів підготовки до забігів 5 км / 10 км / 21 км.

| Функція | Призначення |
|---|---|
| `base_long_run_km(target_distance_km)` | Стартова довжина довгого бігу залежно від цільової дистанції. |
| `sessions_per_week(runner)` | Кількість тренувань на тиждень: травми мають пріоритет над рівнем. |
| `week_shape(week, weeks, long_run_km)` | Фаза тижня та довжина довгого бігу в ньому. |
| `session_profile(session, level, phase)` | Тип тренування та його частка від довгого бігу тижня. |
| `session_intensity(level, phase)` | Інтенсивність тижня залежно від рівня бігуна та фази плану. |
| `build_workout(session, level, phase, long_run_km)` | Одне тренування дня. |
| `generate_training_plan(runner, target_distance_km, weeks)` | Будує потижневий план тренувань. |
| `plan_volume(plan)` | Сумарний обсяг усього плану в кілометрах. |

### `services/report_builder.py`

ВИПРАВЛЕННЯ дублювання (Лаб.1, Завд.3, крок «повернення до PASS»).

| Функція | Призначення |
|---|---|
| `build_report_summary(runs)` | Єдина реалізація зведення, спільна для всіх форматів експорту. |

### `services/report_export_csv.py`

Опис модуля відсутній.

| Функція | Призначення |
|---|---|
| `build_csv_report(runs)` | Без додаткового опису. |

### `services/report_export_json.py`

Опис модуля відсутній.

| Функція | Призначення |
|---|---|
| `build_json_report(runs)` | Без додаткового опису. |

### `services/weather_client.py`

Клієнт для отримання погодних умов перед генерацією плану тренувань.

| Функція | Призначення |
|---|---|
| `get_weather_with_resilience(target_url, policy)` | Отримання погоди із застосуванням патернів Retry, Backoff та Fallback. |

## Пакет `app.privacy`

### `privacy/logging_config.py`

Конфігурація централізованого безпечного логування (Privacy by Design Logging).

| Функція | Призначення |
|---|---|
| `setup_privacy_logging(log_level)` | Ініціалізує політику безпечного логування для всіх логерів застосунку. |

### `privacy/policy_gate.py`

4 - Шлюз перевірки згод (Consent Policy Gate - GDPR Article 7).

### `privacy/sanitizer.py`

Модуль централізованого санітизування та маскування даних (GDPR Secure Logging).

| Функція | Призначення |
|---|---|
| `mask_email(email)` | Частково маскує адресу електронної пошти. |
| `mask_phone(phone)` | Частково маскує номер телефону для діагностики, зберігаючи префікс і останні цифри. |
| `sanitize_text(text)` | Санітизує довільний текстовий рядок: маскує email, телефони та замінює секрети на [REDACTED]. |
| `sanitize_value(val)` | Рекурсивно санітизує об'єкт будь-якого типу: dict, list, Pydantic, Exception, str тощо. |
| `sanitize_dict(data)` | Рекурсивно обробляє словник (структурований лог), застосовуючи правила політики безпеки. |

### `privacy/security.py`

Контроль доступу та автентифікація суб'єктів (Access Control & Subject Verification).

| Функція | Призначення |
|---|---|
| `get_current_principal(request, authorization, x_user_id, x_user_role)` | Витягує автентифікованого користувача із заголовків Authorization або X-User-Id. |
| `verify_subject_access(principal, subject_id)` | Перевіряє право доступу principal до даних subject_id (захист від IDOR). |

### `privacy/service.py`

2-  Сервісний шар реалізації вимог GDPR (Privacy Engineering Service).

| Функція | Призначення |
|---|---|
| `get_runner_or_404(db, runner_id)` | Отримує профіль бігуна за ID або повертає 404 без витоку деталей. |
| `export_personal_data(db, runner_id, actor_id, correlation_id)` | Формує структурований пакет персональних даних суб'єкта. |
| `anonymize_user_data(db, runner_id, actor_id, correlation_id)` | Виконує транзакційний та ідемпотентний workflow незворотної анонімізації. |
| `grant_consent(db, runner_id, purpose, policy_version, source)` | Реєструє надання згоди для конкретної мети із фіксацією версії та аудиту. |
| `revoke_consent(db, runner_id, purpose, source)` | Негайно відкликає згоду суб'єкта даних із фіксацією у журналі аудиту (Zero Delay). |
| `get_user_consents(db, runner_id)` | Повертає перелік актуальних згод користувача. |
| `get_consent_history(db, runner_id)` | Повертає повну історію змін згод (Accountability log). |

**Теги:** #api
