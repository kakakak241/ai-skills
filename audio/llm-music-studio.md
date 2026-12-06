# LLM Music Studio — инструментальная музыка и битмейкинг

Каталог для Codex, Claude Code и других агентов, способных работать с локальным ПО. Цель: оригинальные инструментальные биты и игровые OST без вокала, без обязательных платных API и без генераторов готовой песни. Ссылки на оригиналы, не копии чужих навыков.

## Выбор маршрута

| Задача | Стек |
|---|---|
| Быстро проверить грув, techno, trap, house, DnB | Strudel + music-as-code |
| Полностью автоматизированный локальный рендер | Python + DawDreamer + Surge XT + лицензированные drum kits + Pedalboard |
| Редактируемый проект и ручная доработка | LMMS или Ardour; при наличии лицензии Ableton Live / REAPER |
| Эксперимент с обратной связью агента | daw-ai или ComposerBench |
| Оркестровая/акустическая музыка | [Music Composition Skills](music-composition-skills.md) + [Music Production](music-production.md), MuseScore, FluidSynth/sfizz |

## Agent Skills и MCP

| Проект | Назначение / условия |
|---|---|
| [music-as-code](https://github.com/Janjs/music-as-code) | Навыки Strudel и LilyPond, исходный код и проверка синтаксиса. |
| [prod-skills](https://github.com/tomascabralh/prod-skills) | Электронный продакшен, ритм, аранжировка, рецепты жанров; рассчитан на Ableton MCP, адаптация к другому движку не гарантирована. |
| [Music Composition Skills](music-composition-skills.md) | Гармония, грув, hip-hop, EDM, форма, саунд-дизайн и аудит. |
| [Music Production](music-production.md) | Локальный рендер MIDI/инструментов и экспорт. |
| [Ableton MCP](https://github.com/ahujasid/ableton-mcp) | MIDI-клипы, дорожки, устройства, аранжировка. Ableton Live платный; перед подключением проверить телеметрию и отключить ненужную передачу данных. |
| [REAPER MCP](https://github.com/bonfire-systems/reaper-mcp) | Управление REAPER; пробный период не равен бесплатной лицензии. |
| [daw-ai](https://github.com/hrubiian/daw-ai) | Экспериментальная DAW с MCP/CLI, JSON-проектами и измерениями аудио; [демо и проекты](https://hrubiian.github.io/daw-ai/). |
| [ComposerBench](https://github.com/newmattock/ComposerBench) | Управление MAGDA DAW из Python/MCP, обратимые правки и анализ. |
| [live-coding-music-mcp](https://github.com/williamzujkowski/live-coding-music-mcp) | Управление Strudel, генерация партий и анализ. |
| [strudel-claude](https://github.com/renatoworks/strudel-claude) | REST-эксперимент для управления Strudel из Claude. |
| [mcp-strudel](https://github.com/alienmind/mcp-strudel) | Преобразование паттернов в MIDI для совместной работы с DAW. |
| [mcp-music-studio](https://github.com/linxule/mcp-music-studio) | ABC-нотация и Strudel в одном MCP. |

Установка после просмотра README, LICENSE, зависимостей и скриптов:

```sh
npx skills add Janjs/music-as-code --list
npx skills add Janjs/music-as-code
```

Для prod-skills и MCP следуй документации оригинала, закрепляй проверенный commit/tag, не копируй секреты в конфиги Git, не включай непроверенные сетевые или телеметрические функции. Не устанавливай платную DAW без разрешения.

## Инструменты

| Программа / библиотека | Применение |
|---|---|
| [Strudel](https://strudel.cc/) / [документация](https://strudel.cc/workshop/getting-started/) | Live coding битов; проверяй доступность записи и лицензии звуковых банков отдельно. |
| [TidalCycles](https://tidalcycles.org/) | Алгоритмические паттерны с SuperDirt. |
| [SuperCollider](https://supercollider.github.io/) | Программируемый синтез, секвенсинг и DSP. |
| [Sonic Pi](https://sonic-pi.net/) | Музыка кодом, быстрое прототипирование. |
| [DawDreamer](https://github.com/DBraun/DawDreamer) / [API](https://dbraun.github.io/DawDreamer/) | Python-граф аудиопроцессоров, MIDI, VST, автоматизация и рендер. Проверить поддержку ОС, архитектуры и формата каждого плагина. |
| [LMMS](https://lmms.io/) | Бесплатная DAW, редактируемые проекты и CLI-рендер (проверить lmms render --help). |
| [Ardour](https://ardour.org/) | Открытая DAW; официальные готовые сборки могут быть платными. |
| [Surge XT](https://surge-synthesizer.github.io/) | Синтез баса, пэдов, лидов и FX. |
| [Vital](https://vital.audio/) | Wavetable-синтезатор, бесплатная версия; пресеты и условия проверять отдельно. |
| [Hydrogen](https://hydrogen-music.org/) | Программирование ударных; отдельные лицензии drum kits. |
| [Pedalboard](https://github.com/spotify/pedalboard) | Python DSP, эквалайзер, компрессия, реверберация, VST3/AU при поддержке. |
| [pretty_midi](https://github.com/craffel/pretty-midi) / [Mido](https://mido.readthedocs.io/) | MIDI, длительности, velocity и события. |
| [librosa](https://librosa.org/) / [Essentia](https://essentia.upf.edu/) | Измерения BPM, onset, тональности, спектра, динамики. |
| [FFmpeg](https://ffmpeg.org/) / [SoundFile](https://python-soundfile.readthedocs.io/) | Проверка/конвертация WAV, OGG, LUFS, пики. |
| [FluidSynth](https://www.fluidsynth.org/) / [sfizz](https://sfz.tools/sfizz/) | Рендер SF2/SFZ для акустических инструментов. |

Минимальный Python-стек (изолированное окружение, совместимая версия Python и колёса пакетов):

```sh
python -m venv .venv
# Активируй окружение согласно ОС.
python -m pip install numpy scipy soundfile pretty_midi librosa pedalboard
# Опционально после проверки совместимости:
python -m pip install dawdreamer
```

Проверить импорт, тестовый рендер MIDI и загрузку синтезатора до работы над треком. Установка Python-пакета не устанавливает VST и сэмплы автоматически. Для GPU/ML-моделей отдельное окружение.

## Сэмплы и источники звука

- [Freepats](https://freepats.zenvoid.org/) — SoundFont и инструменты.
- [Sampled](https://oramics.github.io/sampled/) — каталог бесплатных звуковых библиотек; проверить источник и права каждого набора.
- [Producer Space](https://producerspace.com/) — кандидат для поиска drum kits; проверять условия конкретного файла.
- [Freesound](https://freesound.org/) — фильтровать CC0/CC BY и проверять авторство.
- [99Sounds](https://99sounds.org/) — ударные и sound design; лицензия пакета.
- [Groove MIDI Dataset](https://magenta.withgoogle.com/datasets/groove) — записи ритмических партий реальных барабанщиков, не готовый аудиобанк.
- [Versilian Community Sample Library](https://versilian-studios.com/vcsl/) — акустические инструменты.
- [Полный каталог ассетов и правила лицензирования](../resources/README.md).

Коммерческий релиз: отдельно проверять право на музыкальное произведение, семпл, пресет, фонограмму, веса модели, использование AI и распространение stems. Не извлекать защищённые сэмплы из чужих песен. Не загружать сырые чужие ассеты в публичный репозиторий. CC BY требует атрибуции; NC исключить.

## Исследования и сообщества

См. [Music Research & Community](music-research.md). Предпочитать проверяемые примеры с кодом и аудио, не принимать демонстрацию или метрики авторов за гарантию профессионального звучания.

## Практический процесс

См. [Beat Production Workflow](beat-production-workflow.md) — этапы от музыкального брифа до мастер-файла, обратная связь, контроль качества и готовый промпт агенту.

Проверено по открытым описаниям ключевых проектов 2026-12-06. Установка, сравнительное прослушивание и лицензии всех версий/звуковых пакетов не тестировались; некоторые дополнительные ссылки — кандидаты для самостоятельной проверки, не гарантии доступности.