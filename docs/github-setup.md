# Настройка репозитория на GitHub

Куда что вставить. Английский — основной, русский — запасной вариант для тех же полей.

## About (главная страница → блок About → карандаш)

**Description (EN)**

```
AI API balance in the system tray — DeepSeek and Kimi. Windows and Linux, Qt 5.15.
```

**Description (RU)**

```
Баланс AI-API в системном трее — DeepSeek и Kimi. Windows и Linux, Qt 5.15.
```

**Website**

```
https://github.com/immosin/BalancAI/releases/latest
```

**Topics** (вставлять через запятую или Enter)

```
balancai, deepseek, kimi, moonshot, tray, balance, api, qt, windows, linux
```

## Social preview

Settings → General → Social preview → загрузить `docs/social-preview.png` (1280×640).

## Settings → General

| Поле | Значение |
| --- | --- |
| Default branch | `master` |
| Issues | включены |
| Discussions | включены (место для вопросов) |
| Wiki | выключен |
| Projects | выключен |
| Sponsorship | выключен |

## Security

Settings → Code security: включить **Private vulnerability reporting** и **Dependabot alerts**.

## Release v0.6.0 (Releases → Draft a new release)

**Tag:** `v0.6.0` (уже существует)
**Target:** `master`

**Title (EN)**

```
BalancAI 0.6.0 — pixel mark and pixel tray digits
```

**Body (EN)**

```
First release under the BalancAI name.

- Pixel bonsai mark: 16–256 px icons and .ico for the app and the installer
- Tray: pixel 3×5 digits with a 1 px outline, red “!” on errors
- Widget near the clock with the mark and large digits
- Currency: auto / CNY / USD — the “Currency” menu or a click on the plate
- Kimi (Moonshot) balance, currency by host (.ai — USD, .cn — CNY)
- Linux: qmake build, XDG paths, Qt Network transport
- Settings migrate from DeepSeekTray automatically

Windows: run BalancAISetup.exe or unpack the portable zip.
Linux: qmake && make, see README.
```

**Title (RU)**

```
BalancAI 0.6.0 — пиксельный знак и цифры в трее
```

**Body (RU)**

```
Первый релиз под именем BalancAI.

- Пиксельный знак-бансай: иконки 16–256 px и .ico для приложения и установщика
- Трей: пиксельные цифры 3×5 с обводкой 1 px, красный «!» при ошибке
- Виджет у часов со знаком и крупными цифрами
- Валюта: auto / CNY / USD — меню «Валюта» или клик по плашке
- Kimi (Moonshot): баланс, валюта по хосту (.ai — USD, .cn — CNY)
- Linux: сборка qmake, XDG-пути, транспорт Qt Network
- Настройки переезжают из DeepSeekTray автоматически

Windows: запустить BalancAISetup.exe или распаковать портативный zip.
Linux: qmake && make, подробности в README.
```

**Assets**

```
dist/BalancAISetup.exe
dist/BalancAI-portable.zip
```

## Проверка после публикации

- Старый адрес `github.com/immosin/deepseek-tray` редиректит на `BalancAI`.
- В About видны описание и топики.
- В релизе `v0.6.0` два файла, у установщика в свойствах «BalancAI 0.6.0».
- README открывается на английском, переключатель «Русский» ведёт на `README.ru.md`.
