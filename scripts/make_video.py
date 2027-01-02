"""Decide what today's post is, render it, and write out/meta.json.

18:00 cycle (repeats): 5 x word Short  ->  long video (those 5 words)
      Test (Jan 2027): while problems/evening.json still has topics, 18:00 is a "problem first" Short too.
      When they are used up (or the video can't be made) the word Shorts continue by themselves.
12:00 slot (every day, --kind review): the next "problem first" Short from problems/queue.json
      (a sentence learners often say wrong). When that queue is empty, or the video can't be made,
      a review of words already posted: "Do you remember?" (recall) or an A/B/C quiz, alternating.

Usage:
  python scripts/make_video.py                 # automatic: next item in the cycle
  python scripts/make_video.py --kind word --word cozy
  python scripts/make_video.py --kind quiz --words stroll,sip,doze,soothing,linger
  python scripts/make_video.py --kind long --words stroll,sip,doze,soothing,linger
  python scripts/make_video.py --kind review                 # today's 12:00 review
  python scripts/make_video.py --kind problem --problem im-boring
  python scripts/make_video.py --kind story --story rainy-evening
  python scripts/make_video.py --kind listen                 # relaxing listening video: every public word
  python scripts/make_video.py --kind listen --words cozy,sip,doze

Stories (stories/<name>.json, order in stories/queue.json) go out in the 12:00 slot on Tue/Thu/Sun (STORY_DAYS),
once every word in the story has already been posted. A story is recorded as a review post
with style "story", so the rest of the pipeline treats it like any other 12:00 post.
"""
import argparse, json, os, random, sys
from datetime import datetime, timedelta, timezone
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

BATCH = 5
# Weekly long video: paused again (Dec 2026) while the listening-video test runs (2-3 weeks of stats).
# Set LONG_VIDEO=on to bring it back; it then posts to YouTube only (Facebook/Instagram/TikTok skip it).
LONG_VIDEO = os.environ.get("LONG_VIDEO", "off").lower() == "on"
# 12:00 slot: a story on these weekdays (Mon=0 ... Sun=6) when one is ready; other days recall/quiz.
STORY_DAYS = {1, 3, 6}      # Tue, Thu, Sun
from scripts.captions import word_meta, quiz_meta, long_meta, review_meta, story_meta, listen_meta, problem_meta
VN = timezone(timedelta(hours=7))

def load(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return json.load(f)

def word(w):
    return load(f"words/{w}.json")

def plan():
    """Return ("word", "<w>") | ("long", [words]) | (None, reason). (The quiz now lives in the 12:00 review.)"""
    pub = load("state/published.json")["published"]
    last = max([i for i, e in enumerate(pub) if e.get("kind") in ("long", "batch_closed")] or [-1])
    since = pub[last + 1:]
    batch = [e["word"] for e in since if e.get("kind", "word") == "word"]
    posted = {e["word"] for e in pub if e.get("kind", "word") == "word" and "word" in e}
    queue = [w for w in load("words/queue.json")["queue"] if w not in posted]
    if not LONG_VIDEO:
        return ("word", queue[0]) if queue else (None, "Queue is empty: add words to words/queue.json")
    if len(batch) < BATCH:
        if queue:
            return "word", queue[0]
        if len(batch) >= 3:          # queue ran dry: still finish the cycle with what we have
            return "long", batch
        return None, "Queue is empty: add words to words/queue.json"
    return "long", batch[-BATCH:]     # the newest 5 (older ones from the paused weeks are skipped)

def public_words(now=None):
    """Words already public (in the order they were posted). A word scheduled for later today is left out."""
    now = now or datetime.now(VN)
    seen = []
    for e in load("state/published.json")["published"]:
        if e.get("kind", "word") != "word" or "word" not in e:
            continue
        at = e.get("publish_at")
        if at and datetime.fromisoformat(at) > now:
            continue
        if e["word"] not in seen:
            seen.append(e["word"])
    return seen

def story(name):
    return load(f"stories/{name}.json")

def next_story(public_words):
    """First story in the queue that hasn't been posted and only uses words that are already public."""
    pub = load("state/published.json")["published"]
    done = {e.get("story") for e in pub if e.get("style") == "story"}
    for name in load("stories/queue.json")["queue"]:
        if name in done:
            continue
        if all(l["word"] in public_words for l in story(name)["lines"]):
            return name
    return None

def next_problem(queue="queue"):
    """First topic that hasn't been posted yet, from problems/queue.json (12:00) or problems/evening.json (18:00 test)."""
    done = {e.get("problem") for e in load("state/published.json")["published"]}
    return next((n for n in load(f"problems/{queue}.json")["queue"] if n not in done), None)

def plan_review(day=None):
    """Story days (Tue/Thu/Sun): the next ready story, if any. Otherwise pick 3 words that are already public,
    mostly recent ones. Even days: recall, odd days: quiz."""
    day = day or datetime.now(VN).date()
    now = datetime.now(VN)
    pub = load("state/published.json")["published"]
    seen = []
    for e in pub:
        if e.get("kind", "word") != "word" or "word" not in e:
            continue
        at = e.get("publish_at")
        if at and datetime.fromisoformat(at) > now:      # not public yet (e.g. today's 18:00 word)
            continue
        if e["word"] not in seen:
            seen.append(e["word"])
    if len(seen) < 3:
        return None, "Need at least 3 posted words for a review"
    if day.weekday() in STORY_DAYS:
        name = next_story(set(seen))
        if name:
            return "story", name
    pool = seen[-10:]
    rng = random.Random(day.toordinal())
    style = "recall" if day.toordinal() % 2 == 0 else "quiz"
    if style == "quiz":
        return style, rng.sample(pool, min(5, len(pool)))
    return style, rng.sample(pool, 2)   # 2 words keeps it under 40 s (Instagram limit)

def meta_word(wd):
    return {"kind": "word", "word": wd["word"], "words": [wd["word"]], **word_meta(wd)}

def meta_quiz(words, qs):
    return {"kind": "quiz", "words": [w["word"] for w in words], **quiz_meta(words),
            "answers": [q["answer"]["word"] for q in qs]}

def meta_long(words, chapters):
    return {"kind": "long", "words": [w["word"] for w in words], **long_meta(words, chapters)}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", choices=["auto", "word", "quiz", "long", "review", "story", "problem", "listen"], default="auto")
    ap.add_argument("--style", choices=["recall", "quiz"], help="for --kind review (default: by date)")
    ap.add_argument("--story", help="for --kind story: stories/<name>.json (empty = next ready story)")
    ap.add_argument("--problem", help="for --kind problem: problems/<name>.json (empty = next in the queue)")
    ap.add_argument("--word")
    ap.add_argument("--words", help="comma-separated, for quiz/long")
    ap.add_argument("--out", default=os.path.join(ROOT, "out"))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    kind, arg, style = a.kind, None, None
    if kind == "auto":
        if a.word:
            kind, arg = "word", a.word
        elif next_problem("evening"):
            # Recorded as "quiz": both should_run.py and the nightly Claude task count that as today's 18:00 post.
            kind, style, arg = "quiz", "problem", next_problem("evening")
        else:
            kind, arg = plan()
            if kind is None:
                print(arg, file=sys.stderr); sys.exit(2)
    elif kind == "word":
        arg = a.word or plan()[1]
    elif kind == "story":
        kind, style, arg = "review", "story", a.story
        if not arg:
            pub = load("state/published.json")["published"]
            arg = next_story({e["word"] for e in pub if e.get("kind", "word") == "word" and "word" in e})
            if not arg:
                print("No story ready: add one to stories/queue.json (all its words must be posted)", file=sys.stderr); sys.exit(2)
    elif kind == "problem":
        kind, style, arg = "review", "problem", a.problem or next_problem()
        if not arg:
            print("No topic left: add one to problems/queue.json", file=sys.stderr); sys.exit(2)
    elif kind == "review" and not a.style and not a.words and next_problem():
        style, arg = "problem", next_problem()
    elif kind == "review":
        style, arg = plan_review()
        if style is None:
            print(arg, file=sys.stderr); sys.exit(2)
        if a.style:
            style = a.style
            if not isinstance(arg, list):          # today was a story day, but a word review was asked for
                arg = plan_review(datetime.now(VN).date() - timedelta(days=1))[1]
        if a.words:
            arg = a.words.split(",")
    elif kind == "listen":
        arg = a.words.split(",") if a.words else public_words()
        if len(arg) < 3:
            print("Need at least 3 public words for a listening video", file=sys.stderr); sys.exit(2)
    else:
        arg = a.words.split(",") if a.words else plan()[1]

    if style == "problem":
        try:
            from engine.problem import render_problem
            tp = load(f"problems/{arg}.json")
            video = os.path.join(a.out, "problem.mp4")
            dur = render_problem(tp, video, preview_png=os.path.join(a.out, "problem.png"))
            # recorded as a normal 12:00 (review) or 18:00 (quiz) post, so the upload steps need no special case
            meta = {"kind": kind, "style": "problem", "problem": arg, "words": [arg], **problem_meta(tp)}
        except Exception as e:
            if a.kind == "problem":        # asked for by hand: show the error
                raise
            print(f"::warning::problem video '{arg}' failed ({e}); making the usual post instead")
            if kind == "quiz":             # 18:00: the next word Short
                style = None
                kind, arg = plan()
            else:
                style, arg = plan_review()
            if kind is None or (kind == "review" and style is None):
                print(arg, file=sys.stderr); sys.exit(2)

    if style == "problem":
        pass
    elif kind == "review" and style == "story":
        from engine.story import render_story
        st = story(arg)
        words = [word(l["word"]) for l in st["lines"]]
        video = os.path.join(a.out, "story.mp4")
        dur, _ = render_story(st, words, video, music_seed=sum(map(ord, arg)),
                              preview_png=os.path.join(a.out, "story.png"))
        meta = {"kind": "review", "style": "story", "story": arg, "words": [w["word"] for w in words],
                **story_meta(st, words)}
    elif kind == "review":
        words = [word(w) for w in arg]
        seed = datetime.now(VN).date().toordinal()
        if style == "recall":
            from engine.recall import render_recall
            words = words[:2]
            video = os.path.join(a.out, "review.mp4")
            dur = render_recall(words, video, seed=seed, preview_png=os.path.join(a.out, "review.png"))
        else:
            from engine.quiz import render_quiz
            video = os.path.join(a.out, "review.mp4")
            dur, qs = render_quiz(words, video, seed=seed, preview_png=os.path.join(a.out, "review.png"))
            words = [q["answer"] for q in qs] + [w for w in words if w not in [q["answer"] for q in qs]]
        meta = {"kind": "review", "style": style, "words": [w["word"] for w in words], **review_meta(style, words)}
    elif kind == "word":
        from engine.short import render_short
        wd = word(arg)
        video = os.path.join(a.out, f"{arg}.mp4")
        dur = render_short(wd, video, music_seed=sum(map(ord, arg)), preview_png=os.path.join(a.out, f"{arg}.png"))
        meta = meta_word(wd)
    elif kind == "quiz":
        from engine.quiz import render_quiz
        words = [word(w) for w in arg]
        video = os.path.join(a.out, "quiz.mp4")
        seed = sum(map(ord, "".join(arg)))
        dur, qs = render_quiz(words, video, seed=seed, preview_png=os.path.join(a.out, "quiz.png"))
        meta = meta_quiz(words, qs)
    elif kind == "listen":
        from engine.listen import render_listen
        from engine.thumbnail import make_long_thumbnail
        words = [word(w) for w in arg]
        video = os.path.join(a.out, "listen.mp4")
        dur, chapters = render_listen(words, video, seed=len(arg) + 11)
        meta = {"kind": "listen", "words": [w["word"] for w in words], **listen_meta(words, chapters, dur)}
        mins = max(1, round(dur / 60))
        meta["thumbnail"] = make_long_thumbnail(
            words, os.path.join(a.out, "listen_thumbnail.png"), big=(f"{mins} Minutes", "Relaxing"),
            sub=f"English listening · {len(words)} words", vn=f"Nghe {len(words)} từ vựng thư giãn", max_pills=5)
    else:
        from engine.long import render_long
        words = [word(w) for w in arg]
        video = os.path.join(a.out, "weekly.mp4")
        dur, chapters = render_long(words, video, seed=len(arg) + sum(map(ord, arg[0])))
        meta = meta_long(words, chapters)
        from engine.thumbnail import make_long_thumbnail
        meta["thumbnail"] = make_long_thumbnail(words, os.path.join(a.out, "weekly_thumbnail.png"))
    meta.update({"video": video, "duration": round(dur, 2)})
    with open(os.path.join(a.out, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    print(f"Rendered {kind}: {meta['words']} ({dur:.1f}s) -> {video}")

if __name__ == "__main__":
    main()
