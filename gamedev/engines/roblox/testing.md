# Тестирование и Definition of Done

## Уровни
1. Чистые Luau unit/property tests: правила, экономика, state machine, сериализация, seed. TestEZ или небольшой runner, если совместим с окружением.
2. Integration: серверные сервисы с fake storage/clock/RNG; проверять повторы, отказ API и таймаут.
3. Studio Play/Run, Server & Clients: несколько клиентов, приватные данные, синхронизация, disconnect.
4. Device Emulator + реальные PC/mobile/gamepad: layout, ввод, FPS, память.
5. Опубликованный закрытый test universe: TeleportService, межсерверные комнаты, доступ к ассетам, реальные cloud-service права. Не использовать production DataStore для тестов без изоляции.

Для матчевой игры запускать batch seeded bots, сохранять failing seed, assert termination, pool/zone bounds, deterministic replay. Для физики — фиксированная сцена и допуски, а не обязательное побитовое совпадение движка.

## Отчет
В TEST_REPORT фиксировать commit, place/universe, версии, окружение, команды, число passed/failed/skipped, скриншоты/логи и нерешенные дефекты. Различать «код написан», «сборка прошла», «runtime проверен», «закрытая сессия проверена», «опубликовано». Не заявлять 1000 матчей пройденными, если только добавлен тест.

Критерии: базовый пользовательский сценарий от начала до конца, edge cases, отсутствие новых ошибок Output, проверка платформ и безопасности, документированный rollback. При недоступной Studio выполнить доступные статические проверки и назвать ограничение.

Источники: [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes), [TestEZ](https://github.com/Roblox/testez), [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler).
