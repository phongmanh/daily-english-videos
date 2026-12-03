"""Relaxing listening video (1920x1080, ~15-30 min): every word taught so far, slowly, with pauses to repeat.

Made for background listening (studying, commuting, before sleep), so it builds YouTube watch hours.
It is not the weekly video stitched longer: slower pace, the example is read twice, longer "your turn"
pauses, and a "Do you remember?" round after every group of 5 words. No looping, every word appears once
as a lesson and once in a review.

Order: title -> [5 word lessons -> "do you remember?" for those 5] x groups -> outro (subscribe).
Scenes are rendered in parallel (one process per CPU) because a 20-minute video is ~36,000 frames.
"""
import math, os, tempfile
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw
from engine.common import INK, MUTE, PAPER, inter, gel, dejavu, ease, simple, render_rich, Block, composite, pill, ring
from engine.art import get_art
from engine import voice, music
from engine.media import render_frames, concat, write_wav, mux
from engine.long import (W, H, FPS, PS, PX, PY, TX, TW, NEUTRAL, NEUTRAL_ACC, _paper, _masks, _fade, _centered,
                         word_scene)

GROUP = 5
EX_SLOW = 0.76          # speed for the second, slower reading of the example


def groups(n, size=GROUP):
    """Split range(n) into groups of `size`; a last group smaller than 3 joins the previous one."""
    gs = [list(range(i, min(n, i + size))) for i in range(0, n, size)]
    if len(gs) > 1 and len(gs[-1]) < 3:
        last = gs.pop()
        gs[-1] += last
    return gs


# ---------- narration ----------
def _word_track(i, W_):
    """Same marks as voice.long_tracks (so engine.long.word_scene can draw it), with a calmer pace."""
    say = voice.say
    tr = voice.Track(1.0)
    tr.add("label", say(f"Word {i + 1}."), 0.5)
    tr.add("word", say(W_["ph"], ph=True), 1.2)
    tr.add("listen", say("Listen slowly."), 0.6)
    for j, s in enumerate(W_["syl"]):
        tr.add(f"syl{j}", say(s, speed=voice.SLOW, ph=True), 0.7)
    tr.gap(0.3)
    tr.add("word", say(W_["ph"], speed=voice.SLOW, ph=True), 0.9)
    tr.add("word", say(W_["ph"], ph=True), 1.2)
    tr.add("note", say(W_["note_say"]), 1.2)
    tr.add("turn_say", say("Now you. Say it with me."), 0.5)
    tr.add("word", say(W_["ph"], ph=True), 0.3)
    st = tr.t
    tr.gap(3.5)
    tr.marks["turn"] = [[round(st, 3), round(tr.t, 3)]]
    tr.add("word", say(W_["ph"], ph=True), 1.5)
    art = "an" if W_["pos"][0] in "aeiou" else "a"
    tr.add("pos", say(f"It's {art} {W_['pos']}."), 1.0)
    tr.add("meaning", say("It means: " + W_["mean_say"]), 1.2)
    tr.add("example", say("For example: " + W_["ex_say"]), 1.2)
    tr.add("example", say("Once more, slowly."), 0.5)
    tr.add("example", say(W_["ex_say"], speed=EX_SLOW), 1.0)
    tr.add("turn2", say("Now you say it."), 0.3)
    tr.gap(4.5)
    tr.add("tip", say("Tip: " + W_["tip_say"]), 0.0)
    return (*tr.render(2.5), tr.marks)


def _recall_track(W_, head):
    say = voice.say
    tr = voice.Track(0.7)
    if head:
        tr.add("head", say("Let's review. Do you remember these words?"), 0.9)
    tr.add("word", say(W_["ph"], ph=True), 0.5)
    tr.add("ask", say("What does it mean?"), 0.2)
    st = tr.t
    tr.gap(3.5)
    tr.marks["count"] = [[round(st, 3), round(tr.t, 3)]]
    tr.add("mean", say("It means: " + W_["mean_say"]), 0.7)
    tr.add("word", say(W_["ph"], speed=voice.SLOW, ph=True), 1.0)
    return (*tr.render(0.8), tr.marks)


def tracks(words):
    say = voice.say
    n = len(words)
    out = {}
    tr = voice.Track(0.8)
    tr.add("intro", say("Relax, and learn English."), 0.9)
    tr.add("sub", say(f"In this video, you will learn {n} everyday words, slowly. "
                      "Listen, and repeat after me. You can also just relax and listen."), 0.0)
    out["title"] = (*tr.render(1.6), tr.marks)
    for i, W_ in enumerate(words):
        out[f"w{i}"] = _word_track(i, W_)
    for g, idx in enumerate(groups(n)):
        for k, i in enumerate(idx):
            out[f"r{g}_{k}"] = _recall_track(words[i], head=(k == 0))
    tr = voice.Track(0.6)
    tr.add("l1", say("Great job! You learned all of these words today."), 0.8)
    tr.add("l2", say("Subscribe for a new word every day. See you next time."), 0.0)
    out["outro"] = (*tr.render(3.0), tr.marks)
    return out


# ---------- pictures ----------
def title_scene(words, dur, mk):
    first = lambda k: mk[k][0][0]
    n = len(words)
    BGA = _paper(NEUTRAL, panel=False, skip=lambda x, y: 240 < y < 760 and 160 < x < 1760)
    tag = pill("DAILY ENGLISH  ·  RELAX & LISTEN", inter("Bold", 30), PAPER, INK)
    names = [w["word"] for w in words]
    line = " · ".join(names[:8]) + (" …" if n > 8 else "")
    blocks = [Block(tag, (W - tag.width) // 2, 260, first("intro") - 0.3),
              _centered(f"{n} Everyday English Words", gel(110, b"Bold"), INK, 350, first("intro") + 0.3),
              _centered("Slow & calm  ·  Listen and repeat", gel(48, b"Bold Italic", italic=True), NEUTRAL_ACC, 510, first("sub") - 0.3),
              _centered(line, inter("SemiBold", 36), INK, 600, first("sub") + 0.4),
              _centered(f"Học {n} từ vựng tiếng Anh nhẹ nhàng  ·  Nghe và đọc theo", inter("Medium", 38), MUTE, 670, first("sub") + 0.9)]
    sw = Image.new("RGBA", (min(n, 15) * 84, 74), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sw)
    for k, w in enumerate(words[:15]):
        x = k * 84
        sd.rounded_rectangle([x + 5, 5, x + 69, 69], 16, fill=INK)
        sd.rounded_rectangle([x, 0, x + 64, 64], 16, fill=tuple(w["accent"]), outline=INK, width=4)
    blocks.append(Block(sw, (W - sw.width) // 2, 790, first("sub") + 1.4))
    bgc = np.array(NEUTRAL, np.float32)

    def draw(t):
        f = BGA.copy(); composite(f, blocks, t); return _fade(f, t, dur, bgc, fout=0.8)
    return draw


def recall_scene(pos, total, wd, dur, mk):
    """'Do you remember?': the word and its picture, a 3.5 s think pause, then the meaning."""
    first = lambda k: mk[k][0][0]
    accent, bg = tuple(wd["accent"]), tuple(wd["bg"])
    BGA = _paper(bg, skip=lambda x, y: x > TX - 40)
    MASK, BORDER = _masks()
    art = get_art(wd["word"])
    t_in = first("head") - 0.2 if "head" in mk else 0.2
    ca, cb = mk["count"][0]
    reveal = cb - 0.1
    blocks, y = [], 0
    blocks.append(Block(pill(f"DO YOU REMEMBER?  ·  {pos} / {total}", inter("Bold", 24), PAPER, INK), TX, y, t_in)); y += 62
    blocks.append(Block(simple("Bạn còn nhớ nghĩa của từ này không?", inter("Medium", 30), MUTE, TW), TX, y, t_in + 0.3)); y += 64
    wf = gel(124, b"Bold")
    blocks.append(Block(simple(wd["word"], wf, INK, 900, 150), TX - 4, y, first("word") - 0.3,
                        alt=simple(wd["word"], wf, accent, 900, 150), hi=mk["word"])); y += 160
    ipa = simple(wd["ipa"], dejavu(40), MUTE)
    blocks.append(Block(ipa.crop(ipa.getbbox()), TX, y, first("word") + 0.4)); y += 80
    ring_pos = [TX + 8, y]
    think = Image.new("RGBA", (TW, 80), (0, 0, 0, 0))
    ImageDraw.Draw(think).text((96, 20), "Think…  ·  Suy nghĩ nhé…", font=inter("Bold", 34), fill=INK)
    blocks.append(Block(think, TX, y, ca - 0.1, reveal))
    vi = render_rich([("Tiếng Việt:", inter("Regular", 36), MUTE)] + [(x, inter("Bold", 40), accent) for x in wd["vi"].split(" ")], TW, 52)
    blocks.append(Block(vi, TX, y, reveal)); y += vi.getbbox()[3] + 24
    mm = simple(wd["meaning"], inter("Regular", 36), INK, TW, 50)
    blocks.append(Block(mm, TX, y, first("mean") + 0.2)); y += mm.getbbox()[3] + 24
    toks = [(x, inter("BoldItalic" if x.strip(".,!?\"'").lower() in wd["forms"] else "Italic", 34),
             accent if x.strip(".,!?\"'").lower() in wd["forms"] else MUTE) for x in wd["example"].split(" ")]
    ex = render_rich(toks, TW, 48)
    blocks.append(Block(ex, TX, y, first("mean") + 1.2)); y += ex.getbbox()[3]
    off = int((PY + PS / 2) - y / 2)
    for b in blocks:
        b.y += off
    ring_pos[1] += off
    bgc = np.array(bg, np.float32); inkc = np.array(INK, np.float32)

    def draw(t):
        f = BGA.copy()
        ill = art.frame(t + 4.0).reduce(2)
        pa = np.asarray(ill).astype(np.float32)
        reg = f[PY:PY + PS, PX:PX + PS]
        reg = reg * (1 - MASK) + pa * MASK
        f[PY:PY + PS, PX:PX + PS] = reg * (1 - BORDER) + inkc * BORDER
        composite(f, blocks, t)
        vis = ease((t - (ca - 0.1)) / 0.5) * (1 - ease((t - reveal) / 0.45))
        if vis > 0.003:
            prog = min(1.0, max(0.0, (t - ca) / (cb - ca)))
            pulse = 0.5 + 0.5 * math.sin(t * 6) if ca <= t <= cb else 0
            a = np.asarray(ring(prog, pulse, accent)).astype(np.float32) / 255.0
            x0, y0 = ring_pos; hh, ww = a.shape[:2]
            r2 = f[y0:y0 + hh, x0:x0 + ww]
            aa = a[..., 3:4] * vis
            f[y0:y0 + hh, x0:x0 + ww] = r2 * (1 - aa) + a[..., :3] * 255 * aa
        return _fade(f, t, dur, bgc)
    return draw


def outro_scene(dur, mk):
    first = lambda k: mk[k][0][0]
    BGA = _paper(NEUTRAL, panel=False, skip=lambda x, y: 330 < y < 760 and 150 < x < 1770)
    sub = pill("SUBSCRIBE  ·  New word every day at 6 PM", inter("Bold", 34), PAPER, NEUTRAL_ACC)
    blocks = [_centered("Great job! You learned every word today.", gel(64, b"Bold"), INK, 380, first("l1") - 0.2),
              _centered("Tuyệt vời! Hãy thử đặt một câu với một từ hôm nay nhé!", inter("Medium", 40), NEUTRAL_ACC, 490, first("l1") + 0.6),
              Block(sub, (W - sub.width) // 2, 620, first("l2") - 0.1)]
    bgc = np.array(NEUTRAL, np.float32)

    def draw(t):
        f = BGA.copy(); composite(f, blocks, t); return _fade(f, t, dur, bgc, fout=1.5)
    return draw


def _scene(spec, words, dur, mk):
    kind, a = spec
    if kind == "title":
        return title_scene(words, dur, mk)
    if kind == "word":
        return word_scene(a, len(words), words[a], dur, mk)
    if kind == "recall":
        pos, total, i = a
        return recall_scene(pos, total, words[i], dur, mk)
    return outro_scene(dur, mk)


def _render_job(job):
    spec, words, dur, mk, path = job
    render_frames(path, _scene(spec, words, dur, mk), dur, W, H, FPS)
    return path


def _complete(wd):
    """The first words (posted by hand) have no 'note' / 'tip_say': build them from the fields they do have."""
    wd = dict(wd)
    wd.setdefault("note", wd.get("note_say", ""))
    wd.setdefault("tip_say", wd.get("tip", "").replace('"', "").replace("“", "").replace("”", ""))
    return wd


def render_listen(words, out_path, seed=0, workers=None):
    """Returns (total duration, chapters [(seconds, label)])."""
    words = [_complete(w) for w in words]
    tr = tracks(words)
    plan = [("title", ("title", None), "Intro")]
    for g, idx in enumerate(groups(len(words))):
        for i in idx:
            wd = words[i]
            plan.append((f"w{i}", ("word", i), f"{wd['word']} – {wd['vi']}"))
        for k, i in enumerate(idx):
            plan.append((f"r{g}_{k}", ("recall", (k + 1, len(idx), i)), "Do you remember? · Ôn tập" if k == 0 else None))
    plan.append(("outro", ("outro", None), None))
    with tempfile.TemporaryDirectory() as tmp:
        jobs, audio_parts, chapters, t = [], [], [], 0.0
        for name, spec, label in plan:
            audio, dur, mk = tr[name]
            dur = round(dur * FPS) / FPS
            if label:
                chapters.append((t, label))
            jobs.append((spec, words, dur, mk, os.path.join(tmp, f"{len(jobs):03d}_{name}.mp4")))
            buf = np.zeros(int(round(dur * voice.SR)), np.float32)
            buf[:min(len(buf), len(audio))] = audio[:len(buf)]
            audio_parts.append(buf)
            t += dur
        print(f"Listening video: {len(words)} words, {len(jobs)} scenes, {t / 60:.1f} min. Rendering…", flush=True)
        workers = workers or os.cpu_count() or 2
        order = sorted(range(len(jobs)), key=lambda k: -jobs[k][2])     # longest scenes first
        with ProcessPoolExecutor(workers) as ex:
            for k, _ in zip(order, ex.map(_render_job, [jobs[k] for k in order])):
                pass
        vid = os.path.join(tmp, "v.mp4")
        concat([j[4] for j in jobs], vid)
        wav = os.path.join(tmp, "a.wav")
        write_wav(wav, music.mix_with_voice(np.concatenate(audio_parts), voice.SR, t, seed=seed))
        mux(vid, wav, out_path)
    return t, chapters
