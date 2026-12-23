# ai-skills

Каталог готовых AI-навыков: ссылки на оригиналы, короткие описания и команды установки. Копий чужих навыков здесь нет.

Также здесь собраны полезные сайты, бесплатные ассеты и инструменты для разработки игр.

## Начало работы с AI-агентами

- [Codex, AI-агенты, MCP и Skills — полное руководство](development/CODEX_AI_AGENTS_GUIDE.md) — для начинающих: модель и агент, инструменты и MCP, установка Skills, AGENTS.md, плагины, контекст, разрешения, Windows, GitHub, постановка задач и практический workflow.

## Основные наборы

| Набор | Зачем нужен |
|---|---|
| [Superpowers](development/superpowers.md) | Планирование, отладка, тесты и ревью. |
| [Scenario Godot Expert](gamedev/engines/godot-scenario.md) | Сцены, GDScript, UI, рендер и экспорт Godot. |
| [Scenario Unity Expert](gamedev/engines/unity-scenario.md) | Сцены, C#, UI, мобильные сборки и проверка в Unity. |
| [Scenario Blender Expert](art/blender/scenario-expert.md) | Модели, UV, материалы, риг и экспорт. |

## Установка

Запускай из корня нужного проекта. Для Claude Code замени `codex` на `claude-code`, для Cursor — на `cursor`. Сначала просмотри исходник и скрипты, потом устанавливай только то, что нужно.

```sh
npx skills add gamedev-skills/awesome-gamedev-agent-skills --list
npx skills add gamedev-skills/awesome-gamedev-agent-skills -a codex --skill game-ui-ux
npx skills list
```

## Каталог

### Ресурсы для разработки игр

- [Realistic FPS Assets — модели, PBR и MCP-поиск](resources/realistic-fps-assets.md) — IRONLINE, Poly Haven API, 3D Asset Server, Sozai и каталог лицензий.

- [Game Development Resources](resources/README.md) — 3D-модели, PBR, спрайты, UI, шрифты, анимации, SFX, музыка, сэмплы, программы и документация; правила лицензирования.
- [itch.io — ассеты, инструменты, демо и публикация](resources/itch-io.md).

### Разработка и тестирование

- [Next.js + TypeScript — AI-first Web Development & B2C Micro-SaaS](development/nextjs-typescript-micro-saas.md) — Agent Skills, архитектура, SEO, платежи, безопасность, тестирование и релиз.

- [C++ — системная разработка и игровые ядра](development/cpp.md) — Agent Skills, CMake, тестирование, SIMD, GDExtension, Unreal C++ и Vulkan Compute.
- [Superpowers](development/superpowers.md)
- [Тестирование и архитектура](development/testing.md)
- [Unity и Godot из терминала](development/game-engine-cli.md) — CLI, headless-тесты, сборка и workflow для AI-агентов.

### Разработка игр

- [Pixelation, Dithering & Stylized Rendering](gamedev/pixelation-dithering-rendering.md) — пикселизация, Bayer/Blue-noise/Error-diffusion dithering, Godot 2D/3D, обработка фото и видео в игровые ассеты, AI-assisted pipeline и visual QA.

- [Narrative Design — сюжет, сценарии, режиссура и диалоги](gamedev/narrative-design.md) — реактивное повествование, персонажи, roguelike, локализация и источники.

- [Agent-first game development — движки, Rust, графика и автономные агенты](gamedev/engines/agent-first-stacks.md) — сравнительный каталог, библиотеки, CLI/MCP, Playwright и протокол бенчмарков.

- [AI Game Studio — агенты, MCP и генерация ассетов](gamedev/ai-game-studio-tools.md) — Claude Code Game Studios, Unreal Engine Skills, Blender MCP, Godot-MCP, Audio2Face-3D, ACE-Step и workflow для Codex.

- [Эволюционные игры и искусственная жизнь](gamedev/evolutionary-artificial-life.md) — генетическая морфология, MAP-Elites, noisy fitness, искусственная жизнь и воспроизводимые эксперименты.

- [Выбор навыков по задаче](gamedev/router.md)
- [Общие дисциплины разработки игр](gamedev/core.md)
- [Evidence-Based Game Design — геймдизайн, плейтесты и производство](gamedev/evidence-based-game-design.md) — MDA, SDT, Riot/Valve/Ubisoft, этапы разработки, гипотезы и эксперименты по FPS-ролям и перкам.
- [FPS Game Feel — управление, оружие, анимации и измерения](gamedev/fps-game-feel.md) — исследования, технические методы, Godot, критерии приёмки и A/B-тестирование.
- [Stylized Niagara VFX — методы и адаптация для Godot](gamedev/stylized-niagara-vfx.md) — оригинальный Unreal Niagara workflow, многослойные эффекты, flipbooks, сопоставление с концептом и тесты анимации; с учётом ограничений лицензии и движка.
- [Кооперативные 3D-игры](gamedev/coop-architecture.md) — переиспользуемое сетевое ядро, физика и голос; [стеки и проверки релиза](gamedev/coop-stacks.md).
- [Unity Steam Co-op — FishNet, FishySteamworks, MetaVoiceChat](gamedev/engines/unity-steam-coop.md) — CLI-first, сетевые API, интеграция, физика, голос и релизные тесты.
- [Social Co-op — системные механики и прототипирование](gamedev/coop-gameplay-prototyping.md) — изменяемое тело, температура, спасение и проверка игрового цикла.
- [Hybrid Terrain & Neural Physics](gamedev/physics/hybrid-terrain-neural.md) — интерактивный песок и грунт, готовые модели, GPU MPM, процедурный upsampling и бенчмарки.
- [Voxel Games — арт-дирекшен, ассеты, рендеринг и разрушение](gamedev/voxel-games.md) — Drearystate/Vengi, опыт Teardown и Cloudpunk, meshing, свет, кооператив и критерии качества.
- [Воксельный грунт и гранулярная симуляция](gamedev/physics/voxel-granular-simulation.md) — MPM, гибридное хранение, контакты и проверка качества.
- [GPU DEM для сыпучих твёрдых тел](gamedev/physics/gpu-dem.md) — clumps, контакты, Vulkan и воспроизводимые тесты.
- [Godot](gamedev/engines/godot.md)
- [Godot ECS — многопоточность и массовые симуляции](gamedev/engines/godot-ecs.md) — Godot ECS, Flecs, Stagehand, нативные расширения и протокол бенчмарков.
- [Godot Voxel Tools](gamedev/engines/godot-voxel-tools.md) — Transvoxel, SDF, разрушаемый ландшафт, трипланарные PBR-материалы, LOD и интеграция с Nebula.
- [Godot — TranslationServer и локализация игр](gamedev/engines/godot-localization.md) — CSV/PO, шрифты, региональные локали, тесты.
- [Unity](gamedev/engines/unity.md)
- [AssetRipper — анализ сборок Unity](gamedev/engines/assetripper.md) — экспорт ресурсов, сцены, Blender/Godot, автоматизация и лицензирование.
- [Производство и релиз](gamedev/production-release.md)
- [Жанры и игровые системы](gamedev/genres.md)
- [Unreal Engine 5](gamedev/engines/unreal.md)
- [Веб-игры](gamedev/engines/web.md)
- [Roblox](gamedev/engines/roblox.md) — навыки, UI, реклама.
- [Roblox — техническая база знаний](gamedev/engines/roblox/README.md) — 19 руководств по архитектуре, мультиплееру, графике, тестам и релизу.
- [Roblox — адаптивный матчмейкинг и MMR](gamedev/engines/roblox/matchmaking.md) — Automatic, регионы, FFA ranking, FlexMatch, распределенные очереди.
- [Другие движки](gamedev/engines/other.md)
- [Godot Expert — Scenario](gamedev/engines/godot-scenario.md)
- [Unity Expert — Scenario](gamedev/engines/unity-scenario.md)

### Арт и интерфейсы

- [Pixelorama — редактор пиксельной графики](art/pixelorama.md) — open-source инструмент для спрайтов, тайлов, покадровой анимации и spritesheet; подходит для подготовки 2D-ассетов игр.

- [Sculta — процедурное 3D-моделирование для AI-агентов](art/generation/sculta.md) — Rust CLI/WASM/MCP, hard-surface, CSG, GLB, проверки геометрии и границы Blender pipeline.

- [HDRI — освещение, отражения и Godot Forward+](art/materials/hdri-lighting.md)

- [PBR Materials — Material Maker, Materialize, AI и Godot](art/materials/pbr-tools.md)
- [PBR для массовых инстансов](art/materials/pbr-instanced-materials.md) — перенос карт с GLB и сравнение материалов в движке.
- [Blender Expert — Scenario](art/blender/scenario-expert.md)
- [Генеративные ассеты — Scenario](art/generation/scenario.md)
- [Арт-дирекшен и UI/UX](art/ui-ux.md)
- [Модели и ассеты в Blender](art/blender/asset-production.md)
- [Генерация изображений](art/generation/imagegen.md)

### Аудио

- [Игровой звук: Foley, синтез, внедрение и проверка](audio/game-audio-workflow.md)

- [MetaVoiceChat → Godot: полная техническая декомпозиция](audio/metavoicechat-godot-architecture.md) — Opus, RNNoise, NetEQ, нативный аудиопоток, Steam Relay и тесты.

- [LLM Music Studio: музыкальный код, DAW, MCP и битмейкинг](audio/llm-music-studio.md)
- [Music Research & Community: исследования, форумы и эксперименты](audio/music-research.md)
- [Beat Production Workflow: автономное создание инструментальных битов](audio/beat-production-workflow.md)
- [Music Production: локальная музыка](audio/music-production.md)
- [Music Composition Skills: композиция, гармония и оркестровка](audio/music-composition-skills.md)
- [Sound Effects: локальные эффекты](audio/sound-effects.md)
- [ElevenLabs: облачная генерация музыки и эффектов](audio/elevenlabs.md)

### Автоматизация

- [Python и генераторы](automation/python.md)

Чтобы добавить подборку, положи её в подходящую папку и добавь ссылку сюда. Здесь остаются переносимые навыки, методы, исследования и ссылки. Брифы, внутренние ссылки, настройки железа и замеры конкретных проектов храни в их собственной документации.
