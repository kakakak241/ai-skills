# Общие дисциплины разработки игр

| Навык | Зачем нужен |
|---|---|
| [create-game-assets](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/create-game-assets) | Единый стиль спрайтов, иконок, текстур; проверка ассетов и лицензий. |
| [game-ai](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/game-ai) | Архитектура NPC и противников, выбор FSM, BT, навигации. |
| [ai-behavior-trees-utility-ai](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/ai-behavior-trees-utility-ai) | Деревья поведения и выбор действий по utility score. |
| [procedural-gen](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/procedural-gen) | Генерация уровней, шумы, seed, воспроизводимость. |
| [dialogue-systems](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/dialogue-systems) | Диалоги, ветвления, условия и локализация. |
| [save-systems](awesome-gamedev-skills/upstream/skills/disciplines/save-systems/SKILL.md) | Сохранения, слоты, атомарная запись и миграции. |
| [audio-design](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/audio-design) | Громкость, микшер, вариативность SFX, музыка. |
| [shader-programming](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/shader-programming) | Принципы шейдеров, Fresnel, эффекты поверхности. |
| [physics-tuning](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/physics-tuning) | Настройка timestep, CCD, демпфирования и коллизий. |
| [level-design](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/level-design) | Блок-аут, темп уровней, обучение и предотвращение тупиков. |
| [input-systems](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/input-systems) | Схемы управления, deadzone, переназначение и буфер ввода. |
| [game-feel](awesome-gamedev-skills/upstream/skills/disciplines/game-feel/SKILL.md) | Отклик, анимации, частицы, hit-stop и тактильность взаимодействия. |
| [game-ui-ux](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/game-ui-ux) | HUD, меню, фокус, адаптивность и доступность. |
| [camera-systems](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/camera-systems) | Камера, сглаживание, deadzone, ракурсы. |
| [performance-optimization](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/performance-optimization) | Профилирование CPU/GPU и приоритет измеримых оптимизаций. |

```sh
npx skills add gamedev-skills/awesome-gamedev-agent-skills -a codex --skill create-game-assets
```

Подставь нужное имя из таблицы в `--skill`.


## Воксельные игры

- [Voxel Games](voxel-games.md) — арт-дирекшен, конвертация моделей и анимаций, meshing, освещение, разрушения, сеть, исследования и приёмка.

## Физика материалов и массовые частицы

- [Hybrid Terrain & Neural Physics](physics/hybrid-terrain-neural.md) — MPM/PBD/XPBD, объёмный грунт, GPU-реконструкция, предобученные модели, визуальная супердетализация, измеримые критерии приёмки.

## FPS Game Feel

- [FPS Game Feel](fps-game-feel.md) — доказательная база, управление, камера, viewmodel, анимации, звук, материалы, сеть и воспроизводимые тесты.

## Доказательный геймдизайн

- [Evidence-Based Game Design](evidence-based-game-design.md) — MDA, мотивация, осмысленные решения, системная глубина, плейтесты и критерии оценки механик.

## Эволюционные игры и искусственная жизнь

- [Evolutionary Games & Artificial Life](evolutionary-artificial-life.md) — наследуемая анатомия, поведение, отбор, QD, экспериментальные метрики и защита от ошибок симуляции.

## Нарративный дизайн

- [Narrative Design](narrative-design.md) — сюжет, сценарии, режиссура, диалоги и проверка.

Локальные зафиксированные оригиналы и правила применения: [Awesome Gamedev Skills](awesome-gamedev-skills.md).
