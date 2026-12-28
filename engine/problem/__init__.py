"""Render a "problem first" Short (1080x1920, 30 fps): it opens with a sentence Vietnamese learners often say wrong.

Topics live in problems/<name>.json. Most use the talking scene (talk.js) with a small joke picture (gags.js);
a few have their own hand-made scene (scenes.js). Drawn on a canvas in headless Chrome, frame by frame.
"""
import base64, os, subprocess, tempfile, wave
import numpy as np
from engine.problem import sound

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = sound.FPS

class Page:
    """The drawing page. CHROME_PATH picks a browser file; otherwise the installed Google Chrome is used."""
    def __init__(self, topic, timing):
        from playwright.sync_api import sync_playwright
        self.pw = sync_playwright().start()
        exe = os.environ.get("CHROME_PATH")
        try:
            self.browser = self.pw.chromium.launch(**({"executable_path": exe} if exe else {"channel": "chrome"}))
        except Exception:                 # no Google Chrome here: use Playwright's own (playwright install chromium)
            self.browser = self.pw.chromium.launch()
        self.errors = []
        page = self.page = self.browser.new_page()
        page.on("pageerror", lambda e: self.errors.append(str(e)))
        page.goto("file://" + os.path.join(HERE, "page.html"))
        page.evaluate("([tp, d]) => init(tp, d)", [topic, timing])
        if self.errors:
            raise RuntimeError("problem scene: " + "; ".join(self.errors))

    def frame(self, t):
        return base64.b64decode(self.page.evaluate("t => shot(t)", t).split(",", 1)[1])

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.browser.close(); self.pw.stop()

def render_problem(topic, out_path, preview_png=None):
    audio, timing = sound.build(topic)
    dur = timing["dur"]
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "a.wav")
        with wave.open(wav, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sound.SR)
            w.writeframes((audio * 32767).astype(np.int16).tobytes())
        tmp_out = os.path.join(tmp, "v.mp4")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-",
                              "-i", wav, "-c:v", "libx264", "-crf", "19", "-preset", "medium",
                              "-vf", "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p",
                              "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                              "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "160k", "-ar", "44100",
                              "-movflags", "+faststart", "-t", str(dur), tmp_out], stdin=subprocess.PIPE)
        with Page(topic, timing) as page:
            for i in range(round(dur * FPS)):
                p.stdin.write(page.frame(i / FPS))
            if preview_png:
                from io import BytesIO
                from PIL import Image
                Image.open(BytesIO(page.frame(0))).save(preview_png)
        p.stdin.close()
        if p.wait() != 0:
            raise RuntimeError("ffmpeg encode failed")
        import shutil
        shutil.move(tmp_out, out_path)
    return dur
