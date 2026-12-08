# Мультиплеер и лобби

Roblox предоставляет размещение игровых серверов и репликацию, но не реализует автоматически правила матча, пользовательские комнаты и восстановление соединений.

| Задача | Инструмент |
|---|---|
| Комната внутри одного сервера | Серверная таблица с membership |
| Межсерверный каталог комнат | MemoryStore HashMap/SortedMap + TTL |
| Очередь игроков | MemoryStoreQueue |
| Уведомления между серверами | MessagingService (не источник истины) |
| Изолированный матч | TeleportService, TeleportOptions |
| Долговременный прогресс | DataStoreService |

## Межсерверный протокол
- Состояния комнаты: open → locking → teleporting → in_match → closed. Короткий публичный код отличается от внутреннего matchId и приватных данных телепорта.
- Запись содержит owner, version, members, capacity, expiresAt. Изменять членство и захват комнаты атомарно; назначать владельца заново, очищать протухшие записи.
- Сначала создать/получить единый reserved destination, затем записать серверное разрешение на вход с ограниченным сроком. Для игроков из разных серверов все исходные серверы должны использовать один destination; отдельный ShouldReserveServer на каждом создаст разные матчи.
- TeleportAsync вызывать на сервере. Передавать минимум данных; валидировать userId, matchId и membership на принимающем сервере. Не доверять TeleportData как кошельку, инвентарю или разрешению.
- Обрабатывать pcall, TeleportInitFailed, частичный переход группы, ограниченные retries с backoff, истечение комнаты, отсутствие владельца. Защищаться от двойного запуска и повторной обработки очереди.
- Сохранять единый resultId для начисления прогресса; повторный результат не должен выдавать награду дважды.

Сначала реализовать одиночный сервер и ботов; затем реальные сессии из разных серверов. Телепорты проверяются в опубликованном закрытом тестовом окружении, а не только Studio. Нативный matchmaking выбирает подходящий публичный сервер и не заменяет собственную систему комнат.

Источники: [Teleport](https://create.roblox.com/docs/projects/teleport), [private servers](https://create.roblox.com/docs/projects/teleport-private-servers), [MemoryStore](https://create.roblox.com/docs/cloud-services/memory-stores), [matchmaking](https://create.roblox.com/docs/matchmaking), [MessagingService](https://create.roblox.com/docs/reference/engine/classes/MessagingService).

Для автоматического поиска, latency/skill scoring, FFA рейтинга и распределенного claim protocol см. [адаптивный матчмейкинг](matchmaking.md).
