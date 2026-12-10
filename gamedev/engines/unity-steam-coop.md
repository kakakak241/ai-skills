# Unity: физический кооператив в Steam — FishNet, FishySteamworks, MetaVoiceChat

Переносимый рецепт для PC PvE с 1–6 участниками и listen server. Не обязательный стек для всех проектов и не отчёт о проверенной совместимости. Сначала прочитать [архитектуру кооператива](../coop-architecture.md), [выбор стека](../coop-stacks.md) и [CLI](../../development/game-engine-cli.md). Документация провайдеров сверена 2026-12-10; версии закреплять после теста.

## Разделение ответственности

| Уровень | Инструмент | Не делает |
|---|---|---|
| Runtime | Unity 6 LTS, C#, URP, PhysX | Не решает сетевой авторитет автоматически |
| Репликация | [FishNet](https://github.com/FirstGearGames/FishNet) | Не предоставляет облачный игровой сервер |
| Транспорт | [FishySteamworks](https://github.com/FirstGearGames/FishySteamworks) + Steamworks.NET | Не заменяет репликацию и лобби |
| Online | Steamworks, Steam Matchmaking, invites, identity | Не мигрирует симуляцию при смене владельца лобби |
| Relay | [Steam Datagram Relay](https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay) | Не рассчитывает PhysX, не хранит мир |
| Голос | [MetaVoiceChat](https://github.com/Metater/MetaVoiceChat), FishNet provider, Opus | Не отдельный облачный голосовой сервис, не продукт Meta Platforms |
| Локальные тесты | Tugboat, несколько процессов | Не доказательство доступности SDR через интернет |

```mermaid
flowchart TD
 A[Gameplay: pure rules and simulation] --> B[FishNet adapters]
 V[Voice capture and playback] --> C[MetaVoiceChat FishNet provider]
 C --> B
 B --> D[TransportManager]
 D --> E[Tugboat: local testing]
 D --> F[FishySteamworks: Steam sessions]
 F --> G[Steam networking / relay]
 H[Steam identity and lobby] --> I[Session coordinator]
 I --> B
 I --> F
```

В Steam P2P описывает способ подключения транспорта; FishNet остаётся клиент-серверным на уровне игровой логики. Хост — одна из шести машин. В пределах одной сессии использовать один выбранный транспорт. Соло — тот же авторитетный gameplay без удалённых клиентов; при необходимости отдельный offline bootstrap без Steam.

## 1. CLI-first, но не editor-free

Официальные [Unity agent plugin](https://github.com/Unity-Technologies/unity-agent-plugin), [Unity skills](https://github.com/Unity-Technologies/skills), [Unity CLI 1.0](https://unity.com/cn/the-unity-cli-1.0-is-here) и пакет com.unity.pipeline позволяют агенту управлять редактором. Проверить наличие команды, версию CLI, редактор, модуль Windows и лицензию; команды и их аргументы сверять через help и документацию установленной версии. Официальный plugin предпочтительнее множества конкурирующих мостов. Установка и настройка agent plugin — явное действие пользователя, не скрытый побочный эффект. Unity Hub CLI, Unity CLI/Pipeline и Editor batch mode — разные инструменты.

Рабочая последовательность: чистый Git → правки C# и editor scripts → импорт/компиляция → EditMode tests → PlayMode tests → два процесса → build → реальный запуск. Сцены и prefab создавать редакторскими API; GUID и .meta сохранять, не переписывать Library. Изолированные checkout для параллельных агентов; не запускать два редактора для одного checkout. Установленные версии, manifest.json, packages-lock.json, ProjectVersion.txt фиксировать. Для визуального QA нужен рендерящийся клиент, микрофоны и скриншоты; batchmode не заменяет их.

## 2. Интеграция по этапам

1. Создать URP-проект и локальную тестовую сцену. Закрепить поддерживаемую Unity LTS, backend Mono/IL2CPP, версию FishNet. Проверить условия Unity Personal и лицензии пакетов по официальным страницам.
2. Добавить NetworkManager, TimeManager, TransportManager, стандартный Tugboat; зарегистрировать player prefab и остальные сетевые prefab. Проверить spawn/despawn, сцену, host + remote client, остановку сессии. Не менять сетевой стек одновременно с контроллером.
3. Подключить FishySteamworks совместимой версии; убедиться, что Steamworks.NET и нативная библиотека не дублируются. Инициализация Steam должна быть единственной, callbacks должны обслуживаться корректно; очищать подписки при выходе. Документация транспорта предписывает режим Peer to Peer для Steam relay. Проверить адресацию по Steam ID согласно установленному релизу, не смешивать со Steam lobby ID.
4. Добавить Steam lobby, приглашения и единый JoinIntent. Сначала Steam readiness, затем lobby create/join, проверка версии и вместимости, старт транспорта, подтверждение identity, загрузка сцены и spawn. Ошибки и отмена приводят к освобождению lobby и транспорта. Обрабатывать приглашение во время запущенной игры и при запуске по Steam.
5. Подключить MetaVoiceChat и соответствующий FishNetNetProvider по документации конкретного релиза. Проверить define, prefab, привязку к локальному владельцу, backend, зависимости Opus и опциональный RNNoise. Только локальный игрок захватывает микрофон; удалённый воспроизводит речь. Не добавлять второй голосовой transport.
6. Повторить тесты в экспортированном Windows player и на разных аккаунтах/сетях. В Steam test AppID не доказывает релизную конфигурацию собственного AppID. FishySteamworks README предупреждает об ограничениях тестирования двух Steam-клиентов на одной машине; для автоматизации использовать Tugboat. Проверять фактический маршрут и поддержку relay через диагностику текущего Steam SDK, а не наличие лобби.

## 3. FishNet: публичные API и алгоритмы

Источники: [TimeManager](https://fish-networking.gitbook.io/docs/fishnet-building-blocks/components/managers/time-manager), [Prediction](https://fish-networking.gitbook.io/docs/guides/features/prediction), [Controlling an Object](https://fish-networking.gitbook.io/docs/guides/features/prediction/creating-code/controlling-an-object). Названия API сверять с установленной версией. Ниже — инженерная модель использования, не описание закрытых внутренних алгоритмов.

| Система | Применение |
|---|---|
| NetworkObject / NetworkBehaviour | Идентичность и жизненный цикл реплицируемого объекта, связи с owner |
| TimeManager | Единые сетевые тики, tick delta; при prediction настроить управление физическим шагом TimeManager по документации |
| Replicate / Reconcile | Данные ввода по тику, авторитетный снимок, коррекция и повтор ещё не подтверждённых команд |
| PredictionRigidbody | Состояние и силы предсказываемого тела; применять документированный цикл сил и reconcile |
| NetworkTransform | Синхронизация и интерполяция трансформов там, где не используется конкурирующий writer |
| SyncTypes | Авторитетные значения и коллекции: здоровье, масса, состояние механизма |
| ServerRpc / ObserversRpc / TargetRpc | Намерения клиента, события наблюдателям, адресный ответ; RPC не заменяет durable state |
| ObserverManager / условия наблюдения | Видимость сетевых объектов; для малой карты начать с простой модели |
| SceneManager | Сетевой жизненный цикл сцен; готовность клиента перед spawn |
| TransportManager | Выбор транспорта, надёжные и ненадёжные каналы по поддерживаемым гарантиям |

Ввод (ось, кнопки, tick, sequence) → локальное предсказание → серверная проверка → симуляция → снимок с подтверждённым tick → восстановление состояния → replay ввода. Побочные эффекты (звук, частицы, расход ресурса, создание объекта) должны быть идемпотентными либо выполняться только при авторитетном подтверждении. Не проигрывать их повторно при replay.

**Динамические тела:** начинать с authoritative Rigidbody на хосте, удалённые представления интерполировать; не рассчитывать одну тележку независимо у каждого клиента. Для общего хвата сервер ведёт набор участников, силы, пределы и обработку disconnect. Передача ownership не тождественна передаче права определять правила. PredictionRigidbody может помочь, но не гарантирует детерминированность PhysX или автоматическую предикцию всего мира. Внедрять после сравнительного теста. Не применять одновременно prediction и NetworkTransform как независимых владельцев одной позы.

Стартовый эксперимент: simulation 30–60 Hz; удалённые snapshots 15–30 Hz; медленные параметры 2–10 Hz и немедленные важные переходы. Не фиксировать эти числа без измерений. Reliable для spawn, подтверждения ресурсов и редких переходов; unreliable для заменяемых снимков и чувствительных к задержке потоков, если библиотека поддерживает их. Late join получает baseline, не историю одноразовых RPC. Разделять визуальную позу и collider; не менять authoritative collider через render smoothing.

FishNet — source-available со своей [лицензией](https://github.com/FirstGearGames/FishNet/blob/main/LICENSE.md). Бесплатный уровень и платные функции сверять по [документации](https://fish-networking.gitbook.io/docs/). Не считать Pro обязательным для дружеского PvE; не копировать внутреннюю реализацию в другой фреймворк. Для Godot использовать публичную документацию, стандартные алгоритмы и собственную спецификацию с проверкой лицензий; это не гарантия юридического clean-room.

## 4. Голос

Микрофон → frame → кодек → FishNet provider → транспорт → jitter buffer/decode → AudioSource у удалённого персонажа. Реальный путь пакетов и правила подписки проверять в конкретной версии provider. Voice API отделить от gameplay и состояния mute; PTT, индивидуальный mute, deafened, выбор устройства, уровни, переподключение, обработка отсутствующего устройства. Не передавать голос надёжно с неограниченной очередью. Проверить актуальные гарантии канала и политику сброса устаревших аудиофреймов. Голос не должен блокировать симуляцию или подключение. Дистанция/occlusion на клиенте — не гарантия приватного канала: приватность требует фильтрации получателей до отправки. Не записывать PCM и идентификаторы устройств в публичные логи.

## 5. Архитектура проекта

```text
Assets/_Game/
  Core/             # session, lifecycle, common contracts
  Gameplay/         # pure rules, no Steam imports
  Characters/       # movement, input, presentation
  Interaction/      # grab, release, shared constraints
  Networking/       # FishNet adapters, prefab registration
  Online/Steam/     # identity, lobby, invites, transport setup
  Voice/            # provider and audio presentation
  World/            # environment, scene state
  Rendering/ Audio/ UI/
  Tests/ Editor/
Packages/
ProjectSettings/
docs/adr/
scripts/
AGENTS.md
```

Использовать asmdef для реальных границ и ускорения компиляции, не для каждой папки. Runtime state не хранить в общем ScriptableObject-конфиге. Для каждого значимого решения ADR: проблема, альтернативы, решение, причины, ограничения, тест. Не делать универсальный SDK до второго применения.

## 6. Release gate

| Проверка | Критерий |
|---|---|
| 1/2/4/6 игроков | Корректный spawn, управление только своим персонажем |
| RTT 50/100/150/200 ms, loss 1/3/5%, jitter | Нет накопления ошибок и двойных событий; измерять corrections и p95 |
| 100 активных тел, общий хват | Нет дублей, скачков после disconnect; тестировать нагрузку как гипотезу |
| Late join / reconnect / host exit | Полный baseline; старые команды отвергаются; выход или checkpoint, если миграции нет |
| Steam invite / реальные сети | Подтверждённый маршрут и успешное подключение не только в LAN |
| Голос | Реальные микрофоны, PTT/mute, occlusion, отключение устройства, mouth-to-ear и uplink |
| Windows build / IL2CPP при выборе | Чистая сборка, отсутствие ошибок native plugins, запуск вне Editor |
| 1080p60 | Измерение frame time в репрезентативной сцене, включая хост; не обещание до бенчмарка |

Затраты: Steam Direct, лицензия редактора при превышении применимого порога, пакеты и любые коммерческие сервисы проверяются отдельно. Для Steam-only listen server не планировать отдельную аренду compute или voice backend, если выбранный маршрут и условия Valve подтверждены. Relay — не выделенный игровой сервер. Не считать расходы на трафик/сервисы нулевыми для любого сценария.

Полезные ссылки: [FishySteamworks setup](https://fish-networking.gitbook.io/docs/fishnet-building-blocks/transports/fishysteamworks), [Steam lobbies](https://partner.steamgames.com/doc/features/multiplayer/matchmaking), [Steamworks.NET](https://github.com/rlabrecque/Steamworks.NET), [MetaVoiceChat](https://github.com/Metater/MetaVoiceChat). SteamDB и списки игр в README библиотеки — свидетельства поставки или заявленного использования, но не доказательство сетевой топологии, качества или совместимости нашего билда.
