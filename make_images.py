# -*- coding: utf-8 -*-
"""
Qurilish kompaniyasi web saytining 4 ta mokap (mockup) rasmini faqat Python
standart kutubxonasi (zlib) yordamida generatsiya qiladi. Tashqi kutubxona
talab qilinmaydi. Natija: assets/rasm1.png ... rasm4.png
"""
import zlib
import struct
import os

W, H = 1000, 640

# Ranglar (RGB)
BG      = (15, 23, 42)      # navy
HEADER  = (12, 18, 33)
CARD    = (30, 41, 59)
MUTED   = (148, 163, 184)
TEXT    = (226, 232, 240)
AMBER   = (245, 158, 11)
BLUE    = (59, 130, 246)
GREEN   = (34, 197, 94)
LINE    = (51, 65, 85)
WHITE   = (240, 244, 250)

# ----------------------------------------------------------------------------
# 5x7 bitmap shrift (faqat katta harflar, raqamlar va ba'zi belgilar)
# ----------------------------------------------------------------------------
FONT = {
 'A':["01110","10001","10001","11111","10001","10001","10001"],
 'B':["11110","10001","10001","11110","10001","10001","11110"],
 'C':["01110","10001","10000","10000","10000","10001","01110"],
 'D':["11110","10001","10001","10001","10001","10001","11110"],
 'E':["11111","10000","10000","11110","10000","10000","11111"],
 'F':["11111","10000","10000","11110","10000","10000","10000"],
 'G':["01110","10001","10000","10111","10001","10001","01111"],
 'H':["10001","10001","10001","11111","10001","10001","10001"],
 'I':["11111","00100","00100","00100","00100","00100","11111"],
 'J':["00111","00010","00010","00010","00010","10010","01100"],
 'K':["10001","10010","10100","11000","10100","10010","10001"],
 'L':["10000","10000","10000","10000","10000","10000","11111"],
 'M':["10001","11011","10101","10101","10001","10001","10001"],
 'N':["10001","10001","11001","10101","10011","10001","10001"],
 'O':["01110","10001","10001","10001","10001","10001","01110"],
 'P':["11110","10001","10001","11110","10000","10000","10000"],
 'Q':["01110","10001","10001","10001","10101","10010","01101"],
 'R':["11110","10001","10001","11110","10100","10010","10001"],
 'S':["01111","10000","10000","01110","00001","00001","11110"],
 'T':["11111","00100","00100","00100","00100","00100","00100"],
 'U':["10001","10001","10001","10001","10001","10001","01110"],
 'V':["10001","10001","10001","10001","10001","01010","00100"],
 'W':["10001","10001","10001","10101","10101","11011","10001"],
 'X':["10001","10001","01010","00100","01010","10001","10001"],
 'Y':["10001","10001","01010","00100","00100","00100","00100"],
 'Z':["11111","00001","00010","00100","01000","10000","11111"],
 '0':["01110","10001","10011","10101","11001","10001","01110"],
 '1':["00100","01100","00100","00100","00100","00100","01110"],
 '2':["01110","10001","00001","00010","00100","01000","11111"],
 '3':["11111","00010","00100","00010","00001","10001","01110"],
 '4':["00010","00110","01010","10010","11111","00010","00010"],
 '5':["11111","10000","11110","00001","00001","10001","01110"],
 '6':["00110","01000","10000","11110","10001","10001","01110"],
 '7':["11111","00001","00010","00100","01000","01000","01000"],
 '8':["01110","10001","10001","01110","10001","10001","01110"],
 '9':["01110","10001","10001","01111","00001","00010","01100"],
 ' ':["00000","00000","00000","00000","00000","00000","00000"],
 '.':["00000","00000","00000","00000","00000","00000","00100"],
 ',':["00000","00000","00000","00000","00100","00100","01000"],
 '-':["00000","00000","00000","01110","00000","00000","00000"],
 ':':["00000","00100","00000","00000","00100","00000","00000"],
 '/':["00001","00001","00010","00100","01000","10000","10000"],
 '+':["00000","00100","00100","11111","00100","00100","00000"],
 '%':["11001","11010","00100","00100","01011","10011","00000"],
 '$':["00100","01111","10100","01110","00101","11110","00100"],
}

# ----------------------------------------------------------------------------
# Tuval (canvas) va chizish funksiyalari
# ----------------------------------------------------------------------------
buf = bytearray(W * H * 3)


def clear(color):
    r, g, b = color
    for i in range(0, len(buf), 3):
        buf[i] = r; buf[i+1] = g; buf[i+2] = b


def px(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = color[0]; buf[i+1] = color[1]; buf[i+2] = color[2]


def fill(x0, y0, x1, y1, color):
    if x1 < x0: x0, x1 = x1, x0
    if y1 < y0: y0, y1 = y1, y0
    x0 = max(0, x0); y0 = max(0, y0); x1 = min(W, x1); y1 = min(H, y1)
    r, g, b = color
    for y in range(y0, y1):
        base = (y * W + x0) * 3
        for x in range(x0, x1):
            i = base + (x - x0) * 3
            buf[i] = r; buf[i+1] = g; buf[i+2] = b


def border(x0, y0, x1, y1, color, t=2):
    fill(x0, y0, x1, y0 + t, color)
    fill(x0, y1 - t, x1, y1, color)
    fill(x0, y0, x0 + t, y1, color)
    fill(x1 - t, y0, x1, y1, color)


def hgrad(x0, y0, x1, y1, c0, c1):
    span = max(1, x1 - x0)
    for x in range(x0, x1):
        t = (x - x0) / span
        c = (int(c0[0] + (c1[0]-c0[0])*t),
             int(c0[1] + (c1[1]-c0[1])*t),
             int(c0[2] + (c1[2]-c0[2])*t))
        fill(x, y0, x + 1, y1, c)


def text(x, y, s, color, scale=2, spacing=1):
    s = s.upper()
    cx = x
    for ch in s:
        glyph = FONT.get(ch, FONT[' '])
        for ry, row in enumerate(glyph):
            for rx, bit in enumerate(row):
                if bit == '1':
                    fill(cx + rx*scale, y + ry*scale,
                         cx + rx*scale + scale, y + ry*scale + scale, color)
        cx += (5 + spacing) * scale


def text_w(s, scale=2, spacing=1):
    return len(s) * (5 + spacing) * scale


def text_center(cx, y, s, color, scale=2):
    text(cx - text_w(s, scale)//2, y, s, color, scale)


# ----------------------------------------------------------------------------
# PNG enkoder (stdlib zlib)
# ----------------------------------------------------------------------------
def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)  # filtr turi: None
        raw += buf[y*W*3:(y+1)*W*3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(typ, data):
        c = struct.pack(">I", len(data)) + typ + data
        c += struct.pack(">I", zlib.crc32(typ + data) & 0xffffffff)
        return c

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)  # 8-bit RGB
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")
        f.write(chunk(b"IHDR", ihdr))
        f.write(chunk(b"IDAT", comp))
        f.write(chunk(b"IEND", b""))


# ----------------------------------------------------------------------------
# Umumiy elementlar
# ----------------------------------------------------------------------------
def draw_header(active=None):
    fill(0, 0, W, 70, HEADER)
    fill(0, 68, W, 70, LINE)
    text(30, 26, "BUNYODSTROY", AMBER, 3)
    items = ["XIZMATLAR", "LOYIHALAR", "BLOG", "ALOQA"]
    x = 520
    for it in items:
        text(x, 30, it, MUTED, 2)
        x += text_w(it, 2) + 24
    fill(880, 18, 968, 52, AMBER)
    text(894, 28, "MENU", HEADER, 2)


def draw_footer():
    fill(0, H-44, W, H, HEADER)
    fill(0, H-46, W, H-44, LINE)
    text(30, H-32, "BUNYODSTROY 2025   TEL +998 90 123 45 67   FARGONA", MUTED, 2)


# ----------------------------------------------------------------------------
# 1-RASM: BOSH SAHIFA
# ----------------------------------------------------------------------------
def scene1():
    clear(BG)
    draw_header()
    # Hero matni
    text(40, 150, "ORZUINGIZDAGI", TEXT, 5)
    text(40, 205, "BINONI BIZ QURAMIZ", TEXT, 5)
    text(40, 285, "15 YILLIK TAJRIBA VA 250 DAN ORTIQ", MUTED, 2)
    text(40, 312, "YAKUNLANGAN LOYIHA BILAN XIZMATINGIZDA", MUTED, 2)
    # CTA tugma
    fill(40, 360, 330, 405, AMBER)
    text(60, 374, "LOYIHA BUYURTMA", HEADER, 2)
    # Statistika
    text(40, 470, "250+", AMBER, 4); text(44, 520, "LOYIHALAR", MUTED, 2)
    text(250, 470, "15", AMBER, 4);  text(240, 520, "YIL TAJRIBA", MUTED, 2)
    text(430, 470, "98%", AMBER, 4); text(420, 520, "MAMNUN MIJOZ", MUTED, 2)
    # Hero o'ng blok (gradient)
    hgrad(600, 150, 960, 410, BLUE, AMBER)
    border(600, 150, 960, 410, LINE, 2)
    text(660, 270, "BINO VIZUALI", WHITE, 3)
    draw_footer()
    write_png("assets/rasm1.png")


# ----------------------------------------------------------------------------
# 2-RASM: XIZMATLAR
# ----------------------------------------------------------------------------
def scene2():
    clear(BG)
    draw_header()
    text_center(W//2, 110, "BIZNING XIZMATLAR", TEXT, 4)
    titles = ["TURAR-JOY", "TIJORAT", "TAMIRLASH"]
    icons  = [AMBER, BLUE, GREEN]
    xs = [60, 370, 680]
    for i, x in enumerate(xs):
        fill(x, 200, x+260, 520, CARD)
        border(x, 200, x+260, 520, LINE, 2)
        fill(x+20, 225, x+80, 285, icons[i])           # ikona bloki
        text(x+22, 310, titles[i], TEXT, 3)
        for k in range(3):                              # matn qatorlari
            fill(x+22, 360+k*30, x+238, 374+k*30, LINE)
        fill(x+22, 470, x+150, 500, AMBER)             # "batafsil" tugma
        text(x+34, 478, "BATAFSIL", HEADER, 2)
    draw_footer()
    write_png("assets/rasm2.png")


# ----------------------------------------------------------------------------
# 3-RASM: PORTFOLIO
# ----------------------------------------------------------------------------
def scene3():
    clear(BG)
    draw_header()
    text(40, 95, "LOYIHALAR", TEXT, 4)
    # Filtr pilllari
    pills = ["HAMMASI", "TURAR-JOY", "TIJORAT", "TAMIRLASH"]
    x = 40
    for i, p in enumerate(pills):
        w = text_w(p, 2) + 24
        fill(x, 150, x+w, 182, AMBER if i == 0 else CARD)
        text(x+12, 158, p, HEADER if i == 0 else MUTED, 2)
        x += w + 12
    # 3x2 grid
    grads = [(BLUE, GREEN), (AMBER, BLUE), (GREEN, AMBER),
             (BLUE, AMBER), (GREEN, BLUE), (AMBER, GREEN)]
    xs = [40, 360, 680]; ys = [210, 410]
    n = 0
    for gy in ys:
        for gx in xs:
            hgrad(gx, gy, gx+280, gy+120, *grads[n])     # rasm sohasi
            fill(gx, gy+120, gx+280, gy+180, CARD)        # kartochka pasti
            border(gx, gy, gx+280, gy+180, LINE, 2)
            fill(gx+14, gy+134, gx+180, gy+150, LINE)     # sarlavha bari
            text(gx+14, gy+156, "$45 000", AMBER, 2)      # narx
            n += 1
    draw_footer()
    write_png("assets/rasm3.png")


# ----------------------------------------------------------------------------
# 4-RASM: ADMINISTRATOR PANELI
# ----------------------------------------------------------------------------
def scene4():
    clear(BG)
    # Chap sidebar
    fill(0, 0, 220, H, HEADER)
    text(28, 30, "ADMIN", AMBER, 3)
    menu = ["DASHBOARD", "LOYIHALAR", "XIZMATLAR", "SOROVLAR", "YANGILIKLAR", "SOZLAMALAR"]
    for i, m in enumerate(menu):
        if i == 1:
            fill(0, 110+i*46, 220, 110+i*46+40, CARD)
            fill(0, 110+i*46, 4, 110+i*46+40, AMBER)
        text(28, 120+i*46, m, TEXT if i == 1 else MUTED, 2)
    # Yuqori bar
    fill(220, 0, W, 60, CARD)
    text(244, 20, "BOSHQARUV PANELI", TEXT, 3)
    # Statistik kartochkalar
    stats = [("128", "LOYIHALAR", AMBER), ("342", "SOROVLAR", BLUE), ("57", "BLOG", GREEN)]
    sx = 244
    for val, lab, col in stats:
        fill(sx, 84, sx+220, 168, HEADER)
        border(sx, 84, sx+220, 168, LINE, 2)
        text(sx+16, 100, val, col, 4)
        text(sx+16, 142, lab, MUTED, 2)
        sx += 240
    # Jadval
    fill(244, 192, W-30, 232, HEADER)
    text(258, 204, "LOYIHA", MUTED, 2)
    text(540, 204, "HOLAT", MUTED, 2)
    text(720, 204, "SANA", MUTED, 2)
    for r in range(7):
        y = 232 + r*48
        if r % 2 == 0:
            fill(244, y, W-30, y+48, (20, 29, 47))
        fill(258, y+18, 460, y+32, LINE)            # loyiha nomi
        col = GREEN if r % 2 == 0 else AMBER
        fill(540, y+16, 640, y+34, col)             # holat belgisi
        text(720, y+18, "2025-05-1" + str(r), MUTED, 2)
    # Qo'shish tugma
    fill(W-220, 16, W-40, 48, AMBER)
    text(W-204, 26, "+ QOSHISH", HEADER, 2)
    write_png("assets/rasm4.png")


if __name__ == "__main__":
    os.makedirs("assets", exist_ok=True)
    scene1(); scene2(); scene3(); scene4()
    print("4 ta rasm yaratildi: assets/rasm1..4.png")
