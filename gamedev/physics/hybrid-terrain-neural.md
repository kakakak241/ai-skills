# Hybrid Terrain & Neural Physics — perceptual real-time material simulation

Применение: Digger и другие игры с песком, снегом, землёй, грязью, гравием, деформацией и взаимодействием с инструментом. Это собственная карта исследований и workflow, не копия стороннего SKILL.md. Главная цель — воспроизвести наблюдаемое поведение материала и свободу действий в реальном времени, а не максимизировать число вычислений.

Для конкретного примера на Godot/Vulkan см. [Digger: воксельный песок и физика копания](digger-voxel-sand.md).

## 1. Оригинальные навыки и документация

| Навык / документация | Назначение |
|---|---|
| [Performance Optimization](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/performance-optimization/SKILL.md) | Бюджет кадра, профилирование и A/B |
| [Physics Tuning](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/physics-tuning/SKILL.md) | Fixed timestep, контакты, CCD, стабильность |
| [Shader Programming](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/shader-programming/SKILL.md) | GLSL, поля и шейдеры |
| [Godot Physics](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/godot/godot-physics/SKILL.md), [Godot Shaders](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/godot/godot-shaders/SKILL.md) | API движка |
| [Scenario Godot Expert](https://github.com/scenario-labs/skills/blob/main/skills/game-engines/godot/scenario-godot-expert/SKILL.md), [Performance & Export](https://github.com/scenario-labs/skills/blob/main/skills/game-engines/godot/scenario-godot-performance-export/SKILL.md) | Реальные сборки, измерения, визуальная QA |
| [Systematic Debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md), [TDD](https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md), [Verification](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md) | Поиск причины, регрессии, доказательства |
| [Godot RenderingDevice](https://docs.godotengine.org/en/stable/classes/class_renderingdevice.html), [Compute shaders](https://docs.godotengine.org/en/stable/tutorials/shaders/compute_shaders.html) | GPU-буферы, dispatch, барьеры, readback |
| [Vulkan specification](https://docs.vulkan.org/spec/latest/), [NVIDIA Nsight Graphics](https://developer.nvidia.com/nsight-graphics), [RenderDoc](https://renderdoc.org/) | Синхронизация, GPU-профилирование и диагностика |

Читай первоисточники, а не только описания. Для каждой зависимости проверяй зафиксированную ревизию, лицензию кода, модели, датасета и ассетов отдельно.

## 2. Классическая и гибридная физика

| Источник | Что исследовать |
|---|---|
| [Voxel Tools](../engines/godot-voxel-tools.md) | MIT-инфраструктура воксельного мира и гладкого Transvoxel-рендеринга; кандидат для статической поверхности, не MPM-решатель |
| [Nebula](https://github.com/20niship/nebula) | Vulkan MPM, Drucker–Prager, контакты, локальный домен |
| [AGX Terrain](https://www.algoryx.se/documentation/complete/agx/tags/latest/doc/UserManual/source/agxTerrain.html) | Инженерный multiscale earthmoving, активные зоны и передача материала; коммерческий продукт, не считать открытым кодом |
| [Vortex Studio: realistic soil](https://cm-labs.com/en/resource/rendering-even-more-realistic-soil-in-vortex-studio/) | Гибрид heightfield/particles, screen-space mesh; визуальная реконструкция вместо показа всех крупных точек |
| [Disney Matterhorn](https://disneyanimation.com/technology/matterhorn/), [SideFX MPM surfacing](https://www.sidefx.com/docs/houdini/mpm/surfacing.html) | Связные массы, снежные/гранулярные материалы, реконструкция; референсы, не готовый игровой runtime |
| [MLS-MPM](https://github.com/yuanming-hu/taichi_mpm), [GPU MPM](https://github.com/harri665/MPM) | Альтернативные реализации для экспериментов; сравнить условия и лицензии |
| [Position Based Dynamics library](https://github.com/InteractiveComputerGraphics/PositionBasedDynamics) | PBD/XPBD, ограничения и контакты; оценивать пригодность для плотных гранулярных потоков |
| [Principles towards Real-Time Simulation of MPM on Modern GPUs](https://raymondyfei.github.io/gpu_mpm/) | Профилирование и GPU-оптимизация MPM; заявленные авторами ускорения не переносить на игровую сцену без тестов |
| [A Massively Parallel and Scalable Multi-GPU MPM](https://sites.google.com/view/siggraph2020-multigpu), [Claymore](https://github.com/penn-graphics-research/claymore) | G2P2G fusion, sparse grids, пространственное разбиение, буферы; не переносить CUDA-код напрямую в Vulkan |
| [Upsampling of Lagrangian Particle Simulations](https://animation.rwth-aachen.de/publication/05107/) | Процедурное повышение визуальной детализации Lagrangian/DEM/SPH, включая гранулярные материалы; постпроцесс исследования не равен гарантированному real-time |
| [Adaptive Sampling for Interactive Simulation of Granular Material](https://doi.org/10.1002/cav.70062) | Адаптивное разделение/объединение, PBD и визуальный upsampling |
| [Real-Time Multiscale Rendering of Dense Dynamic Stackings](https://perso.telecom-paristech.fr/boubek/papers/RTStacking/) | Многоуровневый рендер зёрен, impostors и point-based representation |

## 3. Neural Physics: готовые модели, данные, ограничения

Не обучать крупные модели с нуля и не генерировать массовый датасет на пользовательском ПК. Сначала проверить готовые веса без обучения, затем сравнить с процедурным вариантом. Дообучение — только после отдельного согласия и оценки ресурсов.

| Проект | Доступность и ограничения |
|---|---|
| [GIOROM code](https://github.com/HrishikeshVish/GIOROM), [sand3d weights](https://huggingface.co/hrishivish23/giorom-3d-t-sand3d-long) | Предобученная 3D-модель песка; карточка весов MIT. Сокращённое представление динамики. Не готовый модуль копания или визуального upsampling; проверить произвольные коллайдеры и OOD |
| [TRACE](https://github.com/Data-Driven-Computational-Geotechnics/TRACE) | Гранулярная динамика с памятью контактов; проверить актуальные checkpoints, формат и лицензию каждой модели. Стоимость графа соседства и inference может превышать бюджет |
| [Subspace Graph Physics](https://github.com/haeriamin/Subspace-Graph-Physics) | Релевантный набор Excavation_PCA с train/valid/test TFRecord; готовые веса ранее не обнаружены в дереве. Проверить лицензию и полноту PCA-артефактов; не обещать inference без необходимых файлов |
| [NeuralMPM](https://github.com/OmerRochman/NeuralMPM), [демо](https://neuralmpm.isach.be/) | Исследовательские данные и код; наличие готовых весов не подтверждено. Проверить текущий README |
| [GNS](https://github.com/geoelements/gns), [paper](https://arxiv.org/abs/2211.10228) | Graph network simulator; использовать при наличии совместимых весов и данных |
| [Autodesk Neural UpFlow](https://www.research.autodesk.com/publications/neural-upflow/) | Learned scene-flow super-resolution жидкостей; перенос на песок — гипотеза, наличие пригодных весов не предполагается |

Проверка модели: входные признаки (история, позиции, типы, граничные условия), нормализация, единицы, фиксированный dt, OOD по скорости/углам лопаты, длинный autoregressive rollout, память, задержка и полный pipeline. Не загружать непроверенные pickle/checkpoint или выполнять remote code; сверять хэш, предпочтительно safetensors/ONNX, изолировать эксперимент.

Runtime: [PyTorch](https://pytorch.org/), [ONNX](https://onnx.ai/), [ONNX Runtime](https://onnxruntime.ai/docs/), [TensorRT](https://docs.nvidia.com/deeplearning/tensorrt/), [DirectML](https://learn.microsoft.com/en-us/windows/ai/directml/dml). Не считать экспорт GNN в ONNX или перенос custom scatter/gather гарантированными. Измерять graph construction, preprocessing, inference, postprocessing, transfer и синхронизацию; GPU inference конкурирует с рендером. Не делать TensorRT обязательным для AMD/Intel. Предусмотреть классический fallback.

## 4. Архитектуры для A/B

A. Полная GPU MPM — контрольная симуляция. B. Perceptual Hybrid Terrain — компактный грунт + локальная MPM/PBD + упрощённые динамические порции + визуальный upsampling. C. Neural Hybrid — опциональные предсказания локального поля скорости, деформации, фрагментации или движения, ограниченные физическими инвариантами. D. Procedural — swept SDF инструмента, модель среза/сопротивления, перемещение массы, осыпание, баллистика, GPU-визуализация.

Сохранять явное владение массой: resting terrain / active MPM / simplified dynamic / airborne / sleeping (если реализовано). Визуальные зёрна не владеют дополнительной массой и не считаются физическими. При handoff сохранять массу, позицию, импульс в пределах заданной модели; не телепортировать свободно летящий материал в грунт. Heightfield подходит для поверхности, но не для произвольных тоннелей и нависающих полостей; если они нужны, использовать объёмное представление.

## 5. GPU-first checklist

- Профилировать синхронный fence/readback, CPU-классификацию, reconstruction и upload отдельно.
- Хранить состояние solver на GPU; асинхронные ring buffers и компактные результаты для CPU; не задерживать авторитетные события владения массой незаметно.
- Godot global RenderingDevice либо корректная межустройственная Vulkan interop с поддерживаемыми external memory/semaphores. Не смешивать ресурсы независимых VkDevice; проверить очереди, lifetime и барьеры.
- Sparse active grid, sorting/binning, G2P2G fusion, локальные атомарные редукции, layouts SoA/AoSoA, persistent buffers, indirect dispatch, compaction.
- Adaptive substeps по условиям численной устойчивости, swept contacts, sleeping/wake-up и активные зоны. Не снижать скорость игрового времени ради FPS.
- GPU Surface Nets / screen-space reconstruction, плотные объёмы, мелкий fringe, стабильные ID и координаты материала, LOD, microgeometry и PBR. Screen-space методы требуют обработки окклюзий и переходов.
- Процедурно двигать визуальные зёрна по интерполированному полю скоростей, с локальными коллизиями; не использовать фиксированные клипы вместо интерактивности.

## 6. Визуальные референсы и QA

Записывать реальное копание обычной лопатой: сухой, слегка влажный и влажный песок, масштаб человека, медленное проникновение, подрезание, подъём, перенос, осыпание, медленный наклон, быстрый бросок, удар, осаждение и повторное копание. Желательно собственные записи 60/120 FPS с фиксированным ракурсом и масштабом. [Pexels — shovel footage](https://www.pexels.com/search/videos/shovel/), [Adobe Stock — digging sand](https://stock.adobe.com/search/video?k=digging+sand) — поиск референсов, не автоматически разрешённые обучающие данные.

Сравнивать силу/нагрузку, глубину, форму среза, удержанную массу, распределение и распад комков, угол откоса, скорость потока, время оседания и внешний вид. Сохранять одинаковые камеру, свет, траекторию, seed и свойства материала. Отмечать ограничения измерений; не объявлять совпадение с реальностью без проверки.

## 7. Бенчмарки и gates

Для Digger: RTX 3070 8 GB + Ryzen 7 3700X + 16 GB RAM, 1920×1080 Forward+, стабильные 60 FPS (16.67 ms), 120 FPS как stretch goal. Проверять 10k/30k/100k/250k/500k/1M/2M/5M в пределах валидного физического домена; отдельно считать физические, спящие, упрощённые, осевшие и визуальные точки. Не менять объём частицы/массу сцены незаметно. Не выдавать статический грунт или визуальные экземпляры за активные MPM-точки.

Три повтора, одинаковый baseline и сцена, uncapped, прогрев, полный интерактивный маршрут и длительный soak. Средний FPS, 1% low (определение явно), p95/p99, CPU/GPU frame time, solver, inference, reconstruction, readback, RAM/VRAM, simulated/wall seconds, ошибки массы и контактов, captures. Отдельно отмечать hardware cap, domain cap, timeout, отсутствие GPU или сборки. Не выдавать расчётные числа за тесты.

Порядок работы: оригинальные skills → baseline → гипотеза → минимальная реализация → тест → визуальное A/B → проверка регрессий → следующий эксперимент. Изменения в отдельных ветках; сохранять работоспособный контроль. Нейросеть не обязательна, количество частиц не цель. Сначала классический процедурный upsampling и устранение измеренных bottlenecks, затем ограниченный pretrained inference spike.

Состояние источников: подборка от 2026-12-07; проверка отдельных страниц не равна аудиту всех лицензий или запуску моделей. Перед коммерческим использованием сверить конкретные артефакты.
