# Карточные игры и автобаттлеры

Применять card-game, game-ai, game-ui-ux, roblox-networking и тестирование. Механики можно изучать на примерах, но персонажи, изображения, музыка и бренд должны быть оригинальными или лицензированными.

## Модель
CardDefinition: id, tier, baseAttack, baseHealth, artId, localizationKey. CardInstance: instanceId, definitionId, owner, zone, modifiers. Не использовать definitionId как уникальный key. GameCore (чистый Luau) → MatchController → NetworkAdapter → View. Общий конечный пул копий; продажа, обновление магазина и выбывание возвращают положенные копии. Инвариант: pool + все реальные зоны = первоначальный запас; боевые копии и ghost не входят в физический пул.

## Матч
Lobby → HeroSelection → Preparation → Combat → Results → следующая подготовка/Final. Серверный deadline; клиент показывает таймер, но не запускает переход. Порядок атаки, выбор первого, случайная цель, одновременный обмен уроном, удаление мертвых и ничья формализованы. Боевой движок получает копию поля, seed/RNG и правила; выдает события, итог и статистику. Ограничение количества действий и раундов; явная политика ничьей, odd players/ghost, simultaneous elimination и disconnect.

## Экономика и боты
- Сначала только buy/sell/play/reorder/refresh/freeze/upgrade и attack/health. Все цены, лимиты, tier pools и cap урона в конфигурациях.
- Боты используют тот же API, что человек, без чтения скрытых данных соперника. Начать с эвристик полезности, кривой золота, заполнения поля и ограниченного поиска; внешние LLM не нужны.
- Эффекты позже: упорядоченная очередь событий, явные trigger windows, запрет бесконечной рекурсии, лимит событий и deterministic ordering.
- Баланс проверять тысячами seeded матчей; фиксировать win rate по стратегиям, median rounds, tie rate, hero damage, gold efficiency, pick rate. Тесты не заменяют реальный playtest.

## UI
Drag ghost, зона продажи, подсветка, preview; анимация атаки перемещает карту к цели и обратно, урон/смерть по событиям сервера. Не раскрывать руки и магазин противника. Арт и статы отделены; уникальные иллюстрации и manifest с правами и Asset IDs.

Проверки: pool conservation, nonnegative gold, bounded zones, deterministic replay, combat immutability, termination, reconnect/disconnect, stale revision, 1 human + bots и полный multiplayer match.
См. [жанровые навыки](../../genres.md), [UI](ui.md), [безопасность](networking-security.md), [тестирование](testing.md).
