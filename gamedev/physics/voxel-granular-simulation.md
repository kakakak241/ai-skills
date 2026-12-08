# Воксельный грунт и гранулярная симуляция

Методы и первоисточники для интерактивного грунта. Нейросетевые подходы: [Hybrid Terrain & Neural Physics](hybrid-terrain-neural.md).

## Навыки

- [Physics Tuning](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/physics-tuning), [Shader Programming](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/shader-programming), [Performance Optimization](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/performance-optimization): фиксированный шаг, контакт тонкой лопаты, GLSL, бюджет кадра.
- [Scenario Godot Expert](https://skills.sh/scenario-labs/skills/scenario-godot-expert), [Performance & Export](https://skills.sh/scenario-labs/skills/scenario-godot-performance-export): игровой прогон, Windows-сборка, экспорт и замеры. [Godot Voxel Tools](../engines/godot-voxel-tools.md) — справочник, не замена физическому решателю.
- [Systematic Debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) и [Verification Before Completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md): воспроизведение, изменение одной переменной и повторная проверка.

```sh
npx skills add gamedev-skills/awesome-gamedev-agent-skills -a codex --skill physics-tuning
```

## Технологии и методы

| Технология | Назначение |
|---|---|
| [Godot 4 Forward+](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html), [godot-cpp / GDExtension](https://github.com/godotengine/godot-cpp) | Godot отвечает за сцену, ввод и рендер, C++ — за владение грунтом, активацию, контакты и запуск решателя. |
| [Nebula](https://github.com/20niship/nebula/tree/7e1d65f9e6e1f02cbd32d040f95e394555c221eb), [Vulkan](https://docs.vulkan.org/spec/latest/), GLSL/SPIR-V | Локальный MPM. Сравни PIC, APIC, полный и локальный домены в одинаковых условиях; время решателя не равно времени кадра. |
| Разреженные CPU-воксели, страничный GPU-атлас контакта | Чанки занятости и меши открытых граней. GPU может читать независимый атлас контактов. Разреженность атласа не означает разреженность MPM-сетки; шаги этих структур выбираются отдельно. |
| [SDF](https://yuanming.taichi.graphics/publication/2018-mlsmpm/) и непрерывная проверка среза | Поле знакового расстояния формы совка, несколько проб вдоль фактического движения, отдельная оценка сопротивления и управляемая сила человека. Масса на лопате получается из контакта, не из фиксированного скриптового объёма. Проверяй глубокий срез при почти заполненном активном буфере. |
| Передача массы, осыпание и осаждение | Одна порция имеет одного владельца; точку удаляют из активного слоя после подтверждённой записи в неподвижный грунт. Подрез будит локальные неустойчивые клетки, под совок сохраняется отдельный бюджет. Для гладкого грунта сравни колонки, гистерезис уклона, живой приток, баллистику, повторный зачерп и сохранение видимого силуэта при переходе. Это не точный перенос напряжений и пластического состояния. |
| [Godot thread-safe APIs](https://docs.godotengine.org/en/stable/tutorials/performance/thread_safe_apis.html), [RenderingDevice](https://docs.godotengine.org/en/stable/classes/class_renderingdevice.html) | Рабочий поток с одним тиком в полёте; Godot не ждёт его в обычном кадре и рисует последний согласованный снимок. Fence и считывание GPU→CPU всё ещё есть внутри воркера. Не смешивать ресурсы независимых VkDevice. |
| [MultiMesh](https://docs.godotengine.org/en/stable/classes/class_multimesh.html), [GPU Particles](https://docs.godotengine.org/en/stable/classes/class_gpuparticles3d.html) | Инстансы кубиков, интерполяция предыдущей и текущей позы в шейдере, отдельная декоративная пыль без массы. Для гладкой поверхности: поле плотности, извлечение поверхности, трипланарный PBR, микро-зёрна и [Sand 03](https://polyhaven.com/a/sand_03) / [Dense Sand](https://polyhaven.com/a/dense_sand). Это оформление, не дополнительная симуляция. |
| [MSYS2 UCRT64](https://www.msys2.org/docs/environments/), [CMake/CTest](https://cmake.org/cmake/help/latest/manual/ctest.1.html), [Godot Movie Maker](https://docs.godotengine.org/en/stable/tutorials/animation/creating_movies.html), [FFmpeg](https://ffmpeg.org/) | Windows-сборка, нативные регрессии, GPU-реплеи и видео. Результаты при записи не использовать как замер FPS. |

## Генерация формы частиц для DEM

Для контактов, интеграции и GPU-профилирования см. [GPU DEM для сыпучих твёрдых тел](gpu-dem.md).

- [CLUMP](https://github.com/vsangelidakis/CLUMP) ([статья в SoftwareX](https://doi.org/10.1016/j.softx.2021.100735)) — набор скриптов Python и MATLAB для приближения неровной частицы набором перекрывающихся или неперекрывающихся сфер. Экспортирует наборы сфер для DEM и может восстановить триангулированную поверхность в STL.
- Это офлайн-подготовка геометрии, не решатель физики. Сравни точность формы, число сфер и стоимость контактов. Проверь массу и инерцию с учётом перекрытий: объёмы сфер нельзя просто складывать. Код Python-версии поставляется с [GPLv3](https://github.com/vsangelidakis/CLUMP/blob/master/CLUMP_Python/LICENSE); перед распространением проверяй лицензии конкретной реализации, зависимостей и исходных моделей.

## Исследования и зачем их читать

| Первоисточник | Практическая польза |
|---|---|
| [Servin, Berglund, Nystedt — A Multiscale Model of Terrain Dynamics](https://doi.org/10.1186/s40323-021-00196-3), [AGX Terrain](https://www.algoryx.se/documentation/complete/agx/tags/latest/doc/UserManual/source/agxTerrain.html) | Разделение покоящегося и подвижного грунта, клин разрушения и реакция на инструмент. Архитектурный ориентир, не открытый порт и не замена проверки лицензии SDK. |
| [Klár et al. — Drucker–Prager Elastoplasticity for Sand Animation](https://www.cs.ucr.edu/~craigs/papers/2016-sand/paper.pdf), [Modified Drucker–Prager/Cap](https://docs.software.vt.edu/abaqusv2026/English/SIMACAEMATRefMap/simamat-c-capplastic.htm) | Давление влияет на сдвиговую прочность, а необратимое уплотнение — отдельный механизм. Небула использует Drucker–Prager; Mohr–Coulomb описывает другой критерий прочности. CPU-проверка cap/пористости не доказывает готовность игровой модели. Параметр решателя нельзя выдавать за измеренный угол откоса. |
| [Pouliquen & Forterre — закон трения для потока по склону](https://arxiv.org/abs/cond-mat/0108398), [Li, Zhang & Goldman — Granular Resistive Force](https://goldmanlab.gatech.edu/pages/publications/pdf/Science-2013-Li-1408-12_ALL.pdf), [CCOHS — эргономика лопаты](https://www.ccohs.ca/oshanswers/ergonomics/shovel.html) | Начало и остановка лавины, опыты с глубиной и углом резания, человеческий масштаб инструмента. Полезны для постановки тестов; не дают готовых коэффициентов для любой лопаты или песка. |
| [Hu et al. — MLS-MPM/CPIC](https://yuanming.taichi.graphics/publication/2018-mlsmpm/), [Fei et al. — ASFLIP](https://raymondyfei.github.io/asflip/) | CPIC — борьба с переносом через тонкие границы, ASFLIP — кандидат при чрезмерном затухании и слипании. Сравни на собственном тесте тонкой границы и отделения материала. |
| [Gao et al. — GPU Optimization of Material Point Methods](https://doi.org/10.1145/3272127.3275044), [Wang et al. — G2P2G и разреженные сетки](https://sites.google.com/view/siggraph2020-multigpu), [Claymore](https://github.com/penn-graphics-research/claymore) | Источники по слиянию проходов и GPU-разбиению. Используй CPU PIC-референс для проверки слияния проходов, но отдельно проверяй GPU и адаптивное уточнение. Не переносить CUDA-результаты напрямую на Vulkan. |
| [Meng et al. — Multiscale Granular Rendering](https://cgl.ethz.ch/publications/papers/paperMeng15a.php), [Dynamic Stackings](https://research.adobe.com/publication/real-time-multiscale-rendering-of-dense-dynamic-stackings/), [Houdini MPM Surfacing](https://www.sidefx.com/docs/houdini/mpm/surfacing.html), [Vortex Studio — Soil Particles](https://docs.vortexsim.com/2026.8/user-guides/mechanical-engineer-guide/earthwork-systems/soil-particles/) | Как отделить вид зёрен и поверхности от масштаба вычислительной сетки. Референсы, не поставляемые зависимости. |
| [harri665/MPM](https://github.com/harri665/MPM), [Newton](https://github.com/newton-physics/newton), [Chrono DEM](https://api.projectchrono.org/module_dem_installation.html), [GIOROM](https://github.com/HrishikeshVish/GIOROM) | Альтернативы для сравнительных тестов; проверяй совместимость и лицензии. Нейросетевой эксперимент не заменяет точный учёт массы. |

## Быстрая проверка

- Один маршрут: срез → подъём из грунта → перенос → сход с кромки → удар о дно → осыпание → повторный зачерп. Записывай момент схода и осаждение отдельно: резкое изменение силуэта не всегда потеря массы, а пиковый груз внутри горы не подтверждает перенос.
- Сравнивай при одинаковом шаге, геометрии и параметрах материала. Записывай реальную позу совка, баланс массы, активные точки и задержку осаждения; для графики снимай тот же маршрут отдельно.
- Для 1080p/60 бюджет кадра 16,67 мс. Измеряй GPU, CPU, readback, p95/p99 и 1% low; проверяй скорость симуляции относительно реального времени. Проверяй каждую заявленную конфигурацию отдельно.
- Перед распространением проверяй лицензии зафиксированных версий и активов; ссылки здесь не заменяют notices к сборке.
