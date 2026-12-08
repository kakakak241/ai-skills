# Сетевая безопасность

Клиент — недоверенная среда. ReplicatedStorage доступен клиенту; секреты, скрытые руки соперника и серверные правила, которые не нужно раскрывать, держать на сервере. ServerScriptService и ServerStorage не реплицируются.

## Протокол
RemoteEvent для команд и репликации, RemoteFunction только когда нужен ответ и приемлемо ожидание; не блокировать критический серверный процесс вызовом клиента. UnreliableRemoteEvent подходит для некритичных частых сигналов, но не для покупок, результата или синхронизации экономики.

Запрос: action, requestId, matchId, revision, entityId, bounded payload. Идентификатор отправителя получать из первого параметра OnServerEvent, не из payload.

Порядок проверок: rate limit → allowlist действия → типы/длины/размер таблиц → конечность чисел (NaN/inf) → принадлежность матчу/объекту → фаза и revision → лимиты/ресурсы → атомарное изменение → acknowledgment и авторитетный snapshot/delta. Не yield между проверкой и мутацией без транзакционного механизма. Хранить ограниченное окно requestId для защиты от повторов. Не логировать секреты и личные данные.

## Античит
- На сервере проверять дистанции, cooldown, скорость, цену, владение и допустимость переходов. Для физики учитывать network ownership и задержку.
- Не отправлять скрытую информацию клиенту с надеждой, что GUI ее не покажет.
- Наблюдать аномалии, корректировать невозможные действия, применять санкции пропорционально уверенности. Не банить по одиночному сетевому сбою.
- Для покупок доверять ProcessReceipt, не клиентским событиям закрытия окна покупки.
- Пользовательский текст и создаваемый контент проверять по правилам платформы и использовать штатную фильтрацию текста.

Тесты: malformed payload, spam, NaN, чужой entityId, повторный requestId, старая revision, смена раунда, disconnect, повторная покупка. Проверять, что не меняются деньги, здоровье и чужие данные.

Источники: [client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary), [remote events](https://create.roblox.com/docs/scripting/events/remote), [server detection](https://create.roblox.com/docs/scripting/security/server-side-detection), [data model](https://create.roblox.com/docs/projects/data-model).
