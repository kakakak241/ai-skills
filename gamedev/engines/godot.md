# Godot

Для модернизации проекта на Godot 4.8: [Native First — аудит и актуальные API](godot-native-first-4.8.md). Для Steam: [Godot + Steam Native First](godot-steam-native-first.md).

| Навык | Зачем нужен |
|---|---|
| [godot-gdscript](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-gdscript) | Типизированный GDScript, жизненный цикл и совместимость. |
| [godot-nodes-scenes](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-nodes-scenes) | Дерево сцен, инстансы, autoload и пути ресурсов. |
| [godot-signals-groups](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-signals-groups) | Сигналы и группы для слабой связанности. |
| [godot-2d-movement](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-2d-movement) | Перемещение персонажей, прыжки и платформы. |
| [godot-tilemap](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-tilemap) | TileMapLayer, тайлы, слои и редактирование карт. |
| [godot-physics](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-physics) | Rigidbody, Area, столкновения, Jolt и raycast. |
| [godot-ui-control](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-ui-control) | Control, контейнеры, темы, фокус и адаптация UI. |
| [godot-animation](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-animation) | AnimationPlayer, AnimationTree, Tween. |
| [godot-shaders](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-shaders) | Spatial, canvas_item и particle shaders; проверка компиляции. |
| [godot-3d-essentials](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-3d-essentials) | 3D-сцены, камеры, материалы, свет и окружение. |
| [godot-resources](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-resources) | Переиспользуемые Resource, .tres и загрузка. |
| [godot-audio](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-audio) | Звуковые узлы, шины, 2D/3D-звук. |
| [godot-multiplayer](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-multiplayer) | ENet, RPC и синхронизация сетевых объектов. |
| [godot-export](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-export) | Экспортные пресеты, CLI-сборки, Web-заголовки. |
| [godot-csharp](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-csharp) | Godot .NET, C#, взаимодействие с GDScript. |
| [godot-gdscript-headless-testing](../awesome-gamedev-skills/upstream/skills/godot/godot-gdscript-headless-testing/SKILL.md) | Автоматические headless-тесты и CI. |

```sh
npx skills add gamedev-skills/awesome-gamedev-agent-skills -a codex --skill godot-gdscript
```

Подставь нужное имя из таблицы в `--skill`.

## Нативный C++ / GDExtension

- [godot-gdextension](https://www.skills.sh/fetasty/godot-skills/godot-gdextension) — сторонний навык по нативным расширениям, ориентирован на Godot 4.6; сверять с текущей версией проекта.
- [C++ — навыки и техническая база](../../development/cpp.md) — cpp-pro, CMake, тестирование, SIMD, многопоточность и Vulkan Compute. Чистое ядро отделять от Godot API; сверять godot-cpp и экспортные шаблоны с закреплённой версией.

## Дополнительные навыки

| Навык | Зачем нужен | Установка |
|---|---|---|
| [godot-gamedev](https://skills.sh/setcodes/gamedev-skills/godot-gamedev) | Общий помощник для существующего Godot-проекта. | `npx skills add setcodes/gamedev-skills -a codex --skill godot-gamedev` |

## Локализация

- [TranslationServer и локализация игр](godot-localization.md) — архитектура переводов, локали, CJK-шрифты, проверка и экспорт.

## Освещение и отражения

- [HDRI / IBL и ReflectionProbe в Godot Forward+](../../art/materials/hdri-lighting.md) — настройка окружения, металлических материалов и производительности.


## GPU Compute и интерактивные материалы

- [Hybrid Terrain & Neural Physics](../physics/hybrid-terrain-neural.md) — RenderingDevice, Vulkan/GDExtension, GPU-resident simulation, MPM, SDF, upsampling и проверка производительности.

## Воксельные и деформируемые миры

- [Voxel Tools / Zylann](godot-voxel-tools.md) — оригинальная MIT-библиотека, Transvoxel, SDF, LOD, трипланарные материалы и архитектура интеграции с GPU-физикой. Для гладкого или кубического воксельного ландшафта сначала оцени совместимый релиз и существующее физическое ядро.

## Кооператив и сетевые провайдеры

- [MetaVoiceChat → Godot](../../audio/metavoicechat-godot-architecture.md) — полный разбор голосового стека, захват, Opus, RNNoise, NetEQ, GodotSteam и native audio playback.

- [Архитектура кооператива](../coop-architecture.md) — MultiplayerAPI, сменный транспорт, авторитет хоста, физический захват и голос.
- [Стеки и тестирование](../coop-stacks.md) — ENet для LAN, Steam/EOS для онлайна, кроссплей и консольные ограничения.

## CLI и автоматизация

- [Unity и Godot из терминала](../../development/game-engine-cli.md) — работа без окна редактора, проверка и экспорт.

## Godot 4.8 Stable — актуализация 2026-12-11

Godot 4.8 Stable опубликован 2026-12-10. Это актуальный стабильный релиз на дату проверки, не отдельная LTS-ветка. Для существующего проекта сохраняй закреплённую версию до завершения миграционных проверок. Для нового проекта рассматривай последний стабильный patch-релиз, проверяя актуальный архив, а не автоматически выбирая dev/RC.

Источники: [официальный релиз](https://godotengine.org/releases/4.8/), [архив 4.8 Stable](https://godotengine.org/download/archive/4.8-stable/), [полный changelog](https://godotengine.github.io/godot-interactive-changelog/), [политика поддержки](https://docs.godotengine.org/en/stable/about/release_policy.html), [миграция 4.7 → 4.8](https://docs.godotengine.org/en/4.8/tutorials/migrating/upgrading_to_godot_4.8.html). Для сигнатур API используй документацию /en/4.8/, а не /latest/; если версия отличается, сверяй её отдельно.

### Физика, Jolt и кооператив

- Для 3D с Jolt проверь встроенный backend и точную версию vendored Jolt в [thirdparty manifest соответствующего тега](https://github.com/godotengine/godot/blob/4.8-stable/thirdparty/README.md). Не устанавливай отдельный Jolt-плагин поверх встроенного backend без необходимости; не переноси все возможности upstream Jolt автоматически на API Godot. Для тега 4.8-stable подтверждён Jolt 5.6.0 (e77f175595e64cb44218cc9d9d56fc365ad0e36a), с backport GH-121974; upstream Compute, Shaders и Hair не входят в vendored набор, поэтому не обещай GPU-физику или другие недоступные возможности.
- В 4.8 введены переиспользуемые типизированные результаты запросов PhysicsDirectSpaceState2D/3D: в 3D это intersect_ray_into, intersect_shape_into, intersect_point_into, cast_motion_into, collide_shape_into и get_rest_info_into. Старые методы остаются доступны. Применяй новые методы на измеренных hot paths: попадания, проверка контакта ствола, выбор объектов, сенсоры NPC. Переиспользуй параметры и результат, проверяй bool перед чтением; при промахе данные предыдущего raycast могут остаться. Не разделяй mutable result между одновременно выполняемыми запросами.
- RigidBody2D/3D: get_velocity_at_position и get_velocity_at_local_position позволяют оценивать скорость точки тела с учётом вращения и центра масс. Подходит для импульсов, падающих стволов, колёс и столкновений. Не путай локальную и глобальную систему координат.
- Фиксированный physics tick, CCD для быстрых тел при необходимости, простые collision shapes, лимиты цепочек столкновений и ragdoll. Изменения Jolt не гарантируют одинаковую симуляцию на разных машинах. В кооперативе host авторитетен для rigid bodies, попаданий, урона и экономики; гости интерполируют состояние, эффекты отделены от симуляции. Тестируй prediction/reconciliation, reconnect, late join и host migration с новой сборкой.
- Ускорение отдельных запросов в опубликованных сценариях не означает аналогичный рост FPS. Сравни CPU physics ms, число запросов, аллокации и p95 frame time до/после; не переписывай холодные участки без пользы.

Пример GDScript для 4.8 (API сверено по документации; выполнение примера отдельно не проверялось):

```gdscript
extends Node3D

var query := PhysicsRayQueryParameters3D.new()
var hit := PhysicsIntersectRayResult3D.new()

func ray_hit(origin: Vector3, target: Vector3) -> bool:
    query.from = origin
    query.to = target
    if not get_world_3d().direct_space_state.intersect_ray_into(query, hit):
        return false
    # hit.position, hit.normal, hit.collider — только при true.
    return true
```

Вызывай из допустимого physics context, задай collision_mask и исключения согласно проекту. Не смешивай идентификаторы локальных Godot Object/RID с устойчивыми сетевыми entity ID. [PhysicsDirectSpaceState3D](https://docs.godotengine.org/en/4.8/classes/class_physicsdirectspacestate3d.html), [PhysicsIntersectRayResult3D](https://docs.godotengine.org/en/4.8/classes/class_physicsintersectrayresult3d.html).

### Рендеринг, материалы, VFX

| Функция 4.8 | Применение | Ограничения / критерий приёмки |
|---|---|---|
| Texture mip streaming | Большие 3D-локации, лес, PBR-материалы | Forward+ и Mobile; не UI и не Compatibility. Rendering > Textures > Streaming > Enabled; настрой бюджет и параметры текстур, сравни VRAM, GPU frame time, подгрузку при быстром движении камеры и визуальные переходы. Не обещай экономию RAM/FPS без измерения. |
| Preserve alpha test coverage при генерации mipmaps | Листва, трава, ветки с alpha scissor | Настрой threshold в соответствии с материалом; проверь дистанции, LOD, тени и мерцание, не заменяет геометрический LOD. API Image.generate_mipmaps получил соответствующие параметры. |
| Trail3D | След топора, движения инструментов, стилизованные снаряды, магия | Настрой ширину, lifetime по времени/расстоянию, материал и UV; ограничивай активные эффекты и очищай их при телепорте. Проверь поддержку целевого renderer и документацию класса. Trail — визуал, не hitbox; не реплицируй каждый сегмент по сети. |
| Screen-space contact shadows | Листва, мелкий мусор, брёвна, контакт персонажа с землёй | Для directional lights; экранное пространство ограничено видимой геометрией. Не заменяет shadow maps, проверь края кадра, движение камеры и GPU ms. |
| Multi-bounce ambient occlusion | Цветные материалы, менее грязные тени | Forward+; в существующем проекте настрой Rendering > Lights and Shadows > Multi Bounce Occlusion > Enabled. Сравни изображения и GPU time. |
| DrawableTexture в decal/projector atlas | Динамические следы, визуальные повреждения и анимация проекций | Это поддержка динамической текстуры атласа, не отдельный AnimatedDecal node. Ограничивай число/размер обновляемых декалей. Decal теперь также доступен в Compatibility с меньшими лимитами. |
| Directional LightmapGI specular | Блики в статическом запечённом окружении | Specular Intensity в LightmapGI; аппроксимация, не замена отражениям. Требуется directional bake. |
| VisualShader node groups / subgraphs | Повторное использование блоков визуального шейдера | Проверяй компиляцию на всех целевых renderers; не усложняй материалы без необходимости. |
| ASTC 6×6 и профили компрессии | Мобильные текстуры | Сравни качество, размер и поддержку устройства; не требуй ASTC для всех desktop-текстур. |
| Детерминированное форматирование float в shader compiler | Межплатформенный shader cache | Проверяй экспорт и shader baking, не путай с детерминизмом игровой физики. |
| Отражения non-volumetric fog в sky | Более согласованное окружение | Проверяй переходы между sky reflections и ReflectionProbe. |

Документация: [Texture streaming](https://docs.godotengine.org/en/4.8/tutorials/rendering/texture_streaming.html), [Trail3D](https://docs.godotengine.org/en/4.8/classes/class_trail3d.html), [релиз и ссылки на PR](https://godotengine.org/releases/4.8/), [alpha test coverage GH-104289](https://github.com/godotengine/godot/pull/104289).

### UI, аудио, редактор и платформы

- Theme sound items: добавляй AudioStream для стандартных UI-событий через Theme; AudioStreamRandomizer для вариаций. Управляй громкостью UI отдельно, не дублируй старые ручные обработчики. Проверь навигацию мышью/геймпадом, mute и отсутствие двойного воспроизведения.
- Label/RichTextLabel: автоматическое изменение font size в допустимом диапазоне. Сначала корректные контейнеры, anchors, перенос строк и локализация, затем auto-fit; не уменьшай текст ниже читаемого минимума. TabBar получил стратегии размера вкладок; SpinBox — Format и Plural Format вместо устаревающих prefix/suffix. Tree поддерживает sticky items.
- Fuzzy search API доступен из скриптов для поиска предметов, карт, команд и настроек; проверяй ранжирование, точные совпадения, локали и время на больших каталогах.
- BoneSpaceAdjuster3D и skin_scale для настройки пропорций скелетных персонажей; проверяй skinning, анимацию, IK и соответствие физических коллайдеров.
- GridMap: визуализация octants и настройка оси редактирования по viewport; баланс между culling и draw calls выбирай профилированием.
- Основные окна редактора стали docks; плагины переводи на add_dock после проверки migration guide. Улучшены FileSystem (wildcards), Find in Files с предпросмотром замен, manipulation CanvasItem в Game view, workflow ресурсов, предупреждения deprecated properties. Symbol Rename экспериментальный: проверяй diff, динамические имена, сигналы, RPC и ресурсы вручную.
- Android SDK Manager автоматизирует Android/Java SDK и Gradle build directory; сохраняй версии и проверяй экспорт APK/AAB на устройстве. Для C# минимальный .NET 10; не обновляй GDScript-проект на .NET без причины. OpenXR spatial containers и visionOS XR — только для целевых XR-проектов; multi-layer camera projection экспериментален.
- Core и производительность: используй профайлер и фиксированные воспроизводимые сцены; локальные улучшения Object, удаления узлов и обработки ввода не заменяют измерение общего FPS и памяти.

### Миграционный чек-лист (4.5/4.6/4.7 → 4.8)

1. Прочитай AGENTS.md, ADR и release/migration guides всех промежуточных minor-версий. Зафиксируй исходный commit, движок, renderer, physics backend, экспортные шаблоны, addons и baseline (FPS/CPU/GPU/VRAM, physics, сеть).
2. Сделай отдельную ветку; установи движок и export templates одной версии. Сохрани UID и исходные ассеты. Проверь совместимость GodotSteam, godot-cpp/GDExtension, нативного аудио, плагинов и SDK; не утверждай ABI-совместимость без проверки.
3. Импортируй проект, исправь parse errors и warnings, проверь изменённые API Image.compress (profile), GDScript inheritance, editor plugins, C# при наличии. Проверяй точные сигнатуры по versioned docs.
4. Сначала сравни старый геймплей без новых эффектов: движение, контакты, совместный захват, падение дерева, ragdoll, сохранения, авторитет хоста, голос. Затем включай новые функции по одной, измеряя изменения. Не повышай версию сетевого протокола без изменения контракта; не смешивай несовместимые сборки.
5. CLI: зафиксируй вывод godot --version; godot --headless --path . --editor --import --quit; запусти существующие тесты; собери реальные export presets. Отдельно проверяй графический Vulkan/Forward+, Windows build, несколько процессов ENet и живой Steam/SDR на разных аккаунтах/сетях. Headless/loopback не заменяют эти проверки.
6. Прими миграцию только после регрессий, A/B-замеров и документирования ограничений. При проблемах откатывай конкретное изменение или миграционную ветку, не меняй исходные ветки принудительно.

### Приоритеты для лесного физического кооператива (пример How to Chop)

Высокий: проверить Jolt, типизированные physics queries на горячих участках, mip streaming при реальном VRAM pressure, alpha coverage листвы, Trail3D для читаемости действий, контактные тени. Средний: динамические декали, theme sounds, multi-bounce AO; приоритет зависит от профиля проекта и бюджета. Это рекомендации к оценке, не обязательство включить каждую функцию. Для low-poly игры с небольшими текстурами streaming может не окупиться. Проверять физику на хосте, сетевые регрессии отдельно, а красоту и производительность — в реальных графических сборках.

**Godot Native First / GDScript First — модульная архитектура (дополнение).**

Для существующей игры сначала использовать типизированный GDScript, композицию PackedScene, Custom Resource, Inspector, Theme, Curve, TileMapLayer, TranslationServer, AnimationPlayer/Tree, Signals/Callable, ResourceLoader/Saver. WorkerThreadPool, MultiMesh, RenderingServer/PhysicsServer2D применять по профилю нагрузки и контрактам потокобезопасности. Не создавать свой редактор, Toolkit или язык, если стандартный Godot достаточен. Для проекта на Godot 4.8 сверить фактическую сборку, release notes, API, godot-cpp и экспортные шаблоны; изучить изменения всей ветки 4.x до установленной версии, не считать экспериментальное новым стандартом. Источники для проверки: [Godot releases](https://github.com/godotengine/godot/releases), [Godot docs](https://docs.godotengine.org/), [godot-cpp](https://github.com/godotengine/godot-cpp). Конкретные нововведения 4.8 здесь не проверялись.

**Data-Driven / Event-Driven / Mod API.**

- Данные отделены от исполнения, не обязательно JSON. Custom Resources для сложных типизированных определений и ссылок на ассеты, сцены для карт/NPC/UI, Curve для прогрессии, JSON для доступных текстовых модов и баланса, CSV/нативные переводы для локализации, GDScript для уникального поведения. Не переписывать рабочие каталоги и не дублировать источник истины.
- Content Registry нормализует входные форматы в единые runtime definitions: namespaced ID, schema/API versions, проверка ссылок, зависимостей, циклов и конфликтов, явные патчи/отключение, кэширование и компактные handles. Не парсить данные каждый кадр. Базовый и внешний контент используют одинаковые контракты.
- Покрыть оружие, модификаторы, синергии, органы, геномы, врагов, доминантов, боссов, статусы, волны, XP, экономику, персонажей, карты, режимы, диалоги, локализацию и FX. Отделять MapDefinition, GameModeDefinition, EncounterDefinition и EnvironmentDefinition; карта не должна определять весь игровой цикл. Новая карта через обычный Godot Editor, без изменения ядра.
- Локальные сигналы Godot для UI/сцен; типизированные игровые события и Rule Engine для расширяемых механик: Trigger → Conditions → Target Selectors → Actions. Команды изменяют состояние, запросы читают, события уведомляют. Примитивы урона, лечения, статусов, спавна, лута, изменения органов и RNG комбинируются декларативно. Например enemy_killed → правило → XP pickup; xp_collected → начисление опыта. Определить порядок, cooldown, stacking, лимиты цепочек, трассировку причин и сериализуемые отложенные действия. Массовое движение/коллизии остаются пакетными, события группируются.
- Mod API: регистрация определений, эффектов, обработчиков, карт, режимов, NPC, UI и прогрессии; стабильные API и схемы, не внутренние указатели. JSON для простых модов, Resources/Scenes/PCK и GDScript для глубоких. Lua необязателен, отдельная песочница не обязательна для доверенных модов. GDScript/PCK может исполнять код с правами процесса: явное согласие, не автоисполнение при входе в лобби, безопасная распаковка ZIP (traversal, symlinks, размеры), резервные копии, запуск без модов, запрет случайного перекрытия ядра. Хеш не доказывает доверенность.
- Менеджер модов: manifest, версии, зависимости, порядок, ошибки, включение до забега, перезапуск при необходимости. Workshop — опциональный адаптер. Total conversion через отключение базового контента, альтернативный режим/стартовый сценарий и профиль, не обещать замену любого алгоритма.
- Mod State API: зарегистрированные динамические компоненты, scopes entity/run/session/profile, стабильные ссылки, версии и миграции, сериализуемый scheduler (handler ID, payload, due tick, order), RNG streams. Не сериализовать произвольные coroutine stacks, closures или внешние ресурсы. Доверенные скрипты обязаны явно использовать контракт для migration compatibility.
- Проверка: внешний пакет с картой, режимом, оружием, уникальным GDScript-эффектом, синергиями, органом, боссом, NPC, диалогами и собственным состоянием; второй пакет для total conversion. Без правок ядра/пересборки C++. Проверить зависимости, конфликт, удаление, ошибки, сохранения, co-op и миграцию. См. [ECS](godot-ecs.md), [кооператив](../coop-architecture.md), [диалоги](../narrative-design.md).

Локальные зафиксированные оригиналы и правила применения: [Awesome Gamedev Skills](../awesome-gamedev-skills.md).
