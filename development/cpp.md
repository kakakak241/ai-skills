# C++ — системная разработка, игровые ядра и производительность

Каталог ссылок на оригинальные Agent Skills и технические источники, не копия сторонних навыков. Проверено 2026-12-12 по опубликованным карточкам Skills.sh и доступному README Unreal-набора. Полный аудит исходников и установка не выполнялись.

## Универсальные навыки

| Навык | Когда применять | Источник |
|---|---|---|
| [cpp-pro](https://www.skills.sh/jeffallan/claude-skills/cpp-pro) | Основной выбор для C++20/23, RAII, STL, шаблонов, системных библиотек, SIMD, профилирования и проверки UB. | [jeffallan/claude-skills](https://github.com/jeffallan/claude-skills) |
| [moai-lang-cpp](https://www.skills.sh/modu-ai/cc-plugins/moai-lang-cpp) | Дополнительный справочник по CMake, vcpkg/Conan, потокам, атомикам и возможностям C++20/23. Проверять совместимость компилятора, не менять сборочный стек без необходимости. | [modu-ai/cc-plugins](https://github.com/modu-ai/cc-plugins) |
| [loom-cpp](https://www.skills.sh/cosmix/loom/loom-cpp) | Альтернативный навык ревью: lifetime, dangling views, UB, владение и target-based CMake. | [cosmix/loom](https://github.com/cosmix/loom) |
| [cpp-testing](https://www.skills.sh/lidge-jun/cli-jaw-skills/cpp-testing) | GoogleTest/GoogleMock, CTest, регрессии, CI, диагностика памяти и гонок. Небольшой сторонний каталог, сверять с документацией GoogleTest. | [lidge-jun/cli-jaw-skills](https://github.com/lidge-jun/cli-jaw-skills) |

Для архитектуры и ревью дополнительно использовать [codebase-design, tdd](testing.md), [Superpowers](superpowers.md), [performance-optimization](../gamedev/core.md). Не устанавливать все альтернативные C++-навыки одновременно: выбрать основной и точечные дополнения.

## Игровой C++

| Навык / набор | Назначение |
|---|---|
| [godot-gdextension](https://www.skills.sh/fetasty/godot-skills/godot-gdextension) | Нативные библиотеки Godot, godot-cpp, регистрация классов, экспорт. Руководство ориентировано на Godot 4.6; API и сборку сверять с версией проекта. |
| [unreal-cpp-gameplay](https://www.skills.sh/gamedev-skills/awesome-gamedev-agent-skills/unreal-cpp-gameplay) | Gameplay Framework, Actor/Pawn/Controller, компоненты и Unreal reflection. |
| [quodsoler/unreal-engine-skills](https://github.com/quodsoler/unreal-engine-skills) | Специализированный UE C++ набор; автор указывает UE 5.8. Проверять API по установленной версии движка. |

Из Unreal-набора выбирать по задаче: `ue-project-context`, `ue-cpp-foundations`, `ue-actor-component-architecture`, `ue-module-build-system`, `ue-async-threading`, `ue-gameplay-framework`, `ue-gameplay-abilities`, `ue-mass-entity`, `ue-networking-replication`, `ue-physics-collision`, `ue-materials-rendering`, `ue-testing-debugging`. Не применять UE-специфичные контейнеры, GC и макросы к чистому C++ или Godot.

Для карточных симуляторов сочетать cpp-pro, cpp-testing, godot-gdextension, card-game, game-ai и performance-optimization; для нативной физики, рендера и DSP — соответствующие дисциплины из [core](../gamedev/core.md) и руководства по движку.

## Установка в Codex

Сначала открыть оригинальный SKILL.md, проверить ссылки, скрипты, лицензию, зависимости и риски. Команды ниже — примеры, не автоматический bootstrap; использовать только нужный навык и фиксировать проверенную ревизию. Каталожная запись не означает проведённый security audit.

```sh
npx skills add jeffallan/claude-skills --list
npx skills add jeffallan/claude-skills -a codex --skill cpp-pro
npx skills add lidge-jun/cli-jaw-skills -a codex --skill cpp-testing
npx skills add modu-ai/cc-plugins -a codex --skill moai-lang-cpp
npx skills add cosmix/loom -a codex --skill loom-cpp
npx skills add fetasty/godot-skills -a codex --skill godot-gdextension
npx skills add gamedev-skills/awesome-gamedev-agent-skills -a codex --skill unreal-cpp-gameplay
npx skills add quodsoler/unreal-engine-skills --list
npx skills add quodsoler/unreal-engine-skills -a codex --skill ue-cpp-foundations --skill ue-async-threading
```

## Техническая база (не Agent Skills)

| Тема | Первичные источники |
|---|---|
| Язык и библиотека | [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines), [cppreference](https://en.cppreference.com/w/), [WG21 papers](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/) |
| Сборка и зависимости | [CMake](https://cmake.org/cmake/help/latest/), [Ninja](https://ninja-build.org/), [vcpkg](https://learn.microsoft.com/en-us/vcpkg/), [Conan](https://docs.conan.io/2/) |
| Тесты | [GoogleTest](https://google.github.io/googletest/), [Catch2](https://github.com/catchorg/Catch2), [Google Benchmark](https://github.com/google/benchmark) |
| Диагностика | [clang-tidy](https://clang.llvm.org/extra/clang-tidy/), [ASan](https://clang.llvm.org/docs/AddressSanitizer.html), [UBSan](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html), [TSan](https://clang.llvm.org/docs/ThreadSanitizer.html), [libFuzzer](https://llvm.org/docs/LibFuzzer.html) |
| CPU / SIMD | [Intel Intrinsics Guide](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html), [Highway](https://github.com/google/highway), [Tracy](https://github.com/wolfpld/tracy), [Compiler Explorer](https://godbolt.org/) |
| Игровые паттерны и ECS | [Game Programming Patterns](https://gameprogrammingpatterns.com/), [EnTT](https://github.com/skypjack/entt), [Flecs](https://github.com/SanderMertens/flecs) |
| Godot C++ | [GDExtension](https://docs.godotengine.org/en/stable/tutorials/scripting/gdextension/index.html), [godot-cpp](https://github.com/godotengine/godot-cpp), [официальный пример](https://github.com/godotengine/godot-cpp-template), [thread-safe APIs](https://docs.godotengine.org/en/stable/tutorials/performance/thread_safe_apis.html) |
| Unreal | [C++ programming](https://dev.epicgames.com/documentation/en-us/unreal-engine/programming-with-cplusplus-in-unreal-engine), [Unreal Insights](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-insights-in-unreal-engine) |
| GPU Compute | [Vulkan Guide](https://docs.vulkan.org/guide/latest/), [Vulkan Samples](https://github.com/KhronosGroup/Vulkan-Samples), [SPIR-V Tools](https://github.com/KhronosGroup/SPIRV-Tools), [VMA](https://github.com/GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator), [RenderDoc](https://renderdoc.org/) |

Выбирать библиотеки только после проверки лицензии, поддержки целевых платформ, необходимости и стоимости интеграции. Не вводить ECS, собственный allocator или lock-free очереди по умолчанию.

## Правила разработки и проверки

- Сохранять закреплённый стандарт и toolchain проекта; C++20 — разумная отправная точка нового переносимого ядра, C++23 — при подтверждённой поддержке. RAII, явное владение, Rule of Zero, проверенные границы массивов и lifetime span/string_view; не хранить dangling references.
- Чистое ядро отделять от UI, SDK и транспорта. Данные и стабильные идентификаторы отделять от экземпляров; проверять ошибки, переполнения, сериализацию и ABI. Не передавать STL-объекты через независимый ABI без согласованного контракта.
- Сначала измерять профиль Release: latency p50/p95/p99, throughput, allocations, память, кеш и фактическую нагрузку. Затем DOD (AoS/SoA по измерениям), batching, кеширование, SIMD и thread pool. Проверять runtime CPU features и scalar fallback. Не включать fast-math для точной авторитетной симуляции без доказательства эквивалентности.
- Параллелить независимые задачи, использовать immutable snapshots, фиксированный порядок commit/событий и воспроизводимый RNG. Не передавать Godot SceneTree или mutable engine objects в нативные workers без подтверждённого thread-safe API. Применять bounded queues, отмену и корректный shutdown.
- GPU использовать для измеримо выгодных пакетов; отдельно мерить upload, dispatch, synchronization, readback и end-to-end. Проверять feature bits, форматы и лимиты; CPU fallback, тесты AMD/NVIDIA, отсутствие обязательной CUDA для переносимого решения. Для headless рассмотреть отдельный Vulkan backend. Сохранять точную целочисленную арифметику и порядок триггеров; непокрытые сценарии отправлять на CPU.
- Игровое ядро тестировать без движка: unit, property/invariant, golden replay, differential testing, fuzzing и регрессии. ASan+UBSan и отдельный TSan там, где поддерживаются, не заменяют тесты. Сравнивать одинаковые seed, входы и конфигурации, не менять механику ради скорости.
- Использовать существующие presets и CI; при наличии CMake presets: `cmake --preset <name>`, `cmake --build --preset <name>`, `ctest --preset <name> --output-on-failure`. Для godot-cpp согласовать SCons/CMake и версию bindings с движком, проверить нативную сборку, headless и реальный экспорт. Не заявлять успех без логов, exit codes и замеров.

Связанные материалы: [Godot](../gamedev/engines/godot.md), [Unreal](../gamedev/engines/unreal.md), [GPU DEM](../gamedev/physics/gpu-dem.md), [Hybrid Terrain](../gamedev/physics/hybrid-terrain-neural.md), [CLI](game-engine-cli.md), [Testing](testing.md).
