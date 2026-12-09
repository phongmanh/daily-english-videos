"""Make the voice clips for the web puzzle (docs/play), in the same Kokoro voice as the videos.

For every words/<word>.json that has no clip yet, writes docs/play/audio/<word>.mp3:
the word, a short pause, then the example sentence.

    python scripts/puzzle_audio.py            # only missing clips
    python scripts/puzzle_audio.py --all      # remake every clip
"""
import glob, json, os, subprocess, sys, tempfile

import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from engine.voice import say, SR  # noqa: E402

OUT = os.path.join(ROOT, "docs", "play", "audio")


def clip(W):
    word = say(W["ph"], ph=True) if W.get("ph") else say(W["word"])
    ex = say(W.get("ex_say") or W["example"])
    gap = lambda s: np.zeros(int(s * SR), np.float32)
    return np.concatenate([gap(0.15), word, gap(0.7), ex, gap(0.3)])


def main():
    redo = "--all" in sys.argv
    os.makedirs(OUT, exist_ok=True)
    made = 0
    for path in sorted(glob.glob(os.path.join(ROOT, "words", "*.json"))):
        if os.path.basename(path) == "queue.json":
            continue
        W = json.load(open(path, encoding="utf-8"))
        dst = os.path.join(OUT, W["word"] + ".mp3")
        if os.path.exists(dst) and not redo:
            continue
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as t:
            wav = t.name
        sf.write(wav, clip(W), SR)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1", "-b:a", "48k", dst], check=True)
        os.remove(wav)
        made += 1
        print("puzzle audio:", W["word"])
    print(f"{made} new clip(s)")


if __name__ == "__main__":
    main()
