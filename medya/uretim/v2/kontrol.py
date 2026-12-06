"""Yayın öncesi kalite kapısı. Kullanım: python kontrol.py video.mp4
GEÇTİ ise çıkış kodu 0, KALDI ise 1 (nedenleriyle)."""
import json, re, subprocess, sys


def main(f):
    sorun = []
    info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height",
                                      "-show_entries", "format=duration", "-of", "json", f],
                                     capture_output=True, text=True).stdout)
    dur = float(info["format"]["duration"])
    v = [s for s in info["streams"] if s["codec_type"] == "video"][0]
    if (v["width"], v["height"]) != (1080, 1920):
        sorun.append(f"boyut {v['width']}x{v['height']} (1080x1920 olmalı)")
    if not any(s["codec_type"] == "audio" for s in info["streams"]):
        sorun.append("ses yok")
    if not 18 <= dur <= 40:
        sorun.append(f"süre {dur:.1f} sn (18-40 olmalı)")
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf",
                          "fps=5,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-"],
                         capture_output=True, text=True).stdout
    y = [float(x) for x in re.findall(r"YAVG=([0-9.]+)", out)]
    if not y or y[0] < 90:
        sorun.append(f"ilk kare karanlık (YAVG {y[0] if y else '?'}; en az 90)")
    if y and min(y) < 25:
        sorun.append(f"siyah/karanlık kare var (en düşük YAVG {min(y):.0f})")
    if y and y[-1] < 90:
        sorun.append(f"son kare karanlık (YAVG {y[-1]:.0f})")
    lo = subprocess.run(["ffmpeg", "-v", "info", "-i", f, "-af", "ebur128", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[0-9.]+) LUFS", lo)
    lufs = float(m[-1]) if m else None
    if lufs is None or not -17 <= lufs <= -11:
        sorun.append(f"ses seviyesi {lufs} LUFS (-17 ile -11 arası olmalı)")
    print(json.dumps({"dosya": f, "sure": round(dur, 1), "ilk_kare": y[0] if y else None,
                      "en_dusuk": min(y) if y else None, "lufs": lufs,
                      "sonuc": "GEÇTİ" if not sorun else "KALDI", "sorunlar": sorun}, ensure_ascii=False))
    sys.exit(1 if sorun else 0)


if __name__ == "__main__":
    main(sys.argv[1])
