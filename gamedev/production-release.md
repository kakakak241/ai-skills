# Производство и релиз

| Навык | Зачем нужен |
|---|---|
| [game-jam](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/game-jam) | Ограничение объёма и проверка сборки перед дедлайном. |
| [prototype-fast](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/prototype-fast) | Быстрый greybox-прототип для проверки одной гипотезы. |
| [steam-publish](awesome-gamedev-skills/upstream/skills/workflows/steam-publish/SKILL.md) | SteamPipe, депо, beta-ветки и загрузка сборок. |
| [itch-publish](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/itch-publish) | Публикация и обновление через butler. |
| [game-docs](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/game-docs) | Краткий GDD и актуализация документации фич. |

```sh
npx skills add gamedev-skills/awesome-gamedev-agent-skills -a codex --skill game-jam
```

Подставь нужное имя из таблицы в `--skill`.


## itch.io

[Практическое руководство: ассеты, страница проекта, демо, butler, devlogs, playtests и лицензии](../resources/itch-io.md). Публикуй только после разрешения владельца проекта, проверки сборки и условий платформы.

## Поиск аналогов физической механики

- Ищите сначала **действие и результат**, затем предмет или сеттинг: например, зачерпнуть → перенести → высыпать → заполнить. Параллельно ищите по инструменту, приёмнику и условиям победы. Сверяйте Steam, itch.io и релевантные платформы; проверяйте и вышедшие игры, и анонсы.
- Разделяйте тематический аналог, прямого конкурента по циклу и технический референс. Пример сравнения: груз реально удерживается на инструменте или записывается в инвентарь; куча осыпается в симуляции или только уменьшается визуально; сортировку выполняет физика или правило автоматически пропускает нужный предмет.
- Карточка магазина подтверждает заявленные функции и статус, но не алгоритм, FPS или стабильность. Физику и управление лучше проверить в демо. Отсутствие результата поиска формулируйте как «прямой аналог не найден», а не «такой игры не существует».

## От концепции до релиза

См. [Evidence-Based Game Design](evidence-based-game-design.md): исследование аудитории, концепция, прототип, pre-production, vertical slice, production, alpha/beta, релиз и поддержка; артефакты и критерии go/pivot/stop. Используй совместно с prototype-fast и game-docs.

Локальные зафиксированные оригиналы и правила применения: [Awesome Gamedev Skills](awesome-gamedev-skills.md).
