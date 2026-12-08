# Графика, PBR и освещение

Roblox может выглядеть реалистично, но не является HDRP/Forward+ с произвольным программируемым shader pipeline. Переносить композицию, материалы и свет, а не обещать точное совпадение рендера.

- Lighting.LightingStyle: Realistic или Soft, выбирать в Studio по виду и производительности. Учитывать автоматическое масштабирование качества; не строить на устаревших настройках Technology без проверки.
- SurfaceAppearance на MeshPart: ColorMap, NormalMap, RoughnessMap, MetalnessMap. Запекать процедурные материалы Blender/Godot в текстуры; цвет и карты данных экспортировать корректно. MaterialVariant для переиспользуемых поверхностей. Не путать normal map с height/displacement.
- Sky, Atmosphere, экспозиция и цветокоррекция задают общую атмосферу. PointLight/SpotLight/SurfaceLight для локальных источников. Ограничивать пересекающиеся shadow lights, не делать тьму обязательным стилем.
- Bloom, ColorCorrectionEffect, DepthOfField, SunRays использовать дозированно; не ухудшать читаемость HUD. Частицы через ParticleEmitter, Beam, Trail; визуальные эффекты отдельно от физической логики.
- Для UI — ImageLabel, UIGradient, UIStroke, ViewportFrame с WorldModel/Camera для миниатюр, 9-slice. ViewportFrame не воспроизводит все эффекты основного мира; проверять результат.
- Сделать эталонную сцену с материалом, светом, камерой и фиксированным ракурсом. Сравнить скриншоты исходного и целевого движков на разных уровнях качества. Измерять GPU/CPU frame time, память текстур, видимость и стоимость эффектов.
- Если нужен сложный кастомный эффект, сначала проверить доступный API. Использовать baked maps, mesh geometry, decals, particles или специализированную процедурную геометрию; не обещать произвольные HLSL/GLSL compute shaders.

Источники: [Lighting](https://create.roblox.com/docs/environment/lighting), [SurfaceAppearance](https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance), [artist onboarding](https://create.roblox.com/docs/onboarding/artists), [effects](https://create.roblox.com/docs/environment).
