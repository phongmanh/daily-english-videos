"""Check the synonym cards before pushing: the shape of every card, and that it draws without overflowing.
Checks cards/cards.json (backup list) and the "card" field of every words/<word>.json.

  python scripts/check_cards.py               # check every card, draw them into out/cards/
  python scripts/check_cards.py tired snuggle # check only these (a base word, or a word file name)

It cannot know if two words really mean the same thing. That is the "fits" test in cards/README.md:
read the sentence with each word in the blank, and every one must sound natural and keep the meaning.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from engine.card import make_card, CardTooLong, LEVELS  # noqa: E402

cards = json.load(open(os.path.join(ROOT, "cards", "cards.json"), encoding="utf-8"))["cards"]
word_cards = {}
for f in sorted(os.listdir(os.path.join(ROOT, "words"))):
    if f.endswith(".json") and f != "queue.json":
        c = json.load(open(os.path.join(ROOT, "words", f), encoding="utf-8")).get("card")
        if c:
            word_cards[f[:-5]] = c
only = set(sys.argv[1:])
errors = []
seen = set()
os.makedirs(os.path.join(ROOT, "out", "cards"), exist_ok=True)

for owner, c in [(None, c) for c in cards] + [(w, dict(c, show=w)) for w, c in word_cards.items()]:
    b = c.get("base", "?")
    if owner is None:
        if b in seen:
            errors.append(f"{b}: this base word is in cards.json twice")
        seen.add(b)
    if only and b not in only and owner not in only:
        continue
    if owner and owner not in [w.get("word") for w in c.get("words", [])]:
        errors.append(f"words/{owner}.json: the card must include the word '{owner}' itself")
        continue
    for k in ("base", "base_vi", "base_strength", "fits", "words"):
        if k not in c:
            errors.append(f"{b}: missing '{k}'")
    if "words" not in c:
        continue
    if c.get("fits", "").count("___") != 1:
        errors.append(f"{b}: 'fits' needs exactly one ___ (the blank)")
    if not 2 <= len(c["words"]) <= 4:
        errors.append(f"{b}: needs 2-4 words, has {len(c['words'])}")
    if not 1 <= c.get("base_strength", 0) <= 5:
        errors.append(f"{b}: base_strength must be 1-5")
    names = [w.get("word") for w in c["words"]]
    if len(set(names)) != len(names):
        errors.append(f"{b}: a word is listed twice")
    if c.get("show") and c["show"] not in names:
        errors.append(f"{b}: 'show' must be one of the words")
    for w in c["words"]:
        n = w.get("word", "?")
        if n == b:
            errors.append(f"{b}: '{n}' is the base word itself")
        if w.get("level") not in LEVELS:
            errors.append(f"{b}/{n}: level must be one of {list(LEVELS)}")
        if not 1 <= w.get("strength", 0) <= 5:
            errors.append(f"{b}/{n}: strength must be 1-5")
        if not w.get("vi"):
            errors.append(f"{b}/{n}: missing 'vi'")
    try:
        make_card(c, os.path.join(ROOT, "out", "cards", f"{b.replace(' ', '_')}.png"))
    except CardTooLong as e:
        errors.append(f"{b}: does not fit on the card: {e}")
    print(f"{b}: " + c["fits"].replace("___", "[" + " / ".join(names) + "]"))

if errors:
    print("\n" + "\n".join("ERROR " + e for e in errors))
    sys.exit(1)
print(f"\nAll good. Look at the pictures in out/cards/.")
