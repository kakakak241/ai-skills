# Адаптивный матчмейкинг, MMR и регионы

Переносимое руководство для соревновательных игр, включая 8-player free-for-all автобаттлеры. Это архитектурные рекомендации, не утверждение о реализованном коде или проверенном runtime. Использовать вместе с [multiplayer](multiplayer.md), [networking-security](networking-security.md), [persistence](persistence.md), [card-games](card-games.md), [testing](testing.md), [analytics](analytics.md).

## Референсы

| Система | Публично описанные принципы | Что перенять |
| --- | --- | --- |
| Hearthstone Battlegrounds | Внутренний рейтинг для подбора восьми участников; видимый рейтинг и сезонная прогрессия могут отличаться от внутренней оценки | FFA ranking, учет силы всех соперников и неопределенности |
| Dota 2 | Glicko и Rank Confidence с обновления 7.33; региональный выбор поиска | Калибровка и доверие к оценке навыка |
| Valorant | Скрытый MMR, видимый ранг, предпочтения серверов с отображением задержки | Разделение skill и progression, качество соединения |
| CS2 | Premier CS Rating, Competitive skill groups, Trust Factor в экосистеме матчмейкинга Counter-Strike | Отдельный рейтинг режима, надежность игроков; не делать непрозрачный trust score без данных и возможности исправления |
| Amazon GameLift FlexMatch | Tickets, rule sets, batching, latency rules, time-based expansions, acceptance, session placement | Чистая оценка кандидатов отдельно от распределенного координатора и размещения |

Точные веса, пороги и алгоритмы Blizzard, Valve и Riot не опубликованы полностью. Не приписывать им собственные формулы. Регион аккаунта, регион очереди и физический регион сервера — разные сущности.

## Roblox: возможности и пределы

| Инструмент | Роль |
| --- | --- |
| Custom Matchmaking, latency и custom signals | Выбор подходящего публичного сервера при подключении; не сборка заранее определенного FFA лобби |
| MemoryStoreSortedMap / HashMap | Временные заявки, leases, reservations, registry комнат; TTL |
| MemoryStoreQueue | Очередь событий или заявок; учитывать повторную доставку и invisibility timeout |
| MessagingService | Best-effort уведомления, не источник истины |
| TeleportService / TeleportOptions | Перемещение на единый reserved destination; серверная проверка membership |
| DataStoreService / OrderedDataStore | Профиль рейтинга и долговременная история; лидерборд как производная проекция |
| Player:GetNetworkPing() | Измерение задержки до текущего сервера; проверить единицы и семантику one-way/RTT в актуальном API |
| DataModel.ServerRegion | Регион текущего сервера, если свойство доступно в целевом runtime; проверить документацию и fallback |
| LocalizationService:GetCountryRegionForPlayerAsync | Приблизительная страна по сетевому местоположению; не измерение пинга |
| Studio Network Simulation | Проверки задержек и потерь, не доказательство реального cross-region размещения |

Нативный подбор публичных серверов не заменяет координацию reserved matches. Не утверждать, что можно принудительно выбрать дата-центр reserved server или измерить RTT до каждого региона без подтвержденного API. Страна, локаль и пинг текущего сервера не равны пингу будущего матча. При отсутствии измерений использовать грубую географическую совместимость и признак confidence, не выдумывать значения в миллисекундах. Собирать агрегированные реальные замеры после подключения для калибровки оценок. Не требовать AWS, VPS или внешнюю БД для базового Roblox решения.

## Режимы и Automatic

- Quick Play: реальные игроки, приоритет задержки и времени ожидания; необязательный мягкий hidden skill signal, без жесткого MMR gate.
- Ranked: реальные игроки, skill spread и задержка, постепенное расширение. Не заполнять рейтинг ботами.
- Private Lobby: межсерверная комната по коду, без skill/geo ограничений; доступность платформы и вместимость проверять.
- Training: локальный запуск одного игрока с ботами, без очереди и изменения рейтинга.
- Automatic по умолчанию: глобальная аудитория, мягкое предпочтение региона; ручной выбор только если обоснован продуктом и технически обеспечен. Не дробить аккаунты, прогресс и рейтинг по регионам без необходимости.

## Rule expansion и score

Пример начальных порогов для нетребовательного к реакции 8-player autobattler, НЕ параметры коммерческих игр и НЕ гарантированный пинг Roblox:

| Ожидание, с | Quick RTT target, ms | Ranked RTT target, ms | Ranked отклонение от центра MMR |
| --- | ---: | ---: | ---: |
| 0–9 | 60 | 60 | 50 |
| 10–19 | 90 | 90 | 100 |
| 20–34 | 120 | 120 | 150 |
| 35–49 | 160 | 160 | 200 |
| 50–74 | 200 | 200 | 300 |
| 75+ | 300 | 250 | 400 |

Все числа в конфиге, с hard cap и явным timeout/cancel. При недоступных региональных RTT заменить критерий миллисекунд на категории совместимости (same/near/global/unknown), не симулировать точные измерения. Учитывать допустимые границы каждого игрока, включая только что вошедшего; если применяется oldest-ticket expansion, явно определить правила, чтобы не ухудшать качество для новичков очереди без предупреждения.

Оценивать группу целиком, не только пару с инициатором. Выбирать кандидатов в ограниченном окне (например, oldest-first anchor + несколько альтернатив из отсортированных buckets), проверять полный состав, затем минимизировать нормализованную стоимость:

- NetworkCost = комбинация mean RTT, max RTT, excess над лучшей достижимой задержкой и uncertainty penalty. Использовать только сопоставимые оценки для общего предполагаемого места размещения; без выбора региона оценивать совместимость, а не обещать placement.
- SkillCost = разброс MMR (max−min), среднее абсолютное отклонение и неопределенность. Явно различать ± от центра и max pairwise spread; ±100 означает диапазон шириной до 200.
- WaitBenefit = ограниченный бонус за возраст заявки, oldest-first fairness; не допускать starvation.
- Пример весов Quick: 0.75 network + 0.25 wait cost; Ranked: 0.55 skill + 0.35 network + 0.10 wait cost. Все признаки нормализовать и ограничить; weights — гипотеза, не доказанная оптимальность. Hard constraints проверять до score.

Не перебирать все комбинации C(n,8). Использовать bounded windows, shortlist, deterministic tie-break, ограничение времени вычисления. При низком онлайне расширять мягкие критерии быстрее на основании метрик, но не отменять safety constraints. Отдельные конфиги по режимам/версиям; обновление правил не должно портить активные reservations.

## Распределенная архитектура

Lobby servers → Global tickets → Pure MatchPolicy → Coordinator → Claim/Reservation → Teleport → Destination admission → Authoritative match → Durable result → Rating/leaderboard.

Ticket: ticketId, userId, sessionId/jobId, mode, createdAt, heartbeatAt, expiresAt, rating snapshot + revision, network signals + confidence, policyVersion, state. MMR, identity и mode allowlist валидировать на сервере. Один активный ticket на пользователя; повторный enqueue идемпотентен.

State machine: queued → claimed → accepting (опционально) → reserved → teleporting → admitted → completed; cancellation/expiry/failure с явной компенсацией. Использовать атомарные условные UpdateAsync на ключах, leases с expiry и fencing/version. MemoryStore не предоставляет общей транзакции на восемь независимых ключей: захватывать tickets по стабильному порядку, при конфликте освобождать только собственные claims, восстанавливать просроченные частичные reservations. Не выполнять внешние side effects внутри retryable UpdateAsync callback.

Один coordinator или ограниченное число workers с lease; не запускать агрессивное polling по каждому игроку. Соблюдать бюджеты MemoryStore, pcall, backoff/jitter, TTL и bounded scans. При падении worker восстановить состояние по authoritative records; MessagingService лишь ускоряет доставку.

Создать один reserved destination для всей группы, сохранить matchId, roster, состояние и TTL. Все исходные серверы читают одну reservation и телепортируют локальных участников к одному access code; код не отправлять клиенту. Destination проверяет серверный roster и UserId, не доверяет TeleportData. Учесть platform/cross-play ограничения, duplicate arrivals, timeout, partial teleport, TeleportInitFailed, retry/cancel/requeue с сохранением возраста заявки где это безопасно. Для Ranked не начинать неполный матч без явной политики; не начислять рейтинг за технически отмененную сессию. Reconnect допускается только авторизованному месту до окончания окна.

Private Lobby: публичный короткий room code → внутренний registry/owner/membership/capacity → один destination; атомарное занятие слотов, host transfer, TTL, rate limit на перебор кода. Training не зависит от cloud storage.

## Рейтинг FFA

Обычный Elo разработан для парных исходов. Для восьми индивидуальных мест рассмотреть OpenSkill (Plackett–Luce), TrueSkill или проверенную multiplayer адаптацию Glicko/Elo. Glicko в Dota не означает, что он автоматически подходит FFA без модели результатов. Проверить лицензию, численную стабильность и эталонные тестовые векторы перед портом в Luau.

Хранить mu (skill), sigma (uncertainty), gamesPlayed, ratingVersion, visible seasonal rating отдельно. Отображаемая шкала 1000 может быть преобразованием mu, а не внутренним параметром модели. Placement matches и высокая начальная sigma позволяют быстрее калибровать; опытные оценки меняются осторожнее. Обновлять по всем местам, силе соперников и ties, не фиксированным бонусом за место. Серверный итог должен включать полный порядок/группы ничьих, а не только победителя; определить одновременно выбывших и disconnect policy.

Сохранять immutable resultId и roster/placements/rating inputs в долговременном журнале до начислений. UpdateAsync для каждого профиля с идемпотентным resultId, revision и защитой от устаревших сессий; отдельные ключи не образуют транзакцию, поэтому иметь reconciliation и безопасный retry для частично примененного результата. Не допускать параллельных ranked матчей пользователя. OrderedDataStore — проекция, а не authoritative rating. Сезонный reset не обязан сбрасывать hidden skill.

## UX и аналитика

Один Automatic, выбор режима, время поиска, Cancel, статусы searching/match found/connecting/retry/error; не показывать фиктивный ETA/пинг. Match acceptance при наличии доказанной пользы; таймаут/отказ не должен терять очередь остальных. Anti-repeat как мягкий штраф при большом пуле; избегать блокировки малой аудитории. Не наказывать за единичный сетевой сбой как за умышленный abandon.

Собирать median/p95 queue time, completion и abandonment, candidate/claim conflict rate, teleport failure, reconnect success, mean/max/p95 actual RTT, prediction error, MMR spread, outcomes по skill buckets, rating calibration, invalid/duplicate result. Сегментировать по mode, population, coarse region, device и policy version; не собирать IP/лишние персональные данные. A/B с guardrails fairness, queue time и технические отказы; не менять пороги автоматически без ограничений и rollback.

## Реализация и тесты

Разделить MatchmakingConfig, pure MatchPolicy, RatingModel, TicketStore, Coordinator, ReservationService, TeleportAdapter, ResultService и UI. Инъекция clock/RNG/storage/teleport, тесты без внешних API. Сначала локальный match flow и Training; затем глобальные tickets и Quick, Private, рейтинговая модель и Ranked; затем уточнение latency signals и аналитика.

Проверить: 8 уникальных игроков; отсутствие двойного claim/start; cancel racing claim; stale heartbeat/lease; worker crash после частичного claim и после reserve; duplicate notification; partial teleport; неавторизованный join; missing RTT; extreme MMR; starvation; tie placement; duplicate/partial rating write; disconnect/reconnect; throttling. Нагрузочный seeded simulator с arrival rates и разными распределениями skill/region, сравнение queue p50/p95, spread и fairness. Studio mock/unit tests не заменяют закрытый опубликованный multi-server test. Документировать фактические результаты, версии API и ограничения.

## Источники и проверка API

- [Blizzard — Personal Rating in Hearthstone Battlegrounds](https://news.blizzard.com/en-gb/article/23239989/developer-insights-personal-rating-in-hearthstone-battlegrounds)
- [Valve — Dota 2 New Frontiers, Glicko](https://www.dota2.com/newfrontiers)
- [Riot — Competitive FAQ](https://support-valorant.riotgames.com/hc/en-us/articles/360047937633-Competitive-Mode-FAQ)
- [Valve — Trust Factor](https://blog.counter-strike.net/index.php/the-trust-factor/)
- [AWS — FlexMatch developer guide](https://docs.aws.amazon.com/gameliftservers/latest/flexmatchguide/match-intro.html)
- [AWS — FlexMatch rule set schema](https://docs.aws.amazon.com/gameliftservers/latest/flexmatchguide/match-ruleset-schema.html)
- [AWS — game session queues](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/queues-intro.html)
- [Roblox — Matchmaking](https://create.roblox.com/docs/matchmaking), [Memory stores](https://create.roblox.com/docs/cloud-services/memory-stores), [Teleport](https://create.roblox.com/docs/projects/teleport)
- [Roblox — Player](https://create.roblox.com/docs/reference/engine/classes/Player), [DataModel](https://create.roblox.com/docs/reference/engine/classes/DataModel), [LocalizationService](https://create.roblox.com/docs/reference/engine/classes/LocalizationService)
- [OpenSkill](https://openskill.me/), [Glicko](https://www.glicko.net/glicko.html)

Перед интеграцией заново проверять актуальные API, eligibility, квоты и семантику. Примеры порогов и архитектура не проходили runtime validation.
