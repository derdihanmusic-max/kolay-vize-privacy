"""Noyansis ERP sahneleri (1080x1920): geniş masaüstü ekranından kırpılmış bölge, tarayıcı/ekran çerçevesinde, yeşil zemin.
Kullanım: python sahneler_erp_ornek.py <çıkış_klasörü>
Her gün sahne sırası, kırpım ve metinler değiştirilir (KURALLAR.md). Ekranlar: ekranlar/noyansis-erp/web_*.png"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).parent))
import sahneler_gercek_ornek as G

G.FD = Path("/home/claude/VIKKI_ORTAK/engine/vikki/fonts")
F, BOLD, MED, REG = G.F, G.BOLD, G.MED, G.REG
W, H = 1080, 1920
EK = Path(__file__).parent / "ekranlar"
erp = EK / "noyansis-erp"
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/erp_sahne"); OUT.mkdir(parents=True, exist_ok=True)

KOYU, YESIL, ACIK, KREM = (15, 77, 56), (31, 122, 91), (227, 241, 234), (246, 245, 240)


def bg():
    return G.gradient((4, 22, 16), (10, 46, 34), [(540, 1150, 460, (20, 110, 70)), (900, 300, 260, (15, 80, 55))])


def ekran(b, shot, crop=None, top=520, w=1000, max_h=1250):
    """Ekran görüntüsünü (isteğe bağlı kırpımla) tarayıcı penceresi çerçevesine koyar."""
    im = Image.open(erp / shot).convert("RGB")
    if crop:
        im = im.crop(crop)
    sw = w - 28
    sh = int(im.height * sw / im.width)
    im = im.resize((sw, sh), Image.LANCZOS)
    if sh > max_h:
        im = im.crop((0, 0, sw, max_h)); sh = max_h
    x0 = (W - w) // 2
    fh = sh + 14 + 64
    s = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle([x0 + 6, top + 26, x0 + w + 6, top + fh + 26], 34, fill=(0, 0, 0, 170))
    s = s.filter(ImageFilter.GaussianBlur(26)); b.paste(s, (0, 0), s)
    d = ImageDraw.Draw(b)
    d.rounded_rectangle([x0, top, x0 + w, top + fh], 34, fill=(18, 30, 25), outline=(70, 130, 100), width=3)
    for i, c in enumerate([(235, 95, 85), (240, 190, 70), (90, 200, 120)]):
        d.ellipse([x0 + 30 + i * 36, top + 22, x0 + 52 + i * 36, top + 44], fill=c)
    d.rounded_rectangle([x0 + 160, top + 16, x0 + w - 30, top + 50], 17, fill=(36, 52, 44))
    d.text((x0 + 186, top + 19), "Noyansis ERP", font=F(MED, 22), fill=(170, 200, 185))
    scr = G.rounded(im, 20)
    b.paste(scr, (x0 + 14, top + 64), scr)
    return b


def pill(b, x, y, s, fill=YESIL, txt=(255, 255, 255), size=40):
    d = ImageDraw.Draw(b)
    f = F(BOLD, size); tw = d.textlength(s, font=f)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x + 6, y + 12, x + tw + 74, y + size + 62], 40, fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(14)); b.paste(sh, (0, 0), sh)
    d.rounded_rectangle([x, y, x + tw + 68, y + size + 50], 40, fill=fill)
    d.text((x + 34, y + 22), s, font=f, fill=txt)


def kapanis(notes):
    b = G.gradient((4, 20, 14), (10, 44, 32), [(540, 620, 360, (30, 130, 80))])
    d = ImageDraw.Draw(b)
    lg = G.icon(EK / "noyansis" / "logo.png", 220, 0.24)
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(gl).rounded_rectangle([430, 500, 650, 720], 52, fill=(0, 0, 0, 170))
    gl = gl.filter(ImageFilter.GaussianBlur(24)); b.paste(gl, (0, 14), gl)
    b.paste(lg, (430, 500), lg)
    G.ctext(d, 540, 780, "NOYANSİS ERP", F(BOLD, 104), (245, 248, 246))
    G.ctext(d, 540, 925, "Muhasebe ve işletme yönetimi", F(MED, 48), (180, 214, 198))
    cta = "Bilgi ve demo: noyansis.com"
    tw = d.textlength(cta, font=F(BOLD, 46)) + 130
    d.rounded_rectangle([540 - tw / 2, 1060, 540 + tw / 2, 1180], 60, fill=ACIK)
    G.ctext(d, 540, 1092, cta, F(BOLD, 46), KOYU)
    G.ctext(d, 540, 1290, "Muhasebe · e-Belge · Finans · Hal · Kantar", F(MED, 38), (180, 214, 198))
    y = 1700
    for n in notes:
        G.ctext(d, 540, y, n, F(REG, 30), (140, 170, 155)); y += 44
    return b


# Örnek: 30 Kasım 2026 ilk ERP videosu (yarın farklı sıra/kırpım/metin kullan)
SAHNELER = [
    # ad, ekran, kırpım (x0,y0,x1,y1), üst, pencere genişliği, rozetler.
    # İpucu: geniş ekranın boş sağ tarafını kırp; kırpım genişliği ~550-750 px olsun ki yazılar telefonda okunsun.
    ("erp_1", "web_yonetim.png", (0, 128, 240, 620), 520, 620, [(40, 1640, "Muhasebe", YESIL), (380, 1720, "e-Fatura", (232, 145, 58)), (690, 1640, "Kantar", YESIL)]),
    ("erp_2", "web_ana_panel.png", (355, 88, 1000, 480), 560, 1000, []),
    ("erp_3", "web_mali_musavir.png", (585, 105, 1150, 866), 440, 1000, []),
    ("erp_4", "web_cari_kartlar.png", (325, 270, 880, 620), 560, 1000, []),
    ("erp_5", "web_kantar.png", (575, 100, 1170, 520), 520, 1000, [(250, 1380, "1. ve 2. tartım", YESIL)]),
    ("erp_6", "web_yonetim.png", (573, 110, 1100, 450), 560, 1000, [(150, 1340, "Bağlantı yokken kayıt", (232, 145, 58))]),
]

if __name__ == "__main__":
    for ad, shot, crop, top, w, rozet in SAHNELER:
        b = ekran(bg(), shot, crop, top=top, w=w)
        for x, y, s, c in rozet:
            pill(b, x, y, s, c)
        b.save(OUT / f"{ad}.png")
    kapanis(["Görüntüler uygulamadan alınmıştır.", "Ekranlardaki şirket ve veriler demodur."]).save(OUT / "erp_son.png")
    print("ok")
