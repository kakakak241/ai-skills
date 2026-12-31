# Awesome Gamedev Agent Skills — восемь зафиксированных навыков

Восемь оригинальных переносимых Agent Skills из набора awesome-gamedev-agent-skills. Ранее в каталоге были ссылки на них; здесь доступны полные локальные пакеты с необходимыми references и вспомогательными проверочными скриптами. Не дублируют общие руководства: выбирай нужное по задаче.

| Навык | Когда применять | Локальный оригинал |
|---|---|---|
| RPG | Статы, XP-кривые, формулы урона, экипировка и модификаторы. | [SKILL.md](awesome-gamedev-skills/upstream/skills/genres/rpg/SKILL.md) |
| Tower Defense | Волны, темп, противники, экономика и баланс DPS/HP; не переносить башни в другой жанр без основания. | [SKILL.md](awesome-gamedev-skills/upstream/skills/genres/tower-defense/SKILL.md) |
| Roguelike | Забеги, награды, seeded generation, перманентная и метапрогрессия. | [SKILL.md](awesome-gamedev-skills/upstream/skills/genres/roguelike/SKILL.md) |
| Survival Crafting | Сбор, рецепты, ресурсы, технологии, нужды и строительство. | [SKILL.md](awesome-gamedev-skills/upstream/skills/genres/survival-crafting/SKILL.md) |
| Game Feel | Hit-stop, screen shake, визуальная отдача, звук, читаемость и доступность. | [SKILL.md](awesome-gamedev-skills/upstream/skills/disciplines/game-feel/SKILL.md) |
| Save Systems | Каноническое состояние, версионирование, атомарные записи и восстановление. | [SKILL.md](awesome-gamedev-skills/upstream/skills/disciplines/save-systems/SKILL.md) |
| Godot GDScript Headless Testing | Godot 4.8 CLI, обработка SCRIPT ERROR, exit code, CI. | [SKILL.md](awesome-gamedev-skills/upstream/skills/godot/godot-gdscript-headless-testing/SKILL.md) |
| Steam Publish | SteamPipe, депо, ветки, сборка и проверка готовности. | [SKILL.md](awesome-gamedev-skills/upstream/skills/workflows/steam-publish/SKILL.md) |

## Применение
1. Прочитай нужный оригинал целиком и релевантные соседние references; прочти инструкции целевого проекта. Не подключай все восемь по умолчанию.
2. Уважай текущие Data-driven/Event-driven, стабильные идентификаторы, Host Authority, моды, RNG и правила совместимости. Не переписывай существующую архитектуру под примеры из навыка; старую схему сохранений поддерживай только если этого требует проект.
3. Для headless проверяй число реально выполненных проверок, логи и код выхода; не называй headless измерением реального rendered FPS. Для game feel проверяй фактический экран при игровой нагрузке; hit-stop не должен менять согласованную авторитетную симуляцию кооператива.
4. Вспомогательные скрипты сначала проверяй на безопасность и входные данные. Наличие Steam Publish не разрешает публикацию, загрузку сборок, изменение Store Page или оплату.
5. Набор хранится как справочный материал, а не глобально установленный агентский плагин. Оригиналы не выполнялись; применимость конкретного рецепта проверяется на проекте.
6. Дополнительно: [жанры](genres.md), [общие дисциплины](core.md), [Godot](engines/godot.md), [тестирование](../development/testing.md), [продакшен и релиз](production-release.md).

## Источник и лицензия
- [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills), закреплённый [commit 87a50afff22be42be0deb8f60c85fac1189794e4](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/commit/87a50afff22be42be0deb8f60c85fac1189794e4), проверено 31 декабря 2026 года.
- Copyright 2026 Abhishek Barali and the awesome-gamedev-agent-skills contributors. Apache-2.0: [LICENSE](awesome-gamedev-skills/upstream/LICENSE), [NOTICE](awesome-gamedev-skills/upstream/NOTICE).
- Вложенные оригиналы, references и scripts сохранены побайтно с upstream. Локальное руководство и маршрутизация — отдельная адаптация. Python-скрипты проверены синтаксически, не запускались.
