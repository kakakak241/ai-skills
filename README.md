# AI Skills

Переносимая база знаний для AI-агентов: практические руководства, оригинальные навыки, инструменты, исследования и ресурсы. Основной фокус — разработка игр; также есть общая инженерия и веб-разработка.

## Начать здесь

- **Агенту:** прочитай [AGENTS.md](AGENTS.md), затем выбери маршрут в [router.md](gamedev/router.md).
- **Разработчику:** [как работать с Codex, MCP и Skills](development/CODEX_AI_AGENTS_GUIDE.md).
- **Найти конкретный материал:** [полный каталог](CATALOG.md) или [JSON-индекс](catalog.json) для программного поиска.

## Выбор по задаче

| Задача | Первое руководство | Дополнительно |
|---|---|---|
| Детально проверить план, идею или дизайн | [Grill Me / Grilling](development/grill-me.md) | [Superpowers](development/superpowers.md), [Game design](gamedev/evidence-based-game-design.md) |
| RPG, roguelike, tower defense, survival-crafting, game feel, save/load, Godot CI, Steam | [8 локальных игровых SKILL.md](gamedev/awesome-gamedev-skills.md) | [Жанры](gamedev/genres.md), [Godot](gamedev/engines/godot.md) |
| Придумать и проверить игру | [Game design](gamedev/evidence-based-game-design.md) | [Жанры](gamedev/genres.md), [core](gamedev/core.md) |
| Сюжет, диалоги, персонажи | [Narrative design](gamedev/narrative-design.md) | [Локализация Godot](gamedev/engines/godot-localization.md) |
| Godot | [Godot](gamedev/engines/godot.md) | [Scenario](gamedev/engines/godot-scenario.md), [ECS](gamedev/engines/godot-ecs.md) |
| Unity | [Unity](gamedev/engines/unity.md) | [Scenario](gamedev/engines/unity-scenario.md), [Steam co-op](gamedev/engines/unity-steam-coop.md) |
| Roblox | [Roblox](gamedev/engines/roblox.md) | [19 технических руководств](gamedev/engines/roblox/README.md) |
| Другой движок | [Agent-first stacks](gamedev/engines/agent-first-stacks.md) | [Unreal](gamedev/engines/unreal.md), [Web](gamedev/engines/web.md), [другие](gamedev/engines/other.md) |
| Производительность и массовые NPC | [Godot ECS](gamedev/engines/godot-ecs.md) | [C++](development/cpp.md), [эволюция](gamedev/evolutionary-artificial-life.md) |
| FPS, управление и отзывчивость | [FPS game feel](gamedev/fps-game-feel.md) | [Тестирование](development/testing.md) |
| Пиксельная графика, ретро, дизеринг | [Pixelation & Dithering](gamedev/pixelation-dithering-rendering.md) | [Pixelorama](art/pixelorama.md), [UI/UX](art/ui-ux.md) |
| 3D, материалы, ассеты | [Blender](art/blender/asset-production.md) | [PBR](art/materials/pbr-tools.md), [ресурсы](resources/README.md) |
| VFX | [Stylized VFX](gamedev/stylized-niagara-vfx.md) | [Пикселизация и визуальный QA](gamedev/pixelation-dithering-rendering.md) |
| Кооператив и сетевой код | [Co-op architecture](gamedev/coop-architecture.md) | [выбор стека](gamedev/coop-stacks.md), [голос](audio/metavoicechat-godot-architecture.md) |
| Воксели и физика материалов | [Voxel Games](gamedev/voxel-games.md) | [Hybrid terrain](gamedev/physics/hybrid-terrain-neural.md), [GPU DEM](gamedev/physics/gpu-dem.md) |
| Звук, музыка | [Game audio workflow](audio/game-audio-workflow.md) | [Music composition](audio/music-composition-skills.md), [SFX](audio/sound-effects.md) |
| Веб-продукт / микро-SaaS | [Next.js + TypeScript](development/nextjs-typescript-micro-saas.md) | [Тестирование](development/testing.md) |
| Сборки, тесты, релиз | [CLI движков](development/game-engine-cli.md) | [Superpowers](development/superpowers.md), [релиз](gamedev/production-release.md) |

## Структура

- `development/` — агентный workflow, код, архитектура, проверки и веб.
- `gamedev/` — геймдизайн, сценарии, производство, сетевые и игровые системы.
  - `engines/` — конкретные движки и интеграции.
  - `physics/` — специализированная физика и симуляции.
- `art/` — художественный pipeline, генерация, Blender, материалы, UI.
- `audio/` — звуковой и музыкальный pipeline.
- `automation/` — автоматизация.
- `resources/` — ресурсы, инструменты и лицензирование.

Это каталог и авторские справочники, а не массовое зеркало чужих SKILL.md. Отдельные оригиналы, явно добавленные для воспроизводимости, хранятся с проверенной лицензией и зафиксированным источником. Существующие пути сохранены.

## Подключить внешний навык

Из корня проекта сначала изучи оригинал, его лицензию и скрипты. Устанавливай только нужные навыки с разрешения владельца проекта.

```sh
npx skills add gamedev-skills/awesome-gamedev-agent-skills --list
npx skills add gamedev-skills/awesome-gamedev-agent-skills -a codex --skill game-ui-ux
npx skills list
```

Для другого агента проверь текущую документацию CLI. Не путай доступность навыка с его установкой.

## Развитие базы

[Правила добавления и проверки материалов](CONTRIBUTING.md).

```sh
python tools/catalog.py
python tools/catalog.py --check
```
