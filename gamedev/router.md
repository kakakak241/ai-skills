# Выбор навыков по задаче

| Навык | Зачем нужен |
|---|---|
| [router](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/router) | Определяет движок проекта и выбирает нужные навыки для задачи. |

## Маршрутизация локализации

Для Godot UI, перевода строк, выбора локали, региональных вариантов, шрифтов и QA сначала прочитай [Godot Localization / TranslationServer](engines/godot-localization.md), затем подключи навыки GDScript, UI, architecture и тестирования.

```sh
npx skills add gamedev-skills/awesome-gamedev-agent-skills -a codex --skill router
```


## Маршрутизация физики материалов

Для песка, снега, грязи, деформируемого грунта и массовых GPU-частиц сначала прочитай [Hybrid Terrain & Neural Physics](physics/hybrid-terrain-neural.md), затем оригиналы physics-tuning, performance-optimization, shader-programming, scenario-godot-expert и systematic-debugging. Сначала измеряй поведение и frame time; не обучай модели с нуля без согласия.

Для кубического песка, лопаты и локального Nebula MPM используй [каталог Digger](physics/digger-voxel-sand.md): там ссылки на проверенные технологии и отдельно на исследовательские варианты.

Для поиска ассетов, демо, devlogs, game jams и публикации на itch.io используй [каталог itch.io](../resources/itch-io.md) и itch-publish.

## Маршрутизация воксельных миров

Для кубического или сглаженного деформируемого ландшафта Godot, Transvoxel, SDF, LOD, пещер и трипланарных материалов сначала прочитай [Voxel Tools](engines/godot-voxel-tools.md). Для физики грунта дополнительно используй [Hybrid Terrain & Neural Physics](physics/hybrid-terrain-neural.md); не путай визуальное сглаживание с физической симуляцией.
