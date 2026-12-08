# Сохранения и облачное состояние

| Сервис | Использование |
|---|---|
| DataStoreService | Долговременный профиль, прогресс, инвентарь |
| OrderedDataStore | Числовые leaderboard entries |
| MemoryStoreService | Временные комнаты, очереди, leases, cache с TTL |
| MessagingService | Межсерверные уведомления |

Профиль: schemaVersion, userId, revision, currencies, unlocks, settings; миграции по версиям. Серверная загрузка через pcall, retries с backoff/jitter и проверка request budgets. При ошибке загрузки не создавать пустой профиль с последующей перезаписью реальных данных.

Использовать UpdateAsync для read-modify-write; callback не yield, может выполняться повторно, не должен содержать необратимых внешних side effects. Для конкурирующих серверов продумать session lock/lease с expiry и защитой от устаревшего владельца. Autosave по интервалу с jitter + PlayerRemoving + BindToClose (ограниченное время); сохранять dirty profiles, не каждое действие отдельно.

Покупки и результаты: идемпотентный receipt/resultId, награда и отметка обработки в устойчивой атомарной записи; не обещать транзакцию между несколькими ключами DataStore. Очереди и MemoryStore не являются долговременной базой. OrderedDataStore — проекция для рейтинга, профиль источник истины.

Тесты: duplicate receipt, concurrent save, disconnect, server crash, throttling, migration, unavailable storage, expired lease. Не включать доступ Studio к production-хранилищу без отдельного разрешения; использовать test universe/namespace. Не хранить ненужные персональные данные.

Источники: [Data stores](https://create.roblox.com/docs/cloud-services/data-stores), [Memory stores](https://create.roblox.com/docs/cloud-services/memory-stores), [choose cloud services](https://create.roblox.com/docs/cloud-services/data-stores-vs-memory-stores).
