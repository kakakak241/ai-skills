# itch.io — ресурсы для разработчиков, ассеты и релиз

[itch.io](https://itch.io/) — площадка инди-игр, демо, инструментов, игровых ассетов и game jams. Используй как источник ресурсов, исследований конкурентов и площадку для тестирования собственных игр. Нулевая цена не означает CC0 или разрешение на коммерческое использование.

## Каталоги и фильтры

| Задача | Ссылка |
|---|---|
| Все ассеты / бесплатные | [Game assets](https://itch.io/game-assets) · [Free](https://itch.io/game-assets/free) |
| 3D / low-poly / voxel | [3D](https://itch.io/game-assets/free/tag-3d) · [Low-poly](https://itch.io/game-assets/free/tag-low-poly) · [Voxel](https://itch.io/game-assets/free/tag-voxel) |
| 2D / pixel art / tilesets | [2D](https://itch.io/game-assets/free/tag-2d) · [Pixel Art](https://itch.io/game-assets/free/tag-pixel-art) · [Tileset](https://itch.io/game-assets/free/tag-tileset) |
| Материалы и текстуры | [Textures](https://itch.io/game-assets/free/tag-textures) · [PBR](https://itch.io/game-assets/free/tag-pbr) |
| Интерфейсы, иконки, шрифты | [UI](https://itch.io/game-assets/free/tag-user-interface) · [Icons](https://itch.io/game-assets/free/tag-icons) · [Fonts](https://itch.io/game-assets/free/tag-fonts) |
| Звуки, музыка | [Sound effects](https://itch.io/game-assets/free/tag-sound-effects) · [Music](https://itch.io/game-assets/free/tag-music) |
| Godot, плагины, шаблоны | [Godot](https://itch.io/game-assets/free/tag-godot) · [Tools](https://itch.io/tools) |
| Поиск CC0 | [CC0 tag](https://itch.io/game-assets/free/tag-cc0) — тег не доказательство лицензии |
| Игры и демо | [Browse games](https://itch.io/games) · [Free games](https://itch.io/games/free) · [Game jams](https://itch.io/jams) |
| Devlogs и сообщество | [Devlogs](https://itch.io/devlogs) · [Community](https://itch.io/community) |

Авторы для начала поиска: [Kenney](https://kenney.itch.io/), [Quaternius](https://quaternius.itch.io/), [KayKit](https://kaylousberg.itch.io/), [OpenGameArt как альтернативный каталог](https://opengameart.org/). Не распространять условия одного набора на весь профиль автора.

Практические запросы: realistic sand PBR, sand digging, dirt texture, shovel, medieval mine, cave props, minecart, marble, physics sandbox, voxel character, UI sound effects, medieval ambience. Теги комбинировать в интерфейсе; проверять реальную карточку, формат и содержимое пака. Для реалистичного PBR также сравнивать Poly Haven и ambientCG. Смотри [основной каталог](README.md).

## Проверка лицензии и импорт

1. Открыть страницу конкретного пака, README/LICENSE внутри скачанного архива и условия автора.
2. Проверить коммерческую игру, модификацию, атрибуцию, право распространения в составе игры, ограничения сырых ассетов, Workshop, AI/ML и перепродажи.
3. При неясной лицензии не интегрировать в релиз; запросить разрешение или заменить.
4. Фиксировать автора, URL, версию, дату, лицензию, файл, атрибуцию в THIRD_PARTY_ASSETS.md. Не размещать сырой архив в публичном Git без разрешения.
5. Импортировать в тестовую сцену, проверить единицы, UV, текстуры, нормали, LOD, коллайдеры, риг и производительность.

Не покупать ассеты, обходить платный доступ, авторизацию или лимиты без согласия. Не использовать видео/демо других игр как обучающие данные без прав. Проверять [Terms of Service](https://itch.io/docs/legal/terms), [Quality guidelines](https://itch.io/docs/creators/quality-guidelines) и актуальные требования раскрытия использования генеративного ИИ для конкретной категории проекта.

## Публикация и тестирование

Официальные руководства: [Getting started](https://itch.io/docs/creators/getting-started), [Creator FAQ](https://itch.io/docs/creators/faq), [Getting indexed](https://itch.io/docs/creators/getting-indexed), [HTML5](https://itch.io/docs/creators/html5), [Access control](https://itch.io/docs/creators/access-control), [Payments](https://itch.io/docs/creators/payments), [Pricing](https://itch.io/docs/creators/pricing), [Game jams](https://itch.io/docs/creators/game-jams).

Рабочий процесс:
- Создать страницу с понятным названием, кратким описанием, жанром, тегами, языками, платформами, управлением, системными требованиями и актуальными скриншотами/видео.
- Использовать draft/restricted для QA, затем согласовать публичную публикацию. Проверять установку на чистой системе, отсутствие секретов, debug-тестовых данных и сторонних ассетов без разрешения.
- Публиковать небольшое играбельное демо, собирать баг-репорты и отзывы; devlogs для прогресса и экспериментов. Не обещать неподтверждённые фичи или FPS.
- Выбирать бесплатную, pay-what-you-want или платную модель осознанно. Перед монетизацией проверять eligibility по стране, платёжным провайдерам, налогам и условиям вывода. Не обещать доступность выплат в РФ или других юрисдикциях без актуальной проверки.
- Для Godot Forward+ + нативного Vulkan/GDExtension (например Digger) сначала Windows desktop build. Web export требует отдельной совместимой архитектуры, Compatibility renderer и проверки GDExtension; не считать native solver автоматически переносимым в браузер.

## Butler CLI / автоматизация

[Butler manual](https://itch.io/docs/butler/) · [Pushing builds](https://itch.io/docs/butler/pushing.html) · [Quick start](https://itch.io/docs/itch/integrating/quickstart). Оригинальный навык itch-publish: [skills.sh](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/itch-publish). Перед использованием прочитай оригинальный SKILL.md и документацию.

Пример (заменить owner/game своими slug; это команды публикации, не выполнять без согласия):
```sh
butler login
butler push ./build/windows owner/game:windows --userversion 0.1.0
butler status owner/game:windows
```
Публиковать только подготовленный экспорт, не весь репозиторий. Раздельные каналы windows/linux/mac; HTML5 канал и флаг browser playable настраивать по документации. Секреты хранить в CI secrets, не в Git или логах; использовать BUTLER_API_KEY только в разрешённом CI. Перед push проверить аккаунт, slug, канал и версию, после — статус и скачивание/обновление. Отдельно согласовать публичность страницы и цену.

## Применение к проектам

Digger: выкладывать отдельные physics demo после подтверждения стабильного FPS и визуальной QA, собирать отзывы об ощущении копания. Marble Falls: демо уровней и редактора, тестировать UI, управление и сложность. Use Your Head: прототипы механик и доступности; камерные разрешения и приватность отдельно. Не считать itch.io заменой Steam Workshop/лидербордов, проверять платформенные интеграции отдельно.

Источники и рекомендации обновлены 2026-12-07. Каталог не означает, что все ассеты проверены; права и совместимость подтверждать для каждого файла.
