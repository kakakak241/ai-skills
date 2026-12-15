# AI Game Studio — агенты, MCP и генерация ассетов

Проверено по документации оригинальных проектов 15.12.2026. Каталог инструментов, а не копия сторонних skills. Версии, зависимости и условия использования проверять перед установкой.

## Выбор инструмента

| Инструмент | Задача | Тип |
|---|---|---|
| Claude Code Game Studios | Планирование, делегирование, QA, релиз | Агентный шаблон |
| Unreal Engine Skills | Управление Unreal Editor | Официальный плагин Epic |
| MCP for Blender | 3D-ассеты, сцены, материалы | Community MCP + addon |
| Godot-MCP | Управление Godot Editor и проверка игры | MCP + C# addon |
| NVIDIA Audio2Face-3D | Лицевая анимация из аудио | SDK, модели, плагины |
| ACE-Step 1.5 | Музыка и саундтреки | Локальная генеративная модель/API |

## 1. Claude Code Game Studios

- [Репозиторий](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [Quick start](https://github.com/Donchitos/Claude-Code-Game-Studios/blob/main/.claude/docs/quick-start.md)
- [Workflow guide](https://github.com/Donchitos/Claude-Code-Game-Studios/blob/main/docs/WORKFLOW-GUIDE.md)
- [Agent roster](https://github.com/Donchitos/Claude-Code-Game-Studios/blob/main/.claude/docs/agent-roster.md)

На момент проверки: 49 специализированных агентов и 75 workflow skills. Использовать для декомпозиции фич, разделения ролей, планирования, ревью, playtest/QA и выпуска. Начинать с минимального режима, подключать дополнительные роли по потребности. Для существующего проекта не заменять AGENTS.md и конфигурацию целиком: сравнить инструкции и адаптировать нужные процессы.

```sh
git clone https://github.com/Donchitos/Claude-Code-Game-Studios.git
```

Для Codex: [codex-game-studio](https://github.com/criticaldeveloper/codex-game-studio) — отдельная неофициальная адаптация, не гарантируется паритет с оригиналом; проверять хуки и совместимость. Не считать Claude-специфичные агенты и команды автоматически совместимыми с Codex.

## 2. Unreal Engine Skills for Claude Code

- [Официальный репозиторий Epic Games](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin)
- [Настройка MCP](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin/blob/main/skills/unreal-mcp/references/setup.md)
- [Unreal MCP skill](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin/tree/main/skills/unreal-mcp)

В Claude Code:
```text
/plugin install unreal-engine-skills-for-claude-code@claude-plugins-official
```

В редакторе включить совместимые MCP-компоненты по инструкции Epic и проверить подключение через /mcp. Инструменты охватывают акторы, Blueprints, материалы, Niagara, Control Rig, Sequencer, UI и автоматизацию. Требуется работающий совместимый Unreal Editor. Для Codex нужна отдельная проверка подключения к серверу и адаптация инструкций; это не плагин Godot или Unity.

## 3. MCP for Blender (ранее Blender MCP)

- [Репозиторий и инструкция](https://github.com/ahujasid/mcp-for-blender)
- [Документация Blender Python API](https://docs.blender.org/api/current/)
- [glTF 2.0](https://www.khronos.org/gltf/)

Community-проект, не официальный плагин Blender Foundation. Установить Blender и uv, затем addon и MCP-клиент по README. Использовать актуальное имя пакета mcp-for-blender.

```sh
uvx mcp-for-blender install-addon
codex mcp add blender -- uvx mcp-for-blender
codex mcp list
```

Для Claude Code вместо команды Codex:
```sh
claude mcp add blender uvx mcp-for-blender
```

Перезапустить клиент, включить addon в Blender и проверить чтение сцены на тестовом .blend. Возможности: процедурная геометрия, редактирование объектов, материалы, освещение, Python, импорт ассетов; доступные внешние генераторы зависят от конфигурации и тарифов.

**Production workflow:** референс → блокинг → моделирование → UV/материалы → риг и анимации при необходимости → GLB/glTF → проверка в движке. Проверять масштаб, оси, pivot, нормали, топологию, коллизии, LOD, текстуры, анимационные клипы и читаемость силуэта. Сохранять исходный .blend и воспроизводимый Python-скрипт, если он использован.

Не считать визуально правдоподобный результат готовым игровым ассетом без проверки.

## 4. Godot-MCP

- [IvanMurzak/Godot-MCP](https://github.com/IvanMurzak/Godot-MCP)
- [Документация Godot](https://docs.godotengine.org/en/stable/)
- [Godot Asset Library](https://godotengine.org/asset-library/asset)

По актуальному README установить addon, проверить поддерживаемую версию Godot и требования .NET/C#. Выбрать режим Cloud или Custom по документации проекта; проверить условия внешнего сервиса, доступ и доступность нужных инструментов. Не путать C#-ориентированный addon с поддержкой обычной сборки Godot без .NET.

Применение: инспекция и редактирование сцен/узлов/ресурсов, выполнение доступных editor tools, запуск и проверка проекта, скриншоты. Smoke test: прочитать дерево сцены, создать тестовый узел, сохранить, запустить игру, проверить журнал ошибок. Не включать runtime MCP в релиз без отдельного анализа безопасности.

Связка Blender MCP → GLB → Godot MCP → визуальный QA позволяет агенту проверять ассеты непосредственно в игровом контексте. Если MCP недоступен, использовать Blender Python/CLI и Godot CLI/headless там, где это возможно, плюс визуальную проверку.

## 5. NVIDIA Audio2Face-3D

- [Официальный каталог SDK, моделей и плагинов](https://github.com/NVIDIA/Audio2Face-3D)
- [NVIDIA Audio2Face-3D models](https://huggingface.co/nvidia)

Аудио → параметры лицевой анимации (blendshapes) → ретаргетинг на риг персонажа. SDK для C++/Python, интеграции Maya и UE5, модели и deployment-варианты имеют разные требования и лицензии. Для Godot готовую интеграцию не считать гарантированной: проверить экспорт/импорт анимационных кривых и соответствие morph targets; сначала тест с одной репликой. Для offline NPC-диалогов предпочтительно предварительно запечь анимацию, если это снижает runtime-нагрузку.

Критерии: синхронизация губ, отсутствие дрожания, качество ретаргетинга и сохранение FPS. Проверять права на модели, датасеты и голосовые записи отдельно от лицензии SDK.

## 6. ACE-Step 1.5

- [Репозиторий, установка, Model Zoo и требования к GPU](https://github.com/ACE-Music/ACE-Step-1.5)

Локальная text-to-music модель с UI и API; генерация фоновой музыки, инструментальных треков, вариаций, а также редактирование и работа с референсным аудио. Не является MCP-плагином сама по себе.

После проверки исходников установить uv, Python 3.11–3.12 и совместимый backend. Запустить UI/API по README; для Windows с CUDA предусмотрены start_gradio_ui.bat и start_api_server.bat.

Ориентиры из документации: 6–8 GB VRAM — 2B turbo и LM 0.6B; XL требует минимум 12 GB с offload/quantization, 20 GB без offload. Реальная скорость и память зависят от параметров и железа.

Для игры: определить музыкальный бриф (темп, настроение, инструменты, длительность), сгенерировать варианты, проверить на повторяемость и артефакты, подготовить loop/stems, нормализовать уровень и импортировать в аудиошины движка. Сохранять параметры генерации и происхождение референсов; проверять лицензии и отсутствие нежелательного сходства с чужой музыкой.

## Общий workflow для Codex / Claude Code

1. Сформулировать игровую задачу, художественный бриф и проверяемые критерии приёмки.
2. Выбрать минимальный набор навыков из каталога, не подключать все агенты одновременно.
3. Сделать небольшой вертикальный срез: одна модель, одна сцена, одна игровая механика.
4. Создать ассеты через Blender MCP или CLI; при необходимости музыку через ACE-Step, лицевые анимации через Audio2Face.
5. Импортировать ассеты в движок и проверить в реальном геймплее; использовать MCP только там, где он даёт преимущество над CLI.
6. Провести визуальный QA, проверить FPS, ошибки, читаемость и результаты плейтеста. Сохранять скриншоты и исходники.
7. Только после проверки масштабировать производство ассетов и делегирование задач.

Безопасность: проверять исходники, версии, разрешения, хуки и команды до запуска; не хранить токены в Git; ограничивать MCP локальным/доверенным окружением и минимальными правами. Платные LLM/API, вычисления и отдельные модели могут требовать расходов. Инструменты не заменяют арт-дирекшен, плейтесты и ручную приёмку.

## Связанные разделы AI Skills

- [Руководство по Codex, агентам, MCP и Skills](../development/CODEX_AI_AGENTS_GUIDE.md)
- [Blender Expert](../art/blender/scenario-expert.md)
- [Производство ассетов](../art/blender/asset-production.md)
- [Sculta](../art/generation/sculta.md)
- [Godot](engines/godot.md)
- [Unreal Engine](engines/unreal.md)
- [Игровое аудио](../audio/game-audio-workflow.md)
- [Тестирование и архитектура](../development/testing.md)
