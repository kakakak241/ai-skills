# Монетизация

| Модель | Применение |
|---|---|
| Passes | Разовая покупка постоянного права |
| Developer Products | Повторяемые покупки |
| Subscriptions | Периодическое право, проверять текущую доступность |
| Private servers / paid access | Платный доступ при доступности модели |
| Rewarded ads / Immersive ads | См. отдельное руководство |

Для соревновательной игры предпочтительно продавать косметику, оформление поля, эффекты и supporter perks без преимущества в бою. Четко описывать, что входит в покупку. Не делать ошибочные цены или навязчивые prompts; региональные цены и сведения о продукте запрашивать штатным API. Соблюдать возрастные/региональные правила, политики случайных платных предметов и ограничения рекламы.

## Надежное начисление
Единый серверный MarketplaceService.ProcessReceipt. Validate productId и игрока, проверка receiptId, устойчивое идемпотентное начисление, PurchaseGranted только после гарантированного результата, иначе NotProcessedYet. Не доверять PromptProductPurchaseFinished как доказательству покупки. Не выдавать повторно при reconnect. Для passes проверять ownership, для подписок актуальный entitlement; не хранить флаг бессрочно.

Различать gross spend, net Robux, fees, eligible Earned Robux и денежную выплату DevEx; не использовать фиксированные комиссии или обменные курсы без текущей проверки. Не обещать право вывода из конкретной страны. Не запускать платные кампании без разрешенного бюджета.

Тесты: отказ, повтор receipt, offline player, неизвестный product, временный сбой DataStore, отмена, истечение подписки, региональная цена, отсутствие рекламы. См. [реклама](../roblox.md#реклама-user-acquisition-и-монетизация).
Источники: [developer products](https://create.roblox.com/docs/production/monetization/developer-products), [passes](https://create.roblox.com/docs/production/monetization/passes), [MarketplaceService](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService), [monetization](https://create.roblox.com/docs/production/monetization).
