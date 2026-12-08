# Инструменты разработки Roblox

| Инструмент | Назначение |
|---|---|
| Roblox Studio | Сцены, импорт, runtime, тесты, публикация |
| Rojo | File-based sync и сборка .rbxl/.rbxlx |
| Script Sync | Нативная синхронизация скриптов; альтернатива для части workflow |
| Rokit | Фиксация версий инструментов |
| Wally | Зависимости Luau |
| Luau LSP | Типы и диагностика в IDE |
| StyLua / Selene | Форматирование / lint (настроить Roblox std) |
| Studio MCP | Управление открытой Studio-сессией агентом |
| Open Cloud | Авторизованное управление ресурсами и API |

## Репозиторий
src/shared → ReplicatedStorage, src/server → ServerScriptService, src/client → StarterPlayerScripts; приватные шаблоны ServerStorage, UI StarterGui. В Git: project.json, исходники, lockfiles, конфиги, документация и тесты. Определить источник истины для каждой сцены: не редактировать один объект одновременно в Studio и файловом sync. Не удалять несинхронизируемые Instance без проверки Rojo.

```sh
rojo serve default.project.json
rojo build default.project.json -o Game.rbxlx
```

Команды требуют установки совместимой версии Rojo. Настроить sourcemap для LSP, закрепить версии инструментов, включить --!strict для нового кода по возможности. CI: формат, lint, typecheck, unit tests, Rojo build, артефакт сборки.

## Studio MCP
Использовать официальный MCP после локальной установки актуального Studio и подключения разрешенного клиента. Проверить выбранный place/universe, возможности, права, режим edit/play. Исследовать дерево и Output до изменений; после правки проверить playtest, скриншоты, ошибки. Если Studio/MCP недоступен, сообщить об этом; GitHub commit не равен запуску Studio или публикации. Open Cloud scopes выдавать минимально; не хранить ключи в Git, клиенте или логах. Публикация, расходы и destructive operations только в разрешенной области.

Источники: [Rojo в Creator Hub](https://create.roblox.com/docs/projects/rojo), [file-based workflows](https://create.roblox.com/docs/projects/file-based-workflows), [Studio MCP](https://create.roblox.com/docs/studio/mcp), [MCP Open Cloud](https://create.roblox.com/docs/studio/mcp-open-cloud), [Rojo](https://rojo.space/docs/v7/), [Wally](https://github.com/UpliftGames/wally), [Luau LSP](https://github.com/JohnnyMorganz/luau-lsp), [Luau](https://luau.org/).
