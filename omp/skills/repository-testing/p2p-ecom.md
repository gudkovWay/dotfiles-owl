- p2p/ecom: `/home/q/.config/worktrunk/projects/project-environment` is read-only
  by default (`wt env -- --profile admin-ui|admin-tests`). p2p admin tests need
  common + admin prepare; p2p UI needs common + selected role + selected app prepare.
  This three-root dev prerequisite was observed on p2p; it is not a full layer build.
- `--install --prepare` materializes only missing/stale prerequisites under
  the shared guard; per-root stamps reuse common/admin across profiles.
  Readiness checks every required output, including the app ESLint config.
  Test-ready is not hook-ready: p2p uses strict `wt commit` or an explicitly
  installed batch mode (`wt batch -- begin`, atomic commits, cumulative
  `verify`, checked fixes and cheap `check`), see starting-worktree-work §6b.
  Hook proof is not native-test/typecheck/UI/CI proof. Run affected checks after
  autofix on final content; no heavy verification on every atomic commit.
  No full build or shared writable output.
- ecom `admin-ui` uses its own backend. `admin-tests` is intentionally refused
  until its native test entrypoint is established; do not borrow p2p scripts.
- Installed `node_modules` without matching lockfile/Node/workspace evidence
  is unverified, not ready. No arbitrary reflink/copy fallback.
- Production build and Nuxt dev are different routes. Confirm the smallest
  working profile once; keep required steps, do not guess them away.
- `wt ui -- --app payscrow-admin --seconds 480` запускает конечный headless профиль;
  `--app payscrow-merchant|payscrow-provider` выбирает другое p2p-приложение.
  Без `--app` остаётся admin; ecom поддерживает только admin и не использует p2p-секреты.
  Readiness/prepare: `wt env -- --profile admin-ui|merchant-ui|provider-ui`;
  каждый UI-профиль готовит common + слой роли + выбранное приложение.
  `wt ui` и `wt dev -- --app=payscrow-admin` автоматически переиспользуют готовое
  окружение или выполняют только недостающие audited install/prepare перед
  запуском, в одном guarded/exclusive scope. Для merchant/provider выбрать
  соответствующее приложение. Создание worktree не запускает подготовку.
  Не запускать голый `npm ci` или `npm run dev` мимо этих entrypoints.
  Это reviewed owned headless профиль проверки UI-исправления по
  `rule://no-autotests`, а не ручной запуск личного desktop; sandbox/caps и
  проверка backend/fixture обязательны. Отдельный dev server вне профиля
  и видимые окна этим не разрешаются.
  server + Chromium + private HOME/XDG/bus в общем scope. Подключить browser API
  только к напечатанному `app.cdp_url`, не к личному relay/default managed browser.
  Записать напечатанный stop_file, закрыть owned tabs и дождаться teardown
  до другой тяжёлой проверки. `--dry-run` только показывает профиль.
  При CDP attach явно применить `tab.emulate({viewport: ...})` и сверить
  observe/geometry: initial open viewport при attach может не примениться.
  Ожидать реальный screen selector, а не networkidle в dev/HMR приложении.
- Пользовательский URL p2p dev — `http://localhost:<port>`, хотя owned listener
  привязан к 127.0.0.1. Backend preflight допускает localhost:3000, но не
  127.0.0.1:3000. Для другого порта проверять CORS, не отключать browser security
  и не считать сетевой отказ доказательством неверного пароля.
- Launcher readiness не доказывает экран: нужен конкретный сценарий, geometry,
  screenshot, console/network evidence и HMR после изменения. Без тестового
  доступа к защищённому экрану — именно этот экран `unverified`, без auth bypass.
- Авторизация p2p: источник ровно `/home/q/.secrets/<app>` —
  `payscrow-admin`, `payscrow-merchant`, `payscrow-provider`. Каталог `0700`,
  файл `0600`, принадлежат пользователю, без symlink. UTF-8, ровно две
  непустые строки: логин, затем пароль; конечный перевод строки допустим.
  Пустые файлы созданы для заполнения владельцем: не подставлять буквальные
  `login`/`password`, не перезаписывать существующую учётку.
  Launcher проверяет файл и выводит только `authentication.credentials_file`,
  `state` (`ready`/`empty`/`missing`) и флоу, никогда сами значения.
  `ready` означает только корректный формат, не проверенный пароль.
  До заявления «нет тестового доступа» проверить этот источник через `wt ui -- --dry-run`.
  После attach читать файл внутри локального eval без print/display/log,
  передавать строки непосредственно в browser fill `#username` и `#password`,
  нажать кнопку «Войти» один раз и дождаться ухода с `/login` И целевого
  screen selector. Не читать секрет через `read`/shell cat, не вставлять
  значения литералами в tool arguments, чат, environment или команды.
  Не сохранять auth request bodies, cookies, tokens, input values и DOM
  заполненной формы; не снимать скрин до ухода с login. При 2FA назвать
  недостающий второй фактор; при CORS/сети не объявлять пароль неверным.
  Сам launcher НЕ выполняет вход: его выполняет агент в owned CDP-браузере.
  `--capture` остаётся без авторизации. Empty/missing — конкретный prerequisite,
  не повод искать личные cookies или обходить auth.
- `wt ui -- --capture --seconds 480` — синхронный finite capture входной страницы
  без авторизации. Проверить screenshot/DOM на error overlay или пустой экран:
  Chromium exit 0 сам по себе не доказывает рендер. Такой capture не проверяет
  защищённый History, mobile details, tooltip или HMR.
- Для интерактивной dev/HMR проверки предпочитать CDP-профиль без `--capture`:
  ecom CLI capture упёрся в 120s timeout, тогда как owned CDP позволил увидеть
  login, desktop/mobile geometry и focus. Точная причина CLI timeout неизвестна;
  не повторять его вслепую и не объявлять общий capture надёжным для всех apps.
### p2p DEV permissions

Отсутствующее право у тестовой учётки — сначала штатная процедура через UI,
не автоматический запрос владельцу и не повод снимать PermissionGuard.

1. Scope: только backend DEV-стенда, разрешённого для текущей задачи, и учётка
   из `/home/q/.secrets/<app>`. Production, другой пользователь и глобальное
   редактирование пермишена этим не разрешены. Для LK merchant/provider выдачу
   выполнять через admin UI с её отдельными credentials, целевая учётка —
   email именно проверяемого LK, не admin по умолчанию.
2. До записи сверить backend и exact email/UUID/membership выбранного пользователя.
   Email брать приватно из credential source; не печатать пароль, токены или
   содержимое login-формы. Если логин не email, установить email через профиль
   вошедшей учётки; не угадывать пользователя по похожему имени.
3. Из проверяемой фичи определить точные permission keys; в разделе управления
   пользователями/ролями найти пользователя по email, открыть его доступы
   (в новом UI — карточка пользователя, вкладка `#permissions`), найти каждый
   ключ поиском. Доступна старая страница ролей — использовать её штатные controls.
4. Добавить только отсутствующие keys, необходимые сценарию. Не выбирать всё
   дерево, не выдавать wildcard/родительское право вместо точного, не копировать
   чужой полный набор. Не отзывать существующие права и не менять membership.
   Не путать выдачу с EditPermissionModal: active/description/2FA глобальны.
5. Сохранить штатной кнопкой, дождаться подтверждения; заново открыть доступы
   и подтвердить persisted keys. Частичный сбой не является успехом:
   перечитать состояние и не повторять уже подтверждённую выдачу вслепую.
6. Обновить контекст целевой учётки (штатный refresh/relogin при необходимости),
   затем повторить исходный сценарий. Изменение checkbox не доказывает доступ.
7. Отчёт без секретов: backend, приложение, добавленные keys, подтверждение
   сохранения и исходного сценария; user identifier маскировать.

Разовая авторизация задачи включает эти минимальные DEV grants без вопроса
на каждый ключ. Если управляющая учётка не имеет `permission.grand-revoke`,
backend отказал, требуется недоступная 2FA, право не существует/не подходит
membership или нельзя однозначно установить учётку/DEV backend — назвать
конкретный prerequisite. Не подменять отказ API-прямым запросом, auth bypass,
локальным mock доступа, отключением 2FA или изменением глобальной политики.
