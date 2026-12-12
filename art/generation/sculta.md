# Sculta — процедурное 3D-моделирование для AI-агентов

- Оригинал: [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- [Оригинальный SKILL.md](https://github.com/wrong-nebula/sculta/blob/f08d145d137019af0dcd362d6e81db710a354486/SKILL.md), [AGENTS.md](https://github.com/wrong-nebula/sculta/blob/f08d145d137019af0dcd362d6e81db710a354486/AGENTS.md), [llms.txt](https://github.com/wrong-nebula/sculta/blob/f08d145d137019af0dcd362d6e81db710a354486/llms.txt)
- Срез документации: 2026-12-12, upstream main `f08d145d137019af0dcd362d6e81db710a354486`, workspace v0.4.6. Перед установкой сверять релиз, команды и лицензию.
- Лицензия исходного Rust workspace: GPL-3.0-or-later ([Cargo.toml](https://github.com/wrong-nebula/sculta/blob/f08d145d137019af0dcd362d6e81db710a354486/Cargo.toml), [LICENSE](https://github.com/wrong-nebula/sculta/blob/f08d145d137019af0dcd362d6e81db710a354486/LICENSE)). Это не CC0-библиотека ассетов.

## Назначение и выбор инструмента

Sculta — headless polyhedral modeling engine на Rust с декларативным языком Sculta-Pipe, CLI, WASM и stdio MCP. Это инструмент генерации геометрии по коду и измеримым ограничениям, а не text-to-image или нейросеть text-to-3D. Основные сущности: полигональная сетка, именованные детали, сцена, операции CSG и проверка инвариантов. STEP экспорт может восстанавливать аналитические B-Rep поверхности, но это не означает, что все внутренние операции выполняются на точном NURBS/B-Rep ядре.

| Задача | Выбор |
|---|---|
| Ящики, двери, трубы, мебель, технические детали, модульное окружение, блокинг, процедурные вариации | Sculta: кандидат на первый проход |
| Скругления, отверстия, полости, повторяющиеся детали, точные габариты | Sculta: CSG, bevel, shell, patterns |
| Геометрические LOD | Sculta decimate (QEM), затем проверка силуэта, UV и импорта |
| Органические персонажи, руки, лица, одежда, rig/skin/animation | Blender или специализированный инструмент |
| Фотореалистичные PBR, normal/AO baking, художественный финальный рендер | Blender и инструменты материалов |
| Объёмный дым, жидкости, runtime GPU/VFX | Движок игры и специализированные симуляции; Sculta не решает эту задачу |

Для игрового ассета использовать Sculta как внешний offline authoring tool, не добавлять Rust/WASM runtime в игру без отдельного обоснования. Не заменять готовый лицензированный качественный ассет примитивами, если качество ухудшится.

## Возможности и технические правила

- Sculta-Pipe: `name = primitive | op | op`; семантические селекторы граней/рёбер (например `vertical`, `top_rim`), скалярные переменные, макросы и повторяемые паттерны.
- Примитивы: box, cyl, cone, sphere, torus, extrude2d, revolve, loft, sweep, text3d; CSG add/cut/intersect, bevel, shell, subsurf, decimate, unwrap, smooth, flat.
- Булевы операции: резак должен выходить за границы тела; объединяемые тела должны слегка пересекаться, а не касаться плоскостями. Скруглять до shell при необходимости; повторные отверстия передавать списком координат.
- Ядро проверяет замкнутость, non-manifold edges, вырожденные/неконечные данные; строгий eval откатывает ошибочные изменения. Не отключать strict ради ложного прохождения теста. Lint/critique, section, clearance и features помогают проверять размеры и сборку, но не заменяют визуальный QA.
- Сцена внутри Z-up, right-handed; GLB автоматически Y-up и в метрах. Не применять вторую конверсию осей вручную. Для игры задавать `units("m")`; сверять размер, pivot, ориентацию и отдельные именованные части после импорта.
- `--scene` экспортирует все именованные части, без него — последняя изменённая деталь. Временные меши с префиксом `_` не входят в экспорт сцены.
- Софтверный PNG preview (quad/iso и ортографические виды) работает без GPU; SVG чертёж — дополнительная проверка размеров. Это не финальный фотореалистичный рендер.
- Форматы: GLB/OBJ/STL import, GLB/OBJ/STL/3MF/STEP export, PNG/SVG preview/drawing. BLEND export использует отдельный локальный Blender bridge. Проверять поддержку команды в native/WASM, особенно локального load/inspect.

## Подключение CLI и MCP

Читать [setup](https://github.com/wrong-nebula/sculta/blob/f08d145d137019af0dcd362d6e81db710a354486/docs/agent-setup.md), [CLI](https://github.com/wrong-nebula/sculta/blob/f08d145d137019af0dcd362d6e81db710a354486/docs/reference/cli.md), [API](https://github.com/wrong-nebula/sculta/blob/f08d145d137019af0dcd362d6e81db710a354486/docs/reference/apis.md). Устанавливать только по необходимости; проверять источник, версию и скрипты пакета, фиксировать проверенную версию вместо плавающего latest. Не редактировать пользовательские конфиги или устанавливать глобальные зависимости без согласования. Node >=18 для npm; Rust >=1.82 указан в Cargo.toml для сборки.

```sh
# Примеры запуска после проверки наличия указанной версии в npm
npx -y sculta-3d@0.4.6 --version
npx -y sculta-3d@0.4.6 spec
npx -y sculta-3d@0.4.6 spec --topic uv
# Native, при необходимости (зафиксировать ревизию)
git clone https://github.com/wrong-nebula/sculta.git
cd sculta
git checkout f08d145d137019af0dcd362d6e81db710a354486
cargo build --release --locked
```

Codex MCP (пример конфига, не автоматическая установка):

```toml
[mcp_servers.sculta]
command = "npx"
args = ["-y", "-p", "sculta-3d@0.4.6", "sculta-mcp"]
```

Если версия npm недоступна, выбрать проверенный опубликованный релиз и записать его; альтернативно использовать абсолютный путь к собранному sculta-mcp. У MCP четыре инструмента: eval (выполнение и опциональные выходы), inspect (спецификация/геометрия/lint), tx (транзакции/отмена), export (выходные файлы). Сначала проверить tools/list и реальные схемы. Использовать ограниченную рабочую директорию, не передавать приватные файлы и не выдавать избыточные разрешения. Оригинальный Skill при необходимости устанавливать в проект по официальному setup; в ai-skills хранится только ссылка и независимое руководство.

## Smoke test и игровой pipeline

Пример оригинального простого теста для статической детали (сохранить как `crate.sculta`):

```text
units("m")
crate = box(0.8, 0.6, 0.5)
  | bevel(vertical, 0.025, segs=3)
  | mat("painted_metal", color=(0.3, 0.4, 0.45), metallic=0.3, roughness=0.65)
```

```sh
npx -y sculta-3d@0.4.6 eval --strict --critique --pivot base --out crate.glb --render crate.png crate.sculta
npx -y sculta-3d@0.4.6 lint --json crate.sculta
```

Это документированный пример синтаксиса, не подтверждённый запуском в рамках добавления руководства. Успех: exit 0, строгие инварианты (WT=ok, NM=0), непустые GLB и PNG, визуально корректная геометрия. При ошибке записать stdout/stderr, исправить скрипт, повторить тест.

1. Зафиксировать арт-направление, референс, габариты в метрах, бюджет треугольников, текстур и материалов, целевой движок.
2. Хранить параметрический .sculta рядом с manifest (версия инструмента, лицензии входных материалов, seed при вариациях, размеры, выходные файлы). Создать high-poly/low-poly варианты осознанно, не путать subdivision с детализацией.
3. Получить GLB и PNG, проверить инварианты и габариты. Для набора деталей использовать --scene. При необходимости decimate с проверкой силуэта, UV и швов. Не назначать один процент decimation всем объектам.
4. Доработать в Blender: UV, текстурные карты, нормали/тангенты, baking, rig и анимации при необходимости. Не пропускать существующий полноценный GLB через Sculta без проверки потерь.
5. Godot: импорт GLB, проверить метрический масштаб, pivot, Y-up, материалы, свет, collision shape отдельно от визуального меша, LOD, GPU frame time и VRAM на целевом железе. Для Unity — проверить актуальный glTF importer; для Roblox — поддерживаемый 3D importer или FBX через Blender. Не считать экспорт GLB гарантией готовности в каждом движке.
6. Сохранить исходник, экспорт, preview, QA-отчёт и provenance. Оценивать скорость генерации отдельно от runtime FPS.

## Важное ограничение GLB round trip

Согласно [матрице форматов](https://github.com/wrong-nebula/sculta/blob/f08d145d137019af0dcd362d6e81db710a354486/docs/reference/language-and-formats.md#what-survives-a-glb-import--export-round-trip):
- Позиции, треугольники, PBR factors, TEXCOORD_0 и часть встроенных base color/emissive PNG/JPEG поддерживаются. Операция unwrap заменяет UV. Node transforms запекаются, структура не идентична исходной.
- Normal, metallic-roughness и occlusion maps, vertex colors, skeleton/weights, morphs, animations, cameras и lights теряются. Нормали пересчитываются, tangents не записываются.
- Документированные import budgets: 32 MB на файл, 200 000 faces на import, 4096 instances, 16384 node visits. Это ограничения данного среза, а не универсальные лимиты GLB.
- Поэтому полноценные анимированные и текстурированные ассеты не обрабатывать round trip без отдельной копии, восстановления атрибутов и проверки результата.

## Производительность и зрелость

В [README/benchmarks](https://github.com/wrong-nebula/sculta/blob/f08d145d137019af0dcd362d6e81db710a354486/README.md#benchmarks) авторы сообщают ~1.7–1.8 MB native, ~0.8–0.99 MB WASM, 6–14 MB RSS, ~15 ms cold-start eval + GLB против ~1307 ms Blender и 3.49x меньше completion tokens в конкретном наборе CAD-задач. Это заявленные upstream измерения, не независимый тест ai-skills, не гарантия скорости для сложной игровой геометрии и не сравнение полных художественных pipelines. В репозитории ai-skills инструмент не был установлен и benchmark не запускался. Для принятия решения сравнить свои репрезентативные ассеты по геометрии, времени, визуалу, ошибкам импорта, token/tool overhead и итоговой производительности игры.

## Лицензирование и связанные инструменты

GPL применяется к коду Sculta; использование отдельной CLI для создания собственных моделей само по себе обычно не переносит GPL на эти модели. Если выход включает защищённые исходные материалы, код или шаблоны, проверять их условия отдельно. При встраивании, модификации или распространении самого движка проверять обязательства GPL и совместимость лицензий; не считать запуск отдельным процессом автоматической юридической гарантией. Не копировать GPL-код в закрытый проект без анализа.

Upstream также перечисляет [Hullyeah](https://github.com/wrong-nebula/hullyeah) (mesh conditioning/colliders), [BoneDry](https://github.com/wrong-nebula/bonedry) (rigging/animation), [Jolteon](https://github.com/wrong-nebula/jolteon) (rendering). Это отдельные кандидаты, не проверенные здесь; их лицензии, готовность и интеграции исследовать отдельно. [ROADMAP](https://github.com/wrong-nebula/sculta/blob/f08d145d137019af0dcd362d6e81db710a354486/ROADMAP.md) отличает реализованные функции от планируемых Unreal collision/UV2/LOD, retopology и других возможностей.

Связанные разделы: [Blender asset production](../blender/asset-production.md), [PBR tools](../materials/pbr-tools.md), [Godot](../../gamedev/engines/godot.md), [ресурсы](../../resources/README.md).
