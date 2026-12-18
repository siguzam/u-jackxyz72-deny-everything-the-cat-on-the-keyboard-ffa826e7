import os, struct, zlib

W = H = 1024
px = bytearray(W * H * 3)

def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    x0, x1 = max(0, x0), min(W - 1, x1)
    row = bytes(c) * max(0, x1 - x0 + 1)
    for y in range(max(0, y0), min(H - 1, y1) + 1):
        i = (y * W + x0) * 3
        px[i:i+len(row)] = row

def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        t = (y - cy) / ry
        dx = int(rx * (1 - t * t) ** 0.5) if abs(t) <= 1 else 0
        rect(cx - dx, y, cx + dx, y, c)

def poly(pts, c):
    ys = [p[1] for p in pts]
    for y in range(min(ys), max(ys) + 1):
        xs = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(int(x0 + (y - y0) * (x1 - x0) / (y1 - y0)))
        if len(xs) >= 2:
            rect(min(xs), y, max(xs), y, c)

def line(x0, y0, x1, y1, c, w=6):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        ellipse(int(x0 + (x1 - x0) * s / steps),
                int(y0 + (y1 - y0) * s / steps), w, w, c)

FONT = {
 'A':"01110 10001 10001 11111 10001 10001 10001",'B':"11110 10001 10001 11110 10001 10001 11110",
 'C':"01110 10001 10000 10000 10000 10001 01110",'D':"11100 10010 10001 10001 10001 10010 11100",
 'E':"11111 10000 10000 11110 10000 10000 11111",'F':"11111 10000 10000 11110 10000 10000 10000",
 'G':"01110 10001 10000 10111 10001 10001 01111",'H':"10001 10001 10001 11111 10001 10001 10001",
 'I':"01110 00100 00100 00100 00100 00100 01110",'J':"00111 00010 00010 00010 00010 10010 01100",
 'K':"10001 10010 10100 11000 10100 10010 10001",'L':"10000 10000 10000 10000 10000 10000 11111",
 'M':"10001 11011 10101 10101 10001 10001 10001",'N':"10001 11001 10101 10011 10001 10001 10001",
 'O':"01110 10001 10001 10001 10001 10001 01110",'P':"11110 10001 10001 11110 10000 10000 10000",
 'Q':"01110 10001 10001 10001 10101 10010 01101",'R':"11110 10001 10001 11110 10100 10010 10001",
 'S':"01111 10000 10000 01110 00001 00001 11110",'T':"11111 00100 00100 00100 00100 00100 00100",
 'U':"10001 10001 10001 10001 10001 10001 01110",'V':"10001 10001 10001 10001 10001 01010 00100",
 'W':"10001 10001 10001 10101 10101 10101 01010",'X':"10001 01010 00100 00100 00100 01010 10001",
 'Y':"10001 01010 00100 00100 00100 00100 00100",'Z':"11111 00001 00010 00100 01000 10000 11111",
 '?':"01110 10001 00001 00010 00100 00000 00100",'.':"00000 00000 00000 00000 00000 01100 01100",
 ';':"00000 01100 01100 00000 01100 01100 00100",',':"00000 00000 00000 00000 01100 00100 01000",
 '[':"00111 00100 00100 00100 00100 00100 00111",']':"11100 00100 00100 00100 00100 00100 11100",
 ' ':"00000 00000 00000 00000 00000 00000 00000",
}
def text(x, y, s, c, scale=4):
    for ch in s.upper():
        glyph = FONT.get(ch, FONT['?']).split()
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == '1':
                    rect(x + gx * scale, y + gy * scale,
                         x + gx * scale + scale - 1, y + gy * scale + scale - 1, c)
        x += 6 * scale

INK = (28, 24, 38); WALL = (24, 58, 74); DESK = (92, 58, 40)
ORANGE = (244, 141, 52); DARK = (196, 96, 30); CREAM = (255, 226, 178)
PINK = (244, 130, 150); SCREEN = (178, 240, 255); GLOW = (38, 120, 150)

# room, monitor with gibberish, desk
rect(0, 0, W - 1, H - 1, WALL)
for x in range(0, W, 128):
    rect(x, 0, x + 3, 700, (20, 48, 62))
rect(0, 720, W - 1, H - 1, DESK)
rect(560, 52, 990, 452, INK)
rect(584, 76, 966, 408, SCREEN)
rect(584, 76, 966, 116, GLOW)
text(600, 84, "UNSENT DRAFT", (255, 255, 255), 4)
for i, s in enumerate(["ASDF;;;;", "QWERTY[[", "ZXCV,,,,",
                       "ASDASD;;", "MEOWMEOW"]):
    text(724, 140 + i * 44, s, (20, 70, 96), 5)
rect(700, 362, 946, 398, (255, 209, 102))
text(724, 368, "SEND?", INK, 4)
text(852, 368, "BOSS", INK, 4)
rect(748, 452, 802, 540, INK); rect(660, 536, 890, 558, INK)

# keyboard in perspective, keys under the cat
poly([(70, 760), (954, 760), (1010, 1000), (14, 1000)], (42, 44, 62))
for r in range(4):
    y = 786 + r * 52
    for k in range(13):
        x = 92 + k * 66 + r * 8
        rect(x, y, x + 52, y + 36, (226, 232, 240) if (r + k) % 3 else (170, 196, 220))
rect(330, 966, 700, 996, (226, 232, 240))

# cat body sitting squarely on the keys, tail curling round
line(250, 850, 120, 930, DARK, 26); line(120, 930, 210, 972, ORANGE, 24)
ellipse(470, 760, 235, 190, ORANGE)
ellipse(470, 800, 150, 135, CREAM)
for x in (330, 410, 530, 610):
    line(x, 640, x - 18, 730, DARK, 9)

# huge head, ears, stripes
poly([(268, 330), (310, 120), (440, 250)], ORANGE)
poly([(672, 330), (630, 120), (500, 250)], ORANGE)
poly([(300, 300), (326, 180), (402, 252)], PINK)
poly([(640, 300), (614, 180), (538, 252)], PINK)
ellipse(470, 410, 245, 205, ORANGE)
for x in (390, 470, 550):
    line(x, 222, x, 292, DARK, 10)
ellipse(470, 500, 130, 92, CREAM)

# innocent denying face: wide eyes glancing away, brows up, tiny mouth
ellipse(372, 400, 58, 68, (255, 255, 255)); ellipse(568, 400, 58, 68, (255, 255, 255))
ellipse(346, 408, 27, 38, INK); ellipse(542, 408, 27, 38, INK)
ellipse(338, 392, 9, 12, (255, 255, 255)); ellipse(534, 392, 9, 12, (255, 255, 255))
line(316, 326, 420, 296, INK, 8); line(624, 326, 520, 296, INK, 8)  # brows up: innocent
poly([(448, 478), (492, 478), (470, 502)], PINK)
line(470, 502, 470, 522, INK, 5)
line(470, 522, 438, 540, INK, 5); line(470, 522, 502, 540, INK, 5)
for s in (-1, 1):
    for i, dy in enumerate((-18, 8, 34)):
        line(470 + s * 120, 492 + dy, 470 + s * 300, 470 + dy * 2, (255, 255, 255), 4)
ellipse(300, 492, 42, 24, PINK); ellipse(640, 492, 42, 24, PINK)

# one paw planted on ENTER, the other raised in denial
line(610, 700, 800, 872, ORANGE, 42)
ellipse(822, 892, 76, 46, ORANGE)
for dx in (-42, -14, 14, 42):
    line(822 + dx, 862, 822 + dx, 902, DARK, 5)
rect(742, 918, 902, 954, (255, 92, 92))
text(772, 926, "ENTER", (255, 255, 255), 4)
line(330, 690, 196, 560, ORANGE, 40)
ellipse(182, 536, 58, 66, ORANGE)
for dx in (-34, -12, 12, 34):
    line(182 + dx, 492, 182 + dx, 536, DARK, 5)
ellipse(182, 556, 26, 20, PINK)

# speech bubble: the denial itself
ellipse(196, 150, 176, 92, (255, 255, 255))
poly([(300, 214), (372, 300), (238, 232)], (255, 255, 255))
text(116, 100, "ME?", INK, 8)
text(88, 176, "NEVER.", INK, 6)

def chunk(kind, data):
    return (struct.pack(">I", len(data)) + kind + data +
            struct.pack(">I", zlib.crc32(kind + data) & 0xffffffff))

raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
png = (b"\x89PNG\r\n\x1a\n" +
       chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)) +
       chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.png"), "wb") as f:
    f.write(png)
print(len(png), "bytes", W, "x", H)
