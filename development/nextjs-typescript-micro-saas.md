# Next.js + TypeScript — AI-first Web Development & B2C Micro-SaaS

Проверенные основные источники: 22.12.2026. Каталог ссылок и собственных рекомендаций, не копии чужих Skills.

## Agent Skills и инструменты

- [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) — React performance, оптимизация Vercel, веб-интерфейсы. Просмотреть доступные навыки: `npx skills add vercel-labs/agent-skills --list`. После проверки исходников: `npx skills add vercel-labs/agent-skills -a codex --skill vercel-react-best-practices`. Сверить имя с выводом --list перед установкой.
- [React Best Practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices) — устранение waterfalls, размер bundle, серверный рендеринг, повторные рендеры.
- [OpenAI Next.js Skill](https://github.com/openai/plugins/tree/main/plugins/vercel/skills/nextjs) — App Router, RSC, async APIs, cache, route handlers. Использовать оригинал вместе с его reference-файлами; не копировать только SKILL.md.
- [Next.js AI agents](https://nextjs.org/docs/app/guides/ai-agents) — встроенная документация, MCP, next-dev-loop, диагностика компиляции и браузера.
- [Superpowers](superpowers.md) — планирование, TDD, отладка и ревью.
- [Agent Skills specification](https://agentskills.io/) — формат переносимых навыков.
- [Playwright](https://playwright.dev/docs/intro) — браузерные E2E-тесты; [Playwright MCP](https://github.com/microsoft/playwright-mcp) — браузерная инспекция агентом. Проверить актуальную конфигурацию перед подключением.

## Документация и практические руководства

- [Next.js installation](https://nextjs.org/docs/app/getting-started/installation) — старт проекта, актуальные требования Node, AGENTS.md.
- [Next.js production checklist](https://nextjs.org/docs/app/guides/production-checklist) — рендеринг, кеширование, доступность, SEO и безопасность.
- [Authentication](https://nextjs.org/docs/app/guides/authentication) — сессии, DAL, проверки прав.
- [Backend for Frontend](https://nextjs.org/docs/app/guides/backend-for-frontend) — API, лимиты, валидация.
- [Next.js documentation](https://nextjs.org/docs/app) — сверять API с установленной версией.
- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html) — типы, narrowing, generics.
- [React Learn](https://react.dev/learn) — состояние, эффекты, композиция.
- [Tailwind CSS](https://tailwindcss.com/docs) и [shadcn/ui](https://ui.shadcn.com/docs) — интерфейсы.
- [Zod](https://zod.dev/) — runtime validation.
- [PostgreSQL](https://www.postgresql.org/docs/) — транзакции, индексы, ограничения.
- [Drizzle](https://orm.drizzle.team/docs/overview) / [Prisma](https://www.prisma.io/docs) — выбрать один ORM.
- [Vitest](https://vitest.dev/guide/) — unit/integration tests.
- [OWASP Cheat Sheets](https://cheatsheetseries.owasp.org/) — XSS, CSRF, SSRF, auth, загрузка файлов.
- [Google Search Central](https://developers.google.com/search/docs) — SEO, индексирование, structured data.
- [web.dev](https://web.dev/) — Core Web Vitals, доступность, производительность.
- [Docker](https://docs.docker.com/) — воспроизводимый деплой.

Дополнительные ссылки выше — справочные точки входа; не все страницы отдельно проверены на текущую версию.

## Референс коммерческого продукта

[Next.js SaaS Starter](https://github.com/nextjs/saas-starter) — Next.js, PostgreSQL, Drizzle, shadcn/ui, auth, billing и dashboard. Использовать как архитектурный референс, не как готовую гарантию безопасности. Stripe в примере не означает доступность для российского продавца.

## Рекомендуемый workflow Codex

1. Проверить спрос, конкурентов, цену и канал привлечения до разработки. Определить одну ключевую пользовательскую задачу.
2. Прочитать AGENTS.md, установленные Skills и документацию версии фреймворка. Не устанавливать непроверенные скрипты автоматически.
3. Начать с монолита Next.js App Router + strict TypeScript. Server Components по умолчанию; клиентские компоненты только для интерактивности. База, очередь, отдельный Python-сервис — только при необходимости.
4. Описать схему данных, границы доверия, пользовательский сценарий и критерии приёмки. Валидация внешних данных на сервере; не подменять её типами TypeScript.
5. Реализовать вертикальный срез: landing → полезный результат → оплата → выдача доступа. Не строить dashboard или подписку без необходимости.
6. Проверить typecheck, lint, unit/integration, E2E и production build. Запустить браузерные тесты мобильного и desktop интерфейсов, ошибок и пустых состояний.
7. Проверить безопасность: авторизация каждой мутации, доступ к чужим объектам, секреты только на сервере, лимиты запросов и размера файлов, таймауты, отсутствие PII в логах.
8. Платежи: адаптер провайдера, проверка подписи webhook, идемпотентность, сверка суммы/валюты/заказа, возвраты. Доступ выдавать после подтверждённого сервером платежа, не по redirect. Проверить реальную доступность провайдера для юрисдикции продавца и стран покупателей.
9. SEO: индексируемые полезные страницы, metadata, canonical, sitemap, robots, локализация при необходимости. Не генерировать массовые пустые SEO-страницы.
10. Деплой: HTTPS, миграции, резервные копии и тест восстановления, healthcheck, логирование, мониторинг ошибок, rollback. Не считать успешный build доказательством работоспособности.

## Экономика B2C

Цель 25–50 тыс. руб. операционной прибыли в месяц. Моделировать цену, конверсию, комиссии, возвраты, API, инфраструктуру, рекламу, налоги и поддержку. Не выдавать прогноз за измеренный спрос. Для подписок учитывать churn и удержание. Для разовых покупок — повторяемость привлечения. Измерять активацию, конверсию в оплату, стоимость привлечения и маржу. Начинать с минимального MVP и теста готовности платить.

## Критерии готовности

- Реальный основной сценарий проходит E2E; мобильный интерфейс работает.
- Нет критических ошибок типов, сборки и известных уязвимостей без оценки риска.
- Негативные тесты авторизации, повторного webhook и отказа платежа.
- Измерены Web Vitals на production-подобной сборке; нет выдуманных метрик.
- Есть инструкции запуска, переменные окружения без секретов, деплой и rollback.
- Агент сообщает, какие проверки реально выполнены и какие остались.
