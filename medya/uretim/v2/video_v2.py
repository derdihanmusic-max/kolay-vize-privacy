"""Noyansis kısa video motoru v2 (1080x1920, 30 fps).

Siyah açılış/kapanış yok; ilk kare tam parlak kanca karesi. Her sahne: büyük kanca/başlık,
yakın kırpılmış gerçek ekran (vurgu çerçevesiyle) ya da kinetik yazı kartları, Türkçe
seslendirme (Piper, çevrimdışı) ve kelime kelime altyazı. Müzik sesin altında kısık.

Kullanım: python video_v2.py storyboard.json cikis.mp4
"""
import json, math, subprocess, sys, wave, tempfile, os
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = Path(os.environ.get("V2_FONTS", Path(__file__).resolve().parent / "fonts"))
PIPER = os.environ.get("PIPER_MODEL", str(Path.home() / ".cache/piper/tr_TR-dfki-medium.onnx"))
_fc = {}


def F(name, size):
    k = (name, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(str(FD / f"{name}.ttf"), size)
    return _fc[k]


def hexc(s, a=255):
    s = s.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), a)


def ease_out(x):
    x = min(max(x, 0), 1)
    return 1 - (1 - x) ** 3


def ease_back(x):
    x = min(max(x, 0), 1)
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


# ------------------------------------------------------------------ ses
# Yapay zekâ sesi yazıldığı gibi okur: seslendirme metni OKUNUŞA göre yazılır, altyazı doğru yazımla kalır.
import re
TELAFFUZ = {  # Whisper geri-dinleme testiyle doğrulandı (6 Ara 2026)
    "fonrunch.com": "fonrançh nokta kom", "noyansis.com": "noyansis nokta kom",
    "Fonrunch": "Fonrançh", "Google Play": "Gugıl Pley", "Google": "Gugıl", "Premium": "Primyum",
    "Monte Carlo": "Monte Karlo", "ERP lisansı": "lisans", "ERP": "e er pe", "KDV": "katma değer vergisi",
    "BIST 100": "Borsa İstanbul yüz endeksi", "BIST": "Borsa İstanbul", "TEFAS": "Tefas",
    "AI Koç": "ey ay koç", "e-Fatura": "e fatura", "e-Arşiv": "e arşiv", "e-Belge": "e belge",
    "transfer": "tıransfer", "Barkodla": "Barkotla", "barkodla": "barkotla", "TL": "lira", "%": "yüzde ",
}


def okunus(text, extra=None):
    m = dict(TELAFFUZ); m.update(extra or {})
    for k in sorted(m, key=len, reverse=True):
        tail = "" if (len(k) >= 5 and k[0].islower()) else r"(?![a-zçğıöşü])"  # uzun kökler ekleriyle eşleşir
        pat = re.escape(k) if not k[0].isalnum() else r"(?<![\wçğıöşüÇĞİÖŞÜ])" + re.escape(k) + tail
        text = re.sub(pat, m[k], text, flags=re.IGNORECASE if k.islower() else 0)
    return text


def tts(text, out, speed):
    subprocess.run([sys.executable, "-m", "piper", "-m", PIPER, "-f", out, "--length-scale", str(speed),
                    "--sentence-silence", "0.3"], input=text.encode("utf-8"), check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    with wave.open(out) as w:
        return w.getnframes() / w.getframerate(), w.getframerate()


def read_wav(p):
    with wave.open(p) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), "int16").astype("float32") / 32768
        return a, w.getframerate()


def whoosh(sr, dur=0.28):
    n = int(sr * dur)
    t = np.linspace(0, 1, n)
    x = np.random.default_rng(3).standard_normal(n)
    from scipy.signal import butter, lfilter
    out = np.zeros(n)
    # süpürülen bant geçiren gürültü
    for i, (a, b) in enumerate(zip(np.linspace(300, 2500, 8), np.linspace(900, 6000, 8))):
        bb, aa = butter(2, [a / (sr / 2), b / (sr / 2)], "band")
        seg = slice(i * n // 8, (i + 1) * n // 8)
        out[seg] = lfilter(bb, aa, x)[seg]
    return out * np.sin(np.pi * t) ** 2 * 0.25


# ------------------------------------------------------------------ çizim yardımcıları
def rounded_mask(size, r):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], r, fill=255)
    return m


def gradient(c1, c2, glow=None):
    t = np.linspace(0, 1, H)[:, None, None]
    a = np.array(c1[:3], "float32") * (1 - t) + np.array(c2[:3], "float32") * t
    a = np.repeat(a, W, axis=1)
    if glow:
        g = Image.new("RGB", (W, H))
        d = ImageDraw.Draw(g)
        for x, y, r, c in glow:
            d.ellipse([x - r, y - r, x + r, y + r], fill=c[:3])
        a = a + np.asarray(g.filter(ImageFilter.GaussianBlur(160)), "float32") * 0.35
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8")).convert("RGBA")


def card_from_shot(path, crop, width, radius=36, border=None, header=None):
    im = Image.open(path).convert("RGB")
    if crop:
        im = im.crop(tuple(crop))
    s = width / im.width
    im = im.resize((width, int(im.height * s)), Image.LANCZOS)
    hh = 0
    if header:  # dizüstü/pencere başlığı
        hh = 46
        top = Image.new("RGB", (width, hh), header)
        d = ImageDraw.Draw(top)
        for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
            d.ellipse([22 + i * 30, 15, 38 + i * 30, 31], fill=c)
        full = Image.new("RGB", (width, im.height + hh))
        full.paste(top, (0, 0)); full.paste(im, (0, hh)); im = full
    pad = 70
    card = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 14, pad + im.width, pad + im.height + 14], radius,
                                         fill=(10, 20, 40, 95))
    card = Image.alpha_composite(card, sh.filter(ImageFilter.GaussianBlur(18)))
    face = im.convert("RGBA")
    face.putalpha(rounded_mask(im.size, radius))
    card.alpha_composite(face, (pad, pad))
    if border:
        ImageDraw.Draw(card).rounded_rectangle([pad, pad, pad + im.width - 1, pad + im.height - 1], radius,
                                               outline=border, width=5)
    return card, s, pad, hh


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ sahne
class Scene:
    def __init__(self, spec, brand, start, dur, idx):
        self.s, self.b, self.t0, self.d, self.i = spec, brand, start, dur, idx
        bgk = spec.get("bg", "light")
        bgs = brand["backgrounds"][bgk]
        self.bg = gradient(hexc(bgs[0]), hexc(bgs[1]), [(g[0], g[1], g[2], hexc(g[3])) for g in bgs[2:]] or None)
        self.dark = bgk in brand.get("dark_backgrounds", [])
        self.head_col = hexc(brand["head_on_dark"] if self.dark else brand["head_on_light"])
        self.acc = hexc(brand["accent"])
        v = spec.get("visual", {})
        self.card = None
        if v.get("type") == "shot":
            self.card, self.sc, self.pad, self.hh = card_from_shot(
                v["src"], v.get("crop"), v.get("width", 900), border=None, header=hexc(v["header"])[:3] if v.get("header") else None)
            self.hl = v.get("highlight")
            self.lens = None
            if self.hl and v.get("lens", False):  # büyüteç: vurgulanan satır telefonda okunur boyda
                src = Image.open(v["src"]).convert("RGB")
                x0, y0, x1, y1 = self.hl
                pd = 6
                reg = src.crop((max(x0 - pd, 0), max(y0 - pd, 0), min(x1 + pd, src.width), min(y1 + pd, src.height)))
                lw = v.get("lens_width", 980)
                reg = reg.resize((lw - 20, int(reg.height * (lw - 20) / reg.width)), Image.LANCZOS)
                pad = 40
                L = Image.new("RGBA", (reg.width + 20 + pad * 2, reg.height + 20 + pad * 2), (0, 0, 0, 0))
                sh = Image.new("RGBA", L.size, (0, 0, 0, 0))
                ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 16, pad + reg.width + 20, pad + reg.height + 36], 30,
                                                     fill=(10, 20, 40, 120))
                L = Image.alpha_composite(L, sh.filter(ImageFilter.GaussianBlur(20)))
                ImageDraw.Draw(L).rounded_rectangle([pad, pad, pad + reg.width + 19, pad + reg.height + 19], 30,
                                                    fill=self.acc)
                face = reg.convert("RGBA"); face.putalpha(rounded_mask(reg.size, 22))
                L.alpha_composite(face, (pad + 10, pad + 10))
                self.lens = L
        self.static = self.bg.copy()
        self.head_bottom = self._head_bottom()

    def _head_bottom(self):
        text = self.s.get("headline")
        y = self.s.get("headline_y", 210)
        if not text:
            return y
        d = ImageDraw.Draw(self.bg.copy())
        size = self.s.get("headline_size", 92)
        return y + len(wrap(d, text, F("Poppins-Bold", size), 960)) * int(size * 1.18)

    # başlık: kelime kelime pop (ilk sahnede t=0'da tam görünür)
    def draw_headline(self, img, t):
        text = self.s.get("headline")
        if not text:
            return
        d = ImageDraw.Draw(img)
        size = self.s.get("headline_size", 92)
        font = F("Poppins-Bold", size)
        lines = wrap(d, text, font, 960)
        accents = {a.lower() for a in self.s.get("accent_words", [])}
        y = self.s.get("headline_y", 210)
        lh = int(size * 1.18)
        k = 0
        for line in lines:
            ws = line.split()
            total = d.textlength(line, font=font)
            x = (W - total) / 2
            for w in ws:
                appear = 0 if self.i == 0 else 0.07 * k
                p = ease_back((t - appear) / 0.22) if self.i else 1.0
                if p > 0:
                    ww = d.textlength(w, font=font)
                    is_acc = w.lower().strip(".,?!:") in accents
                    yy = y + (1 - p) * 40
                    if is_acc:
                        d.rounded_rectangle([x - 14, yy + size * 0.12, x + ww + 14, yy + size * 1.16], 18,
                                            fill=self.acc)
                        col = hexc(self.b["on_accent"])
                    else:
                        col = self.head_col
                    d.text((x, yy), w, font=font, fill=col)
                    x += ww + d.textlength(" ", font=font)
                else:
                    x += d.textlength(w + " ", font=font)
                k += 1
            y += lh
        return y

    def draw_shot(self, img, t):
        v = self.s["visual"]
        ent = 1.0 if self.i == 0 else ease_out(t / 0.35)
        zoom = 1.0 + v.get("zoom", 0.06) * (t / self.d)
        if self.i == 0:
            zoom *= 1.0 + 0.05 * (1 - ease_out(t / 0.5))  # açılış vuruşu
        card = self.card
        avail_top = self.head_bottom + 10
        avail_bot = self.s.get("caption_y", 1480) - 30
        fit = min(1.0, (avail_bot - avail_top) / (card.height * (1 + v.get("zoom", 0.06))))
        zoom *= fit
        cw, ch = int(card.width * zoom * (0.94 + 0.06 * ent)), int(card.height * zoom * (0.94 + 0.06 * ent))
        c = card.resize((cw, ch), Image.BILINEAR)
        cy = (avail_top + avail_bot) / 2
        x, y = (W - cw) // 2, int(cy - ch / 2 + (1 - ent) * 90)
        # Ekran sınırına göre (kart taşarsa kırpmaya izin)
        img.alpha_composite(c, (max(x, -cw), y)) if x >= 0 else img.alpha_composite(c.crop((-x, 0, -x + W, ch)), (0, y))
        if self.hl and t > 0.45:
            f = cw / card.width
            x0, y0, x1, y1 = self.hl
            cr = v.get("crop") or [0, 0]
            X0 = x + (self.pad + (x0 - cr[0]) * self.sc) * f
            Y0 = y + (self.pad + self.hh + (y0 - cr[1]) * self.sc) * f
            X1 = x + (self.pad + (x1 - cr[0]) * self.sc) * f
            Y1 = y + (self.pad + self.hh + (y1 - cr[1]) * self.sc) * f
            p = ease_back((t - 0.45) / 0.3)
            g = 14 * (1 - p) + 6 * math.sin((t - 0.45) * 6) ** 2
            d = ImageDraw.Draw(img)
            d.rounded_rectangle([X0 - g, Y0 - g, X1 + g, Y1 + g], 22, outline=self.acc, width=8)
            if self.lens is not None and t > 0.95:
                q = ease_back((t - 0.95) / 0.35)
                sc = 0.8 + 0.2 * min(q, 1.05)
                L = self.lens.resize((int(self.lens.width * sc), int(self.lens.height * sc)), Image.BILINEAR)
                ly = Y1 + 20 if Y1 + 20 + L.height <= avail_bot + 40 else Y0 - 20 - L.height
                ly = int(min(max(ly, avail_top - 20), avail_bot + 40 - L.height) + (1 - min(q, 1)) * 60)
                img.alpha_composite(L, ((W - L.width) // 2, ly))

    def draw_cards(self, img, t):
        v = self.s["visual"]
        items = v["items"]
        d = ImageDraw.Draw(img)
        n = len(items)
        top = max(v.get("y", 720), self.head_bottom + 60)
        hgt = v.get("h", 170)
        gap = 34
        for k, it in enumerate(items):
            appear = 0.05 + k * v.get("stagger", 0.45)
            p = 1.0 if self.i == 0 else ease_back((t - appear) / 0.3)  # ilk kare eksiksiz
            if p <= 0:
                continue
            yy = top + k * (hgt + gap)
            xoff = (1 - min(p, 1)) * (700 if k % 2 == 0 else -700)
            box = [90 + xoff, yy, 990 + xoff, yy + hgt]
            fill = hexc(it.get("fill", self.b["card"]))
            d.rounded_rectangle([box[0] + 6, box[1] + 12, box[2] + 6, box[3] + 12], 40, fill=(10, 20, 40, 60))
            d.rounded_rectangle(box, 40, fill=fill)
            tag = it.get("tag")
            tx = box[0] + 50
            if tag:
                tf = F("Poppins-Bold", 54)
                tw = d.textlength(tag, font=tf) + 50
                d.rounded_rectangle([tx, yy + hgt / 2 - 46, tx + tw, yy + hgt / 2 + 46], 30, fill=self.acc)
                d.text((tx + 25, yy + hgt / 2 - 38), tag, font=tf, fill=hexc(self.b["on_accent"]))
                tx += tw + 30
            d.text((tx, yy + hgt / 2 - 42), it["text"], font=F("Poppins-Bold", it.get("size", 66)),
                   fill=hexc(it.get("color", self.b["card_text"])))
            if it.get("strike") and t > appear + 0.6:
                q = ease_out((t - appear - 0.6) / 0.25)
                d.line([box[0] + 40, yy + hgt / 2, box[0] + 40 + (box[2] - box[0] - 80) * q, yy + hgt / 2],
                       fill=hexc("#E5484D"), width=12)

    def draw_end(self, img, t):
        b, e = self.b, self.s["end"]
        d = ImageDraw.Draw(img)
        p = 1.0 if self.i == 0 else ease_back(t / 0.4)
        ic = Image.open(e["icon"]).convert("RGBA")
        sz = int(e.get("icon_size", 300) * (0.8 + 0.2 * p))
        ic = ic.resize((sz, sz), Image.LANCZOS)
        m = rounded_mask((sz, sz), int(sz * 0.22))
        ic.putalpha(m)
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([540 - sz / 2, 470 - sz / 2 + 24, 540 + sz / 2, 470 + sz / 2 + 24], 60,
                                             fill=(10, 20, 40, 90))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)))
        img.alpha_composite(ic, (540 - sz // 2, 470 - sz // 2))
        col = hexc(e.get("name_color", b["head_on_light"]))

        def c(y, s, f, fill):
            d.text((540 - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)
        c(660, e["name"], F("Poppins-Bold", 120), col)
        c(815, e["tagline"], F("Poppins-Medium", 50), hexc(e.get("sub_color", b["head_on_light"]), 220))
        y = 930
        for line in e.get("offer", []):
            c(y, line, F("Poppins-Bold", 48), col); y += 64
        bt = e["button"]
        bf = F("Poppins-Bold", 54)
        tw = d.textlength(bt, font=bf) + 130
        pulse = 1 + 0.03 * math.sin(t * 6)
        bw, bh = tw * pulse, 132 * pulse
        by = y + 40
        d.rounded_rectangle([540 - bw / 2, by, 540 + bw / 2, by + bh], 66, fill=self.acc)
        c(by + (bh - 70) / 2, bt, bf, hexc(b["on_accent"]))
        c(by + bh + 40, e["url"], F("Poppins-Bold", 62), col)
        if e.get("question"):
            qf = F("Poppins-Bold", 50)
            q = e["question"]
            qy = by + bh + 170
            qw = d.textlength(q, font=qf) + 70
            d.rounded_rectangle([540 - qw / 2, qy, 540 + qw / 2, qy + 92], 30, fill=hexc(b["caption_bg"]))
            c(qy + 14, q, qf, (255, 255, 255, 255))
        y = 1700 - 44 * (len(e.get("notes", [])) - 1)
        for n in e.get("notes", []):
            c(y, n, F("Poppins-Regular", 30), hexc(e.get("note_color", b["head_on_light"]), 200)); y += 44

    def frame(self, t):
        img = self.static.copy()
        v = self.s.get("visual", {})
        if self.s.get("end"):
            self.draw_end(img, t)
        else:
            self.draw_headline(img, t)
            if v.get("type") == "shot":
                self.draw_shot(img, t)
            elif v.get("type") == "cards":
                self.draw_cards(img, t)
            if self.s.get("footnote"):
                d = ImageDraw.Draw(img)
                y = 1640
                for ln in self.s["footnote"]:
                    f = F("Poppins-Medium", 32)
                    d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f,
                           fill=hexc(self.b["head_on_dark"] if self.dark else self.b["head_on_light"], 230))
                    y += 46
        return img


# ------------------------------------------------------------------ altyazı
def caption_words(text, t0, dur, scene=0):
    words = text.replace("\n", " ").split()
    wts = [len(w) + 2 for w in words]
    tot = sum(wts)
    out, acc = [], t0 + 0.05
    for w, k in zip(words, wts):
        dd = (dur - 0.15) * k / tot
        out.append((w, acc, acc + dd, scene)); acc += dd
    return out


def chunks_of(words, maxw=880):
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    f = F("Poppins-Bold", 74)
    out, cur = [], []
    for k, w in enumerate(words):
        if cur and (w[3] != words[cur[0]][3] or len(cur) >= 3 or
                    d.textlength(" ".join(words[j][0] for j in cur + [k]), font=f) > maxw):
            out.append(cur); cur = []
        cur.append(k)
    if cur:
        out.append(cur)
    return out


def draw_caption(img, words, t, brand, y=1480, scene=None):
    cur = [i for i, wd in enumerate(words) if wd[1] <= t and (scene is None or wd[3] == scene)]
    if not cur:
        return
    i = cur[-1]
    if t > words[i][2] + 0.35 and (i == len(words) - 1 or words[i + 1][3] != words[i][3]):
        return
    global _chunks
    if "_chunks" not in globals() or _chunks[0] is not words:
        _chunks = (words, chunks_of(words))
    idxs = next(c for c in _chunks[1] if i in c)
    start = idxs[0]
    chunk = [words[j][:3] for j in idxs]
    d = ImageDraw.Draw(img)
    f = F("Poppins-Bold", 74)
    txt = " ".join(w for w, _, _ in chunk)
    tw = d.textlength(txt, font=f)
    x = (W - tw) / 2
    d.rounded_rectangle([x - 34, y - 18, x + tw + 34, y + 104], 34, fill=hexc(brand["caption_bg"], 235))
    for j, (w, a, b) in enumerate(chunk):
        ww = d.textlength(w, font=f)
        active = start + j == i
        if active:
            d.rounded_rectangle([x - 10, y - 4, x + ww + 10, y + 90], 18, fill=hexc(brand["accent"]))
        d.text((x, y), w, font=f, fill=hexc(brand["on_accent"]) if active else (255, 255, 255, 255))
        x += ww + d.textlength(" ", font=f)


# ------------------------------------------------------------------ ana akış
def main(sb_path, out):
    sb = json.load(open(sb_path, encoding="utf-8"))
    base = Path(sb_path).resolve().parent

    def R(p):
        return str(p) if os.path.isabs(p) else str((base / p).resolve())
    sb["music"] = R(sb["music"])
    for sc in sb["scenes"]:
        v = sc.get("visual", {})
        if v.get("src"):
            v["src"] = R(v["src"])
        if sc.get("end", {}).get("icon"):
            sc["end"]["icon"] = R(sc["end"]["icon"])
    brand = sb["brand"]
    tmp = Path(tempfile.mkdtemp(prefix="v2_"))
    speed = sb.get("voice_speed", 0.92)
    # 1) seslendirme
    starts, durs, wavs, t = [], [], [], 0.0
    for k, sc in enumerate(sb["scenes"]):
        p = str(tmp / f"vo{k}.wav")
        spoken = sc.get("okunus") or okunus(sc["vo"], sb.get("telaffuz"))
        sc["_spoken"] = spoken
        vd, sr = tts(spoken, p, speed)
        d = max(vd + sc.get("pad", 0.18), sc.get("min", 1.6))
        starts.append(t); durs.append(d); wavs.append(p); t += d
    total = t
    if os.environ.get("ASR"):  # seslendirme denetimi: geri yazıya çevir
        from asr import transcribe
        for k, sc in enumerate(sb["scenes"]):
            print(json.dumps({"sahne": k + 1, "okunus": sc["_spoken"], "duyulan": transcribe(wavs[k])}, ensure_ascii=False))
        if os.environ.get("ASR") == "only":
            return
    # 2) ses karışımı
    sr = read_wav(wavs[0])[1]
    voice = np.zeros(int((total + 0.5) * sr), "float32")
    sfx = np.zeros_like(voice)
    caps = []
    for k, (p, s0) in enumerate(zip(wavs, starts)):
        a, _ = read_wav(p)
        i0 = int((s0 + 0.04) * sr)
        voice[i0:i0 + len(a)] += a[:len(voice) - i0]
        if k:
            wh = whoosh(sr)
            j0 = max(int(s0 * sr) - len(wh) // 2, 0)
            sfx[j0:j0 + len(wh)] += wh[:len(sfx) - j0]
        caps += caption_words(sb["scenes"][k].get("cap", sb["scenes"][k]["vo"]), s0 + 0.04, len(a) / sr, k)
    vp = tmp / "voice.wav"
    with wave.open(str(vp), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(voice + sfx, -1, 1) * 32767).astype("int16").tobytes())
    # 3) görüntü
    scenes = [Scene(sc, brand, s0, d, k) for k, (sc, s0, d) in enumerate(zip(sb["scenes"], starts, durs))]
    if os.environ.get("PREVIEW"):  # tam render öncesi tam boy kare kontrolü
        pv = Path(out).with_suffix("")
        times = [0.0] + [s0 + min(1.0, d * 0.6) for s0, d in zip(starts, durs)][1:] + [total - 0.05]
        for j, tt in enumerate(times):
            k = max(i for i, sc in enumerate(scenes) if sc.t0 <= tt)
            img = scenes[k].frame(tt - scenes[k].t0)
            if not scenes[k].s.get("end"):
                draw_caption(img, caps, tt, brand, scenes[k].s.get("caption_y", 1480), k)
            img.convert("RGB").save(f"{pv}_onizleme_{j:02d}.jpg", quality=88)
        print("onizleme", len(times), [round(x, 2) for x in durs]); return
    nfr = int(math.ceil(total * FPS))
    silent = tmp / "video.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                           "-pix_fmt", "yuv420p", str(silent)], stdin=subprocess.PIPE)
    k = 0
    for fi in range(nfr):
        tt = fi / FPS
        while k < len(scenes) - 1 and tt >= scenes[k + 1].t0:
            k += 1
        sc = scenes[k]
        img = sc.frame(tt - sc.t0)
        if not sc.s.get("end"):
            draw_caption(img, caps, tt, brand, sc.s.get("caption_y", 1480), k)
        # ilerleme çubuğu
        ImageDraw.Draw(img).rectangle([0, 0, W * tt / total, 10], fill=hexc(brand["accent"]))
        ff.stdin.write(img.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    if ff.returncode:
        raise SystemExit("ffmpeg görüntü hatası")
    # 4) müzik + ses birleştirme
    music = sb["music"]
    tmp_out = out + ".tmp.mp4"
    fc = (f"[1:a]aresample=44100,volume=1.0[v];"
          f"[2:a]atrim=0:{total:.2f},volume={sb.get('music_volume', 0.16)},afade=t=out:st={max(total - 1.2, 0):.2f}:d=1.2[m];"
          f"[v][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(silent), "-i", str(vp), "-i", music,
                    "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", tmp_out], check=True)
    os.replace(tmp_out, out)
    print(json.dumps({"out": out, "sure": round(total, 2), "sahneler": [round(x, 2) for x in durs]}))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
