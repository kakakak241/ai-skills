# Выбор навыков по задаче
## Быстрый выбор

Определи движок и задачу; открывай только подходящие руководства, а не весь репозиторий. [Полный каталог](../CATALOG.md) и [машиночитаемый индекс](../catalog.json) покрывают остальные темы.

| Если задача про… | Сначала открыть | Проверка результата |
|---|---|---|
| Проверку плана или проектного решения через интервью | [Grill Me / Grilling](../development/grill-me.md) | Дерево решений, раунды независимых вопросов, проверенные факты и итоговое согласие владельца |
| RPG-прогрессию, roguelite-забеги, волны башен, survival crafting, game feel, сохранения, headless CI или SteamPipe | [Локальные оригиналы восьми skills](awesome-gamedev-skills.md) | Применять только нужные навыки; соблюдать контракты проекта, запускать релевантные регрессии |
| Идею, баланс, core loop, коммерческую гипотезу | [Evidence-Based Game Design](evidence-based-game-design.md), [жанры](genres.md) | Игровой прототип, наблюдение за игроками, не путать рейтинги LLM с данными рынка |
| Диалоги, сюжет и контекстные события | [Narrative Design](narrative-design.md), затем локализацию конкретного движка | Путь игрока, триггеры, повторы, переносы текста и смысл на других языках |
| Массовый бой, FPS, CPU/GPU | [Godot ECS](engines/godot-ecs.md) для Godot, [C++](../development/cpp.md) для нативных ядер | Сопоставимые нагрузки, p95/p99, скорость симуляции; профилировать до переписывания |
| Стилизованный визуал и эффекты | [Pixelation & Dithering](pixelation-dithering-rendering.md), [Stylized VFX](stylized-niagara-vfx.md) | Кадры в движении, общая сетка, читаемость механик и frame time |
| Пиксельные спрайты и портреты | [Pixelorama](../art/pixelorama.md), [UI/UX](../art/ui-ux.md) | Alpha, масштаб, палитра, силуэт и фактический импорт в движок |
| Звук и музыка | [Game Audio Workflow](../audio/game-audio-workflow.md), [Sound Effects](../audio/sound-effects.md) | Уровни громкости, наложение, лицензии, слышимость сигналов в игре |
| Веб и B2C сервисы | [Next.js + TypeScript](../development/nextjs-typescript-micro-saas.md) | Реальные сценарии, безопасность, типизация, мобильный UX |
| Сборка, автоматизация, выпуск | [CLI](../development/game-engine-cli.md), [релиз](production-release.md) | Запуск экспортированной сборки, целевая платформа, сохранения |

Если нужно выбирать технологический стек с нуля, см. [Agent-first stacks](engines/agent-first-stacks.md). При работе с существующей игрой не меняй стек только потому, что другой движок выглядит лучше в таблице.

| Навык | Зачем нужен |
|---|---|
| [router](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/router) | Определяет движок проекта и выбирает нужные навыки для задачи. |

## Маршрутизация C++ и нативных игровых ядер

Для C++ (.cpp/.hpp, CMakeLists.txt, SConstruct, .gdextension, Build.cs) сначала открой [C++ — навыки и техническая база](../development/cpp.md). Общий код: cpp-pro; тесты: cpp-testing, tdd; ускорение: performance-optimization, измерения и систематическая отладка. Godot: godot-gdextension и документация godot-cpp; Unreal: unreal-cpp-gameplay либо подходящие ue-* навыки. GPU Compute: Vulkan Guide, shader-programming, бенчмарки и CPU fallback. Не применять Unreal API к чистому C++.

## Маршрутизация локализации

Для Godot UI, перевода строк, выбора локали, региональных вариантов, шрифтов и QA сначала прочитай [Godot Localization / TranslationServer](engines/godot-localization.md), затем подключи навыки GDScript, UI, architecture и тестирования.

```sh
npx skills add gamedev-skills/awesome-gamedev-agent-skills -a codex --skill router
```


## Маршрутизация физики материалов

Для песка, снега, грязи, деформируемого грунта и массовых GPU-частиц сначала прочитай [Hybrid Terrain & Neural Physics](physics/hybrid-terrain-neural.md), затем оригиналы physics-tuning, performance-optimization, shader-programming, scenario-godot-expert и systematic-debugging. Сначала измеряй поведение и frame time; не обучай модели с нуля без согласия.

Для кубического песка, инструментов и локального MPM см. [воксельный грунт и гранулярную симуляцию](physics/voxel-granular-simulation.md).

Для отдельных тел, которые перекатываются и удерживаются в инструменте, см. [GPU DEM](physics/gpu-dem.md).

Для поиска ассетов, демо, devlogs, game jams и публикации на itch.io используй [каталог itch.io](../resources/itch-io.md) и itch-publish.

## Маршрутизация воксельных миров

Для воксельного арт-дирекшена, конвертации моделей и анимаций, красивого света, разрушений и кооператива сначала прочитай [Voxel Games](voxel-games.md). Выбери между обычными мешами, гибридной архитектурой и полноценным объёмным движком; подключи Blender, create-game-assets, game-feel, performance-optimization и навыки рендера целевого движка. Сначала эталонная сцена и профилирование, затем массовая миграция.

Для кубического или сглаженного деформируемого ландшафта Godot, Transvoxel, SDF, LOD, пещер и трипланарных материалов сначала прочитай [Voxel Tools](engines/godot-voxel-tools.md). Для физики грунта дополнительно используй [Hybrid Terrain & Neural Physics](physics/hybrid-terrain-neural.md); не путай визуальное сглаживание с физической симуляцией.

## Маршрутизация PC/консольного кооператива

Для Godot proximity voice, Opus/RNNoise, адаптивного jitter buffer, Steam Relay и C++ GDExtension сначала прочитай [полный разбор MetaVoiceChat и спецификацию порта](../audio/metavoicechat-godot-architecture.md). Это исследование исходников, не готовый плагин; лицензию Rust-обёртки NetEQ и совместимость транспорта проверить отдельно.

Для 3D PvE с хостом на ПК прочитай [архитектуру кооператива](coop-architecture.md) и [критерии выбора стека](coop-stacks.md). Затем открой оригиналы навыков по multiplayer, physics-tuning, audio-design и headless testing для выбранного движка. Не выдавай LAN за реальный Relay и не предполагай совместимость консольных SDK по рабочей PC-сборке.

## Маршрутизация Roblox

Для любой задачи Roblox сначала открыть [каталог Roblox](engines/roblox.md), [технические руководства](engines/roblox/README.md) и [правила агента](engines/roblox/AGENTS.md). Выбирать только нужные оригинальные навыки. Multiplayer: multiplayer + networking-security + persistence; UI: ui; импорт/перенос: asset-pipeline + rendering + engine-migration; карточки: card-games; релиз: testing + publishing. Проверять Studio/MCP по доступности и не объявлять неподтвержденный runtime готовым.

Для matchmaking, MMR, Ranked, регионов и глобальной очереди дополнительно прочитай [адаптивный матчмейкинг](engines/roblox/matchmaking.md), затем multiplayer, networking-security, persistence, analytics и testing.

Для Unity + Steam + FishNet + пространственного голоса открывай [практическое руководство Unity Steam Co-op](engines/unity-steam-coop.md). Для системных механик изменяемого тела, температуры и кооперативного прототипа — [Social Co-op prototyping](coop-gameplay-prototyping.md).

## Маршрутизация анализа сборок Unity

Для AssetRipper, UnityPy, анализа доступных bundles, восстановления собственных ресурсов и разрешённого исследования сцен/ассетов сначала прочитай [AssetRipper](engines/assetripper.md), затем Unity, Blender asset production, UI/UX и навыки целевого движка по задаче. Проверяй права, версии инструментов и фактический результат экспорта; не включай чужие проприетарные ресурсы в игру.

## Маршрутизация процедурного 3D-моделирования

Для генерации hard-surface, модульных props, параметрической геометрии, CSG, GLB и LOD через CLI/MCP сначала прочитай [Sculta](../art/generation/sculta.md) и оригинальный SKILL.md. Сравни с готовыми лицензированными ассетами и Blender; для рига, анимаций, органики и полноценного PBR используй специализированный pipeline. Проверяй strict, масштаб, pivot, материалы и импорт в целевой движок; не прогоняй готовые PBR/rigged GLB через Sculta без проверки потерь.

## Маршрутизация реалистичных FPS-ассетов

Для детализированных FPS viewmodels, рук, персонажей, окружения, PBR и звуков сначала прочитай [Realistic FPS Assets](../resources/realistic-fps-assets.md). Используй IRONLINE как референс, Poly Haven для окружения и проверенные MCP/API для поиска. Затем выбирай Blender, PBR, animation, audio, asset-pipeline и performance-optimization по задаче. Не подменяй реалистичный визуал случайными low-poly моделями, не максимизируй polycount без профилирования и проверяй лицензию каждого файла.

## Маршрутизация FPS Game Feel

Для FPS gunplay, отдачи, viewmodel, камеры, движения, акустики, читаемости и input lag сначала прочитай [FPS Game Feel](fps-game-feel.md), затем оригиналы fps-shooter, game-feel, input-systems, camera-systems, physics-tuning, audio-design и навыки целевого движка. Зафиксируй baseline, проверяй отдельно игровые и визуальные слои, измеряй задержку и frame pacing; не подменяй проверку качества субъективными рейтингами игр.

## Маршрутизация геймдизайна и плейтестов

Для концепции игры, core loop, ролей, перков, баланса, исследования аудитории и стадий производства сначала открой [Evidence-Based Game Design](evidence-based-game-design.md). Затем выбери brainstorming, prototype-fast, game-docs, level-design, game-feel, game-ui-ux и verification-before-completion по задаче. Отделяй гипотезу от результата плейтеста; не масштабируй непроверенные механики. Для технического FPS-отклика дополнительно используй [FPS Game Feel](fps-game-feel.md).

## Маршрутизация генетической эволюции и искусственной жизни

Для эволюционирующих NPC, морфологических геномов, функциональных вокселей и искусственной жизни сначала прочитай [Evolutionary Games & Artificial Life](evolutionary-artificial-life.md). Затем подключи game-ai, ai-behavior-trees-utility-ai, procedural-gen, performance-optimization, TDD и навыки целевого движка. Разделяй геном, фенотип и контроллер; сравнивай алгоритмы при равном бюджете оценок. Не заменяй эволюцию скрытыми контрмерами.

## Маршрутизация пикселизации, дизеринга и стилизованного рендеринга

Для pixel art, low-resolution rendering, Bayer/blue-noise/error-diffusion dithering, color quantization, обработки фото/видео в спрайты и Godot post-processing сначала прочитай [Pixelation, Dithering & Stylized Rendering](pixelation-dithering-rendering.md). Затем выбери CanvasItem/Spatial shaders, SubViewport, image/video preprocessing и visual QA по конкретной задаче. Не накладывай глобальную пикселизацию на готовые спрайты без A/B-теста; сохраняй UI native-resolution, проверяй temporal flicker, alpha blending, aspect ratio, лицензии исходников и frame time.


## Godot 4.8: Native First

Перед рефакторингом, оптимизацией, нативной сериализацией и выбором GDExtension прочитай [аудит современных API Godot 4.8](engines/godot-native-first-4.8.md). Сначала измерь baseline и проверь установленный API.


## Godot + Steam Native First

Для Steamworks/GodotSteam 4.24, AppID, LAN/SDR, модов, Cloud, Presence, Input, Deck и SteamPipe прочитай [проверенный гайд](engines/godot-steam-native-first.md). Не выдавай локальный тест за live Steam и не используй общий AppID для постоянных записей.
