# Music Research & Community

Исследования и практический опыт по созданию инструментальной музыки посредством LLM, кода и DAW. Цель — использовать выводы для работы агента, а не считать статьи готовыми навыками.

## Исследования

| Источник | Практическое применение |
|---|---|
| [CoComposer (2025)](https://arxiv.org/abs/2509.00132) · [код](https://github.com/PhotonCombiner/CoComposer) | Разделение ролей композитора, исполнителей и критика; символьная композиция, итеративное согласование. Результаты авторов относятся к их эксперименту. |
| [ChatMusician (2024)](https://arxiv.org/abs/2402.16153) | ABC-нотация, символьное представление музыки, обучение музыкальному языку. |
| [MIDI-LLM (2025)](https://arxiv.org/abs/2511.03942) | Адаптация языковых моделей к текстовому управлению MIDI; полезно для lead sheets и редактируемых партий. |
| [Language Models are Drummers](https://openreview.net/forum?id=haiht1U7pGL) | Генерация грува из символьных представлений, вариации по мотиву. |
| [GrooVAE (2019)](https://magenta.withgoogle.com/groovae) | Микротайминг, velocity и естественные ритмические вариации. Не LLM, а специализированная модель. |
| [Groove MIDI Dataset](https://magenta.withgoogle.com/datasets/groove) | Реальные MIDI-исполнения ударных для изучения грува; проверить лицензию и условия ML. |
| [LLM2Fx-Tools (ICLR 2026)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a4b0057a452dfc8ad4c31dce819274d7-Abstract-Conference.html) · [демо](https://llm2fx-tool-paper.github.io/demo/) | Выбор цепочки DSP-эффектов, порядка и параметров. |
| [Agentic Music Post-Production (2026, препринт)](https://arxiv.org/abs/2610.29093) | MixAgent: планирование сведения относительно референса и итеративные поправки. |
| [KAIST — LLM for Music Production](https://mac.kaist.ac.kr/llm4musicproduction/llm4musicproduction.html) | Исследовательские материалы по LLM и аудиопродакшену. |

Препринты и исследовательские модели не гарантируют коммерческие права или готовый production-grade результат. Проверять код, лицензию, веса, данные, оборудование и воспроизводимость. Не запускать внешние API, если требуется полностью бесплатный локальный процесс.

## Форумы и эксперименты

| Обсуждение | Что изучить |
|---|---|
| [Claude Code + Strudel](https://www.reddit.com/r/ClaudeCode/comments/1qt6q8n/i_made_claude_teach_me_how_to_live_code_music/) | Автор сообщает о проблемах синтаксиса и качества; локальный API для воспроизведения, записи и сохранения. |
| [Claude для композиции в Strudel](https://www.reddit.com/r/ClaudeAI/comments/1wvgjzl/has_anybody_tried_claude_for_music_composition/) | Генерация мелодии, аккордов, ударных, баса и аранжировки. |
| [Claude Code для EDM-ремикса](https://www.reddit.com/r/ClaudeWorkflows/comments/1wqjhkd/workflow_claude_code_for_music_production/) | Анализ аудио, beat grid, разделение дорожек, Strudel. Для релиза использовать только материал с разрешёнными правами. |
| [Claude + Strudel + MIDI MCP](https://www.reddit.com/r/mcp/comments/1y0xy5y/an_mcp_server_that_lets_claude_play_live_music_it/) | Управление музыкой в реальном времени, синтезаторы. |
| [Claude-driven electronic dance track](https://www.reddit.com/r/ClaudeWorkflows/comments/1xlyk9i/workflow_claudedriven_electronic_dance_track/) | Синтез, композиция, stems и сведение через MCP. |
| [Непрерывный DJ-сет в Strudel](https://www.reddit.com/r/ClaudeAI/comments/1x0tmrn/i_gave_claude_a_nightclub_it_plays_one_endless/) | Смена паттернов по тактам и непрерывность воспроизведения. |
| [Агент управляет DAW через UI](https://www.reddit.com/r/ClaudeCode/comments/1y8xacq/vibe_coded_a_daw_then_had_claude_code_make_a/) | Пример end-to-end создания трека через интерфейс. |

Обсуждения — свидетельства авторов, а не независимые бенчмарки.

## Сообщества и учебные материалы

- [TidalCycles Club](https://club.tidalcycles.org/) — паттерны, электронная музыка и live coding.
- [TOPLAP](https://toplap.org/) — культура и практика live coding.
- [Sonic Pi Community](https://in-thread.sonic-pi.net/) — примеры и обсуждения музыки кодом.
- [SuperCollider Forum](https://scsynth.org/) — DSP, синтез, алгоритмическая композиция.
- [KVR Audio](https://www.kvraudio.com/forum/) — VST, синтезаторы, микширование.
- [Learning Music](https://learningmusic.ableton.com/) — основы ритма, гармонии и аранжировки.
- [Learning Synths](https://learningsynths.ableton.com/) — основы синтеза.
- [Strudel workshop](https://strudel.cc/workshop/getting-started/) — практический старт.

## Что перенести в workflow

1. Представлять музыку структурно (MIDI, события, паттерны, JSON проекта), не генерировать финальный звук одним непрозрачным шагом.
2. Разделять композицию, грув, саунд-дизайн, аранжировку, микс и контроль качества.
3. Рендерить несколько вариантов, получать реальные измерения, сохранять удачные версии.
4. Использовать микротайминг и velocity целенаправленно, не произвольно расшатывать метр.
5. Оценивать микс относительно жанра и референсов, без копирования чужой мелодии и записи.
6. Не путать измеримый технический успех с музыкальной ценностью; для последней требуется прослушивание и обратная связь.

Ключевые публикации и обсуждения сверены по доступным описаниям 2026-12-06. Полный анализ текстов, воспроизводимость всех экспериментов и лицензии отдельных репозиториев не проверялись.
