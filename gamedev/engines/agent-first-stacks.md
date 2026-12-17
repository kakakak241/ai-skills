# Agent-first game development stacks

Цель: максимальная автономность агента при профессиональном качестве 2D, 2.5D и 3D игр. Это каталог кандидатов и методика проверки, а не доказанный рейтинг.

## Движки и фреймворки

| Стек | Применение и ограничения |
|---|---|
| [raylib](https://github.com/raysan5/raylib), C/C++ | Code-first, простые 2D/3D игры; инфраструктуру придется собирать |
| [Macroquad](https://github.com/not-fl3/macroquad), Rust | Компактные 2D/3D прототипы |
| [Bevy](https://github.com/bevyengine/bevy), Rust | ECS, массовые симуляции; фиксировать версию API, использовать cargo check/test/clippy и [Remote Protocol](https://docs.rs/bevy_remote/) |
| [Three.js](https://github.com/mrdoob/three.js), TypeScript | Программный 3D-рендеринг; физика, игровые системы и упаковка отдельно |
| [Babylon.js](https://github.com/BabylonJS/Babylon.js), TypeScript | Web 3D, PBR и игровая инфраструктура |
| [Godot](https://github.com/godotengine/godot), GDScript/C# | Зрелый 2D/3D, CLI/headless, текстовые сцены; [godot-rust](https://github.com/godot-rust/gdext) для GDExtension, проверить совместимость |
| [Rive](https://rive.app/), [runtime](https://github.com/rive-app/rive-runtime) | Интерактивная анимация, UI и экспериментальная игровая разработка; проверить доступность CLI, GPU Canvas, нативного экспорта и условия лицензии |
| [GameMaker](https://gamemaker.io/), GML | Проверенная 2D-разработка; проверить GM-CLI, GMRT, коммерческую лицензию и [GMS MCP](https://github.com/Ampersand-Game-Studios/gms-mcp) |
| [Wicked Engine](https://github.com/turanszkij/WickedEngine), C++ | Современный рендеринг, PBR, ray tracing; проверить инструменты автоматизации и сборки |
| [Unity](https://unity.com/), C# | Зрелая инфраструктура, batchmode, тесты, ассеты |
| [Unreal Engine](https://www.unrealengine.com/), C++ | Высокий потолок 3D, commandlets, Python editor scripting; сложность сборок и бинарных ассетов |
| [Defold](https://github.com/defold/defold), Lua | Дополнительный кандидат для 2D |
| [Stride](https://github.com/stride3d/stride), C# | Дополнительный кандидат для 3D |
| [Phaser](https://github.com/phaserjs/phaser), TS/JS | Дополнительный кандидат для веб-2D |

## Библиотеки и арт-пайплайн

- [Jolt Physics](https://github.com/jrouwe/JoltPhysics): физика.
- [Effekseer](https://github.com/effekseer/Effekseer): частицы и VFX.
- [Terrain3D](https://github.com/TokisanGames/Terrain3D): ландшафт Godot.
- [Voxel Tools](https://github.com/Zylann/godot_voxel): воксельные миры Godot.
- [Material Maker](https://github.com/RodZil4/material-maker): процедурные PBR-материалы.
- [Recast Navigation](https://github.com/recastnavigation/recastnavigation): navmesh и навигация.
- [Ozz Animation](https://github.com/guillaumeblanc/ozz-animation): скелетная анимация.
- [meshoptimizer](https://github.com/zeux/meshoptimizer): оптимизация геометрии.
- [FastNoise2](https://github.com/Auburn/FastNoise2): процедурный шум.
- [Blender Python API](https://docs.blender.org/api/current/): headless-генерация моделей, UV, ригов, анимаций, GLB и рендеров.
- [Sculta](../../art/generation/sculta.md), [PBR tools](../../art/materials/pbr-tools.md), [HDRI](../../art/materials/hdri-lighting.md), [аудио](../../audio/game-audio-workflow.md).

Ozz, meshoptimizer и FastNoise2 — самостоятельные кандидаты, а не подтвержденные три скрытых пункта исходной публикации. Terrain3D и Voxel Tools не универсальные библиотеки для всех движков. Проверять лицензии, совместимость, платформы и версии перед интеграцией.

## Автономный цикл

- [Playwright CLI](https://github.com/microsoft/playwright-cli): исследовать управление браузером, скриншоты и экономию контекста для веб-игр; для нативных игр нужны собственные hooks ввода и захвата кадров.
- [CLI workflow](../../development/game-engine-cli.md), [AI Game Studio](../ai-game-studio-tools.md), [руководство по агентам](../../development/CODEX_AI_AGENTS_GUIDE.md).
- Зафиксировать версии SDK и документацию в AGENTS.md; использовать CLI, MCP и Skills только после проверки источников.
- Создать детерминированные сценарии ввода, seed, телеметрию, скриншоты, профили CPU/GPU и автоматические проверки.
- Разделить агентов по контрактам: gameplay/ECS, рендер, ассеты, UI, звук, QA. Оркестратор отвечает за интеграцию.
- Проверять арт по референсам, силуэту, композиции, материалам, освещению, анимации и читаемости; PBR и ray tracing сами по себе не гарантируют AAA.
- Проверять Steamworks, упаковку, сохранения, настройки, контроллеры, локализацию и лицензии ассетов.

## Протокол сравнительного исследования

Собрать одинаковые прототипы: 2D roguelike с сотнями сущностей, 2.5D с процедурной морфологией и 3D сцену с физикой, PBR, VFX и анимацией. Одинаковые модель, бюджет токенов, время, оборудование, требования и доступ к ассетам. Измерять время до сборки, токены, ошибки, ручные вмешательства, стабильность, FPS/frametime, память и качество слепой оценки скриншотов. Повторить несколько раз. Отдельно оценить готовность к релизу Steam. Не выдавать отзывы или демонстрации за сравнительные бенчмарки.

## Промпт для исследования

Исследуй все перечисленные стеки и альтернативы по актуальной документации, GitHub, Reddit, реальным проектам и независимым тестам. Оцени максимальный программный контроль ИИ над кодом, моделями, текстурами, анимациями, шейдерами, светом, VFX, звуком и UI; автономное тестирование, скорость итераций, токены, параллельную работу, производительность и коммерческий релиз. Сравни также комбинации библиотек. Дай отдельные рейтинги и аргументированный выбор для 2D, 2.5D и 3D. Отдели подтвержденные факты от гипотез; при отсутствии данных предложи воспроизводимый эксперимент.

Статус: ссылки-кандидаты и методика; независимый аудит актуальности всех ссылок, лицензий и заявлений о новых CLI еще не выполнен.
