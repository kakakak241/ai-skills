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
