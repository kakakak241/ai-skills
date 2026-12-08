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
