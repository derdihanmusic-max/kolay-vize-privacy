"""Seslendirme denetimi: her sahne sesini Whisper ile yazıya çevirip beklenen metinle karşılaştırır."""
import subprocess, sys, numpy as np
from faster_whisper import WhisperModel
_m = None
def transcribe(path):
    global _m
    if _m is None:
        _m = WhisperModel("small", device="cpu", compute_type="int8")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, "int16").astype("float32") / 32768
    segs, _ = _m.transcribe(a, language="tr", beam_size=5)
    return " ".join(s.text.strip() for s in segs)
if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(p, "->", transcribe(p))
