#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard (make.fun, free entry).

Pure-stdlib drawing: a cat caught on the keyboard, paw still on the keys,
wearing its most innocent denying face while the screen glows with the
gibberish it typed. Writes 1024x1024 PNG to $MAKEFUN_OUTPUT_DIR/entry.png.
"""
import math
import os
import struct
import zlib

W = H = 1024
buf = bytearray(W * H * 3)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        row = bytes(c) * (min(W, x1) - max(0, x0))
        i = (y * W + max(0, x0)) * 3
        buf[i:i + len(row)] = row


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = int(rx * math.sqrt(1 - t * t))
        rect(cx - dx, y, cx + dx, y + 1, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def thick_line(x0, y0, x1, y1, w, c):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        circle(int(x0 + (x1 - x0) * s / steps),
               int(y0 + (y1 - y0) * s / steps), w, c)


def triangle(x0, y0, x1, y1, x2, y2, c):
    for y in range(min(y0, y1, y2), max(y0, y1, y2) + 1):
        xs = []
        for (ax, ay), (bx, by) in [((x0, y0), (x1, y1)), ((x1, y1), (x2, y2)),
                                   ((x2, y2), (x0, y0))]:
            if ay != by and min(ay, by) <= y <= max(ay, by):
                xs.append(ax + (bx - ax) * (y - ay) / (by - ay))
        if len(xs) >= 2:
            rect(int(min(xs)), y, int(max(xs)) + 1, y + 1, c)


def draw():
    for y in range(H):                                   # dim room gradient
        t = y / H
        rect(0, y, W, y + 1, (int(38 + 30 * t), int(42 + 26 * t), int(72 + 34 * t)))
    # monitor with gibberish
    rect(120, 70, 904, 560, (25, 27, 38))
    rect(142, 92, 882, 520, (18, 60, 66))
    rect(142, 92, 882, 132, (30, 90, 96))
    circle(172, 112, 9, (255, 110, 110)); circle(204, 112, 9, (255, 205, 90))
    circle(236, 112, 9, (120, 230, 150))
    import random
    rng = random.Random(42)
    y = 165
    while y < 490:                                       # typed gibberish bars
        x = 175
        while x < rng.randint(480, 830):
            wlen = rng.randint(26, 95)
            rect(x, y, min(x + wlen, 855), y + 17, (150, 245, 225))
            x += wlen + 18
        y += 42
    rect(462, 560, 562, 640, (25, 27, 38))               # stand
    rect(372, 632, 652, 656, (25, 27, 38))
    rect(0, 820, W, H, (86, 62, 48))                     # desk
    rect(0, 820, W, 842, (112, 84, 62))
    # keyboard
    rect(190, 838, 834, 985, (40, 42, 56))
    for r in range(4):
        for col in range(13):
            kx, ky = 212 + col * 47, 856 + r * 32
            rect(kx, ky, kx + 38, ky + 24, (88, 94, 115))
    rect(360, 952, 664, 976, (88, 94, 115))              # spacebar
    # spilled coffee mug
    ellipse(905, 905, 78, 20, (120, 78, 50))
    rect(862, 845, 948, 905, (235, 120, 90))
    ellipse(905, 848, 43, 12, (90, 55, 35))

    # ---- cat: big innocent close-up ----
    fur, fur_d, cream = (245, 166, 80), (214, 128, 52), (255, 238, 214)
    ellipse(512, 1010, 300, 120, fur)                    # body behind keyboard
    triangle(300, 470, 345, 250, 470, 400, fur)          # ears
    triangle(724, 470, 679, 250, 554, 400, fur)
    triangle(335, 435, 360, 320, 435, 395, (255, 180, 180))
    triangle(689, 435, 664, 320, 589, 395, (255, 180, 180))
    ellipse(512, 590, 265, 225, fur)                     # head
    ellipse(512, 700, 150, 105, cream)                   # muzzle
    for sx in (430, 512, 594):                           # forehead stripes
        thick_line(sx, 385, sx + (sx - 512) // 6, 455, 13, fur_d)
    # huge innocent eyes, looking up-left (who, me?)
    circle(415, 565, 58, (255, 255, 255)); circle(609, 565, 58, (255, 255, 255))
    circle(398, 548, 34, (40, 90, 60)); circle(592, 548, 34, (40, 90, 60))
    circle(398, 548, 17, (15, 15, 20)); circle(592, 548, 17, (15, 15, 20))
    circle(388, 535, 10, (255, 255, 255)); circle(582, 535, 10, (255, 255, 255))
    thick_line(352, 478, 448, 462, 10, fur_d)            # raised brows
    thick_line(576, 462, 672, 478, 10, fur_d)
    triangle(488, 648, 536, 648, 512, 678, (240, 120, 140))   # nose
    circle(512, 706, 16, (120, 70, 60))                  # tiny "o" mouth of denial
    circle(512, 706, 8, (70, 40, 38))
    for sgn in (-1, 1):                                  # whiskers
        for dy in (-18, 4, 26):
            thick_line(512 + sgn * 120, 672 + dy // 2,
                       512 + sgn * 300, 660 + dy, 4, (255, 250, 240))
    circle(345, 660, 30, (255, 170, 150)); circle(679, 660, 30, (255, 170, 150))
    # paw planted guiltily on the keys
    thick_line(640, 830, 690, 905, 42, fur)
    ellipse(700, 918, 72, 42, fur)
    for tx in (655, 692, 729, 762):
        circle(tx, 945, 17, cream)
    # other paw raised in a shrug
    thick_line(385, 835, 300, 760, 40, fur)
    ellipse(288, 745, 58, 44, fur)
    for tx in (252, 282, 312):
        circle(tx, 712, 15, cream)


def png_bytes():
    raw = b"".join(b"\x00" + bytes(buf[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def main():
    draw()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as fh:
        fh.write(png_bytes())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
