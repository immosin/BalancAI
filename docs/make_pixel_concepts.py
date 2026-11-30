"""Пиксель-арт концепты для BalancAI: логотипы и варианты иконки в трее."""

from PIL import Image, ImageDraw, ImageFont

OUT = r"D:\solutions\DeepSeekHomeQuestion\deepseek-tray\docs\pixel-concepts.png"

BG = (13, 17, 23, 255)
CARD = (22, 27, 34, 255)
BORDER = (48, 54, 61, 255)
WHITE = (240, 246, 252, 255)
GRAY = (139, 148, 158, 255)

GREEN = (63, 185, 80, 255)
GREEN_D = (35, 122, 52, 255)
GOLD = (227, 179, 65, 255)
GOLD_D = (160, 120, 30, 255)
POT = (176, 106, 59, 255)
POT_D = (120, 70, 36, 255)
TRUNK = (139, 94, 52, 255)

FONT = lambda size: ImageFont.truetype("C:\\Windows\\Fonts\\segoeui.ttf", size)
FONT_B = lambda size: ImageFont.truetype("C:\\Windows\\Fonts\\segoeuib.ttf", size)

# 5×7 для wordmark
GLYPHS = {
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "A": ["00100", "01010", "10001", "11111", "10001", "10001", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
}

# 3×5 для иконок трея
SMALL = {
    "4": ["101", "101", "111", "001", "001"],
    "0": ["111", "101", "101", "101", "111"],
}


def new_grid(size=16):
    return Image.new("RGBA", (size, size), (0, 0, 0, 0))


def px(img, x, y, color):
    if 0 <= x < img.width and 0 <= y < img.height:
        img.putpixel((x, y), color)


def rect(img, x0, y0, x1, y1, color):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            px(img, x, y, color)


def pot(img, y_top=11, x0=3, x1=12):
    rect(img, x0, y_top, x1, y_top, POT)
    rect(img, x0 + 1, y_top + 1, x1 - 1, y_top + 1, POT)
    rect(img, x0 + 2, y_top + 2, x1 - 2, y_top + 2, POT_D)


def bonsai(size=16):
    img = new_grid(size)
    rect(img, 6, 2, 9, 3, GREEN)
    rect(img, 4, 3, 5, 4, GREEN)
    rect(img, 10, 3, 11, 4, GREEN)
    rect(img, 3, 5, 6, 6, GREEN)
    rect(img, 9, 5, 12, 6, GREEN)
    rect(img, 5, 4, 6, 4, GREEN_D)
    rect(img, 8, 6, 11, 6, GREEN_D)
    rect(img, 7, 7, 8, 10, TRUNK)
    rect(img, 6, 8, 6, 9, TRUNK)
    rect(img, 9, 8, 10, 8, TRUNK)
    pot(img)
    return img


def coin_sprout(size=16):
    img = new_grid(size)
    for y in range(size):
        for x in range(size):
            dx = x - 7.5
            dy = y - 10
            if dx * dx + dy * dy <= 20:
                px(img, x, y, GOLD)
            elif dx * dx + dy * dy <= 27:
                px(img, x, y, GOLD_D)
    rect(img, 7, 4, 8, 6, TRUNK)
    rect(img, 5, 3, 6, 4, GREEN)
    rect(img, 9, 2, 10, 3, GREEN)
    return img


def b_monogram(size=16):
    img = new_grid(size)
    for row, bits in enumerate(GLYPHS["B"]):
        for col, bit in enumerate(bits):
            if bit == "1":
                px(img, 5 + col, 4 + row, GREEN)
    rect(img, 9, 2, 10, 2, GOLD)
    rect(img, 10, 3, 11, 3, GOLD)
    return img


def chart_bonsai(size=16):
    img = new_grid(size)
    rect(img, 3, 6, 6, 10, GREEN)
    rect(img, 7, 3, 10, 10, GREEN)
    rect(img, 11, 5, 13, 10, GREEN)
    rect(img, 3, 9, 13, 10, GREEN_D)
    rect(img, 7, 11, 8, 12, TRUNK)
    pot(img, y_top=12)
    return img


def small_digits(text, scale=1):
    widths = sum(len(SMALL[c][0]) + 1 for c in text) - 1
    img = Image.new("RGBA", (widths * scale, 5 * scale), (0, 0, 0, 0))
    x = 0
    for ch in text:
        for row, bits in enumerate(SMALL[ch]):
            for col, bit in enumerate(bits):
                if bit == "1":
                    rect(img, (x + col) * scale, row * scale,
                         (x + col) * scale + scale - 1, row * scale + scale - 1, WHITE)
        x += len(SMALL[ch][0]) + 1
    return img


def tray_digits(text):
    img = new_grid(16)
    d = small_digits(text, scale=2)
    img.alpha_composite(d, ((16 - d.width) // 2, (16 - d.height) // 2))
    return img


def tray_number_in_pot(text):
    img = new_grid(16)
    d = small_digits(text, scale=2)
    img.alpha_composite(d, ((16 - d.width) // 2, 2))
    pot(img, y_top=13, x0=2, x1=13)
    rect(img, 5, 10, 5, 11, GREEN)
    rect(img, 10, 10, 10, 11, GREEN)
    return img


def tray_logo_plus_digits(text):
    img = new_grid(16)
    logo = bonsai().resize((10, 10), Image.NEAREST)
    img.alpha_composite(logo, (0, 3))
    d = small_digits(text[0], scale=1)
    img.alpha_composite(d, (11, 5))
    return img


def tray_badge(text):
    img = bonsai()
    for y in range(9, 16):
        for x in range(9, 16):
            dx = x - 12.5
            dy = y - 12.5
            if dx * dx + dy * dy <= 7:
                px(img, x, y, GOLD_D)
            elif dx * dx + dy * dy <= 10:
                px(img, x, y, GOLD)
    d = small_digits(text[0], scale=1)
    img.alpha_composite(d, (11, 11))
    return img


def scale(img, factor):
    return img.resize((img.width * factor, img.height * factor), Image.NEAREST)


def main():
    W, H = 1240, 820
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, W - 1, H - 1), radius=26, fill=BG)

    d.text((48, 34), "BalancAI", font=FONT_B(34), fill=WHITE)
    d.text((50, 78), "пиксель-арт: сетка 16×16, 4–5 цветов, без сглаживания", font=FONT(14), fill=GRAY)

    logos = [
        ("A. Бансай в горшке", bonsai()),
        ("B. Монета с ростком", coin_sprout()),
        ("C. Монограмма B", b_monogram()),
        ("D. Дерево-график", chart_bonsai()),
    ]
    x = 48
    for title, art in logos:
        d.rounded_rectangle((x - 10, 118, x + 180, 336), radius=16, fill=CARD, outline=BORDER)
        img.alpha_composite(scale(art, 8), (x + 16, 134))
        small = art.resize((16, 16), Image.NEAREST)
        img.alpha_composite(small, (x + 148, 296))
        d.rectangle((x + 147, 295, x + 165, 313), outline=BORDER)
        d.text((x + 2, 306), title, font=FONT(12), fill=WHITE)
        x += 196

    d.text((48, 366), "В трее рядом с балансом", font=FONT_B(20), fill=WHITE)
    d.text((50, 396), "16×16 — это 256 пикселей на всё, поэтому вариантов немного", font=FONT(12), fill=GRAY)

    variants = [
        ("1. Только цифры", "цифры 3×5, читаются", tray_digits("44")),
        ("2. Логотип + цифры", "логотип 10 px, цифра 3 px — мелко", tray_logo_plus_digits("44")),
        ("3. Число в горшке", "логотип и баланс в одном", tray_number_in_pot("44")),
        ("4. Только логотип", "баланс — в тултипе и виджете", bonsai()),
    ]
    x = 48
    for title, note, art in variants:
        d.rounded_rectangle((x - 10, 430, x + 280, 650), radius=16, fill=CARD, outline=BORDER)
        img.alpha_composite(scale(art, 7), (x + 16, 446))
        d.text((x + 2, 570), title, font=FONT(14), fill=WHITE)
        d.text((x + 2, 592), note, font=FONT(11), fill=GRAY)
        x += 296

    d.text((48, 686), "Wordmark: пиксельный шрифт 5×7, «AI» зелёным", font=FONT_B(16), fill=WHITE)

    word = Image.new("RGBA", (90, 9), (0, 0, 0, 0))
    wx = 0
    for ch in "BALANC":
        bits = GLYPHS[ch]
        for row, line in enumerate(bits):
            for col, bit in enumerate(line):
                if bit == "1":
                    word.putpixel((wx + col, row + 1), WHITE)
        wx += len(bits[0]) + 1
    for ch in "AI":
        bits = GLYPHS[ch]
        for row, line in enumerate(bits):
            for col, bit in enumerate(line):
                if bit == "1":
                    word.putpixel((wx + col, row + 1), GREEN)
        wx += len(bits[0]) + 1

    img.alpha_composite(word.crop((0, 0, wx, 9)).resize((wx * 6, 54), Image.NEAREST), (48, 716))
    img.save(OUT)
    print("saved", OUT)


if __name__ == "__main__":
    main()
