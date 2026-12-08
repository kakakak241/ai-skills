# Digger: воксельный песок и физика копания

Ссылки и практические заметки для Godot-проектов. Это не новый навык и не инструкция по установке Digger. Для более широкого поиска, включая нейросети, см. [Hybrid Terrain & Neural Physics](hybrid-terrain-neural.md).

## Навыки

- [Physics Tuning](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/physics-tuning), [Shader Programming](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/shader-programming), [Performance Optimization](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/performance-optimization): фиксированный шаг, контакт тонкой лопаты, GLSL, бюджет кадра.
- [Scenario Godot Expert](https://skills.sh/scenario-labs/skills/scenario-godot-expert), [Performance & Export](https://skills.sh/scenario-labs/skills/scenario-godot-performance-export): игровой прогон, Windows-сборка, экспорт и замеры. [Godot Voxel Tools](../engines/godot-voxel-tools.md) — справочник, не зависимость кубической лаборатории.
- [Systematic Debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) и [Verification Before Completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md): воспроизведение, изменение одной переменной и повторная проверка.

```sh
npx skills add gamedev-skills/awesome-gamedev-agent-skills -a codex --skill physics-tuning
```

## Технологии, опробованные в проекте

| Технология | Что пригодилось |
|---|---|
| [Godot 4 Forward+](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html), [godot-cpp / GDExtension](https://github.com/godotengine/godot-cpp) | Godot отвечает за сцену, ввод и рендер, C++ — за владение грунтом, активацию, контакты и запуск решателя. |
| [Nebula](https://github.com/20niship/nebula/tree/7e1d65f9e6e1f02cbd32d040f95e394555c221eb), [Vulkan](https://docs.vulkan.org/spec/latest/), GLSL/SPIR-V | Локальный MPM; проверены PIC и APIC. Пробное сравнение полного MPM и гибрида проведено на одной маленькой куче: гибрид там требовал меньше активных точек и меньшего GPU-времени решателя. Это не сравнение FPS всей игры. |
| Разреженные CPU-воксели, страничный GPU-атлас контакта | Покоящийся песок: клетки 10 мм, битовые чанки 32³, меши открытых граней с обновлением затронутых чанков. GPU читает занятую геометрию из отдельного атласа кирпичей 16³. Атлас разреженный, **MPM-сетка нет**: один подвижный домен с плотной сеткой около 22,5 мм. Это разные разрешения и структуры. |
| [SDF](https://yuanming.taichi.graphics/publication/2018-mlsmpm/) и непрерывная проверка среза | Поле знакового расстояния формы совка, несколько проб вдоль фактического движения, отдельная оценка сопротивления и управляемая сила человека. Масса на лопате получается из контакта, не из фиксированного скриптового объёма. Глубокий срез при заполнении буфера всё ещё требует отдельной проверки. |
| Передача массы, осыпание и осаждение | Одна порция имеет одного владельца; точку удаляют из активного слоя после подтверждённой записи в неподвижный грунт. Подрез будит локальные неустойчивые клетки, под совок сохраняется отдельный бюджет. В гладком прототипе пробовали колонки, гистерезис уклона, живой приток, баллистику, повторный зачерп и сохранение видимого силуэта при переходе. Это не точный перенос напряжений и пластического состояния. |
| [Godot thread-safe APIs](https://docs.godotengine.org/en/stable/tutorials/performance/thread_safe_apis.html), [RenderingDevice](https://docs.godotengine.org/en/stable/classes/class_renderingdevice.html) | Рабочий поток с одним тиком в полёте; Godot не ждёт его в обычном кадре и рисует последний согласованный снимок. Fence и считывание GPU→CPU всё ещё есть внутри воркера. Не смешивать ресурсы независимых VkDevice. |
| [MultiMesh](https://docs.godotengine.org/en/stable/classes/class_multimesh.html), [GPU Particles](https://docs.godotengine.org/en/stable/classes/class_gpuparticles3d.html) | Инстансы кубиков, интерполяция предыдущей и текущей позы в шейдере, отдельная декоративная пыль без массы. В гладком прототипе: поле плотности, извлечение поверхности, трипланарный PBR, микро-зёрна и [Sand 03](https://polyhaven.com/a/sand_03) / [Dense Sand](https://polyhaven.com/a/dense_sand). Это оформление, не дополнительная симуляция. |
| [MSYS2 UCRT64](https://www.msys2.org/docs/environments/), [CMake/CTest](https://cmake.org/cmake/help/latest/manual/ctest.1.html), [Godot Movie Maker](https://docs.godotengine.org/en/stable/tutorials/animation/creating_movies.html), [FFmpeg](https://ffmpeg.org/) | Windows-сборка, нативные регрессии, GPU-реплеи и видео. Результаты при записи не использовать как замер FPS. |

## Исследования и зачем их читать

| Первоисточник | Практическая польза и статус |
|---|---|
| [Servin, Berglund, Nystedt — A Multiscale Model of Terrain Dynamics](https://doi.org/10.1186/s40323-021-00196-3), [AGX Terrain](https://www.algoryx.se/documentation/complete/agx/tags/latest/doc/UserManual/source/agxTerrain.html) | Разделение покоящегося и подвижного грунта, клин разрушения и реакция на инструмент. Использовали как архитектурный ориентир, не порт и не подключённый SDK. |
| [Klár et al. — Drucker–Prager Elastoplasticity for Sand Animation](https://www.cs.ucr.edu/~craigs/papers/2016-sand/paper.pdf), [Modified Drucker–Prager/Cap](https://docs.software.vt.edu/abaqusv2026/English/SIMACAEMATRefMap/simamat-c-capplastic.htm) | Давление влияет на сдвиговую прочность, а необратимое уплотнение — отдельный механизм. Небула использует Drucker–Prager; Mohr–Coulomb служил для объяснения прочности, cap/пористость проверялись как CPU-прототип, не как игровая геомеханика. Параметр решателя нельзя выдавать за измеренный угол откоса. |
| [Pouliquen & Forterre — закон трения для потока по склону](https://arxiv.org/abs/cond-mat/0108398), [Li, Zhang & Goldman — Granular Resistive Force](https://goldmanlab.gatech.edu/pages/publications/pdf/Science-2013-Li-1408-12_ALL.pdf), [CCOHS — эргономика лопаты](https://www.ccohs.ca/oshanswers/ergonomics/shovel.html) | Начало и остановка лавины, опыты с глубиной и углом резания, человеческий масштаб инструмента. Полезны для постановки тестов; не дают готовых коэффициентов для любой лопаты или песка. |
| [Hu et al. — MLS-MPM/CPIC](https://yuanming.taichi.graphics/publication/2018-mlsmpm/), [Fei et al. — ASFLIP](https://raymondyfei.github.io/asflip/) | CPIC — борьба с переносом через тонкие границы, ASFLIP — кандидат при чрезмерном затухании и слипании. Реализации не перенесены в Digger. |
| [Gao et al. — GPU Optimization of Material Point Methods](https://doi.org/10.1145/3272127.3275044), [Wang et al. — G2P2G и разреженные сетки](https://sites.google.com/view/siggraph2020-multigpu), [Claymore](https://github.com/penn-graphics-research/claymore) | Источники по слиянию проходов и GPU-разбиению. G2P2G/PIC и локальное уточнение 10→5 мм пробовали на CPU как проверку принципа; в игровой GPU-ветке их нет. Не переносить CUDA-результаты напрямую на Vulkan. |
| [Meng et al. — Multiscale Granular Rendering](https://cgl.ethz.ch/publications/papers/paperMeng15a.php), [Dynamic Stackings](https://research.adobe.com/publication/real-time-multiscale-rendering-of-dense-dynamic-stackings/), [Houdini MPM Surfacing](https://www.sidefx.com/docs/houdini/mpm/surfacing.html), [Vortex Studio — Soil Particles](https://docs.vortexsim.com/2026.8/user-guides/mechanical-engineer-guide/earthwork-systems/soil-particles/) | Как отделить вид зёрен и поверхности от масштаба вычислительной сетки. Референсы, не поставляемые зависимости. |
| [harri665/MPM](https://github.com/harri665/MPM), [Newton](https://github.com/newton-physics/newton), [Chrono DEM](https://api.projectchrono.org/module_dem_installation.html), [GIOROM](https://github.com/HrishikeshVish/GIOROM) | Изучались как альтернативы или ориентиры, не используются в игровой сборке. Нейросетевой эксперимент не заменяет точный учёт массы. |

## Быстрая проверка

- Один маршрут: срез → подъём из грунта → перенос → сход с кромки → удар о дно → осыпание → повторный зачерп. Записывай момент схода и осаждение отдельно: резкое изменение силуэта не всегда потеря массы, а пиковый груз внутри горы не подтверждает перенос.
- Сравнивай при одинаковом шаге, геометрии и параметрах материала. Записывай реальную позу совка, баланс массы, активные точки и задержку осаждения; для графики снимай тот же маршрут отдельно.
- Для 1080p/60 бюджет кадра 16,67 мс. Измеряй GPU, CPU, readback, p95/p99 и 1% low; проверяй скорость симуляции относительно реального времени. GTX 1660 Super и RTX 2060 — отдельные цели проверки, не подтверждённый минимум по результатам на RTX 3070.
- Перед распространением проверяй лицензии зафиксированных версий и активов; ссылки здесь не заменяют notices к сборке.
