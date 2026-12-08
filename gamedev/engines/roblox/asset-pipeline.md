# Импорт ассетов: Blender / Godot / Unity → Roblox

## Pipeline
1. Инвентаризировать модели, материалы, лицензии, исходные файлы и назначение. Не брать чужие ассеты без разрешения; сохранить attribution.
2. В Blender проверить UV, нормали, origin/pivot, scale/rotation, topology, материалы, риг и экспорт. Отдельно подготовить коллизионные прокси при сложной геометрии. Согласовать масштаб по эталонному объекту.
3. Использовать Studio Importer с поддерживаемым форматом glTF/GLB, FBX или OBJ (проверять возможности конкретной версии и типа ассета). Для анимаций проверить rig, bone names и ключи.
4. Запечь PBR-текстуры отдельно; проверить ColorMap/NormalMap/RoughnessMap/MetalnessMap после импорта, ориентацию нормалей и отсутствие перевернутых UV. Сравнить модель в целевом освещении.
5. Проверить MeshPart.Size, Pivot, collision fidelity, anchoring, assemblies и поведение в play mode.
6. Загрузить в правильный account/group и выдать experience необходимые разрешения. Дождаться модерации; подтвердить Asset ID в Studio и закрытой игре. Локальный preview не доказывает доступность на сервере.
7. Хранить manifest: logicalId, source path, SHA256, license, author, attribution, assetId, owner, moderation status, версия, notes. SHA — проверка целостности и происхождения, не способ обходить модерацию или права.

Для 2D: оригинальная иллюстрация без встроенных текста/рамки/статов; отдельный PNG и реестр. Для множества карт допустимы атласы после проверки размеров и читаемости. Для аудио — WAV/OGG и разрешения.

Open Cloud Assets API использует авторизацию и асинхронный статус операций. Не выдумывать ID, не публиковать недоступные ассеты как финальные. Если авторизованный upload недоступен, подготовить исходники и manifest.

Источники: [Importer](https://create.roblox.com/docs/studio/importer), [DCC workflow](https://create.roblox.com/docs/art/overview-dcc), [Assets API](https://create.roblox.com/docs/cloud/guides/usage-assets), [SurfaceAppearance](https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance).
