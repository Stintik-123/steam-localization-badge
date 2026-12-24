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

## 🇷🇺 Русский

Расширение для Chromium и все-в-одном плагин для [**Millennium**](https://steambrew.app/) от [**Yataktyni**](https://x.com/yataktyni), который показывает значки локализации в **магазине Steam**, **корзине и бандлах**, **списке желаемого** и **сообществе Steam**, а через Millennium также на **обложках Библиотеки, страницах игр и в достижениях**. Поддерживает **30 языков Steam** с полным переводом интерфейса и интеграцией с сообществами локализаторов (**Kuli.com.ua** для украинского и **Zone of Games** для русского). Создан вместе с плагином [Decky Localization Badge](https://github.com/yataktyni/decky-lang-badge) для Steam Deck.

### ✨ Возможности

- **🌐 30 языков Steam + полный перевод интерфейса**: автоматическое определение языка браузера или Steam либо ручной выбор в настройках; все значки, модальные окна и настройки мгновенно переводятся.
- **🇷🇺 Русский язык свободно**: русский является обычным бесплатным целевым языком, а поиск переводов сообщества выполняется через каталог [Zone of Games](https://www.zoneofgames.ru/).
- **🖼️ Значки на карточках**: компактные значки со скруглением `6px` на карточках Магазина, в поиске и подсказках, в Списке желаемого, в Корзине и на обложках Бандлов.
- **🎮 Страницы игр и Сообщество**: понятный статус локализации (**Официальный**, **Установлено**, **Сообщество**, **Отсутствует**) рядом с названием игры в Магазине и центрах сообщества.
- **🧩 Нативный плагин Millennium**: в десктопном Steam значки Библиотеки, прогресс перекладов LBK (`✓`, `⬆`, `🎙`) и переводы достижений читаются локально через нативный SQLite без Python.
- **🌍 Порталы сообществ**: быстрые ссылки в настройках на порталы локализаций для выбранного языка.

### 🌐 Поддерживаемые языки (30)

🇺🇦 Украинский • 🇵🇱 Польский • 🇨🇿 Чешский • 🇹🇷 Турецкий • 🇧🇷 Португальский (Бразилия) • 🇵🇹 Португальский • 🇪🇸 Испанский • 🌎 Испанский (ЛатАм) • 🇩🇪 Немецкий • 🇫🇷 Французский • 🇮🇹 Итальянский • 🇯🇵 Японский • 🇰🇷 Корейский • 🇨🇳 Китайский (упрощенный) • 🇹🇼 Китайский (традиционный) • 🇳🇱 Нидерландский • 🇸🇪 Шведский • 🇩🇰 Датский • 🇫🇮 Финский • 🇳🇴 Норвежский • 🇭🇺 Венгерский • 🇷🇴 Румынский • 🇧🇬 Болгарский • 🇬🇷 Греческий • 🇸🇦 Арабский • 🇹🇭 Таиландский • 🇻🇳 Вьетнамский • 🇮🇩 Индонезийский • 🇬🇧 Английский • 🇷🇺 Русский

### 📥 Установка

Инструкции по установке см. в разделах на английском и украинском языке выше: [плагин Millennium](millennium-plugin/README.md), браузерное расширение (Chrome Web Store или ZIP) и ванильный клиент Steam.

### 🔒 Данные и приватность

Полная [политика приватности](PRIVACY.md). AppID игр запрашиваются из Steam Store API; названия игр могут отправляться в Kuli (украинский) или Zone of Games (русский). Локальный `lbk.db` и файлы Workshop читаются только на вашем ПК в режиме чтения.

---

## 📊 Project statistics / Статистика проєкту

[![Release downloads / Завантаження релізів](https://img.shields.io/github/downloads/yataktyni/steam-localization-badge/total)](https://github.com/yataktyni/steam-localization-badge/releases)

[![Release download history / Історія завантажень](https://release-monitor.com/chart/yataktyni/steam-localization-badge.svg?range=month&theme=dark)](https://release-monitor.com/#/yataktyni/steam-localization-badge)

[![Star history / Історія зірок](https://repostars.dev/api/embed?repo=yataktyni/steam-localization-badge&theme=dark)](https://repostars.dev/?repos=yataktyni/steam-localization-badge&theme=dark)

---

## 📄 License

Copyright © 2025-2026 Yataktyni.

This project is licensed under the [GNU General Public License v3.0 (GPL-3.0)](LICENSE). Any forks or derivative works must preserve copyright notices and remain open source under GPL-3.0.
