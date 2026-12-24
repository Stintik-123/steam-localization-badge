# 🌐 Steam Localization Badge

![Иллюстрация Localization Badge](docs/media/preview.png)

[![Звёзды GitHub](https://img.shields.io/github/stars/yataktyni/steam-localization-badge?style=flat&logo=github)](https://github.com/yataktyni/steam-localization-badge/stargazers)
[![Последний релиз](https://img.shields.io/github/v/release/yataktyni/steam-localization-badge?color=brightgreen&label=latest%20release)](https://github.com/yataktyni/steam-localization-badge/releases/latest)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)

[🇬🇧 English](README.en.md) • [🇺🇦 Українська](README.md) • [🇷🇺 Русский](README.ru.md)

---

## 📷 Скриншоты

**Магазин Steam в браузере Chromium**

![Главная страница Магазина Steam со значками локализации](docs/media/screenshots/browser-store.png)

<details>
<summary>Больше скриншотов</summary>

**Страница игры в браузере**

![Страница игры в Магазине Steam с официальным значком языка](docs/media/screenshots/browser-game.png)

**Клиент Steam**

![Подсказки поиска Steam со значками локализации](docs/media/screenshots/extendium-search.png)

![Страница игры в клиенте Steam с официальным значком языка](docs/media/screenshots/extendium-game.png)

**Настройки расширения и мост LBK**

![Настройки расширения с подключённым мостом LBK](docs/media/screenshots/extendium-settings.png)

![Настройки расширения на английском](docs/media/screenshots/settings-english.png)

</details>

Расширение для Chromium и плагин «всё в одном» для [**Millennium**](https://steambrew.app/) от [**Yataktyni**](https://x.com/yataktyni). Он показывает значки локализации в **магазине Steam**, **корзине и бандлах**, **списке желаемого**, **сообществе Steam**, а через Millennium также на **обложках библиотеки, страницах игр и в достижениях**. Поддерживает **30 языков Steam** с полным переводом интерфейса и тесной интеграцией с украинским сообществом локализаторов (**Kuli.com.ua** и **LBK Launcher**). Создан вместе с плагином [Decky Localization Badge](https://github.com/yataktyni/decky-lang-badge) для Steam Deck.

### 🧭 Какой вариант выбрать

| Где вы пользуетесь Steam | Что установить | Значки в библиотеке и достижения | Магазин, корзина, бандлы и сообщество | Интеграция с LBK |
|---|---|---|---|---|
| **Настольный Steam + Millennium** | [Плагин Millennium](millennium-plugin/README.md) | Да | Да | Встроена (читает `lbk.db` через нативный SQLite + Workshop ACF, без моста и без Python) |
| **Браузер** (Chrome, Vivaldi, Edge, Brave) | Расширение Chrome / ZIP | Нет | Да | Опциональный локальный мост (`lbk-setup.zip`) |
| **Ванильный клиент Steam** (без Millennium) | Расширение через `chrome://extensions/` в Steam | Нет | Да | Опциональный локальный мост (`lbk-setup.zip`) |
| **Steam Deck (Decky Loader)** | [Плагин Decky](https://github.com/yataktyni/decky-lang-badge) | Да | Да | Встроена (`lbk.db` + Workshop ACF + AppImage в 1 клик) |

### ✨ Возможности

- **🌐 30 языков Steam + полный перевод интерфейса**: автоопределение языка браузера или Steam либо ручной выбор в настройках; все значки, окна и интерфейс переводятся сразу.
- **🖼️ Карточки магазина, списка желаемого, корзины и бандлов**: компактные значки со скруглением `6px` на карточках магазина, в поиске и подсказках, в списке желаемого, корзине и на обложках бандлов. Для бандла показывается **Официальная** только если официально поддерживается каждая игра комплекта, либо **Сообщество** (жёлтый значок), если для всех игр есть официальный или подтверждённый перевод сообщества.
- **🎮 Страницы игр и сообщество**: понятный индикатор локализации (**Официальная**, **Установлена**, **Сообщество**, **Нет**) рядом с названием игры в магазине и на страницах сообщества.
- **🧩 Нативный плагин Millennium (всё в одном)**: в настольном Steam добавляет значки на обложки и страницы игр в библиотеке через локальные битовые поля `AppOverview`, показывает установленные переводы и обновления (`✓`, `⬆`, `🎙`) и переводит достижения, если `lbk-bridge` не активен. Читает `lbk.db` напрямую через нативный SQLite FFI (`winsqlite3.dll` в Windows, `libsqlite3` в Linux/macOS), поэтому в Windows не требует установленного Python.
- **🧩 Подсказки и настройки LBK**: если для украинского включена интеграция с LBK, сначала установите [LBK Launcher](https://lbklauncher.com/setup) на ПК и откройте его один раз для синхронизации каталога. В обычном браузере или ванильном Steam подключите опциональный локальный мост для проверки `lbk.db` и запуска `lbk://` в 1 клик. В настройках ясно видно, если лаунчер или мост не установлены.
- **🌍 Порталы сообществ**: быстрые ссылки в настройках на порталы локализаций для выбранного языка.

**Значение значков:** «Официальная» (зелёный) означает подтверждённую официальную поддержку Steam; «Установлена» (`✓` / `⬆`) показывает локально установленный перевод LBK или подписку на локализацию Steam Workshop; «Сообщество» (жёлтый) означает подтверждённый перевод в LBK или на Kuli; «Нет» (красный) означает, что перевод не найден. Плагин сообщает о наличии локализации и сам игры не переводит.

### 🌐 Поддерживаемые языки (30)

🇺🇦 Украинский • 🇵🇱 Польский • 🇨🇿 Чешский • 🇹🇷 Турецкий • 🇧🇷 Португальский (Бразилия) • 🇵🇹 Португальский • 🇪🇸 Испанский • 🌎 Испанский (ЛатАм) • 🇩🇪 Немецкий • 🇫🇷 Французский • 🇮🇹 Итальянский • 🇯🇵 Японский • 🇰🇷 Корейский • 🇨🇳 Китайский (упрощённый) • 🇹🇼 Китайский (традиционный) • 🇳🇱 Нидерландский • 🇸🇪 Шведский • 🇩🇰 Датский • 🇫🇮 Финский • 🇳🇴 Норвежский • 🇭🇺 Венгерский • 🇷🇴 Румынский • 🇧🇬 Болгарский • 🇬🇷 Греческий • 🇸🇦 Арабский • 🇹🇭 Тайский • 🇻🇳 Вьетнамский • 🇮🇩 Индонезийский • 🇬🇧 Английский • 🇷🇺 Русский

### 📥 Установка

#### Способ 1: Настольный Steam с Millennium (рекомендуется, всё в одном)

Покрывает **библиотеку Steam** (обложки, страницы игр, окно LBK, достижения, обнаружение Workshop) **и магазин / список желаемого / корзину / бандлы / сообщество** без Extendium и без браузерного моста:

1. Установите [Millennium](https://steambrew.app/) для настольного Steam (Windows, Linux или macOS).
2. Скачайте `steam-localization-badge-millennium-<версия>.zip` из [последнего релиза](https://github.com/yataktyni/steam-localization-badge/releases/latest).
3. Распакуйте архив так, чтобы `plugin.json` лежал по пути:
   - **Windows:** `C:\Program Files (x86)\Steam\millennium\plugins\steam-localization-badge\plugin.json`
   - **Linux:** `~/.local/share/Steam/millennium/plugins/steam-localization-badge/plugin.json`
   - **macOS:** `~/Library/Application Support/Steam/millennium/plugins/steam-localization-badge/plugin.json`
4. Перезапустите Steam, включите **Steam Localization Badge** в **Millennium Settings -> Plugins** и откройте **Millennium Settings -> Localization Badge**.
5. Для интеграции с LBK установите [LBK Launcher](https://lbklauncher.com/setup) на ПК и откройте его один раз для синхронизации каталога (в Windows и Linux/macOS `lbk.db` читается напрямую через нативный SQLite FFI, без Python).

Подробнее: [документация плагина Millennium](millennium-plugin/README.md).

#### Способ 2: Расширение для браузера (Chrome Web Store или ZIP вручную)

**Из Chrome Web Store:** установите **Steam Localization Badge**, откройте настройки расширения, выберите язык и обновите вкладки Steam.

**Из релизов GitHub (распакованным архивом):**
1. Скачайте `steam-localization-badge-<версия>.zip` со страницы [GitHub Releases](https://github.com/yataktyni/steam-localization-badge/releases/latest) и распакуйте в постоянную папку.
2. Откройте `chrome://extensions` (`vivaldi://extensions` / `edge://extensions`), включите **Режим разработчика** и нажмите **Загрузить распакованное**.
3. Выберите распакованную папку с `manifest.json`. Для обновления замените файлы, перезагрузите расширение и обновите страницы Steam.

#### Способ 3: Ванильный клиент Steam (без Millennium)

Встроенный Chromium клиента Steam (`steamwebhelper`) поддерживает расширения MV3 на веб-страницах магазина и сообщества:

1. Откройте встроенный браузер Steam (через оверлей `Shift+Tab` или веб-окно Steam).
2. Перейдите на страницу **Chrome Web Store** или откройте `chrome://extensions/`.
3. Установите **Steam Localization Badge** (или включите режим разработчика и загрузите распакованный архив).
4. В настройках расширения выберите язык и при желании подключите опциональный мост LBK ниже.

*Примечание: расширение в ванильном Steam не работает в библиотеке Steam (`steamloopback.host`). Для полной поддержки библиотеки используйте плагин Millennium.*

#### 🧩 Способ 4: Опциональный локальный мост LBK (только для браузера и ванильного Steam)

**Кому нужен:** тем, кто пользуется расширением без Millennium и хочет видеть локальные переводы из `lbk.db` / Workshop и открывать LBK Launcher в 1 клик со страниц магазина.

1. Установите [LBK Launcher](https://lbklauncher.com/setup) на ПК и откройте его один раз для синхронизации каталога.
2. Установите Python 3 (в Windows с компонентом `py`, в macOS/Linux пакет `python3` с `sqlite3`).
3. Откройте настройки расширения -> **Отображение** (с украинским языком и включённым LBK) или **Клиент Steam и LBK** -> **Опциональный локальный мост LBK**.
4. Скачайте и распакуйте `lbk-setup.zip`, скопируйте ID расширения:
   - **Windows:** запустите `Install-LBK-Bridge.cmd` и вставьте ID.
   - **macOS / Linux:** откройте терминал в распакованной папке, выполните `sh install.sh` и вставьте ID.
5. Нажмите **Проверить снова** и обновите вкладки Steam.

<details>
<summary>Как удалить локальный мост LBK</summary>

- **Windows:** удалите `%LOCALAPPDATA%\SteamLocalizationBadge\native` и ключ реестра `HKCU\Software\Google\Chrome\NativeMessagingHosts\com.steam_localization_badge.lbk`.
- **macOS:** удалите `~/Library/Application Support/SteamLocalizationBadge/native` и симлинки `com.steam_localization_badge.lbk.json` в `~/Library/Application Support/*/NativeMessagingHosts`.
- **Linux:** удалите `~/.local/share/steam-localization-badge/native` и симлинки `com.steam_localization_badge.lbk.json` в `~/.config/*/NativeMessagingHosts`.

</details>

### ⚙️ Обзор настроек

- **Настройки веб-расширения**: **Отображение** (выбор языка, значки на страницах и обложках, угол и стиль значка, источники Kuli и LBK Launcher с подсказкой по установке), **Клиент Steam и LBK** (варианты для клиента и мастер локального моста), **Инфо и поддержка** (ресурсы сообществ, код на GitHub, добровольные пожертвования).
- **Настройки плагина Millennium**: **Общие** (язык, тип значка, переключатели библиотеки/магазина, Kuli и LBK Launcher, статус установки и кнопка обновления базы LBK), **Позиция** (угол на странице игры и на обложках), **Инфо** (Ko-fi, крипто, ссылки на сообщества и GitHub).

### Установка переводов сообщества

Переводы создают независимые авторы, поэтому способ установки зависит от конкретной игры. Всегда проверяйте совместимость с вашей версией игры и делайте резервные копии сохранений.

- Для украинских игр из каталога **LBK Launcher** нажмите на жёлтый или зелёный значок **LBK**, чтобы посмотреть команду, прогресс перевода, наличие озвучки и открыть игру в **LBK Launcher** в 1 клик.
- Для русской озвучки используйте официальный каталог студии [GamesVoice](https://gamesvoice.ru/library) (фильтр «Озвучка»): у каждой игры есть страница с описанием и ссылкой на установку. Озвучки GamesVoice бывают и официально интегрированы в Steam, например для Enclave.
- Для русских переводов сообщества также есть лаунчер [UTranslator](https://github.com/GooDDarK/UTranslator): указываете папку с игрой, он ставит перевод из своей базы (поддерживает обновление перевода после патчей).
- Для других языков используйте порталы во вкладке «Инфо» или сайты [Kuli.com.ua](https://kuli.com.ua/) (украинский), [Graj Po Polsku](https://grajpopolsku.pl/) (польский), [Lokalizace.net](https://lokalizace.net/) и [PřekladyHer.eu](https://prekladyher.eu/) (чешский), [Sirius Çeviri](https://siriusceviri.com/) (турецкий), [TraduSquare](https://tradusquare.es/) (испанский), [Tribo Gamer](https://tribogamer.com/) (бразильский португальский), [schote.biz](https://www.schote.biz/) (немецкий), [TraductionJeux.com](https://traductionjeux.com/) (французский), [RPG Italia](https://www.rpgitalia.net/) (итальянский), [Magyarítások Portál](https://magyaritasok.hu/) (венгерский) и [Việt Hóa Game](https://viethoagame.com/) (вьетнамский).

### 🔒 Данные и приватность

Полная [политика приватности](PRIVACY.md).

В Steam Store API отправляются только AppID игр. Если включён поиск по сообществу, названия игр могут отправляться в Kuli (украинский) или в каталог Zone of Games (русский). И плагин Millennium, и локальный мост LBK читают `lbk.db` и файлы Workshop только локально, в режиме чтения, без выгрузки на серверы.

### 🛠️ Сборка и тестирование из исходников

**Требования:** Node.js 20+, Python 3.11+ и по желанию `luajit` для проверки нативного SQLite FFI в Lua.

```bash
git clone https://github.com/yataktyni/steam-localization-badge.git
cd steam-localization-badge

# Тесты JS и Python (включая проверку LuaJIT FFI и нативного моста)
node --test tests/*.test.js
python3 -m unittest discover -s tests -p 'test_*.py'

# Сборка детерминированных релизных архивов в папку dist/
python3 dev/package.py
```

### 🔗 Поддержка и ссылки

- ❤️ [Поддержать на Ko-fi](https://ko-fi.com/yataktyni/tip)
- 💚 [Поддержать криптовалютой через NOWPayments](https://nowpayments.io/donation/yataktyni)
- 🐦 [X (Twitter)](https://x.com/yataktyni)
- 📦 [Репозиторий на GitHub](https://github.com/yataktyni/steam-localization-badge)
- 🎮 [Плагин Decky для Steam Deck (`decky-lang-badge`)](https://github.com/yataktyni/decky-lang-badge)
- 🎈 [Kuli.com.ua](https://kuli.com.ua/) • 🧩 [LBK Launcher](https://lbklauncher.com/) ([GitHub](https://github.com/Vadko/lbk-launcher))

### ⚖️ Благодарности и отказ от ответственности

- **[LBK Launcher](https://lbklauncher.com/)** создан [Vadko](https://github.com/Vadko/lbk-launcher) и украинским сообществом локализаторов под лицензией **GNU GPL v3.0**. `Steam Localization Badge` создан Yataktyni и не аффилирован с Valve, Steam, Kuli или LBK Launcher.
- Иконки флагов взяты из [flag-icons](https://github.com/lipis/flag-icons) под [лицензией MIT](flags/LICENSE). Сторонняя лицензия: [Ultimate Steam Enhancer](LICENSE-ultimate-steam-enhancer). Общая логика значков и перевода достижений происходит из [decky-lang-badge](https://github.com/yataktyni/decky-lang-badge) под лицензией GPL-3.0.

## 📊 Статистика проекта

[![Загрузки релизов](https://img.shields.io/github/downloads/yataktyni/steam-localization-badge/total)](https://github.com/yataktyni/steam-localization-badge/releases)

[![История загрузок релизов](https://release-monitor.com/chart/yataktyni/steam-localization-badge.svg?range=month&theme=dark)](https://release-monitor.com/#/yataktyni/steam-localization-badge)

[⭐ История звёзд](https://repostars.dev/?repos=yataktyni/steam-localization-badge&theme=dark)

---

## 📄 Лицензия

Авторские права © 2025-2026 Yataktyni.

Проект распространяется по [GNU General Public License v3.0 (GPL-3.0)](LICENSE). Любые форки и производные работы должны сохранять уведомления об авторских правах и оставаться открытыми под GPL-3.0.
