"""Hero и мок уведомления для README с новым именем и пиксельным знаком."""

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


def hero():
    W, H = 1280, 420
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, W - 1, H - 1), radius=28, fill=BG)

    logo = Image.open(os.path.join(DOCS, "logo-256.png")).resize((104, 104), Image.NEAREST)
    img.alpha_composite(logo, (64, 66))

    word = pixel_word("BALANCAI", 8, {"A": GREEN, "I": GREEN})
    img.alpha_composite(word, (190, 92))

    d.text((192, 186), "баланс AI-API в трее — DeepSeek и Kimi", font=FONT(21), fill=GRAY)

    x = 192
    for text in ("Qt 5.15", "WinHTTP / Qt Network", "Windows · Linux"):
        x += chip(d, x, 236, text) + 12

    card_x, card_y, card_w, card_h = 700, 54, 520, 312
    d.rounded_rectangle((card_x, card_y, card_x + card_w, card_y + card_h), radius=22, fill=CARD, outline=BORDER)

    widget = Image.open(os.path.join(DOCS, "widget.png"))
    widget = widget.resize((int(widget.width * 0.92), int(widget.height * 0.92)), Image.LANCZOS)
    img.alpha_composite(widget, (card_x + (card_w - widget.width) // 2, card_y + 44))

    icon = Image.open(os.path.join(DOCS, "icon-16.png")).resize((48, 48), Image.NEAREST)
    row_y = card_y + 226
    img.alpha_composite(icon, (card_x + 158, row_y))
    d.text((card_x + 220, row_y + 10), "иконка в трее", font=FONT(15), fill=GRAY)

    label = "виджет у часов"
    d.text((card_x + (card_w - d.textlength(label, font=FONT(13))) / 2, card_y + 288),
           label, font=FONT(13), fill=GRAY)

    img.save(os.path.join(DOCS, "hero.png"))
    print("hero ok")


def notification():
    W, H = 460, 128
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, W - 1, H - 1), radius=16, fill=(32, 32, 32, 255))

    icon = Image.open(os.path.join(DOCS, "icon-error-16.png")).resize((40, 40), Image.NEAREST)
    img.alpha_composite(icon, (18, 44))

    d.text((74, 16), "BalancAI", font=FONT(13), fill=GRAY)
    d.text((74, 38), "Низкий баланс", font=FONT_B(19), fill=WHITE)
    d.text((74, 70), "DeepSeek: 4.20 CNY (порог 10)", font=FONT(14), fill=(200, 205, 212, 255))

    d.line((432, 22, 446, 36), fill=GRAY, width=2)
    d.line((446, 22, 432, 36), fill=GRAY, width=2)

    img.save(os.path.join(DOCS, "notification.png"))
    print("notification ok")


if __name__ == "__main__":
    hero()
    notification()
