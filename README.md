# ai-skills

Личный каталог готовых AI-навыков: ссылки на оригиналы, короткие описания и команды установки. Копий чужих навыков здесь нет.

## Установка

Запускай из корня нужного проекта. Для Claude Code замени `codex` на `claude-code`, для Cursor — на `cursor`. Сначала просмотри исходник и скрипты, потом устанавливай только то, что нужно.

```sh
npx skills add gamedev-skills/awesome-gamedev-agent-skills --list
npx skills add gamedev-skills/awesome-gamedev-agent-skills -a codex --skill game-ui-ux
npx skills list
```

## Каталог

### Разработка и тестирование

- [Superpowers](development/superpowers.md)
- [Тестирование и архитектура](development/testing.md)

### Разработка игр

- [Выбор навыков по задаче](gamedev/router.md)
- [Общие дисциплины разработки игр](gamedev/core.md)
- [Godot](gamedev/engines/godot.md)
- [Unity](gamedev/engines/unity.md)
- [Производство и релиз](gamedev/production-release.md)
- [Жанры и игровые системы](gamedev/genres.md)
- [Unreal Engine 5](gamedev/engines/unreal.md)
- [Веб-игры](gamedev/engines/web.md)
- [Roblox](gamedev/engines/roblox.md)
- [Другие движки](gamedev/engines/other.md)
- [Godot Expert — Scenario](gamedev/engines/godot-scenario.md)
- [Unity Expert — Scenario](gamedev/engines/unity-scenario.md)

### Арт и интерфейсы

- [Blender Expert — Scenario](art/blender/scenario-expert.md)
- [Генеративные ассеты — Scenario](art/generation/scenario.md)
- [Арт-дирекшен и UI/UX](art/ui-ux.md)
- [Модели и ассеты в Blender](art/blender/asset-production.md)
- [Генерация изображений](art/generation/imagegen.md)

### Аудио

- [Игровой звук и музыка](audio/elevenlabs.md)

### Автоматизация

- [Python и генераторы](automation/python.md)

Чтобы добавить подборку, положи её в подходящую папку и добавь ссылку сюда.
