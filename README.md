# 🌐 Steam Localization Badge

![Localization Badge promotional illustration](docs/media/preview.png)

[![GitHub stars](https://img.shields.io/github/stars/yataktyni/steam-localization-badge?style=flat&logo=github)](https://github.com/yataktyni/steam-localization-badge/stargazers)
[![Latest Release](https://img.shields.io/github/v/release/yataktyni/steam-localization-badge?color=brightgreen&label=latest%20release)](https://github.com/yataktyni/steam-localization-badge/releases/latest)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)

[🇬🇧 English](README.en.md) • [🇺🇦 Українська](README.md) • [🇷🇺 Русский](README.ru.md)

---

## 📷 Screenshots / Скриншоти

**Steam Store in a Chromium browser / Магазин Steam у браузері**

![Steam Store home with localization badges](docs/media/screenshots/browser-store.png)

<details>
<summary>More screenshots / Більше скриншотів</summary>

**Game page in a browser / Сторінка гри в браузері**

![Steam Store game page with an official language badge](docs/media/screenshots/browser-game.png)

**Steam client / Клієнт Steam**

![Steam client search suggestions with localization badges](docs/media/screenshots/extendium-search.png)

![Steam client game page with an official language badge](docs/media/screenshots/extendium-game.png)

**Extension settings and LBK bridge / Налаштування розширення та міст LBK**

![Extension settings with the LBK bridge connected](docs/media/screenshots/extendium-settings.png)

![Extension settings in English](docs/media/screenshots/settings-english.png)

</details>

## 🇺🇦 Українська

Розширення для Chromium і все-в-одному плагін для [**Millennium**](https://steambrew.app/) від [**Yataktyni**](https://x.com/yataktyni), який показує бейджі локалізації в **магазині Steam**, **кошику й бандлах**, **списку бажаного**, **спільноті Steam**, а через Millennium також на **обкладинках Бібліотеки, сторінках ігор і в досягненнях**. Підтримує **30 мов Steam** із повним перекладом інтерфейсу та глибокою інтеграцією з українською спільнотою локалізаторів (**Kuli.com.ua** і **LBK Launcher**). Створено разом із плагіном [Decky Localization Badge](https://github.com/yataktyni/decky-lang-badge) для Steam Deck.

### 🧭 Який варіант обрати

| Де ви користуєтеся Steam | Що встановлювати | Бейджі в бібліотеці та досягнення | Крамниця, кошик, бандли і спільнота | Інтеграція з LBK |
|---|---|---|---|---|
| **Десктопний Steam + Millennium** | [Плагін Millennium](millennium-plugin/README.md) | Так | Так | Вбудована (читає `lbk.db` через нативний SQLite + Workshop ACF, без моста й без Python) |
| **Браузер** (Chrome, Vivaldi, Edge, Brave) | Розширення Chrome / ZIP | Ні | Так | Опційний локальний міст (`lbk-setup.zip`) |
| **Ванільний клієнт Steam** (без Millennium) | Розширення через `chrome://extensions/` у Steam | Ні | Так | Опційний локальний міст (`lbk-setup.zip`) |
| **Steam Deck (Decky Loader)** | [Плагін Decky](https://github.com/yataktyni/decky-lang-badge) | Так | Так | Вбудована (`lbk.db` + Workshop ACF + AppImage в 1 клік) |

### ✨ Можливості

- **🌐 30 мов Steam + повний переклад інтерфейсу**: автовизначення мови браузера або Steam чи ручний вибір у налаштуваннях; усі бейджі, модалки й інтерфейс миттєво перекладаються.
- **🖼️ Картки Крамниці, Списку бажаного, Кошика та Бандлів**: компактні бейджі зі скругленням `6px` на картках магазину, у пошуку та підказках, списку бажаного, кошику та на обкладинках бандлів. Для бандлу показується **Офіційна**, лише якщо офіційно підтримується кожна гра комплекту, або **Спільнота** (жовтий бейдж), якщо для всіх ігор є офіційний або підтверджений переклад спільноти.
- **🎮 Сторінки ігор і Спільнота**: чіткий індикатор локалізації (**Офіційна**, **Встановлено**, **Спільнота**, **Відсутня**) біля назви гри в Крамниці та центрах спільноти.
- **🧩 Нативний плагін Millennium (усе в одному)**: у десктопному Steam додатково додає бейджі на обкладинки та сторінки ігор Бібліотеки через локальні бітові поля `AppOverview`, показує встановлені переклади та оновлення (`✓`, `⬆`, `🎙`) і перекладає досягнення, якщо не активний `lbk-bridge`. Читає `lbk.db` напряму через нативний SQLite FFI (`winsqlite3.dll` на Windows, `libsqlite3` на Linux/macOS), тому на Windows не вимагає встановленого Python.
- **🧩 Підказки та налаштування LBK**: якщо для української увімкнено інтеграцію з LBK, спочатку встановіть [LBK Launcher](https://lbklauncher.com/setup) на ПК і відкрийте його один раз для синхронізації каталогу. У звичайному браузері чи ванільному Steam підключіть опційний локальний міст для перевірки `lbk.db` і запуску `lbk://` в 1 клік. Налаштування чітко попереджають, якщо лаунчер або міст ще не встановлені.
- **🌍 Портали спільнот**: швидкі посилання в налаштуваннях на портали локалізацій для вибраної мови.

**Значення бейджів:** «Офіційна» (зелений) означає підтверджену офіційну підтримку Steam; «Встановлено» (`✓` / `⬆`) показує локально встановлений українізатор LBK або підписку Steam Workshop; «Спільнота» (жовтий) означає підтверджений переклад у LBK або на Kuli; «Відсутня» (червоний) - переклад не знайдено. Плагін інформує про локалізацію й не перекладає ігри самостійно.

### 🌐 Підтримувані мови (30)

🇺🇦 Українська • 🇵🇱 Польська • 🇨🇿 Чеська • 🇹🇷 Турецька • 🇧🇷 Португальська (Бразилія) • 🇵🇹 Португальська • 🇪🇸 Іспанська • 🌎 Іспанська (ЛатАм) • 🇩🇪 Німецька • 🇫🇷 Французька • 🇮🇹 Італійська • 🇯🇵 Японська • 🇰🇷 Корейська • 🇨🇳 Китайська (спрощена) • 🇹🇼 Китайська (традиційна) • 🇳🇱 Нідерландська • 🇸🇪 Шведська • 🇩🇰 Данська • 🇫🇮 Фінська • 🇳🇴 Норвезька • 🇭🇺 Угорська • 🇷🇴 Румунська • 🇧🇬 Болгарська • 🇬🇷 Грецька • 🇸🇦 Арабська • 🇹🇭 Тайська • 🇻🇳 В'єтнамська • 🇮🇩 Індонезійська • 🇬🇧 Англійська • 🇷🇺 Російська

### 📥 Встановлення

#### Спосіб 1: Десктопний Steam із Millennium (рекомендовано, усе в одному)

Покриває **Бібліотеку Steam** (обкладинки, сторінки ігор, модалку LBK, досягнення, виявлення Workshop) **та Крамницю / Список бажаного / Кошик / Бандли / Спільноту** без Extendium і без браузерного моста:

1. Встановіть [Millennium](https://steambrew.app/) для десктопного Steam (Windows, Linux або macOS).
2. Завантажте `steam-localization-badge-millennium-<версія>.zip` з [останнього релізу](https://github.com/yataktyni/steam-localization-badge/releases/latest).
3. Розпакуйте архів так, щоб `plugin.json` лежав за шляхом:
   - **Windows:** `C:\Program Files (x86)\Steam\millennium\plugins\steam-localization-badge\plugin.json`
   - **Linux:** `~/.local/share/Steam/millennium/plugins/steam-localization-badge/plugin.json`
   - **macOS:** `~/Library/Application Support/Steam/millennium/plugins/steam-localization-badge/plugin.json`
4. Перезапустіть Steam, увімкніть **Steam Localization Badge** у **Millennium Settings -> Plugins** та відкрийте **Millennium Settings -> Localization Badge**.
5. Для інтеграції з LBK встановіть [LBK Launcher](https://lbklauncher.com/setup) на ПК і відкрийте його один раз для синхронізації каталогу (на Windows і Linux/macOS читання `lbk.db` працює напряму через нативний SQLite FFI без Python).

Детальніше: [документація плагіна Millennium](millennium-plugin/README.md).

#### Спосіб 2: Розширення для браузера (Chrome Web Store або ZIP вручну)

**Із Chrome Web Store:** встановіть **Steam Localization Badge**, відкрийте налаштування розширення, виберіть мову й оновіть вкладки Steam.

**Із релізів GitHub (розпакованим архівом):**
1. Завантажте `steam-localization-badge-<версія>.zip` зі сторінки [GitHub Releases](https://github.com/yataktyni/steam-localization-badge/releases/latest) та розпакуйте в постійну папку.
2. Відкрийте `chrome://extensions` (`vivaldi://extensions` / `edge://extensions`), увімкніть **Режим розробника** і натисніть **Завантажити розпаковане**.
3. Виберіть розпаковану папку з `manifest.json`. Для оновлення замініть файли, перезавантажте розширення та оновіть сторінки Steam.

#### Спосіб 3: Ванільний клієнт Steam (без Millennium)

Внутрішній Chromium клієнта Steam (`steamwebhelper`) підтримує розширення MV3 на вебсторінках Магазину та Спільноти:

1. Відкрийте внутрішній браузер Steam (через оверлей `Shift+Tab` або вебвікно Steam).
2. Перейдіть на сторінку **Chrome Web Store** або відкрийте `chrome://extensions/`.
3. Встановіть **Steam Localization Badge** (або увімкніть режим розробника і завантажте розпакований архів).
4. У налаштуваннях розширення оберіть мову й, за бажання, підключіть опційний міст LBK нижче.

*Примітка: розширення у ванільному Steam не працює в Бібліотеці Steam (`steamloopback.host`). Для повної підтримки Бібліотеки використовуйте плагін Millennium.*

#### 🧩 Спосіб 4: Опційний локальний міст LBK (лише для браузера й ванільного Steam)

**Кому потрібно:** тим, хто користується розширенням без Millennium і хоче бачити локальні переклади з `lbk.db` / Workshop та відкривати LBK Launcher у 1 клік зі сторінок Крамниці.

1. Встановіть [LBK Launcher](https://lbklauncher.com/setup) на ПК і відкрийте його один раз для синхронізації каталогу.
2. Встановіть Python 3 (на Windows із компонентом `py`, на macOS/Linux пакет `python3` із `sqlite3`).
3. Відкрийте налаштування розширення -> **Відображення** (з українською мовою та увімкненим LBK) або **Клієнт Steam і LBK** -> **Опційний локальний міст LBK**.
4. Завантажте й розпакуйте `lbk-setup.zip`, скопіюйте ID розширення:
   - **Windows:** запустіть `Install-LBK-Bridge.cmd` і вставте ID.
   - **macOS / Linux:** відкрийте термінал у розпакованій папці, виконайте `sh install.sh` і вставте ID.
5. Натисніть **Перевірити знову** та оновіть вкладки Steam.

<details>
<summary>Як видалити локальний міст LBK</summary>

- **Windows:** видаліть `%LOCALAPPDATA%\SteamLocalizationBadge\native` та ключ реєстру `HKCU\Software\Google\Chrome\NativeMessagingHosts\com.steam_localization_badge.lbk`.
- **macOS:** видаліть `~/Library/Application Support/SteamLocalizationBadge/native` та симлінки `com.steam_localization_badge.lbk.json` у `~/Library/Application Support/*/NativeMessagingHosts`.
- **Linux:** видаліть `~/.local/share/steam-localization-badge/native` та симлінки `com.steam_localization_badge.lbk.json` у `~/.config/*/NativeMessagingHosts`.

</details>

### ⚙️ Огляд налаштувань

- **Параметри веброзширення**: **Відображення** (вибір мови, бейджі сторінок і обкладинок, кут і стиль бейджа, джерела Kuli та LBK Launcher з підказкою встановлення), **Клієнт Steam і LBK** (варіанти для клієнта та майстер локального моста), **Інфо та підтримка** (ресурси спільнот, код на GitHub, добровільні донати).
- **Налаштування плагіна Millennium**: **Загальні** (мова, тип бейджа, перемикачі Бібліотеки/Крамниці, Kuli і LBK Launcher, статус встановлення та кнопка оновлення бази LBK), **Позиція** (кут на сторінці гри та на обкладинках), **Інфо** (Ko-fi, крипто, посилання на спільноти й GitHub).

### Встановлення перекладів спільноти

Переклади створюють незалежні автори, тому спосіб встановлення залежить від конкретної гри. Завжди перевіряйте сумісність із вашою версією гри й робіть резервні копії збережень.

- Для українських ігор із каталогу **LBK Launcher** натисніть на жовтий або зелений бейдж **LBK**, щоб переглянути команди, прогрес перекладу, наявність озвучки й відкрити гру в **LBK Launcher** в 1 клік.
- Для інших мов використовуйте портали у вкладці «Інфо» або на [Kuli.com.ua](https://kuli.com.ua/) (українська), [Graj Po Polsku](https://grajpopolsku.pl/) (польська), [Lokalizace.net](https://lokalizace.net/) і [PřekladyHer.eu](https://prekladyher.eu/) (чеська), [Sirius Çeviri](https://siriusceviri.com/) (турецька), [TraduSquare](https://tradusquare.es/) (іспанська), [Tribo Gamer](https://tribogamer.com/) (бразильська португальська), [schote.biz](https://www.schote.biz/) (німецька), [TraductionJeux.com](https://traductionjeux.com/) (французька), [RPG Italia](https://www.rpgitalia.net/) (італійська), [Magyarítások Portál](https://magyaritasok.hu/) (угорська) та [Việt Hóa Game](https://viethoagame.com/) (в'єтнамська).

### 🔒 Дані та приватність

Повна [політика приватності](PRIVACY.md).

До Steam Store API надсилаються лише AppID ігор. Якщо ввімкнено пошук спільноти, назви ігор можуть надсилатися до Kuli (українська) або до каталогу Zone of Games (російська). І плагін Millennium, і локальний міст LBK читають `lbk.db` та файли Workshop лише локально в режимі читання без жодного вивантаження на сервери.

### 🛠️ Збірка й тестування з вихідного коду

**Вимоги:** Node.js 20+, Python 3.11+ та за бажанням `luajit` для перевірки нативного SQLite FFI у Lua.

```bash
git clone https://github.com/yataktyni/steam-localization-badge.git
cd steam-localization-badge

# Тести JS і Python (включно з перевіркою LuaJIT FFI та нативного моста)
node --test tests/*.test.js
python3 -m unittest discover -s tests -p 'test_*.py'

# Збірка детермінованих релізних архівів у папку dist/
python3 dev/package.py
```

### 🔗 Підтримка та посилання

- ❤️ [Підтримати на Ko-fi](https://ko-fi.com/yataktyni/tip)
- 💚 [Підтримати криптовалютою через NOWPayments](https://nowpayments.io/donation/yataktyni)
- 🐦 [X (Twitter)](https://x.com/yataktyni)
- 📦 [Репозиторій на GitHub](https://github.com/yataktyni/steam-localization-badge)
- 🎮 [Плагін Decky для Steam Deck (`decky-lang-badge`)](https://github.com/yataktyni/decky-lang-badge)
- 🎈 [Kuli.com.ua](https://kuli.com.ua/) • 🧩 [LBK Launcher](https://lbklauncher.com/) ([GitHub](https://github.com/Vadko/lbk-launcher))

### ⚖️ Подяки та відмова від відповідальності

- **[LBK Launcher](https://lbklauncher.com/)** створений [Vadko](https://github.com/Vadko/lbk-launcher) та українською спільнотою локалізаторів за ліцензією **GNU GPL v3.0**. `Steam Localization Badge` створений Yataktyni та не афілійований із Valve, Steam, Kuli або LBK Launcher.
- Іконки прапорів узято з [flag-icons](https://github.com/lipis/flag-icons) за [ліцензією MIT](flags/LICENSE). Стороння ліцензія: [Ultimate Steam Enhancer](LICENSE-ultimate-steam-enhancer). Спільна логіка бейджів і перекладу досягнень походить із [decky-lang-badge](https://github.com/yataktyni/decky-lang-badge) за ліцензією GPL-3.0.

## 📊 Project statistics / Статистика проєкту

[![Release downloads / Завантаження релізів](https://img.shields.io/github/downloads/yataktyni/steam-localization-badge/total)](https://github.com/yataktyni/steam-localization-badge/releases)

[![Release download history / Історія завантажень](https://release-monitor.com/chart/yataktyni/steam-localization-badge.svg?range=month&theme=dark)](https://release-monitor.com/#/yataktyni/steam-localization-badge)

[![Star history / Історія зірок](https://repostars.dev/api/embed?repo=yataktyni/steam-localization-badge&theme=dark)](https://repostars.dev/?repos=yataktyni/steam-localization-badge&theme=dark)

---

## 📄 License

Copyright © 2025-2026 Yataktyni.

This project is licensed under the [GNU General Public License v3.0 (GPL-3.0)](LICENSE). Any forks or derivative works must preserve copyright notices and remain open source under GPL-3.0.
