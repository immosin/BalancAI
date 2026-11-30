"""Hero и мок уведомления для README: английская и русская версии."""

import os

from PIL import Image, ImageDraw, ImageFont

DOCS = os.path.dirname(os.path.abspath(__file__))

BG = (13, 17, 23, 255)
CARD = (22, 27, 34, 255)
BORDER = (48, 54, 61, 255)
WHITE = (240, 246, 252, 255)
GRAY = (139, 148, 158, 255)
GREEN = (63, 185, 80, 255)

FONT = lambda s: ImageFont.truetype("C:\\Windows\\Fonts\\segoeui.ttf", s)
FONT_B = lambda s: ImageFont.truetype("C:\\Windows\\Fonts\\segoeuib.ttf", s)

GLYPHS = {
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "A": ["00100", "01010", "10001", "11111", "10001", "10001", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
}

TEXT = {
    "en": {
        "hero": "hero.png",
        "notification": "notification.png",
        "tagline": "AI API balance in the tray — DeepSeek and Kimi",
        "tray_icon": "tray icon",
        "widget": "widget near the clock",
        "low": "Low balance",
        "body": "DeepSeek: 4.20 CNY (threshold 10)",
    },
    "ru": {
        "hero": "hero.ru.png",
        "notification": "notification.ru.png",
        "tagline": "баланс AI-API в трее — DeepSeek и Kimi",
        "tray_icon": "иконка в трее",
        "widget": "виджет у часов",
        "low": "Низкий баланс",
        "body": "DeepSeek: 4.20 CNY (порог 10)",
    },
}


def pixel_word(text, scale, colors):
    cols = sum(len(GLYPHS[c][0]) + 1 for c in text) - 1
    img = Image.new("RGBA", (cols, 8), (0, 0, 0, 0))
    x = 0
    for ch in text:
        bits = GLYPHS[ch]
        color = colors.get(ch, WHITE)
        for row, line in enumerate(bits):
            for col, bit in enumerate(line):
                if bit == "1":
                    img.putpixel((x + col, row + 1), color)
        x += len(bits[0]) + 1
    return img.resize((img.width * scale, img.height * scale), Image.NEAREST)


def chip(draw, x, y, text, size=15):
    font = FONT(size)
    width = draw.textlength(text, font=font) + 28
    draw.rounded_rectangle((x, y, x + width, y + 34), radius=17, outline=BORDER, width=1)
    draw.text((x + 14, y + 8), text, font=font, fill=GRAY)
    return width


def hero(lang):
    text = TEXT[lang]
    W, H = 1280, 420
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, W - 1, H - 1), radius=28, fill=BG)

    logo = Image.open(os.path.join(DOCS, "logo-256.png")).resize((104, 104), Image.NEAREST)
    img.alpha_composite(logo, (64, 66))

    word = pixel_word("BALANCAI", 8, {"A": GREEN, "I": GREEN})
    img.alpha_composite(word, (190, 92))

    d.text((192, 186), text["tagline"], font=FONT(21), fill=GRAY)

    x = 192
    for label in ("Qt 5.15", "WinHTTP / Qt Network", "Windows · Linux"):
        x += chip(d, x, 236, label) + 12

    card_x, card_y, card_w, card_h = 700, 54, 520, 312
    d.rounded_rectangle((card_x, card_y, card_x + card_w, card_y + card_h), radius=22, fill=CARD, outline=BORDER)

    widget = Image.open(os.path.join(DOCS, "widget.png"))
    widget = widget.resize((int(widget.width * 0.92), int(widget.height * 0.92)), Image.LANCZOS)
    img.alpha_composite(widget, (card_x + (card_w - widget.width) // 2, card_y + 44))

    icon = Image.open(os.path.join(DOCS, "icon-16.png")).resize((48, 48), Image.NEAREST)
    row_y = card_y + 226
    img.alpha_composite(icon, (card_x + 120, row_y))
    d.text((card_x + 182, row_y + 10), text["tray_icon"], font=FONT(15), fill=GRAY)

    label = text["widget"]
    d.text((card_x + (card_w - d.textlength(label, font=FONT(13))) / 2, card_y + 288),
           label, font=FONT(13), fill=GRAY)

    img.save(os.path.join(DOCS, text["hero"]))
    print("hero", lang, "ok")


def notification(lang):
    text = TEXT[lang]
    W, H = 460, 128
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, W - 1, H - 1), radius=16, fill=(32, 32, 32, 255))

    icon = Image.open(os.path.join(DOCS, "icon-error-16.png")).resize((40, 40), Image.NEAREST)
    img.alpha_composite(icon, (18, 44))

    d.text((74, 16), "BalancAI", font=FONT(13), fill=GRAY)
    d.text((74, 38), text["low"], font=FONT_B(19), fill=WHITE)
    d.text((74, 70), text["body"], font=FONT(14), fill=(200, 205, 212, 255))

    d.line((432, 22, 446, 36), fill=GRAY, width=2)
    d.line((446, 22, 432, 36), fill=GRAY, width=2)

    img.save(os.path.join(DOCS, text["notification"]))
    print("notification", lang, "ok")



def social():
    W, H = 1280, 640
    img = Image.new("RGBA", (W, H), BG)
    d = ImageDraw.Draw(img)

    logo = Image.open(os.path.join(DOCS, "logo-256.png")).resize((170, 170), Image.NEAREST)
    img.alpha_composite(logo, (110, 120))

    word = pixel_word("BALANCAI", 10, {"A": GREEN, "I": GREEN})
    img.alpha_composite(word, (300, 140))

    d.text((304, 250), "AI API balance in the tray", font=FONT(28), fill=GRAY)
    d.text((304, 292), "DeepSeek and Kimi", font=FONT(28), fill=GRAY)

    x = 304
    for label in ("Qt 5.15", "Windows · Linux", "MIT"):
        x += chip(d, x, 360, label, 17) + 14

    card_x, card_y, card_w, card_h = 740, 270, 460, 310
    d.rounded_rectangle((card_x, card_y, card_x + card_w, card_y + card_h), radius=22, fill=CARD, outline=BORDER)

    widget = Image.open(os.path.join(DOCS, "widget.png"))
    widget = widget.resize((int(widget.width * 0.85), int(widget.height * 0.85)), Image.LANCZOS)
    img.alpha_composite(widget, (card_x + (card_w - widget.width) // 2, card_y + 34))

    icon = Image.open(os.path.join(DOCS, "icon-16.png")).resize((44, 44), Image.NEAREST)
    img.alpha_composite(icon, (card_x + 144, card_y + 218))
    d.text((card_x + 200, card_y + 228), "tray icon", font=FONT(15), fill=GRAY)

    img.save(os.path.join(DOCS, "social-preview.png"))
    print("social ok")
if __name__ == "__main__":
    for language in ("en", "ru"):
        hero(language)
        notification(language)
    social()
