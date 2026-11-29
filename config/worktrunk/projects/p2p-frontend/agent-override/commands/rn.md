# Release Notes

Генерируй release notes для этого монорепо.

## Шаг 1 — определи диапазон

Если диапазон не указан, используй два последних `release-*` тега. Если их недостаточно — назови недостающую границу и спроси её, не выдумывай релиз.

```bash
git tag --list 'release-*' --sort=-version:refname
```

Если указан один тег — это FROM, TO = HEAD.  
Если указано два — FROM и TO явно.

## Шаг 2 — собери данные

```bash
# Все коммиты в диапазоне
git log FROM..TO --format="%h|%an|%s" --no-merges --reverse

# Все release-теги внутри диапазона (для обзора хотфиксов)
git tag --list 'release-*' --sort=version:refname

# Коммиты между конкретными тегами (повтори для каждой пары)
git log TAG_PREV..TAG_NEXT --format="%h|%an|%s" --no-merges --reverse
```

Запомни, какие коммиты попали в хотфикс-теги (4.9.1, 4.9.2, …) — они уже задеплоены.

## Шаг 3 — структура (двухуровневая)

Группировка **двухуровневая**, сверху вниз по важности:

1. **Проект / слой** (`═══` заголовок) — верхний уровень.
   - База — `scope` из conventional commit: `provider-layer`, `admin-layer`, `common-layer`, `psc`, `cascade`, …
   - Но порядок секций и пометку `· новый проект` определяй **по смыслу/важности**, а не механически по scope. Новый крупный модуль (которого раньше не было) идёт первым с пометкой `· новый проект`.
   - Типичный приоритет: новый проект → app-слои с пользовательскими фичами (`admin-layer`, `psc`) → `common-layer` (shared/инфра) внизу.
   - Мелкие shared-утилиты (FileUpload/Export, ComboBox/Методы, общие фиксы) сворачивай под `common-layer`, даже если scope коммита был app-слоя.

2. **Глобальная фича** (`[Название]`) внутри проекта.
   - Группируй по смысловой области. Названия — описательные фразы, русский язык.
   - У крупных фич добавляй 1–2 строки описания под заголовком (что это и зачем), особенно для нового функционала.

## Шаг 4 — правила распределения коммитов

- **refactor** → сворачивается **в ту фичу, которую он обслуживает** (отдельной секции «Рефактор» не делаем). Например, вынос auth/login в shared, extract bulk storage — это часть соответствующей фичи.
- **fix внутри новой фичи** → это НЕ фикс, а часть фичи. Сворачивай в саму фичу (раздел/виджет раньше не существовал — фиксы по нему были просто процессом разработки). НЕ выноси в отдельную секцию фиксов.
- **fix существующей функциональности** (то, что уже работало в прошлом релизе) → отдельная группа `[Мелкие фиксы]` внутри соответствующего проекта/слоя.
- **коммиты, уже вышедшие хотфиксами** (попавшие в release-теги внутри диапазона) → показывай **только** в «Обзоре хотфиксов», НЕ дублируй в основных секциях проектов. Основные секции = то, что новое в релизе и ещё не задеплоено.
- chore / wip / return apibase / temp / lockfile / docs-инфра / tooling-коммиты — пропускай.
- Если коммит заканчивается на `[PSC]`, `[PCR]`, `[GH]`, `[LP]` — сохрани этот тег в тексте.
- Убирай бэктики и префикс типа (`feat:`/`fix:`/`refactor:`) из описаний — оставляй суть.

## Автор-мап

| git username | telegram |
|---|---|
| gudkovWay | @IuriiGudkov |
| IuriiGudkov | @IuriiGudkov |
| k1llah | @k1llah |
| Andy Tate | @k1llah |

Для остальных: `@{username}`.  
Автор группы — по большинству коммитов внутри неё. Если в группе есть отдельные коммиты другого автора — помечай их инлайном `[k1llah]` в конце строки.

## Шаг 5 — формат вывода

**Всегда** выводи весь RN внутри код-блока (```), чтобы markdown-рендер не превращал отступы в списки и не дорисовывал дефисы к заголовкам фич (баг проявляется на 2-й и последующих фичах, идущих сразу после буллетов). Без код-блока вывод ломается.

Строго следуй формату, plain text, без markdown:

```
● RN

  ═══════════  Project · новый проект  ═══════════

    [Глобальная фича] — @Author
    Краткое описание крупной фичи: что это и зачем (1–2 строки).
  - abcd1234 описание коммита
  - abcd1234 описание коммита (refactor свёрнут сюда же)
  - abcd1234 описание коммита (fix-в-процессе свёрнут сюда же)

    [Следующая фича] — @Author
  - abcd1234 описание

  ═══════════  admin-layer  ═══════════

    [Фича] — @Author
  - abcd1234 описание

  ═══════════  common-layer · shared  ═══════════

    [Фича / рефактор-направление] — @Author
  - abcd1234 описание
  - abcd1234 описание [k1llah]

    [Мелкие фиксы] — @Author
  - abcd1234 описание

  ═══════════  Обзор хотфиксов: X.X.X → Y.Y.Y  ═══════════

    X.X.X → X.X.X+1 — @Author
  - abcd1234 описание
  - abcd1234 описание

    X.X.X+1 → X.X.X+2 — @Author
  - abcd1234 описание

  ═══════════
```

- Заголовок фичи — **всегда** `    [Название] — @Author` (4 пробела отступа, без ведущего `- `). Дефис `- ` ставится ТОЛЬКО перед буллетами коммитов. Все фичи оформляются одинаково, первая и последующие — без исключений.
- Проект без коммитов (после вычета хотфикс-дублей) — пропускай.
- В обзоре хотфиксов — схлопывай wip/dev-шум в один bullet, если тег большой (>10 коммитов).
- Версии в заголовке хотфиксов без префикса `release-`, только цифры: `4.9.0 → 4.9.5`.

## Пример готового вывода

```
● RN

  ═══════════  Payscrow Provider · новый проект  ═══════════

    [Раздел провайдера] — @IuriiGudkov
    Новое рабочее пространство провайдера: страницы providers / deals / users,
    общий слой, навигация и права (balance под provider.read.full).
  - ab775df1 add payscrow-provider app and shared layer
  - a89b3f79 add providers page, move interfaces to common
  - f83ed7ec extract api composables and centralize types
  - ced1beb3 fix users, deals, and providers page layout

    [Bulk-обновление сделок] — @IuriiGudkov
    Массовое обновление статусов сделок: модалка, прогресс по SSE, сохранение
    задачи между перезагрузками, retry при ошибке, warning при уходе.
  - dedffe1d add bulk order update and order status modal
  - ee46f491 extract bulk storage and SSE stream into dedicated modules
  - 912d7f79 extract onReset in bulk widget, use import icon, fix svg fill color

  ═══════════  admin-layer  ═══════════

    [User Account & Профиль] — @IuriiGudkov
  - c23acf18 add copy icon to email field in user account
  - 49dc3019 extract UserAccountBase and action sub-components

  ═══════════  common-layer · shared  ═══════════

    [Авторизация / 2FA / Login — вынос в shared] — @IuriiGudkov
  - ed64b883 extract login logic into shared composable and component
  - 1a6b0218 centralize auth middleware and fetch plugin
  - 47c817dd remove duplicate fetch plugin causing $api redefine error [k1llah]

    [Мелкие фиксы] — @IuriiGudkov
  - 210a81dc remove duplicate disabled prop in Combobox

  ═══════════  Обзор хотфиксов: 4.9.0 → 4.9.5  ═══════════

    4.9.0 → 4.9.1 — @IuriiGudkov
  - 7170617e add telegram id field to user account form
  - c8c53110 OTP input — push-password-manager-strategy

    4.9.2 → 4.9.3 — @IuriiGudkov
  - 0a858c91 remove currency filter from priority cascade content
  - 6ad4b13b invert permission check for edit integration confirm button

  ═══════════
```
