"""Synonym "word upgrade" photo card (1080x1350, 4:5 for the Facebook feed).

One plain word at the top ("Instead of tired"), then 2-4 better words. Each row shows:
  how formal it is (casual / everyday / formal) and how strong it is (1-5 dots).
At the bottom, the test sentence from the card with one of the words filled in.
"""
from PIL import Image, ImageDraw
from engine.common import inter, gel

W, H = 1080, 1350
PAD = 80
GREEN = (31, 74, 58)
GREEN_LT = (191, 216, 204)
CREAM = (243, 233, 210)
YELLOW = (245, 197, 66)
INK = (31, 42, 34)
BROWN = (107, 90, 46)
DOT_OFF = (205, 192, 160)

LEVELS = {"casual": ("Casual", "thân mật"),
          "everyday": ("Everyday", "thông dụng"),
          "formal": ("Formal", "trang trọng")}
LEVEL_ORDER = ["casual", "everyday", "formal"]


class CardTooLong(ValueError):
    pass


def shown_word(card):
    """The word used in the example sentence: card["show"], or the strongest one."""
    if card.get("show"):
        return card["show"]
    return max(card["words"], key=lambda w: w["strength"])["word"]


def rows(card):
    return sorted(card["words"], key=lambda w: (LEVEL_ORDER.index(w["level"]), w["strength"]))


def _fit_font(d, text, maker, sizes, width):
    for s in sizes:
        f = maker(s)
        if d.textlength(text, font=f) <= width:
            return f
    raise CardTooLong(f"'{text}' does not fit in {width}px")


def _dots(d, x_right, y, n, on, off, r=12, gap=12):
    """5 dots, right-aligned, first n filled."""
    x = x_right - 5 * 2 * r - 4 * gap
    for i in range(5):
        cx = x + r + i * (2 * r + gap)
        d.ellipse([cx - r, y - r, cx + r, y + r], fill=on if i < n else off)


def _wrap(d, tokens, width):
    """tokens: list of (text, font, color). Returns lines of tokens."""
    lines, cur, cw = [], [], 0
    for t in tokens:
        tw = d.textlength(t[0], font=t[1])
        sp = d.textlength(" ", font=t[1]) if cur else 0
        if cur and cw + sp + tw > width:
            lines.append(cur); cur, cw = [], 0; sp = 0
        cur.append(t); cw += sp + tw
    if cur:
        lines.append(cur)
    return lines


def make_card(card, path):
    im = Image.new("RGB", (W, H), GREEN)
    d = ImageDraw.Draw(im)

    # top bar
    d.text((PAD, 96), "Daily English", font=inter("SemiBold", 38), fill=CREAM, anchor="lm")
    pill = "Yesterday's word" if card.get("video_word") else "Word upgrade"
    fp = inter("SemiBold", 30)
    pw = d.textlength(pill, font=fp) + 48
    d.rounded_rectangle([W - PAD - pw, 70, W - PAD, 122], 26, fill=YELLOW)
    d.text((W - PAD - pw / 2, 96), pill, font=fp, fill=(58, 44, 5), anchor="mm")

    # the plain word
    d.text((PAD, 190), "Instead of  ·  Thay vì nói", font=inter("Medium", 40), fill=GREEN_LT)
    fv0 = inter("Medium", 42)
    dots_w = 5 * 24 + 4 * 12
    room = W - 2 * PAD - dots_w - 40 - 28 - d.textlength(card["base_vi"], font=fv0)
    try:
        fb = _fit_font(d, card["base"], lambda s: gel(s, b"Bold"), range(150, 86, -6), room)
        below = False
    except CardTooLong:   # long base ("get comfortable"): Vietnamese goes under it
        fb = _fit_font(d, card["base"], lambda s: gel(s, b"Bold"), range(110, 56, -6), W - 2 * PAD - dots_w - 40)
        below = True
    d.text((PAD, 250), card["base"], font=fb, fill=(255, 255, 255))
    bw = d.textlength(card["base"], font=fb)
    if below:
        d.text((PAD + 4, 250 + fb.size * 1.22), card["base_vi"], font=fv0, fill=GREEN_LT)
    else:
        d.text((PAD + bw + 28, 250 + fb.size * 0.62), card["base_vi"], font=fv0, fill=GREEN_LT, anchor="ls")
    _dots(d, W - PAD, 250 + fb.size * 0.45, card["base_strength"], GREEN_LT, (60, 105, 88))

    # word rows
    show = shown_word(card)
    rs = rows(card)
    top, bottom, gap = 470, 1100, 24
    rh = min(200, (bottom - top - gap * (len(rs) - 1)) / len(rs))
    inner = W - 2 * PAD - 56
    for i, w in enumerate(rs):
        y0 = top + i * (rh + gap)
        hi = w["word"] == show
        bg = YELLOW if hi else CREAM
        lab_c = (90, 67, 6) if hi else BROWN
        d.rounded_rectangle([PAD, y0, W - PAD, y0 + rh], 24, fill=bg)
        en, vi = LEVELS[w["level"]]
        d.text((PAD + 28, y0 + 26), f"{en} · {vi}", font=inter("SemiBold", 28), fill=lab_c)
        fv = _fit_font(d, w["vi"], lambda s: inter("Medium", s), range(36, 24, -2), inner * 0.48)
        vw = d.textlength(w["vi"], font=fv)
        fw = _fit_font(d, w["word"], lambda s: gel(s, b"Bold"), range(76, 40, -4),
                       inner - max(vw, 5 * 24 + 4 * 12) - 36)
        d.text((PAD + 28, y0 + rh - 30), w["word"], font=fw, fill=INK, anchor="ls")
        d.text((W - PAD - 28, y0 + 26), w["vi"], font=fv, fill=(58, 58, 46), anchor="ra")
        _dots(d, W - PAD - 28, y0 + rh - 48, w["strength"], INK if not hi else (58, 44, 5), DOT_OFF if not hi else (214, 165, 40))

    # example sentence
    before, after = card["fits"].split("___")
    fi = gel(44, b"Italic", italic=True)
    fh = gel(44, b"Bold Italic", italic=True)
    toks = [(t, fi, CREAM) for t in ("“" + before).split()]
    toks += [(t, fh, YELLOW) for t in show.split()]
    if after.strip():
        rest = after.strip().split()
        # keep punctuation glued to the word before it
        if rest and toks and after[0] in ".,!?":
            toks[-1] = (toks[-1][0] + rest[0] + ("”" if len(rest) == 1 else ""), toks[-1][1], toks[-1][2])
            rest = rest[1:]
        toks += [(t, fi, CREAM) for t in rest]
        if rest:
            toks[-1] = (toks[-1][0] + "”", toks[-1][1], toks[-1][2])
    else:
        toks[-1] = (toks[-1][0] + "”", toks[-1][1], toks[-1][2])
    lines = _wrap(d, toks, W - 2 * PAD)
    if len(lines) > 2:
        raise CardTooLong("example sentence is longer than 2 lines")
    y = 1150 if len(lines) == 1 else 1124
    for line in lines:
        x = PAD
        for j, (t, f, c) in enumerate(line):
            if j:
                x += d.textlength(" ", font=f)
            d.text((x, y), t, font=f, fill=c)
            x += d.textlength(t, font=f)
        y += 58

    # footer
    d.text((PAD, H - 56), "Save this · Lưu lại để học", font=inter("Medium", 28), fill=GREEN_LT, anchor="ls")
    lg = "= how strong · độ mạnh"
    fl = inter("Medium", 26)
    lw = d.textlength(lg, font=fl)
    d.text((W - PAD, H - 56), lg, font=fl, fill=GREEN_LT, anchor="rs")
    d.ellipse([W - PAD - lw - 34, H - 79, W - PAD - lw - 14, H - 59], fill=GREEN_LT)

    im.save(path, "PNG", optimize=True)
    return path
