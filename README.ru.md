[English](README.md) · [Русский](README.ru.md)

<div align="center">
  <img src="docs/hero.ru.png" width="900" alt="BalancAI">
</div>

<h1 align="center">BalancAI</h1>

<p align="center">
  Баланс AI-API в системном трее — DeepSeek и Kimi.<br>
  Пиксельная цифра на иконке и крупная плашка рядом с часами.
</p>

<p align="center">
  <img alt="Platform Windows and Linux" src="https://img.shields.io/badge/platform-Windows%20%7C%20Linux-0078D6?logo=linux&logoColor=white">
  <img alt="License MIT" src="https://img.shields.io/badge/license-MIT-2ea44f">
  <img alt="Qt 5.15" src="https://img.shields.io/badge/Qt-5.15-41CD52?logo=qt&logoColor=white">
  <img alt="Version 0.6.0" src="https://img.shields.io/badge/version-0.6.0-6e7781">
</p>

---

## Зачем это нужно

Баланс API виден только в личном кабинете: чтобы проверить остаток, нужно открыть сайт, войти и найти нужную страницу. Когда деньги заканчиваются, запросы начинают падать с ошибкой — и это замечаешь уже по сломанному коду, а не по счёту.

BalancAI держит остаток на виду: цифра в трее и крупная плашка рядом с часами. Один взгляд — и понятно, хватит ли баланса на сегодняшнюю работу.

## Возможности

- **Цифры в трее.** Пиксельные цифры 3×5: `44`, `2.2`, `1.5k`; красная `!` — если API недоступен или баланс исчерпан.
- **Виджет у часов.** Плашка с знаком, цифрами 24 px и подписью валюты: перетаскивается, позиция запоминается, включается галочкой в меню.
- **Несколько источников.** DeepSeek и Kimi (Moonshot); провайдеры описываются секциями `[providers.*]`, активный выбирается в настройках.
- **Валюта на выбор.** `auto`, CNY или USD — в меню «Валюта» или кликом по плашке (auto → CNY → USD).
- **Уведомление о низком балансе.** Порог — свой для каждого провайдера и валюты.
- **Настройки на ходу.** Частота опроса, пороги, валюта и активный API — в `config.ini`, перечитывается без перезапуска.
- **Windows и Linux.** На Windows — WinHTTP, на Linux — Qt Network; пути данных по XDG.

<p align="center">
  <img src="docs/widget.png" alt="Виджет у часов" height="112">
  &nbsp;&nbsp;
  <img src="docs/notification.ru.png" alt="Уведомление о низком балансе" height="112">
</p>

## Установка

**Windows.** Скачайте последнюю сборку со страницы [Releases](https://github.com/immosin/BalancAI/releases/latest):

| Файл | Что это |
| --- | --- |
| `BalancAISetup.exe` | установщик, права администратора не нужны |
| `BalancAI-portable.zip` | портативная сборка: распаковать и запустить `BalancAI.exe` |

Программа ставится в `%LOCALAPPDATA%\BalancAI`. Удаление — «Параметры → Приложения» или `Uninstall.exe` в папке установки.

**Linux.** Пока из исходников (AppImage и deb — в планах):

```bash
sudo apt install -y build-essential qtbase5-dev qtbase5-dev-tools qt5-qmake
git clone https://github.com/immosin/BalancAI.git
cd BalancAI && qmake && make -j"$(nproc)"
./BalancAI
```

**Переход с DeepSeekTray.** Настройки и позиция виджета переносятся автоматически: при первом запуске BalancAI копирует `config.ini` и `ui.ini` из старого каталога (`%APPDATA%\DeepSeekTray` или `~/.config/deepseek-tray`).

## Использование

Правый клик по иконке — меню:

- **Обновить** — запросить баланс сейчас;
- **Валюта** — `auto`, `CNY` или `USD` для иконки, виджета и уведомлений;
- **Открыть настройки** — `config.ini` в блокноте;
- **Виджет у часов** — плашка с крупными цифрами; клик по ней переключает валюту;
- **Личный кабинет** — расход и пополнение у активного провайдера;
- **Выход**.

## Настройки

Файл открывается из меню и перечитывается перед каждым обновлением — перезапуск не нужен. Windows: `%APPDATA%\BalancAI\config.ini`, Linux: `~/.config/balancai/config.ini`.

```ini
[settings]
refresh_minutes=5          ; период опроса, минуты (1–1440)
low_balance_threshold=10   ; общий порог уведомления (0 — выключить)
currency=auto              ; auto, CNY или USD (auto: CNY, затем USD)
provider=deepseek          ; id активного источника

[providers.deepseek]
type=deepseek
title=DeepSeek
url=https://api.deepseek.com/user/balance
console=https://platform.deepseek.com/usage
key=                       ; пусто — ключ возьмётся из DEEPSEEK_API_KEY или профиля DSH
enabled=true

[providers.kimi]
type=moonshot
title=Kimi
url=https://api.moonshot.ai/v1/users/me/balance
console=https://platform.kimi.ai/console
key=                       ; пусто — ключ возьмётся из MOONSHOT_API_KEY
enabled=false

; свои пороги по валютам — для каждого провайдера отдельная секция
[thresholds.deepseek]
CNY=10
USD=1

[thresholds.kimi]
USD=5
```

Провайдеров может быть несколько: добавьте ещё одну секцию `[providers.<id>]` и укажите её id в `provider=`. Поддержаны типы `deepseek` и `moonshot` (он же `kimi`).

Порог уведомления ищется по цепочке: ключ валюты в `[thresholds.<id>]` → `default=` в той же секции → общий `low_balance_threshold`. Если у провайдера заданы только отдельные валюты, остальные не контролируются; `0` отключает уведомления для этой валюты.

Для Kimi валюта определяется хостом: `api.moonshot.ai` — доллары, `api.moonshot.cn` — юани. Ключи этих платформ независимы, чужой ключ вернёт 401.

## Сборка

**Windows.** Нужны Qt 5.15.2 (msvc2022), Visual Studio 2022 и Python 3.

```powershell
powershell -ExecutionPolicy Bypass -File scripts\build-and-deploy.ps1
```

| Скрипт | Что делает |
| --- | --- |
| `build-qmake.bat` | `qmake` + `nmake`, релизная сборка приложения |
| `scripts\build-and-deploy.ps1` | всё сразу: приложение, `windeployqt`, установщик и zip |
| `installer\build-installer.bat` | только `Uninstall.exe` и `BalancAISetup.exe` |
| `tests\run-tests.ps1` | проверки на локальном mock: DeepSeek и Kimi |

**Linux.** `qmake && make` из корня репозитория; зависимость — `qtbase5-dev` (Qt 5.15) и `build-essential`.

Проверка без трея: `BalancAI --check`, выбор источника: `--check --provider kimi`, отрисовка: `--render <папка>`.

## Знак

Пиксельный бансай 16×16: сетка, пять цветов, без сглаживания. Исходники и генераторы — `src/balancai.ico`, `docs/make_icons.py`; цифры в трее собраны тем же приёмом (шрифт 3×5, обводка 1 px).

## Структура

```text
src/main.cpp        приложение: трей, виджет, пиксельные цифры иконки
src/provider.*      провайдеры баланса: DeepSeek и Moonshot, разбор ответов
src/settings.*      config.ini: параметры и список источников
src/http.*          WinHTTP на Windows, Qt Network на остальных платформах
src/appdirs.*       пути данных: %APPDATA% или ~/.config, миграция со старого имени
installer/          установщик и деинсталлятор на Win32
scripts/            сборка и упаковка
tests/              mock API и проверки
docs/               изображения, генераторы знака и мокапов
```

## Планы

- [ ] Лимиты Kimi Code CLI (квоты окна) в дополнение к балансу.
- [ ] Показывать доллары и юани одновременно — в иконке, виджете и тултипе.
- [ ] AppImage и deb для Linux.
- [ ] Другие провайдеры (OpenAI, Anthropic и т. п.) в том же интерфейсе.

## Лицензия

MIT — см. [LICENSE](LICENSE).
