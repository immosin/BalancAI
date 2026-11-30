[English](README.md) · [Русский](README.ru.md)

<div align="center">
  <img src="docs/hero.png" width="900" alt="BalancAI">
</div>

<h1 align="center">BalancAI</h1>

<p align="center">
  AI API balance in the system tray — DeepSeek and Kimi.<br>
  A pixel number on the icon and a large plate next to the clock.
</p>

<p align="center">
  <img alt="Platform Windows and Linux" src="https://img.shields.io/badge/platform-Windows%20%7C%20Linux-0078D6?logo=linux&logoColor=white">
  <img alt="License MIT" src="https://img.shields.io/badge/license-MIT-2ea44f">
  <img alt="Qt 5.15" src="https://img.shields.io/badge/Qt-5.15-41CD52?logo=qt&logoColor=white">
  <img alt="Version 0.6.0" src="https://img.shields.io/badge/version-0.6.0-6e7781">
</p>

---

## Why

Your API balance only lives behind a login: to check what is left you open the dashboard, sign in and find the right page. When the money runs out, requests start failing — and you notice it from broken code, not from the invoice.

BalancAI keeps the balance in sight: a number in the tray and a large plate next to the clock. One glance tells you whether today's work fits.

## Features

- **Digits in the tray.** Pixel 3×5 digits: `44`, `2.2`, `1.5k`; a red `!` when the API is unreachable or the balance is gone.
- **Widget near the clock.** A plate with the mark, 24 px digits and the currency: draggable, remembers its position, toggled from the menu.
- **Multiple sources.** DeepSeek and Kimi (Moonshot); providers are described by `[providers.*]` sections, the active one is chosen in the settings.
- **Currency of your choice.** `auto`, CNY or USD — from the “Currency” menu or by clicking the plate (auto → CNY → USD).
- **Low balance notification.** The threshold is set per provider and per currency.
- **Settings on the fly.** Refresh interval, thresholds, currency and the active API live in `config.ini` and are re-read without a restart.
- **Windows and Linux.** WinHTTP on Windows, Qt Network elsewhere; data paths follow XDG.

<p align="center">
  <img src="docs/widget.png" alt="Widget near the clock" height="112">
  &nbsp;&nbsp;
  <img src="docs/notification.png" alt="Low balance notification" height="112">
</p>

## Install

**Windows.** Download the latest build from the [Releases](https://github.com/immosin/BalancAI/releases/latest) page:

| File | What it is |
| --- | --- |
| `BalancAISetup.exe` | installer, no administrator rights needed |
| `BalancAI-portable.zip` | portable build: unpack and run `BalancAI.exe` |

It installs to `%LOCALAPPDATA%\BalancAI`. Uninstall via Settings → Apps or `Uninstall.exe` in the install folder.

**Linux.** From source for now (AppImage and deb are planned):

```bash
sudo apt install -y build-essential qtbase5-dev qtbase5-dev-tools qt5-qmake
git clone https://github.com/immosin/BalancAI.git
cd BalancAI && qmake && make -j"$(nproc)"
./BalancAI
```

**Coming from DeepSeekTray.** Settings and the widget position migrate automatically: on first start BalancAI copies `config.ini` and `ui.ini` from the old folder (`%APPDATA%\DeepSeekTray` or `~/.config/deepseek-tray`).

## Usage

Right-click the icon to open the menu:

- **Refresh** — fetch the balance now;
- **Currency** — `auto`, `CNY` or `USD` for the icon, widget and notifications;
- **Open settings** — `config.ini` in Notepad;
- **Widget near the clock** — the plate with large digits; clicking it cycles the currency;
- **Dashboard** — usage and top-up for the active provider;
- **Quit**.

## Settings

The file opens from the menu and is re-read before every refresh — no restart needed. Windows: `%APPDATA%\BalancAI\config.ini`, Linux: `~/.config/balancai/config.ini`.

```ini
[settings]
refresh_minutes=5          ; refresh interval, minutes (1–1440)
low_balance_threshold=10   ; global notification threshold (0 disables)
currency=auto              ; auto, CNY or USD (auto: CNY, then USD)
provider=deepseek          ; id of the active source

[providers.deepseek]
type=deepseek
title=DeepSeek
url=https://api.deepseek.com/user/balance
console=https://platform.deepseek.com/usage
key=                       ; empty — taken from DEEPSEEK_API_KEY or the DSH profile
enabled=true

[providers.kimi]
type=moonshot
title=Kimi
url=https://api.moonshot.ai/v1/users/me/balance
console=https://platform.kimi.ai/console
key=                       ; empty — taken from MOONSHOT_API_KEY
enabled=false

; per-currency thresholds — one section per provider
[thresholds.deepseek]
CNY=10
USD=1

[thresholds.kimi]
USD=5
```

You can have as many providers as you like: add another `[providers.<id>]` section and point `provider=` at it. Supported types are `deepseek` and `moonshot` (also known as `kimi`).

The notification threshold is resolved in order: the currency key in `[thresholds.<id>]` → `default=` in the same section → the global `low_balance_threshold`. If a provider lists only some currencies, the rest are not watched; `0` disables notifications for that currency.

For Kimi the currency comes from the host: `api.moonshot.ai` is USD, `api.moonshot.cn` is CNY. Keys for the two platforms are independent, and a key from the other platform returns 401.

## Building

**Windows.** Requires Qt 5.15.2 (msvc2022), Visual Studio 2022 and Python 3.

```powershell
powershell -ExecutionPolicy Bypass -File scripts\build-and-deploy.ps1
```

| Script | What it does |
| --- | --- |
| `build-qmake.bat` | `qmake` + `nmake`, release build of the app |
| `scripts\build-and-deploy.ps1` | everything: app, `windeployqt`, installer and zip |
| `installer\build-installer.bat` | only `Uninstall.exe` and `BalancAISetup.exe` |
| `tests\run-tests.ps1` | checks against a local mock: DeepSeek and Kimi |

**Linux.** `qmake && make` from the repository root; dependencies are `qtbase5-dev` (Qt 5.15) and `build-essential`.

Headless checks: `BalancAI --check`, pick a provider with `--check --provider kimi`, render icons with `--render <dir>`.

## The mark

A pixel bonsai on a 16×16 grid: five colours, no anti-aliasing. Sources and generators live in `src/balancai.ico` and `docs/make_icons.py`; the tray digits use the same approach (3×5 font, 1 px outline).

## Layout

```text
src/main.cpp        app: tray, widget, pixel icon digits
src/provider.*      balance providers: DeepSeek and Moonshot, response parsing
src/settings.*      config.ini: parameters and the list of sources
src/http.*          WinHTTP on Windows, Qt Network elsewhere
src/appdirs.*       data paths: %APPDATA% or ~/.config, migration from the old name
installer/          Win32 installer and uninstaller
scripts/            build and packaging
tests/              mock API and checks
docs/               images, mark and mockup generators
```

## Roadmap

- [ ] Kimi Code CLI limits (window quotas) alongside the balance.
- [ ] Show USD and CNY at the same time — in the icon, widget and tooltip.
- [ ] AppImage and deb for Linux.
- [ ] More providers (OpenAI, Anthropic, etc.) behind the same interface.

## License

MIT — see [LICENSE](LICENSE).
