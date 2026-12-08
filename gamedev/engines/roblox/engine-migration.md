# Перенос Unity / Godot → Roblox

Сначала инвентаризация всех систем, скриншотов, ассетов, лицензий и критериев parity. Не конвертировать синтаксис без учета различий платформ.

| Unity | Godot | Roblox |
|---|---|---|
| GameObject/Transform | Node3D | Instance/Model/BasePart, CFrame |
| Prefab | PackedScene | Model/Clone, шаблон Instance |
| ScriptableObject | Resource | ModuleScript/config table |
| uGUI | Control | ScreenGui/GuiObject |
| DOTween | Tween | TweenService |
| Rigidbody | RigidBody3D | Assembly/BasePart + constraints |
| Physics.Raycast | PhysicsDirectSpaceState | Workspace:Raycast |
| Netcode | MultiplayerAPI | RemoteEvent/RemoteFunction + серверные правила |
| Shader Graph | ShaderMaterial | SurfaceAppearance/MaterialVariant (частично) |
| Particle System | GPUParticles3D | ParticleEmitter/Beam/Trail (частично) |
| Addressables | ResourceLoader | Asset IDs/ContentProvider (частично) |
| Cinemachine | Camera3D | Camera + Luau |
| AudioMixer | Audio buses | SoundGroup / modular Audio |
| PlayerPrefs | ConfigFile | Серверный DataStore для постоянных данных |

## Порядок
1. Разложить исходную игру по модулям, выявить несовместимости: shaders, compute, input, файловый доступ, runtime asset loading, сети, плагины.
2. Перенести один вертикальный slice: меню → игра → результат. Сохранить исходные механики, единицы, тайминги и layout; определить числовые допуски.
3. Модели и PBR импортировать по manifest, проверять лицензию и ownership; никаких подмен SHA для обхода модерации.
4. Реализовать эквиваленты UI и input, адаптировать touch/gamepad. Перенести локализацию в нативную систему.
5. Отдельно серверная авторитетность, сохранения, ограничения платформы. Roblox не поддерживает произвольный нативный C#/GDScript runtime или прямой перенос GPU compute shaders.
6. Проверить parity по тестовым сценам и скриншотам, performance budget, закрытому multiplayer playtest. Документировать все намеренные отклонения и блокеры. Не заявлять 1:1, если визуал или механика отличаются.

Источники: [developer onboarding](https://create.roblox.com/docs/onboarding/developers), [artist onboarding](https://create.roblox.com/docs/onboarding/artists), [Importer](https://create.roblox.com/docs/studio/importer), [client/server](https://create.roblox.com/docs/projects/client-server).
