# Локализация Roblox

Использовать нативную языковую настройку Roblox и LocalizationService. Не делать отдельный переключатель языка без продуктовой необходимости. Locale UI не равна стране, валюте или языку пользователя во всех ситуациях.

- Задать source language, включить нужные языки в Creator Hub, собрать исходные строки в localization table. Stable keys/context для одинаковых строк с разным смыслом.
- Автоматический перевод заполняет пустые записи и не заменяет ручные переводы; использовать QA и manual overrides для важных терминов, tutorial, карточек и монетизации.
- Для динамических сообщений использовать Translator:FormatByKey с параметрами, не конкатенировать фрагменты предложения. Получение переводчика асинхронно: обрабатывать ошибки и fallback. Реагировать на изменение локали для scripted UI.
- Для текста внутри картинок создавать локализованные варианты только при необходимости; лучше вынести текст в TextLabel. Проверять FontFace, glyph coverage, японский/корейский/китайский, переносы, длинные немецкие строки и plural forms.
- Отдельно локализовать название и описание experience, thumbnails/metadata при необходимости. Пользовательские строки не переводить в обход модерации и фильтрации.
- Экспорт/импорт таблиц, backup и проверка ключей; не удалять ручные переводы при регенерации. Проверять квоты и поддерживаемые локали по текущей документации.

Источники: [localization](https://create.roblox.com/docs/production/localization), [automatic translation](https://create.roblox.com/docs/production/localization/automatic-translations), [manual translations](https://create.roblox.com/docs/production/localization/manual-translations), [scripting](https://create.roblox.com/docs/production/localization/localize-with-scripting).
