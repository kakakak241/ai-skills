# UI: Native, React Luau, Fusion

Полная таблица аналогов uGUI, источники и базовые правила находятся в [общем руководстве](../roblox.md#roblox-ui--аналог-unity-ugui). Здесь — практическая архитектура.

## Выбор
Native UI для малого MVP; React Luau для сложного дерева экранов и управляемого состояния; Fusion для реактивных привязок. Не внедряй все одновременно. UI Styling, UIScale, UIListLayout и UIGridLayout остаются средствами движка.

## Рабочий процесс
1. Описать screen flow и состояния loading/empty/error/disabled/success; создать дизайн-токены цвета, типографики, spacing.
2. Выделить независимые компоненты: Button, Dialog, Card, Shop, Hand, Board, HUD. Состояние сервера хранить отдельно от hover/selection/drag.
3. Использовать стабильные ключи экземпляров, а не названия карт. Обновлять только изменившиеся компоненты; не пересоздавать дерево при изменении таймера.
4. Для drag создать overlay, ghost и placeholder; проверять допустимые зоны, координаты с учетом safe area и UIScale, отправлять намерение с revision. Подтверждение или отказ сервера завершает действие.
5. Поддержать tap-to-select, фокус gamepad и клавиатуры, возврат после отмены. Preview через hover/long press не должен блокировать жест.
6. Тестировать несколько разрешений, мобильные safe areas, длинные переводы, прозрачность, контраст, цветонезависимую обратную связь и отключение анимаций.

Для карточек отделять оригинальную картинку от рамки, локализуемых строк, статов; 9-slice, атлас и ViewportFrame применять по необходимости. Не выдавать placeholder за готовый арт.

Источники: [UI](https://create.roblox.com/docs/ui), [UIDragDetector](https://create.roblox.com/docs/reference/engine/classes/UIDragDetector), [React Luau](https://github.com/Roblox/react-luau), [Fusion](https://github.com/dphfox/Fusion).
