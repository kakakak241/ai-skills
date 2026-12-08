# Социальные механики и совместная игра

Использовать платформенные SocialService invite prompts, Players, party APIs при подтвержденной доступности, TeleportService для совместного перехода. Проверять eligibility и отсутствие возможности приглашения, предоставлять fallback (код комнаты). Приглашение не дает автоматически доступ к приватной комнате: проверить membership и вместимость на сервере.

- Группы/party: владелец, ready, kick до начала, transfer ownership, disconnect/reconnect, ограничение слотов. Не раскрывать приватный reserved access code.
- Coop: shared objectives, распределение наград по авторитетному результату, защита от AFK/duplicate rewards. Friend join не должен обходить закрытый матч.
- Чат через TextChatService и штатные правила платформы. Для пользовательских имен комнат, уровней и иных отображаемых строк использовать разрешенную серверную фильтрацию; предусмотреть отказ и модерацию.
- External links: использовать только поддерживаемые платформой места и допустимые форматы/аудитории; не помещать произвольные Discord-ссылки или обходные приглашения в UI без проверки актуальной политики. Не собирать внешние контакты детей.
- Spectator: видит только разрешенную информацию; не раскрывать скрытые зоны, приватную переписку и данные аккаунта.

Тесты: invite accepted/declined/unavailable, full room, expired code, blocked user, owner disconnect, cross-server party, reconnect, доступность на устройствах. Не имитировать успешную отправку приглашения при отказе API.
Источники: [SocialService](https://create.roblox.com/docs/reference/engine/classes/SocialService), [TextChatService](https://create.roblox.com/docs/reference/engine/classes/TextChatService), [Teleport](https://create.roblox.com/docs/projects/teleport), [Roblox Community Standards](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards).
