# Физика Roblox

BasePart/MeshPart образуют assemblies; Anchored для статического мира, constraints для суставов, силы через современные mover constraints (LinearVelocity, VectorForce, AlignPosition/Orientation). Не переносить Unity Rigidbody или Godot RigidBody3D буквально: массы, units, solver и коллизии различаются.

## Надежность
- Collision groups для разных классов, CanCollide/CanTouch/CanQuery под назначение. Для сложных мешей проверять CollisionFidelity и простые прокси.
- Raycast/shape casts с RaycastParams для быстрых объектов, не полагаться только на Touched. Touched не является доказательством валидного попадания.
- Network ownership может отдавать физику клиенту. Для критических предметов рассмотреть SetNetworkOwner(nil) и стоимость серверной симуляции; валидировать положение, скорость и результат. Учитывать смену владельца.
- PivotTo для перемещения моделей; не телепортировать физические детали каждый frame вместо корректного constraint, если нужна естественная динамика.
- Для шаров, рельс и вагонеток сначала эталонная тестовая сцена: радиус, уклон, friction, elasticity, плотность, зазоры, скорость, tunneling. Проверять физику на разных FPS и при сетевой задержке.
- Terrain voxels подходят для крупного рельефа; точное выкапывание 2D песка лучше моделировать своей сеткой/геометрией с локальным обновлением. Не обещать GPU MPM/DEM как в нативном движке без доступного API и бенчмарка.
- Разделять визуальные частицы и авторитетные физические объекты; лимитировать активные тела по устройству и серверу.

Источники: [physics](https://create.roblox.com/docs/physics), [network ownership](https://create.roblox.com/docs/physics/network-ownership), [assemblies](https://create.roblox.com/docs/physics/assemblies), [raycasting](https://create.roblox.com/docs/workspace/raycasting).
