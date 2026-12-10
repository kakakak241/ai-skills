# Godot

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
| [godot-gdscript-headless-testing](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/godot-gdscript-headless-testing) | Автоматические headless-тесты и CI. |

```sh
npx skills add gamedev-skills/awesome-gamedev-agent-skills -a codex --skill godot-gdscript
```

Подставь нужное имя из таблицы в `--skill`.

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
