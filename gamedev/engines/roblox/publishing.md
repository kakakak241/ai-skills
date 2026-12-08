# Публикация и управление версиями

Experience/universe объединяет places; placeId не равен universeId. Git commit, локальная сборка, publish place и открытие доступа — разные операции.

## Release pipeline
1. Проверить repo/branch, целевой universe/place, владельца/группу, доступы и changelog. Сделать backup исходного place и отметить текущий опубликованный номер версии.
2. Rojo build или Studio sync; проверка иерархии, ассетов, лицензий, скриптов, Content Maturity, device support, локализации.
3. Studio → закрытый test place/universe; проверить обычным аккаунтом, multiplayer, teleports, DataStore isolation, receipt handling, device UX.
4. Публиковать только разрешенную версию в указанное место; не переключать приватную игру в public без явного согласия. Проверять доступность и требования текущего Creator Hub, включая возраст/верификацию и анкету.
5. Записать git SHA, place version, дата, изменения, тесты и rollout/rollback. Мониторить ошибки, retention, crashes. Старые серверы могут продолжать предыдущую версию; обеспечить совместимость протоколов и миграций либо контролируемый restart.
6. При откате восстановить известный рабочий place version и проверить совместимость данных; откат кода не откатывает автоматически покупки и DataStore.

Open Cloud/Studio MCP могут управлять частью workflow при достаточных правах. Не обещать publish без реального подтверждения. Не запрашивать пароли/2FA, хранить токены только локально/в секретах CI.

Источники: [Studio](https://create.roblox.com/docs/studio), [Creator Hub](https://create.roblox.com/), [publishing](https://create.roblox.com/docs/production/publishing/publish-experiences-and-places), [Open Cloud](https://create.roblox.com/docs/cloud).
