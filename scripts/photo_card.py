"""Synonym "word upgrade" photo posts for the Facebook Page (cards/cards.json).

Facebook schedules them itself, so a late GitHub run does not matter:
  python scripts/photo_card.py schedule   # book the next free slots (08:30 and 20:30 Vietnam time) for today/tomorrow
  python scripts/photo_card.py now [base] # post one card right away (the next one, or the card for <base>)
  python scripts/photo_card.py render     # only draw every card into out/cards/ (no posting)

Needs env: FB_PAGE_ID, FB_PAGE_TOKEN (same Page token as the videos; needs pages_manage_posts).
Without them it only draws the cards. Posted cards are saved in state/cards_posted.json.
"""
import json, os, sys, time
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from engine.card import make_card, rows, shown_word, LEVELS  # noqa: E402

CARDS = os.path.join(ROOT, "cards", "cards.json")
STATE = os.path.join(ROOT, "state", "cards_posted.json")
OUT = os.path.join(ROOT, "out", "cards")
VN = timezone(timedelta(hours=7))
SLOTS = [(8, 30), (20, 30)]          # Vietnam time; the videos go out at 12:00 and 18:00
API = "https://graph.facebook.com/v25.0"
HASHTAGS = "#DailyEnglish #LearnEnglish #EnglishVocabulary #HocTiengAnh #TuVungTiengAnh #Synonyms"


def load_cards():
    return json.load(open(CARDS, encoding="utf-8"))["cards"]


def load_state():
    if os.path.exists(STATE):
        return json.load(open(STATE, encoding="utf-8"))
    return {"posted": []}


def save_state(st):
    json.dump(st, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def caption(card):
    lines = [f"🇻🇳 Thay vì nói “{card['base']}” ({card['base_vi']}), thử những từ này nhé 👇", ""]
    for w in rows(card):
        lines.append(f"• {w['word']} – {w['vi']} ({LEVELS[w['level']][1]})")
    lines += ["", f"✏️ {card['fits'].replace('___', shown_word(card))}", "",
              "💬 Which one do you use most? · Bạn hay dùng từ nào nhất? Comment bên dưới nhé!",
              "💾 Save this post to review later · Lưu lại để ôn sau", "", HASHTAGS]
    return "\n".join(lines)


def next_card(cards, st, base=None):
    if base:
        for c in cards:
            if c["base"] == base:
                return c
        sys.exit(f"No card for '{base}' in cards/cards.json")
    used = {p["card"] for p in st["posted"]}
    for c in cards:
        if c["base"] not in used:
            return c
    return None


def free_slots(st, now):
    """Slots today/tomorrow that are at least 20 min away and not booked yet."""
    booked = {p.get("slot") for p in st["posted"]}
    out = []
    for day in (0, 1):
        d = (now + timedelta(days=day)).date()
        for h, m in SLOTS:
            t = datetime(d.year, d.month, d.day, h, m, tzinfo=VN)
            if t - now >= timedelta(minutes=20) and t.isoformat() not in booked:
                out.append(t)
    return out


def post_photo(path, message, when=None):
    import requests
    page, token = os.environ["FB_PAGE_ID"], os.environ["FB_PAGE_TOKEN"]
    data = {"access_token": token, "message": message}
    if when:
        data.update({"published": "false", "scheduled_publish_time": str(int(when.timestamp()))})
    with open(path, "rb") as f:
        r = requests.post(f"{API}/{page}/photos", data=data, files={"source": ("card.png", f, "image/png")}, timeout=120)
    if not r.ok:
        print(r.text, file=sys.stderr)
    r.raise_for_status()
    j = r.json()
    return j.get("post_id") or j["id"]


def render_one(card):
    os.makedirs(OUT, exist_ok=True)
    return make_card(card, os.path.join(OUT, f"{card['base'].replace(' ', '_')}.png"))


def have_keys():
    return bool(os.environ.get("FB_PAGE_ID") and os.environ.get("FB_PAGE_TOKEN"))


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "schedule"
    cards, st = load_cards(), load_state()
    now = datetime.now(VN)

    if cmd == "render":
        for c in cards:
            print(render_one(c))
        return

    if cmd == "now":
        card = next_card(cards, st, sys.argv[2] if len(sys.argv) > 2 else None)
        if not card:
            sys.exit("No cards left. Add more to cards/cards.json.")
        path = render_one(card)
        if not have_keys():
            print(f"No Facebook keys: drew {path} only."); return
        pid = post_photo(path, caption(card))
        st["posted"].append({"card": card["base"], "slot": now.isoformat(timespec="minutes"),
                             "facebook_id": pid, "state": "PUBLISHED"})
        save_state(st)
        print(f"Facebook photo OK: {card['base']} → {pid} (published now)")
        return

    if cmd == "schedule":
        slots = free_slots(st, now)
        if not slots:
            print("Every slot for today and tomorrow is already booked."); return
        for t in slots:
            card = next_card(cards, st)
            if not card:
                print("::warning::No synonym cards left. Add more to cards/cards.json."); break
            path = render_one(card)
            if not have_keys():
                print(f"No Facebook keys: drew {path} only (would post at {t:%Y-%m-%d %H:%M})."); return
            pid = post_photo(path, caption(card), when=t)
            st["posted"].append({"card": card["base"], "slot": t.isoformat(), "facebook_id": pid, "state": "SCHEDULED"})
            save_state(st)
            print(f"Facebook photo OK: {card['base']} → {pid} (scheduled {t:%Y-%m-%d %H:%M} Vietnam time)")
        left = len(cards) - len({p['card'] for p in st['posted']})
        print(f"Cards left: {left}")
        if left < 6:
            print(f"::warning::Only {left} synonym cards left. Add more to cards/cards.json.")
        return

    sys.exit(__doc__)


if __name__ == "__main__":
    try:
        main()
    except KeyError as e:
        print(f"Missing secret {e}. See SETUP.md.", file=sys.stderr); sys.exit(1)
