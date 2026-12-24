# Godot ECS — массовые симуляции и многопоточность

Проверка документации: 2026-12-17. Это каталог решений, не устанавливаемый Agent Skill и не результат бенчмарка.

## Выбор
- [Godot ECS](https://github.com/godothub/godot-ecs) — первый кандидат для GDScript: MIT, Godot >=4.5, ECSParallel, DAG планирования, WorkerThreadPool, анализ конфликтов. Проверить реальную скорость и совместимость.
- [Godot Turbo](https://github.com/callmefloof/godot-turbo/) — Flecs, C++, многопоточность, Godot 4.6+, требует собственной сборки движка и экспортных шаблонов.
- [Stagehand](https://github.com/60k41p/Stagehand) — Flecs через C++ GDExtension, MultiMeshRenderer2D/3D, пример Surwave с тысячами врагов. Ранняя стадия; проверить поддержку параллельного выполнения, стабильность и лицензии.
- [VortarisECS](https://github.com/Vortaris/VortarisECS) — нативная archetype ECS, но версия 0.4.0 имеет однопоточный контракт.
- [Godex](https://github.com/GodotECS/godex) — модуль движка; актуальную совместимость проверить.
- Альтернативная архитектура: Rust GDExtension + [bevy_ecs](https://crates.io/crates/bevy_ecs) через [godot-rust](https://github.com/godot-rust/gdext), либо C++ GDExtension + [Flecs](https://github.com/SanderMertens/flecs). Это варианты самостоятельной интеграции, не готовые плагины.

## Архитектура для агентов
Оставлять Godot для рендера, UI, аудио и ввода. Хранить симуляцию в ECS, отделять данные от Node, использовать фиксированный шаг, spatial hash, пакетные снимки и команды. Не обращаться к активному SceneTree из рабочих потоков; применять изменения на главном потоке. Использовать MultiMesh при подходящем профиле нагрузки. Не создавать Node на каждый воксель или декоративную частицу.

## Проверка перед внедрением
Сравнить обычный Godot, GDScript ECS и нативный ECS на одинаковых seed и нагрузке 100/500/1000 организмов, отдельно считать органы и снаряды. Измерять CPU simulation time, GPU time, p95/p99, память, стоимость синхронизации, время сборки. Проверить 1/2/4/8 рабочих потоков, корректность результатов, гонки, длительный прогон и экспорт Windows. Зафиксировать версии, лицензии и воспроизводимые команды. Не считать ECS решением GPU bottleneck. Выбирать по результатам, а не по звёздам GitHub.

## Официальные источники
- [Thread-safe APIs](https://docs.godotengine.org/en/stable/tutorials/performance/thread_safe_apis.html)
- [GDExtension](https://docs.godotengine.org/en/stable/tutorials/scripting/gdextension/what_is_gdextension.html)
- [Godot FAQ](https://github.com/godotengine/godot-docs/blob/master/about/faq.rst)

Нативные библиотеки не собирались и не тестировались в рамках этой подборки.

## ECS и Flecs: базовые знания для AI-агентов

- Entity — идентификатор сущности; Component — данные (Position, Velocity, Health, Genome); System — пакетная логика над компонентами.
- Flecs — библиотека C/C++ под MIT, не игровой движок. Archetype-таблицы группируют сущности по наборам компонентов; плотные колонки и queries помогают локальности кеша и выборочной обработке. Частые структурные изменения имеют стоимость.
- Для Godot: C++ GDExtension + godot-cpp + Flecs; Godot сохраняет рендер, UI, звук и ввод. Передавать пакетные снимки и команды, а не делать вызов через границу языка на каждую сущность.
- Системы движения, сенсорики, spatial hash, снарядов, HP, статусов, размножения и генетики — кандидаты на перенос после профилирования. ECS не заменяет пространственный индекс и не исправляет GPU bottleneck.
- Многопоточность требует явных зависимостей, безопасных фаз записи и проверки порядка событий. Последовательное движение, читающее уже обновлённые позиции соседей, не эквивалентно пакетному обновлению по снимку. Сравнивать поведение и детерминизм, согласовывать изменения семантики.
- Для оценки вклада архитектуры сравнивать GDScript, нативный C++ с плотными массивами без ECS и C++ + Flecs на одинаковом алгоритме, seed и release-нагрузке. Измерять также стоимость API, p95/p99 кадра и память. Не обещать ускорение без измерений.

### Учебные материалы
- [Entity Component System FAQ — автор Flecs](https://www.flecs.dev/ecs-faq/) — концепция, отличие от ООП и организация данных.
- [Flecs documentation](https://www.flecs.dev/flecs/) — документация API, queries, systems, pipelines и threading.
- [Flecs Quickstart](https://www.flecs.dev/flecs/Quickstart.html) — практическое начало работы.
- [Flecs source and examples](https://github.com/SanderMertens/flecs) — исходники и лицензия.
- [Entity component system — Wikipedia](https://en.wikipedia.org/wiki/Entity_component_system) — общий обзор.
- [godot-cpp](https://github.com/godotengine/godot-cpp) — официальные C++ bindings; выбирать совместимую с проектом версию.

**GDScript First / Native When Necessary.** Нативный поиск соседей сам по себе не ECS. Оставлять игровой цикл, правила, магазин, UI, диалоги, сеть, загрузку модов и orchestration на GDScript; переносить только измеренные горячие системы. Сравнить плотные массивы C++, Flecs, EnTT ([source](https://github.com/skypjack/entt)), GDScript и при необходимости Rust Bevy ECS на одинаковом алгоритме и нагрузке. Flecs — кандидат для runtime-компонентов и reflection, но не готовая миграция хоста. Стабильные handles с поколениями, deferred structural changes, фиксированный tick, пакетные bridge-вызовы, единая авторитетная симуляция, отдельный визуальный слой. Проверять 100/500/1000/2000/5000 сущностей, при необходимости 10k/50k, структурные изменения, память, bridge, сериализацию и restore, Windows/macOS export. Не считать прирост отдельного микробенчмарка приростом FPS. ADR выбора, версии и лицензии, не внедрять несколько ECS одновременно. См. [Godot](godot.md) и [кооператив](../coop-architecture.md).
