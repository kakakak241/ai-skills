# Godot 4.8: Native First — аудит и модернизация

Для существующей игры: использовать стабильные возможности движка прежде, чем создавать собственный движок. Проверено по документации, исходникам 4.8-stable и локальным API-пробам Windows Godot 4.8 (6b1d9928daae3867beddb1110a99468b4b09cf34, 24.12.2026). Не означает, что все рекомендации проверены в вашей игре или на всех ОС.

## Порядок принятия решений
1. Закрепи точную версию движка, экспортных шаблонов, renderer, платформы, плагинов. Сверь release notes, migration guide, ClassDB и исходники соответствующего тега; не принимай API из latest за stable.
2. Измерь воспроизводимый baseline: одинаковый seed/карта/длительность/нагрузка; p50/p95/p99 frame time, CPU/GPU, память, draw calls, allocation, сеть. Сохрани поведение и визуальный эталон.
3. Сначала встроенный API, затем типизированный GDScript и Data/Event-driven слой, затем библиотека, наконец GDExtension только для измеренного узкого места. Сравни end-to-end A/B, не только microbench.
4. Сохраняй простую игровую архитектуру. Не заменяй стабильный код ради свежести API. Не делай глобальный event bus для всего, не превращай UI в поллинг и не переписывай весь проект одновременно.

## GDScript, данные, сцены и память
- Типизируй частые циклы, массивы и возвращаемые значения; typed Dictionary поддерживается современным GDScript. Не обещай глобальный JIT/AOT или автоматическое ускорение от аннотаций.
- Конфигурация через Resource/.tres с экспортируемыми полями; композиция через PackedScene. Для упаковки сцены нужно корректное Node.owner. Используй идентификаторы контента, схемы и проверки ссылок. Отдели неизменяемые definitions от runtime. ResourceLoader кеширует разделяемые ресурсы; duplicate(true) у контейнеров не гарантирует независимую копию объектов/ресурсов. Проверяй владение.
- Native JSON ResourceLoader/Saver в 4.8; проверено: const R = preload("res://test.json"), const DAMAGE = int(R.data.damage). JSON-числа могут стать float; не удаляй компилятор проверяемых каталогов, если он обеспечивает типы, стабильный порядок, схему или воспроизводимость. Сравни проекции старого/нового контента и экспорт.
- FileAccess.get_var(false), временный файл, flush, atomic rename/backup; API ResourceSaver не гарантирует транзакцию, идемпотентность или восстановление профиля.
- PackedArrays для горячих числовых данных. PackedDataContainer полезен для неизменяемых lookup, а не mutable simulation. Профилируй выделения и lifetime.

## Потоки и C++
- Thread для длительного одиночного worker; WorkerThreadPool для раздельных независимых задач. is_task_completed + wait_for_task_completion; последнее возвращает Error, не результат, и должно вызываться для освобождения ресурсов. Не блокируй кадр ожиданием незавершённой работы.
- Не трогай активное дерево Nodes и изменяемые Resources с worker. Передавай независимые plain data / PackedArrays; GPU upload и scene integration на главном. Сначала уменьши копирование, введи версионирование/dirty sets и ownership transfer, затем измеряй.
- GDExtension: pin godot-cpp и ABI/precision, отдельное чистое ядро, крупные батчи вместо одного вызова на сущность, тесты parity на одинаковом seed, fallback GDScript, сборки под каждую ОС. ptr/ptrw — не хранить указатель после invalidation; не ожидать ускорения от копирования Variant туда-обратно. Не заявлять Mac/Linux support по Windows DLL.

## 2D и физика
- CanvasItem custom draw, atlas/culling и повторное использование ресурсов часто достаточно. MultiMesh для однородных инстансов; custom_aabb/chunk culling, visible_instance_count, PackedFloat32Array buffer; не заменяй им без проверки layered sprites/Y-sort/alpha. Compatibility и Forward+/Mobile различаются по данным и GPU-эффектам.
- GPUParticles2D — косметика, не авторитетная симуляция; emit_particle поддерживается Forward+/Mobile, не Compatibility; amount_ratio не уменьшает обработанное/выделенное количество до новой capacity. Разделяй RNG визуала и gameplay.
- Используй новые PhysicsDirectSpaceState2D методы *_into и повторно используемые result objects для горячих запросов; проверь размер буфера (PhysicsIntersectShapeResult2D default 32), порядок результатов и truncation. Не заменяй детерминированную spatial grid для сотен агентов физическими Nodes/Broadphase без теста. 4.8 не гарантирует автоматическую предварительную компиляцию 2D pipeline: реальные draw-прогоны и проверка первого кадра важны. Texture streaming новых 3D функций не ускоряет 2D автоматически. Не включай отдельный render thread вслепую.
- AnimationNodeObserver/Makima и улучшения editor 2D View Information/Frametime исследуй только для применимого visual workflow.

## Сеть и сериализация
- MultiplayerAPI/SceneMultiplayer + ENetMultiplayerPeer или подходящий Steam peer, каналы и auth_callback/complete_auth. Для управления low-frequency можно MultiplayerSynchronizer с visibility; bulk-мобы — измерять packed snapshots, LOD, interpolation, не один RPC на entity. Не выдавать LAN за Steam или transport за game authority.
- Native var_to_bytes / bytes_to_var (без object decoding) сохраняют типы, но теряют общие aliases и не гарантируют одинаковые bytes при разных порядках вставки Dictionary. Отдельный канонический логический hash, schema, IDs и явный граф ссылок необходимы для совместимости.
- PackedByteArray.compress(FileAccess.COMPRESSION_ZSTD) / decompress(expected_size, ...) с жёсткой границей размера ДО распаковки; decompress_dynamic не для ZSTD. Проверяй размер, формат, контрольную сумму, версию и semantic validation после распаковки. HashingContext SHA-256 — нативный. Хеш без ключа не аутентифицирует peer. Отдельный надёжный канал, ограниченные chunks, rate limits, epoch/sequence, ACK после действительного восстановления.
- Миграция хоста требует независимого управления, fencing, election, полномочий, committed checkpoint и recovery barrier. Steam lobby owner != authoritative game owner. Не называть snapshot/restore unit test доказательством real host failover.
- PCK/load_resource_pack и .tres/.tscn с неизвестным кодом не являются sandbox. Для недоверенных модов ограниченные JSON/проверки пути, размера, схемы и зависимостей; executable mods отдельно и явно trusted. ResourceLoader не гарантирует безопасность.

## UI, локализация и экспорт
- Control/Containers + .tscn + Theme variations + Control focus/shortcuts; не позиционируй вручную ребёнка Container. В 4.8 проверены Label.resize_font_to_fit, minimum_font_size, maximum_font_size: ограниченно для коротких заголовков, основной текст wrap/scroll. Theme.set_sound только если не дублирует существующий UI audio pipeline.
- TranslationServer, contextual tr/tr_n, fallback, native pseudolocalization. find_translations вместо deprecated get_translation_object при явном выборе locale, сравни порядок fallback. format_number не универсальный locale formatter: меняет систему цифр, не гарантирует decimal/grouping. Проверяй живые длинные строки, CJK fallback, keyboard/gamepad.
- Windows/Linux/macOS: native headless export и pinned templates; raw файлы FileAccess могут требовать include_filter; запускай фактическую сборку, не только editor. macOS: ZIP сохраняет permissions при cross-export; single-arch/universal зависит от всех библиотек, signing/notarization/entitlements проверяются на Mac. Steam AppID тестовый ≠ релизный; overlay и crossplay на реальном клиенте отдельно.
- Performance.add_custom_monitor, Debugger/Profiler, ENetPacketPeer.get_statistic; некоторые мониторы обновляются редко или debug-only. Для p95/p99 фиксируй Time.get_ticks_usec; не смешивай CPU stage и полный frame time. Сравни release на целевых платформах.

## Минимальная проверка
- Локальный ClassDB/API probe и headless import/parse, тесты позитивных и негативных данных, baseline parity.
- Replay с одинаковым seed для game logic; реальное управление, рендер и 4:3/16:9/ultrawide, разные языки; network 2–4 процесса с latency/loss/rejoin.
- Отчёт: применено, заменено, упрощено, измерено, отклонено/почему, не проверено. Версия, команда, renderer/OS и точные единицы.

## Первичные источники
- [Godot 4.8 release](https://godotengine.org/releases/4.8/), [stable tag](https://github.com/godotengine/godot/releases/tag/4.8-stable), [migration](https://docs.godotengine.org/en/4.8/tutorials/migrating/upgrading_to_godot_4.8.html).
- [Static typing](https://docs.godotengine.org/en/4.8/tutorials/scripting/gdscript/static_typing.html), [Dictionary](https://docs.godotengine.org/en/4.8/classes/class_dictionary.html), [Resources](https://docs.godotengine.org/en/4.8/tutorials/scripting/resources.html), [ResourceLoader](https://docs.godotengine.org/en/4.8/classes/class_resourceloader.html), [JSON](https://docs.godotengine.org/en/4.8/classes/class_json.html), [PackedScene](https://docs.godotengine.org/en/4.8/classes/class_packedscene.html).
- [Thread-safe APIs](https://docs.godotengine.org/en/4.8/tutorials/performance/thread_safe_apis.html), [WorkerThreadPool](https://docs.godotengine.org/en/4.8/classes/class_workerthreadpool.html), [C++ core types](https://docs.godotengine.org/en/4.8/tutorials/scripting/cpp/core_types.html).
- [MultiMesh](https://docs.godotengine.org/en/4.8/classes/class_multimesh.html), [GPUParticles2D](https://docs.godotengine.org/en/4.8/classes/class_gpuparticles2d.html), [PhysicsDirectSpaceState2D](https://docs.godotengine.org/en/4.8/classes/class_physicsdirectspacestate2d.html), [pipeline compilation](https://docs.godotengine.org/en/4.8/tutorials/performance/pipeline_compilations.html).
- [SceneMultiplayer](https://docs.godotengine.org/en/4.8/classes/class_scenemultiplayer.html), [ENet](https://docs.godotengine.org/en/4.8/classes/class_enetmultiplayerpeer.html), [PackedByteArray](https://docs.godotengine.org/en/4.8/classes/class_packedbytearray.html), [serialization source](https://github.com/godotengine/godot/blob/6b1d9928daae3867beddb1110a99468b4b09cf34/core/io/marshalls.cpp), [Steam lobby owner API](https://partner.steamgames.com/doc/api/ISteamMatchmaking#GetLobbyOwner).
- [Theme](https://docs.godotengine.org/en/4.8/classes/class_theme.html), [Label](https://docs.godotengine.org/en/4.8/classes/class_label.html), [TranslationServer](https://docs.godotengine.org/en/4.8/classes/class_translationserver.html), [Performance](https://docs.godotengine.org/en/4.8/classes/class_performance.html), [Mac export](https://docs.godotengine.org/en/4.8/tutorials/export/exporting_for_macos.html), [Windows export](https://docs.godotengine.org/en/4.8/tutorials/export/exporting_for_windows.html).

Смежные: [Godot](godot.md), [Localization](godot-localization.md), [Godot ECS](godot-ecs.md), [co-op architecture](../coop-architecture.md), [C++](../../development/cpp.md).
