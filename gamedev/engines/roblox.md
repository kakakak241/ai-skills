# Roblox

| Навык | Зачем нужен |
|---|---|
| [roblox-luau](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/roblox-luau) | Типизированный Luau, сервисы и структура скриптов. |
| [roblox-datastores](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/roblox-datastores) | Сохранения и таблицы лидеров. |
| [roblox-ui](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/roblox-ui) | ScreenGui, масштабирование, safe area. |
| [roblox-networking](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/roblox-networking) | Серверная авторитетность, валидация и лимиты. |
| [roblox-characters](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/roblox-characters) | Персонажи, риги, возрождение и инструменты. |
| [roblox-physics](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/roblox-physics) | Constraints, коллизии и network ownership. |
| [roblox-studio-workflow](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/roblox-studio-workflow) | Безопасная работа в Studio/Rojo и проверка изменений. |
| [roblox-simulator-economy](https://skills.sh/gamedev-skills/awesome-gamedev-agent-skills/roblox-simulator-economy) | Кривые стоимости, темп прогрессии, экономика симулятора. |

```sh
npx skills add gamedev-skills/awesome-gamedev-agent-skills -a codex --skill roblox-luau
```

Подставь нужное имя из таблицы в `--skill`.

## Техническая база знаний

[18 практических руководств](roblox/README.md) и [правила AI-агентов](roblox/AGENTS.md): мультиплеер, безопасность, инструменты, UI, карточные игры, рендер, импорт, оптимизация, физика, тесты, сохранения, локализация, аудио, публикация, аналитика, монетизация, социальные механики и миграция.

## Roblox UI — аналог Unity uGUI

Проверено по Creator Hub и репозиторию React Luau 2026-12-08. Для экранных интерфейсов используй нативные ScreenGui/GuiObject. React Luau и другие библиотеки управляют созданием и обновлением тех же Roblox Instance, а не заменяют движок рендеринга UI.

| Unity uGUI | Roblox |
|---|---|
| Canvas (Screen Space) | ScreenGui в PlayerGui; StarterGui как исходный шаблон |
| Canvas (World Space) | SurfaceGui / BillboardGui |
| RectTransform | Position, Size (UDim2), AnchorPoint |
| Canvas Scaler | UIScale, UISizeConstraint, UIAspectRatioConstraint |
| Panel / Image | Frame / ImageLabel |
| Button / TMP Input Field | TextButton, ImageButton / TextBox |
| Text / TextMeshPro | TextLabel, FontFace, RichText, UITextSizeConstraint (не полный аналог TMP) |
| Scroll Rect | ScrollingFrame, AutomaticCanvasSize |
| Horizontal / Vertical Layout Group | UIListLayout, UIFlexItem |
| Grid Layout Group | UIGridLayout |
| Content Size Fitter | AutomaticSize |
| Padding / Outline | UIPadding / UIStroke |
| RectMask2D | ClipsDescendants (не произвольная stencil-маска) |
| Canvas sorting | ScreenGui.DisplayOrder, GuiObject.ZIndex |
| EventSystem | GuiButton.Activated, GuiObject input events, UserInputService, ContextActionService |
| DOTween | TweenService (приблизительный аналог для tween-анимаций) |
| Prefab | Шаблон Instance + Clone() или переиспользуемый компонент Luau |
| Drag handler | UIDragDetector либо собственный контроллер жестов |

### Выбор UI-стека

- Native UI: оптимальный старт для небольших меню, HUD и MVP; Studio позволяет собирать и редактировать визуальную иерархию.
- [React Luau](https://github.com/Roblox/react-luau): компонентный подход, props, hooks, reconciliation, ReactRoblox.createRoot. Подходит для сложных интерфейсов с магазином, инвентарём, карточными игровыми полями. Не путай с React DOM; старый Roact используй только при необходимости поддержки legacy.
- [Fusion](https://github.com/dphfox/Fusion): декларативное создание Instance и реактивные вычисления; альтернатива React.
- Vide: компактная реактивная библиотека Luau; перед выбором проверь актуальное сопровождение, документацию и совместимость.
- [UI Styling](https://create.roblox.com/docs/ui/styling): встроенные CSS-подобные правила, токены и запросы для переиспользуемой дизайн-системы; полезны и без стороннего фреймворка.
- [Rojo](https://rojo.space/docs/v7/): синхронизация исходников и сборка place; зависимости при необходимости фиксируй через Wally и lockfile. Не мигрируй работающий UI на новый фреймворк без измеримой пользы; не смешивай несколько реактивных библиотек без причины.

### Архитектура сложного игрового интерфейса

- Разделяй серверные правила, репликацию состояния, клиентский UI store, UI-компоненты, input/drag controller и анимации.
- Держи компоненты CardView, CardPreview, ShopView, HandView, BoardView, HeroPortrait, MatchHUD и Dialog независимыми от RemoteEvent. Передавай данные и callbacks извне.
- Используй стабильные ID экземпляров карт как keys; ID определения карты не уникален, если есть несколько копий. Не уничтожай и не пересоздавай весь ScreenGui при изменении таймера, золота или одного слота.
- Отделяй авторитетное состояние от временного клиентского состояния (hover, drag ghost, selection, animation). Валидация покупки, продажи, перемещения, урона и экономики выполняется сервером.
- Для анимации боя сервер рассчитывает последовательность событий; клиент воспроизводит их через TweenService. Не используй анимацию как источник боевых результатов.

### Drag & Drop

- [UIDragDetector](https://create.roblox.com/docs/reference/engine/classes/UIDragDetector) — нативный 2D drag-компонент. Используй DragStart, DragContinue, DragEnd, BoundingUI и настройки ограничений по актуальной документации. Не путай с 3D DragDetector.
- Для карточек в UIListLayout/UIGridLayout не перемещай оригинальную карту напрямую: layout может перезаписать её позицию. Создавай drag ghost в отдельном overlay с высоким ZIndex/DisplayOrder, оставляя placeholder в исходном слоте.
- Сохраняй pointer ID, исходную зону, индекс/ID карты, фазу, раунд и ревизию состояния. Преобразовывай координаты указателя в единую систему с учётом ScreenInsets, UIScale и AbsolutePosition.
- Подсвечивай допустимые цели; hit-test через AbsolutePosition/AbsoluteSize или GuiService/PlayerGui API по документации. При drop отправляй намерение на сервер, не меняй ресурсы локально. Сервер проверяет принадлежность карты, вместимость, баланс, фазу, ревизию, rate limit; отклонение возвращает карточку и показывает причину.
- При отмене, потере фокуса, смене фазы, disconnect или удалении исходного объекта освобождай input connections и ghost. Таймерные обновления не должны прерывать жест.
- Поддерживай click/tap-to-select и последующий выбор цели, клавиатуру/gamepad, если они входят в целевые платформы. Long press для preview должен отличаться от drag и обычного tap.

### Визуал, адаптивность и производительность

- Используй UDim2 Scale/Offset совместно с layout, aspect ratio, min/max size, AutomaticSize и ограничениями текста. Проверяй реальные брейкпоинты, а не только равномерное уменьшение макета с ПК на телефон.
- ScreenInsets/CoreUISafeInsets для интерактивных элементов; полноэкранный фон можно вынести в отдельный слой. Проверяй вырезы экрана, системный top bar, touch targets и ориентацию. GuiService и PreferredInput помогают адаптировать ввод.
- Для карточек храни оригинальную иллюстрацию отдельно от рамки, названия, чисел и эффектов; ImageLabel + ScaleType.Crop/Fit, ImageRectOffset/ImageRectSize для атласов, ScaleType.Slice для 9-slice рамок. Проверяй модерацию, права и разрешения использования Asset ID. Не выдавай временные procedural portraits за финальный арт.
- Переиспользуй компоненты и изображения, предзагружай только необходимые ассеты через ContentProvider, виртуализируй большие списки и измеряй нагрузку на слабых устройствах. Не создавай сотни Instance каждый кадр.
- Тестируй mouse/touch/gamepad, недопустимые drop, несколько одинаковых карт, сетевую задержку, изменение фазы во время жеста, маленький экран и повторное открытие интерфейса. Проверка кода не заменяет запуск в Studio.

### Источники UI

- [UI overview](https://create.roblox.com/docs/ui)
- [Position and size](https://create.roblox.com/docs/ui/position-and-size)
- [Size modifiers](https://create.roblox.com/docs/ui/size-modifiers)
- [Appearance modifiers](https://create.roblox.com/docs/ui/appearance-modifiers)
- [ScreenGui](https://create.roblox.com/docs/reference/engine/classes/ScreenGui)
- [UIDragDetector](https://create.roblox.com/docs/reference/engine/classes/UIDragDetector)
- [Interactive UI tutorial](https://create.roblox.com/docs/tutorials/use-case-tutorials/ui/interactive-ui)
- [Adaptive design](https://create.roblox.com/docs/production/publishing/adaptive-design)
- [Cross-platform development](https://create.roblox.com/docs/projects/cross-platform)
- [React Luau](https://github.com/Roblox/react-luau)

## Реклама, User Acquisition и монетизация

Проверено по Roblox Creator Hub 2026-12-08. Правила, доступность форматов и API меняются: перед внедрением сверяй официальную документацию и статус конкретной игры в Creator Hub.

### Два независимых направления

| Формат | Назначение |
|---|---|
| Sponsored experiences / Ads Manager | Платное привлечение игроков в собственную игру. |
| Rewarded Video | Добровольное полноэкранное видео 6–30 секунд за игровую награду. |
| Immersive Image / Video Ads | Рекламные поверхности в игровом мире. |
| Portal Ads | Переходы в другие experiences через рекламный портал. |
| Brand Integrations | Отдельная модель сотрудничества с брендами; проверяй правила регистрации интеграции. |

### Допуск к рекламе внутри игры

- Публичная игра, одобренная анкета зрелости/контента, соблюдение правил платформы; ориентир допуска — не менее 2 000 уникальных посетителей в месяц (проверяй определение и период для формата).
- Владелец: возраст от 13 лет, ID-верификация, 2FA; для групповых игр проверь требования к владельцу группы.
- Rewarded Video имеет дополнительные ограничения: игра должна быть unrestricted и не содержать free-form user creation, strong language, romance или social hangouts с приватными пространствами. Для игр с редактором уровней/UGC отдельно проверяй, подпадает ли функциональность под эти ограничения; не обещай доступность формата.
- Проверяй индивидуальную eligibility игрока, включая возрастные, региональные и прочие ограничения. Не считай всех DAU доступными для рекламы.
- Допуск не гарантирует показы, fill rate или доход. Не покупай фальшивые просмотры и не стимулируй искусственные рекламные взаимодействия.

### Реализация Rewarded Video (Luau)

1. Creator Hub → Monetization → Ads: проверь Eligibility, включи Serving, создай placement и developer product для награды в нужном universe.
2. На клиенте проверяй доступность ролика и показывай добровольную кнопку с точным описанием награды. При отсутствии рекламы скрывай/отключай кнопку; основной игровой цикл должен оставаться доступным.
3. На сервере валидируй RemoteEvent, состояние игрока, cooldown и разрешённые product/placement IDs. Используй AdService:CreateAdRewardFromDevProductId и ShowRewardedVideoAdAsync согласно актуальному примеру Roblox.
4. Выдавай награду через единый серверный MarketplaceService.ProcessReceipt; обрабатывай повторные receipt идемпотентно с устойчивым хранением. Не доверяй клиентскому сообщению о просмотре. При ошибке не выдавай фиктивную награду и не теряй необработанный receipt.
5. Награда — внутриигровой developer product, не Robux. Не делай просмотр обязательным для прогресса; показывай рекламу в безопасной зоне или после завершения игровой сессии.
6. Тестируй отсутствие рекламы, отказ, ошибку API, повторные запросы, отключение игрока и дубли receipt. Для Immersive Ads проверяй PolicyService и fallback рекламных поверхностей.

### Ads Manager — привлечение игроков

- https://ads.roblox.com/ — кампании, креативы, таргетинг, бюджет, отчётность. Учитывай требования аккаунта и модерацию.
- Оплата картой либо ad credits; для несовершеннолетних и групп действуют отдельные правила. Проверяй доступные методы оплаты, регион и стоимость конвертации.
- Начинай с ограниченного тестового бюджета, сравнивай креативы, измеряй CTR, cost per play (CPP), D1/D7 retention, время игры, конверсию в покупку и LTV когорт. Не масштабируй кампанию только по низкому CPP.
- Ads API / Open Cloud и Studio MCP позволяют автоматизировать управление и чтение статистики. Разрешения ad.campaign:read, ad.billing:read — для анализа; ad.campaign:write — только при явном разрешении на изменения. Перед запуском или изменением расходов согласуй бюджет, валюту, срок и платёжный аккаунт. По умолчанию не включай auto-reload.

### Экономика и эксперименты

- Доход от показов оценивай в Robux: impressions / 1000 × фактический EPM. Учитывай eligible DAU, opt-in rate, частоту, fill rate и завершение ролика. Не подставляй выдуманный фиксированный EPM.
- Сравнивай доход на игрока и удержание до/после интеграции. A/B-тестируй placement, награду и частоту; учитывай каннибализацию покупок.
- Для F2P сначала проверь базовую воронку и удержание, затем добавляй необязательную рекламу и косметическую монетизацию. Не нарушай соревновательный баланс наградами.
- Robux не равны денежным выплатам: отдельно проверяй актуальные условия Developer Exchange и право на вывод.

### Официальные источники

- [Advertising for creators](https://create.roblox.com/docs/production/promotion/advertise)
- [Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager)
- [Rewarded Video Ads — eligibility и Luau](https://create.roblox.com/docs/production/promotion/rewarded-video-ads)
- [Rewarded Video Playbook](https://create.roblox.com/docs/production/promotion/rewarded-video-playbook)
- [Immersive Ads](https://create.roblox.com/docs/production/monetization/immersive-ads)
- [Ad Integrations](https://create.roblox.com/docs/production/promotion/ad-integrations)
- [Advertising API](https://create.roblox.com/docs/cloud/reference/features/advertising)
- [AdService](https://create.roblox.com/docs/reference/engine/classes/AdService)
- [Experiments](https://create.roblox.com/docs/production/experiments)
