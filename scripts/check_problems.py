"""Topics for the "problem first" Shorts: problems/queue.json (12:00) and problems/evening.json (18:00 test).

  python scripts/check_problems.py --status            # how many topics are waiting (low=yes/no)
  python scripts/check_problems.py --check <name> ...  # check the fields, then draw a preview sheet of each: out/problem_<name>.jpg
"""
import argparse, json, os, re, sys
from io import BytesIO
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
LOW = 6                  # one topic a day, and the scheduled task runs every 2 days
PLACES = {"home", "kitchen", "street", "cafe", "office"}
CAST = {"mai", "ben", "hoa", "nam", "linh", "tom"}
MAX_SECONDS = 38         # Instagram refuses Reels over about 40 s

def load(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return json.load(f)

def waiting(queue="queue"):
    done = {e.get("problem") for e in load("state/published.json")["published"]}
    return [n for n in load(f"problems/{queue}.json")["queue"] if n not in done]

def check_fields(name):
    errs = []
    try:
        d = load(f"problems/{name}.json")
    except Exception as e:
        return None, [f"can't read problems/{name}.json: {e}"]
    if d.get("name") != name or not re.fullmatch(r"[a-z0-9-]+", name):
        errs.append("name must match the file name (lowercase letters, numbers and dashes)")
    need = ["wrong", "right", "right_vi", "examples", "quiz"]
    if not d.get("custom"):
        need += ["place", "a", "b", "wrong_show", "wrong_vi", "react", "right_show"]
    errs += [f"missing field: {k}" for k in need if not d.get(k)]
    if errs:
        return d, errs
    if len(d["examples"]) != 2 or any(not e.get("en") or not e.get("vi") for e in d["examples"]):
        errs.append("examples: exactly 2, each with en and vi")
    if d.get("custom"):
        return d, errs
    q = d["quiz"]
    errs += [f"missing field: quiz.{k}" for k in ("vi", "blank", "answer", "answer_show") if not q.get(k)]
    if errs:
        return d, errs
    if d["place"] not in PLACES:
        errs.append(f"place must be one of {sorted(PLACES)}")
    if d["a"] not in CAST or d["b"] not in CAST or d["a"] == d["b"]:
        errs.append(f"a and b must be two different people from {sorted(CAST)}")
    for spoken, shown, where in ((d["wrong"], d["wrong_show"], "wrong"), (d["right"], d["right_show"], "right"), (q["answer"], q["answer_show"], "quiz.answer")):
        if shown.replace("|", " ") != spoken:
            errs.append(f"{where}_show must be the same text as {where}, with | where the line breaks")
    for text in (d["wrong_show"], d["right_show"], q["blank"], q["answer_show"]):
        lines = text.split("|")
        if len(lines) > 2 or max(map(len, lines)) > 20:
            errs.append(f"too long for big letters (2 lines, 20 letters each): {text}")
    if "_____" not in q["blank"]:
        errs.append("quiz.blank needs a gap: _____")
    gags = open(os.path.join(ROOT, "engine", "problem", "gags.js"), encoding="utf-8").read()
    if f"'{d.get('gag', name)}':" not in gags:
        errs.append(f"no picture for '{d.get('gag', name)}' in engine/problem/gags.js")
    return d, errs

def sheet(d, out):
    """Render small pictures of every moment. Also proves that the voice and the scene work."""
    from PIL import Image
    from engine.problem import Page, sound
    _, timing = sound.build(d)
    if timing["dur"] > MAX_SECONDS:
        raise RuntimeError(f"{timing['dur']:.0f} s is too long (limit {MAX_SECONDS} s)")
    marks = {k: v for k, v in timing["m"].items() if not k.endswith("_env")}
    times = [0] + [a + min(.6, (b - a) * .8) for a, b in marks.values()]
    with Page(d, timing) as page:
        ims = [Image.open(BytesIO(page.frame(t))).resize((324, 576)) for t in times]
        if page.errors:
            raise RuntimeError("; ".join(page.errors))
    cols = 7
    im = Image.new("RGB", (cols * 330, -(-len(ims) // cols) * 582), "white")
    for i, x in enumerate(ims):
        im.paste(x, (i % cols * 330, i // cols * 582))
    im.save(out, quality=88)
    return timing["dur"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--check", nargs="+", metavar="NAME")
    a = ap.parse_args()
    if a.check:
        os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
        bad = False
        for n in a.check:
            d, errs = check_fields(n)
            if n not in load("problems/queue.json")["queue"] + load("problems/evening.json")["queue"]:
                errs.append("not in problems/queue.json or problems/evening.json")
            if not errs:
                p = os.path.join(ROOT, "out", f"problem_{n}.jpg")
                try:
                    print(f"{n}: {sheet(d, p):.1f} s, preview {os.path.relpath(p, ROOT)}")
                except Exception as e:
                    errs.append(str(e))
            for e in errs:
                bad = True
                print(f"ERROR {n}: {e}")
        print("Fix the errors above." if bad else "All good.")
        sys.exit(1 if bad else 0)
    w = waiting()
    print(f"low={'yes' if len(w) < LOW else 'no'} waiting={len(w)}: {', '.join(w)}")
    e = waiting("evening")
    print(f"18:00 test: waiting={len(e)}: {', '.join(e)}")

if __name__ == "__main__":
    main()
