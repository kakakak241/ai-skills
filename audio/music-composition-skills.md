# Music Composition Skills

Готовый набор из 29 навыков музыкальной композиции и аранжировки для Claude Code и OpenAI Codex.

- [GitHub и документация](https://github.com/jtydhr88/music-composition-skills)
- [Лицензия](https://github.com/jtydhr88/music-composition-skills/blob/main/LICENSE): MIT для самих навыков; цитаты из книг имеют отдельные права.

По README автора, набор основан на 50 книгах и анализе 62 аранжировок. Это описание методики автора, а не независимая проверка качества музыки.

## Установка

**Codex:**

```sh
codex plugin marketplace add jtydhr88/music-composition-skills
```

Затем Plugins → Music Composition Skills → Install.

**Claude Code:**

```text
/plugin marketplace add jtydhr88/music-composition-skills
/plugin install music-composition@music-composition-skills
```

**Локально в конкретном проекте (Bash, из корня проекта):**

```sh
git clone https://github.com/jtydhr88/music-composition-skills.git /tmp/music-composition-skills
mkdir -p .agents/skills
cp -r /tmp/music-composition-skills/plugins/music-composition/skills/* .agents/skills/
```

Для Claude Code вместо `.agents/skills/` используй `.claude/skills/`. Перед копированием проверь исходники и конфликты имён; желательно закрепить проверенный тег или SHA. В Claude Code пример вызова: `/music-composition:mc-workflow`. В Codex проверь доступность навыков через интерфейс агента и вызови `$mc-workflow`.

## Каталог навыков

| Навык | Назначение |
|---|---|
| `mc-workflow` | Маршрутизация и спецификация аранжировки ARR-SPEC |
| `mc-melody` | Мелодия, мотив, диапазон и кульминация |
| `mc-harmony` | Гармония, каденции, аккордовые функции |
| `mc-progressions` | Аккордовые последовательности |
| `mc-modulation` | Переходы между тональностями |
| `mc-rhythm-groove` | Ритм, синкопы и микротайминг |
| `mc-form` | Музыкальная форма и структура |
| `mc-counterpoint` | Независимые мелодические линии и голосоведение |
| `mc-development` | Развитие и вариации мотивов |
| `mc-arrangement-arch` | Динамика композиции и вступление/выход инструментов |
| `mc-orchestration` | Оркестровка и баланс инструментальных партий |
| `mc-texture-layering` | Слои аранжировки, регистры и частотное маскирование |
| `mc-rhythm-section` | Бас, ударные и ритмический аккомпанемент |
| `mc-sound-design` | Проектирование тембров |
| `mc-vocal-direction` | Вокальная подача и вокальные слои |
| `mc-mix-intent` | Цели сведения, баланс и пространственный замысел |
| `mc-style-jpop` | J-pop |
| `mc-style-citypop-rnb` | City pop и R&B |
| `mc-style-jazz` | Джаз |
| `mc-style-latin` | Латиноамериканские стили |
| `mc-style-chinese-pop` | Китайская поп-музыка |
| `mc-style-edm` | Электронная танцевальная музыка |
| `mc-style-rock-band` | Рок-группа |
| `mc-style-cinematic` | Кинематографическая и гибридная оркестровая музыка |
| `mc-style-hiphop` | Хип-хоп |
| `mc-render-compile` | Подготовка спецификации для выбранного генератора или музыкального ПО |
| `mc-symbolic-score` | Символьная партитура, ABC, MusicXML, MIDI |
| `mc-ai-tell-audit` | Проверка характерных признаков машинной музыки |
| `mc-case-studies` | Анализ примеров аранжировок |

## Применение в Sand Falls

> Используй mc-workflow, mc-melody, mc-harmony, mc-development, mc-orchestration, mc-style-cinematic и mc-symbolic-score. Сочини оригинальную спокойную инструментальную композицию на 30 секунд: ведущая скрипка, мягкое фортепиано и виолончель. Подготовь ARR-SPEC и партитуру/MIDI, затем с помощью Music Production и локальных инструментов отрендери WAV и OGG с бесшовным циклом. Проверь лицензии инструментальных библиотек, длительность, пики и стык цикла. Работай на удалённом ПК без платных API. Не заявляй о прослушивании, если оно недоступно.

## Ограничения

Набор текстовый, инструкции преимущественно на китайском, ответы могут быть на русском. Основной результат — ARR-SPEC (структурированная спецификация аранжировки), а не самостоятельно отрендеренная аудиодорожка. Для готовой музыки используй также [Music Production](music-production.md), MuseScore Studio, Python, FluidSynth и лицензированные звуковые библиотеки. Доступность MIDI/MusicXML и качество итогового рендера проверяй на практике. Облачные генераторы не обязательны; их бесплатность и коммерческие права не следуют из MIT-лицензии навыков.
