# Производительность и оптимизация

Профилировать до изменения архитектуры. Цели 60 FPS ≈16.7 ms/frame, 30 FPS ≈33.3 ms/frame; это бюджеты, не обещания. Отдельно измерять клиент CPU/GPU, серверный heartbeat, память, bandwidth, join/load time и p95/p99 задержек.

## Инструменты
MicroProfiler (timeline), Developer Console (F9: logs, memory/network), Script Profiler и stats. Для участков Luau использовать debug.profilebegin/profileend. Проверять на реальном слабом телефоне, а не только мощном ПК и Studio.

## Приоритеты
- Избегать работы на каждый frame, если достаточно event-driven/низкой частоты. Не делать unbounded task.spawn и бесконечные loops без cancellation.
- Кэшировать данные, использовать pooling при измеренной пользе, очищать RBXScriptConnection, tweens и Instances. Ограничивать частицы, свет, физические тела и сложность мешей.
- Не пересоздавать HUD при тике таймера; обновлять только нужные поля. Виртуализировать длинные списки.
- StreamingEnabled для больших миров; клиент должен переживать stream-in/out, не зависеть от наличия произвольного объекта. Для маленького UI-only матча может не дать значимой пользы.
- Для physics sandbox: ограничить активные тела, sleep/LOD, collision groups и spatial partition. Массовую косметическую симуляцию делать локально, сервер валидирует результат; не отправлять координаты всех частиц каждый кадр.
- Репликация: snapshot на join/reconnect, небольшие delta, отдельно public/private, разумная частота; некритичные эффекты допускают unreliable канал. Замерять размер и частоту сообщений.

Бенчмарк фиксирует сцену, устройство, resolution/quality, игроки, seed, длительность и версию; повторять после каждого изменения. Не заявлять процент ускорения без сравнения.

Источники: [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler), [network profiling](https://create.roblox.com/docs/performance-optimization/microprofiler/network), [performance](https://create.roblox.com/docs/performance-optimization), [streaming](https://create.roblox.com/docs/workspace/streaming).
