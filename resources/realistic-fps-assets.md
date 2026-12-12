# Realistic FPS Assets — бесплатные модели, PBR и автоматизация поиска

Проверка README источников: 2026-12-12. Каталог для реалистичных игровых проектов; ссылки и методика, не копии чужих ассетов. «Бесплатно» не означает high-poly, game-ready или право перераспространения.

## Приоритетные GitHub-проекты

| Источник | Что брать | Ограничения |
|---|---|---|
| [IRONLINE / cktang88/3d-fps](https://github.com/cktang88/3d-fps) | Реализованный браузерный тактический FPS; GLB игровых моделей, first-person rigs, персонажи, анимации, props, PBR, звук, Blender pipeline и референс оптимизации | Не отдельный универсальный high-poly pack. Часть мешей упрощена. Лицензии проверять по каждому файлу |
| [Poly-Haven/Public-API](https://github.com/Poly-Haven/Public-API) | Официальный API фотореалистичных моделей, материалов и HDRI; автоматизация загрузки нужных форматов и разрешений | Ассеты CC0; для приложений на live API действуют отдельные условия, включая credit |
| [arielshad/3d-asset-server](https://github.com/arielshad/3d-asset-server) | Поиск по 28 площадкам согласно README, MCP/CLI/HTTP, разрешённые загрузки моделей и карт материалов | Не все источники доступны для прямой загрузки; часть только ссылки или авторизация; лицензия конкретного ассета обязательна |
| [kanaworksai-hue/sozai-search-mcp](https://github.com/kanaworksai-hue/sozai-search-mcp) | MCP поиска, превью, фильтрации по размерам и polycount, экспорт GLB и credits; по README 47 472 индексированных ассета | Смешанный каталог реализма и low-poly. Индекс не хостит ассеты; проверять доступность скачивания, лицензии и метаданные |
| [TMHSDigital/Free-Game-Dev-Assets](https://github.com/TMHSDigital/Free-Game-Dev-Assets) | Каталог 466 источников по README с данными о лицензиях, provenance и рекомендациями для коммерческого релиза | Не FPS-пак и не хранилище файлов. Использовать для проверки и расширения поиска, не вместо оригинальной лицензии |

Не добавлять очередные общие списки ссылок, если они дублируют существующий каталог. Для стилизованных и прототипных моделей отдельно доступны [shooter-asset-library](https://github.com/Touhid-HZ/shooter-asset-library) и [fps-asset-kit](https://github.com/petroulacl/fps-asset-kit); не считать их источниками гарантированно реалистичной high-poly геометрии.

## IRONLINE: практический референс

Читать [Credits & licences](https://github.com/cktang88/3d-fps#credits--licences) и [PERF.md](https://github.com/cktang88/3d-fps/blob/main/docs/PERF.md). README описывает:
- `public/assets/models/fp/` — GLB first-person viewmodels; `tools/blender/` — pipeline подготовки.
- `public/assets/models/characters/` — персонажи и rig/animation; `public/assets/models/props/` — реалистичные объекты окружения.
- `public/assets/textures/`, HDRI и аудио: готовые ресурсы для изучения импорта и визуального согласования.
- Poly Haven и ambientCG для окружения, Quaternius для отдельных анимаций, сторонние авторы Sketchfab для моделей.
- CC0 и CC BY у многих ресурсов; присутствуют также Fab и другие условия. Лицензия кода проекта не распространяется автоматически на сторонние ассеты, даже если они лежат в том же Git.

Выбирать конкретные исходные модели по атрибуции, предпочтительно скачивать у оригинального автора. Проверять право на коммерческое использование и модификацию, а не копировать весь каталог вслепую. Учитывать, что игровые GLB могут иметь уже запечённый AO, уменьшенные текстуры WebP, упрощённую геометрию, пересобранные материалы и риги. Браузерный рендеринг не переносится в Godot/Unity автоматически.

## Автоматизированный поиск

- Poly Haven: [API](https://api.polyhaven.com), [спецификация](https://redocly.github.io/redoc/?url=https://api.polyhaven.com/api-docs/swagger.json&nocors), [условия API](https://github.com/Poly-Haven/Public-API/blob/master/ToS.md), [лицензия ассетов](https://polyhaven.com/license). Использовать models, textures, HDRIs, получать форматы и доступные разрешения из метаданных API; соблюдать credit и лимиты.
- 3D Asset Server: читать [README](https://github.com/arielshad/3d-asset-server#readme) и его таблицу источников. Сначала поиск с фильтром free/лицензии, затем сравнение кандидатов и разрешённая загрузка. Не обходить авторизацию, bot protection, ограничения массовой загрузки или платные страницы.
- Sozai: читать [Quick start](https://github.com/kanaworksai-hue/sozai-search-mcp#-quick-start). По документации есть search_assets, view_assets, fetch_asset; проверить реальные schemas и версию перед запуском. Фильтры размеров, polycount и redistributable_only помогают отбору, но не заменяют проверку лицензии. Пример команды Codex из README: `codex mcp add sozai -- uvx --from git+https://github.com/kanaworksai-hue/sozai-search-mcp sozai`. Для воспроизводимости закрепить проверенный commit/release, сначала проверить uv и получить согласие на изменения глобального конфига. Не включать обязательные MCP-зависимости в проект игры.
- Free Game Dev Assets: [веб-каталог](https://tmhsdigital.github.io/Free-Game-Dev-Assets/) и [репозиторий](https://github.com/TMHSDigital/Free-Game-Dev-Assets); применять как дополнительный фильтр provenance/licensing.

## Критерии качества и интеграции

1. Сначала определить арт-дирекшен и категории нужных игровых моделей: viewmodels, руки, персонажи, экипировка, props, архитектура, транспорт, материалы, звуки и анимации. Сравнивать реальные превью с референсами; не подменять реализм количеством полигонов.
2. High-poly использовать как источник деталей для baking; в runtime предпочтительны оптимизированная сетка, normal maps, корректные UV, PBR, LOD и адекватные коллизии. 2K/4K для крупных объектов и деталей вблизи камеры — стартовый выбор, не обязательный стандарт; 8K только при подтверждённой необходимости.
3. Проверять фактический triangle count, размеры текстур, материал, нормали/тангенты, UV, pivot, scale, rig, skinning и clips. Для анимаций первого лица отдельно проверять grip, ADS, clipping и переходы; для персонажей — retargeting и деформации.
4. Сохранять оригиналы отдельно, конвертировать копии в GLB/FBX по требованиям движка, не разрушать PBR/rig. Sculta использовать для недостающей статической геометрии, а не для round-trip полноценного rigged GLB.
5. В движке проверять внешний вид при разных условиях освещения, LOD, collision, mipmaps, VRAM, draw calls, CPU/GPU frame time и загрузку уровней. Профилировать на целевом железе, не выдавать примерный бюджет за измеренную производительность.
6. Записывать название, автора, URL, версию, дату, лицензию, разрешённость модификации/коммерческого использования и изменения в THIRD_PARTY_ASSETS.md. Не добавлять исходники в публичный Git без разрешения.

Связанные навыки: [Blender asset production](../art/blender/asset-production.md), [Sculta](../art/generation/sculta.md), [PBR](../art/materials/pbr-tools.md), [HDRI](../art/materials/hdri-lighting.md), [игровой звук](../audio/game-audio-workflow.md), [маршрутизация навыков](../gamedev/router.md).

Статус: исследованы README и заявленные возможности; MCP-серверы не установлены и не запускались, отдельные меши, текстуры и лицензии всех файлов не проверены. Число индексированных источников/ассетов меняется. Не считать каталог готовым проверенным паком AAA-качества.
