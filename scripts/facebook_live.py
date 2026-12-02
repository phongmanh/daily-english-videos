"""Facebook test: scheduled posts vs posts published live at posting time.

Facebook showed our scheduled (API) Reels to far fewer people than Reels posted by hand
(Dec 2026: 3-34 plays vs ~250). To find out whether scheduling is the reason, the posting
days alternate:
  scheduled  - the night run uploads the Reel and Facebook publishes it at 12:00 / 18:00 (as before)
  live       - the night run only saves a note in state/pending_facebook.json; the 11:47 / 17:47
               "Publish Instagram" run downloads the video from the night run and publishes it
               right away, like posting by hand.
Each post is tagged with fb_mode in state/published.json, and collect_stats.py shows it.
Set FB_TEST=off to stop the test (everything goes back to scheduled).

Usage:
  python scripts/facebook_live.py mode --publish-at 2026-12-03T18:00:00+07:00   # prints scheduled|live
  python scripts/facebook_live.py save out/meta.json --publish-at ... --run-id 123 --artifact word-sip
  python scripts/facebook_live.py publish      # needs GH_TOKEN, GITHUB_REPOSITORY, FB_PAGE_ID, FB_PAGE_TOKEN
"""
import argparse, json, os, subprocess, sys, tempfile, time
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
PENDING = os.path.join(ROOT, "state", "pending_facebook.json")
PUBLISHED = os.path.join(ROOT, "state", "published.json")


def mode(publish_at):
    if os.environ.get("FB_TEST", "on").lower() == "off" or not publish_at:
        return "scheduled"
    day = datetime.fromisoformat(publish_at).date()
    return "live" if day.toordinal() % 2 else "scheduled"


def load():
    return json.load(open(PENDING, encoding="utf-8")) if os.path.exists(PENDING) else []


def save(items):
    if items:
        json.dump(items, open(PENDING, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    elif os.path.exists(PENDING):
        os.remove(PENDING)


def out(key, value):
    f = os.environ.get("GITHUB_OUTPUT")
    if f:
        with open(f, "a") as fh:
            fh.write(f"{key}={value}\n")


def record(item, fb_id):
    data = json.load(open(PUBLISHED, encoding="utf-8"))
    for e in reversed(data["published"]):
        if e.get("kind", "word") == item["kind"] and e.get("publish_at") == item["publish_at"]:
            e["facebook_id"] = fb_id
            e["fb_mode"] = "live"
            break
    json.dump(data, open(PUBLISHED, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def cmd_save(a):
    meta = json.load(open(a.meta, encoding="utf-8"))
    items = load()
    items.append({"run_id": a.run_id, "artifact": a.artifact, "kind": meta["kind"], "words": meta["words"],
                  "video": os.path.basename(meta["video"]), "publish_at": a.publish_at,
                  "created": int(time.time())})
    save(items)
    print(f"Facebook (live test day): will be published at {a.publish_at} by the Publish Instagram run")
    out("facebook_pending", a.artifact)


def cmd_publish(a):
    from scripts.upload_facebook import post_reel, post_video
    items = load()
    if not items:
        print("Nothing waiting for Facebook.")
        return
    page, token = os.environ["FB_PAGE_ID"], os.environ["FB_PAGE_TOKEN"]
    keep, errors = [], []
    for p in items:
        label = f"{p['kind']} {'-'.join(p['words'])}"
        if time.time() - p["created"] > 2.5 * 86400:
            errors.append(f"{label}: the video copy expired (3 days); post it by hand"); continue
        if datetime.fromisoformat(p["publish_at"]).timestamp() - time.time() > 30 * 60:
            keep.append(p); continue
        with tempfile.TemporaryDirectory() as tmp:
            r = subprocess.run(["gh", "run", "download", str(p["run_id"]), "-n", p["artifact"], "-D", tmp,
                                "-R", os.environ["GITHUB_REPOSITORY"]], capture_output=True, text=True)
            meta_path = os.path.join(tmp, "meta.json")
            if r.returncode != 0 or not os.path.exists(meta_path):
                errors.append(f"{label}: could not download the video ({r.stderr.strip()[:200]})")
                keep.append(p); continue
            meta = json.load(open(meta_path, encoding="utf-8"))
            meta["video"] = os.path.join(tmp, p["video"])
            try:
                post = post_video if meta["kind"] == "long" else post_reel
                fb_id, state = post(meta, page, token, None)      # None = publish now
            except Exception as e:
                errors.append(f"{label}: {e}"); keep.append(p); continue
        record(p, fb_id)
        print(f"Facebook published live: {fb_id} ({label})")
        out("facebook_id", fb_id)
    save(keep)
    if errors:
        sys.exit("Facebook problems:\n" + "\n".join(errors))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("mode"); m.add_argument("--publish-at", default="")
    s = sub.add_parser("save"); s.add_argument("meta"); s.add_argument("--publish-at", required=True)
    s.add_argument("--run-id", required=True); s.add_argument("--artifact", required=True)
    sub.add_parser("publish")
    a = ap.parse_args()
    if a.cmd == "mode":
        print(mode(a.publish_at))
    elif a.cmd == "save":
        cmd_save(a)
    else:
        cmd_publish(a)


if __name__ == "__main__":
    main()
