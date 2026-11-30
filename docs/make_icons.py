"""Пиксельный знак BalancAI: PNG для документации и .ico для exe/установщика."""

import os
import struct

from PIL import Image

DOCS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(DOCS)
SRC = os.path.join(ROOT, "src")

GREEN = (63, 185, 80, 255)
GREEN_D = (35, 122, 52, 255)
POT = (176, 106, 59, 255)
POT_D = (120, 70, 36, 255)
TRUNK = (139, 94, 52, 255)


def new_grid(size=16):
    return Image.new("RGBA", (size, size), (0, 0, 0, 0))


def rect(img, x0, y0, x1, y1, color):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if 0 <= x < img.width and 0 <= y < img.height:
                img.putpixel((x, y), color)


def bonsai():
    img = new_grid()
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
    rect(img, 3, 11, 12, 11, POT)
    rect(img, 4, 12, 11, 12, POT)
    rect(img, 5, 13, 10, 13, POT_D)
    return img


def scaled(img, factor):
    return img.resize((img.width * factor, img.height * factor), Image.NEAREST)


def build_ico(base, sizes, path):
    """Собирает .ico из PNG-кадров без сглаживания."""
    frames = []
    for size in sizes:
        factor = size // 16
        frame = scaled(base, factor) if factor >= 1 else base.resize((size, size), Image.NEAREST)
        frames.append((size, frame))

    payloads = []
    for size, frame in frames:
        tmp = os.path.join(DOCS, "_ico_tmp.png")
        frame.save(tmp, format="PNG")
        with open(tmp, "rb") as f:
            payloads.append(f.read())
        os.remove(tmp)

    header = struct.pack("<HHH", 0, 1, len(frames))
    offset = 6 + 16 * len(frames)
    entries = b""
    for (size, _), data in zip(frames, payloads):
        entries += struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
    with open(path, "wb") as f:
        f.write(header + entries + b"".join(payloads))


def main():
    art = bonsai()
    for size in (16, 32, 48, 64, 128, 256):
        scaled(art, size // 16).save(os.path.join(DOCS, "logo-%d.png" % size))
    scaled(art, 4).save(os.path.join(SRC, "balancai-64.png"))
    build_ico(art, (16, 32, 48, 64, 128, 256), os.path.join(SRC, "balancai.ico"))
    print("icons written")


if __name__ == "__main__":
    main()
