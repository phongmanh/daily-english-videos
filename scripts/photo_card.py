"""Synonym "word upgrade" photo post on the Facebook Page, one a day at 07:00 Vietnam time.

The card is built from YESTERDAY's word of the day (the "card" field in words/<word>.json), with that
word highlighted and a link to its video. If yesterday's word has no card (nouns like "lantern"),
or there was no word video, the next card from cards/cards.json is used instead.

Facebook schedules the post itself, so a late GitHub run does not matter:
  python scripts/photo_card.py schedule    # book the free slots for today/tomorrow
  python scripts/photo_card.py now [base]  # post one card right away (yesterday's word, or the card for <base>)
  python scripts/photo_card.py cancel BASE # delete a booked post that hasn't gone out yet
  python scripts/photo_card.py render      # only draw every card into out/cards/ (no posting)

Needs env: FB_PAGE_ID, FB_PAGE_TOKEN (same Page token as the videos; needs pages_manage_posts).
Without them it only draws the cards. Posted cards are saved in state/cards_posted.json.
"""
import json, os, sys
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from engine.card import make_card, rows, shown_word, LEVELS  # noqa: E402

CARDS = os.path.join(ROOT, "cards", "cards.json")
STATE = os.path.join(ROOT, "state", "cards_posted.json")
PUBLISHED = os.path.join(ROOT, "state", "published.json")
WORDS = os.path.join(ROOT, "words")
OUT = os.path.join(ROOT, "out", "cards")
VN = timezone(timedelta(hours=7))
SLOTS = [(7, 0)]                     # Vietnam time; the videos go out at 12:00 and 18:00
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


def used_bases(st):
    return {p["card"] for p in st["posted"]}


def caption(card):
    lines = []
    if card.get("video_word"):
        lines += [f"📺 Từ của ngày hôm qua: “{card['video_word']}”. Cùng học thêm các từ cùng nghĩa nhé!", ""]
    lines += [f"🇻🇳 Thay vì nói “{card['base']}” ({card['base_vi']}), thử những từ này nhé 👇", ""]
    for w in rows(card):
        lines.append(f"• {w['word']} – {w['vi']} ({LEVELS[w['level']][1]})")
    lines += ["", f"✏️ {card['fits'].replace('___', shown_word(card))}", ""]
    if card.get("video_fb"):
        lines += [f"▶️ Xem lại video “{card['video_word']}”: https://www.facebook.com/reel/{card['video_fb']}", ""]
    lines += ["💬 Which one do you use most? · Bạn hay dùng từ nào nhất? Comment bên dưới nhé!",
              "💾 Save this post to review later · Lưu lại để ôn sau", "", HASHTAGS]
    return "\n".join(lines)


def word_of_day(day):
    """The 18:00 word video that went out on <day> (Vietnam date): (word, facebook_id) or (None, None)."""
    if not os.path.exists(PUBLISHED):
        return None, None
    for e in reversed(json.load(open(PUBLISHED, encoding="utf-8"))["published"]):
        if e.get("kind") == "word" and e.get("publish_at", "")[:10] == day.isoformat():
            return e["word"], e.get("facebook_id") or None
    return None, None


def word_card(word, fb_id):
    p = os.path.join(WORDS, f"{word}.json")
    if not os.path.exists(p):
        return None
    c = json.load(open(p, encoding="utf-8")).get("card")
    if not c:
        return None
    c = dict(c, show=word, video_word=word)
    if fb_id:
        c["video_fb"] = fb_id
    return c


def list_card(cards, st, base=None):
    if base:
        for c in cards:
            if c["base"] == base:
                return c
        sys.exit(f"No card for '{base}' in cards/cards.json")
    used = used_bases(st)
    return next((c for c in cards if c["base"] not in used), None)


def card_for(day, cards, st):
    """Card for a post on <day>: yesterday's word if it has a card, else the next list card."""
    word, fb = word_of_day(day - timedelta(days=1))
    if word:
        c = word_card(word, fb)
        if c and c["base"] not in used_bases(st):
            return c
        print(f"Yesterday's word '{word}' has no card (or it was used): using the next card from cards.json.")
    return list_card(cards, st)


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


def fb_token():
    return os.environ["FB_PAGE_ID"], os.environ["FB_PAGE_TOKEN"]


def post_photo(path, message, when=None):
    import requests
    page, token = fb_token()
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


def delete_post(post_id):
    import requests
    _, token = fb_token()
    r = requests.delete(f"{API}/{post_id}", params={"access_token": token}, timeout=60)
    if not r.ok:
        print(r.text, file=sys.stderr)
    r.raise_for_status()


def render_one(card):
    os.makedirs(OUT, exist_ok=True)
    return make_card(card, os.path.join(OUT, f"{card['base'].replace(' ', '_')}.png"))


def have_keys():
    return bool(os.environ.get("FB_PAGE_ID") and os.environ.get("FB_PAGE_TOKEN"))


def record(st, card, slot, pid, state):
    e = {"card": card["base"], "slot": slot, "facebook_id": pid, "state": state}
    if card.get("video_word"):
        e["word"] = card["video_word"]
    st["posted"].append(e)
    save_state(st)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "schedule"
    arg = sys.argv[2] if len(sys.argv) > 2 else None
    cards, st = load_cards(), load_state()
    now = datetime.now(VN)

    if cmd == "render":
        for c in cards:
            print(render_one(c))
        for f in sorted(os.listdir(WORDS)):
            if f.endswith(".json") and f != "queue.json":
                c = word_card(f[:-5], None)
                if c:
                    print(render_one(c))
        return

    if cmd == "cancel":
        if not arg:
            sys.exit("Usage: photo_card.py cancel <base word>")
        hits = [p for p in st["posted"] if p["card"] == arg and p["state"] == "SCHEDULED"
                and datetime.fromisoformat(p["slot"]) > now]
        if not hits:
            sys.exit(f"No booked post for '{arg}' that is still waiting.")
        for p in hits:
            delete_post(p["facebook_id"])
            st["posted"].remove(p)
            print(f"Deleted the booked '{arg}' post for {p['slot']} ({p['facebook_id']})")
        save_state(st)
        return

    if cmd == "now":
        card = list_card(cards, st, arg) if arg else card_for(now.date(), cards, st)
        if not card:
            sys.exit("No cards left. Add more to cards/cards.json.")
        path = render_one(card)
        if not have_keys():
            print(f"No Facebook keys: drew {path} only."); print(caption(card)); return
        pid = post_photo(path, caption(card))
        record(st, card, now.isoformat(timespec="minutes"), pid, "PUBLISHED")
        print(f"Facebook photo OK: {card['base']} → {pid} (published now)")
        return

    if cmd == "schedule":
        slots = free_slots(st, now)
        if not slots:
            print("Every slot for today and tomorrow is already booked."); return
        for t in slots:
            card = card_for(t.date(), cards, st)
            if not card:
                print("::warning::No synonym cards left. Add more to cards/cards.json."); break
            path = render_one(card)
            if not have_keys():
                print(f"No Facebook keys: drew {path} only (would post at {t:%Y-%m-%d %H:%M}).")
                print(caption(card)); return
            pid = post_photo(path, caption(card), when=t)
            record(st, card, t.isoformat(), pid, "SCHEDULED")
            src = f"yesterday's word '{card['video_word']}'" if card.get("video_word") else "cards.json"
            print(f"Facebook photo OK: {card['base']} ({src}) → {pid} (scheduled {t:%Y-%m-%d %H:%M} Vietnam time)")
        left = len([c for c in cards if c["base"] not in used_bases(st)])
        print(f"Backup cards left in cards.json: {left}")
        if left < 6:
            print(f"::warning::Only {left} backup synonym cards left. Add more to cards/cards.json.")
        return

    sys.exit(__doc__)


if __name__ == "__main__":
    try:
        main()
    except KeyError as e:
        print(f"Missing secret {e}. See SETUP.md.", file=sys.stderr); sys.exit(1)
