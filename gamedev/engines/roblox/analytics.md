# Аналитика и эксперименты

Использовать Creator Hub Analytics и AnalyticsService. Сначала продуктовые вопросы, затем events; не собирать лишние персональные данные, не записывать текст чата, платежные данные или секреты.

| Метрика | Смысл |
|---|---|
| DAU/MAU | Уникальные активные игроки за период |
| CCU | Одновременные игроки, не дневной охват |
| D1/D7/D30 | Возврат когорт по определению dashboard |
| Session length | Длительность сессии (median + distribution) |
| Conversion | Доля целевой когорты, совершившая действие |
| CPP, LTV | Стоимость привлечения/ценность игрока; одинаковые валюты и горизонты |

Funnel: first_join → tutorial_start → tutorial_complete → first_match_start → first_match_end → second_match_start. Уникальный funnel session ID, фиксированная последовательность шагов. Для повторных матчей отдельный matchId и агрегирование. Economy events: currency, source/sink, amount, balance после подтвержденной серверной операции. Custom events: mode, tier, result, error category; не плодить имена событий на каждую карту/предмет.

A/B: гипотеза, primary metric, guardrails (ошибки, удержание, fairness), стабильное распределение по userId, достаточная выборка/длительность, фиксированная версия. Не делать вывод по одному дню или CCU; учитывать mix стран, устройств, источников трафика. Не стимулировать искусственные показы.

См. [Roblox UA и реклама](../roblox.md#реклама-user-acquisition-и-монетизация).
Источники: [analytics](https://create.roblox.com/docs/production/analytics), [event types](https://create.roblox.com/docs/production/analytics/event-types), [funnels](https://create.roblox.com/docs/production/analytics/funnel-events), [economy](https://create.roblox.com/docs/production/analytics/economy-events), [observability](https://create.roblox.com/docs/production/analytics/observability).
