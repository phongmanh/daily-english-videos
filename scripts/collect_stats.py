"""Collect channel stats from YouTube, Facebook and Instagram (read-only).

Writes:
  stats/latest.json               full snapshot (every video + channel totals)
  stats/history/YYYY-MM-DD.json   same snapshot, one per day (to see growth over time)
  stats/summary.md                easy-to-read tables

Needs env (same secrets as the upload runs):
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
      the refresh token must include the read scopes (run scripts/get_youtube_token.py again once)
  FB_PAGE_ID, FB_PAGE_TOKEN
      Page token with read_insights (+ instagram_manage_insights for Instagram)
A platform whose secrets or permissions are missing is skipped with a warning; the others still run.

Usage: python scripts/collect_stats.py [--days 90]
"""
import argparse, json, os, sys
from datetime import datetime, timedelta, timezone
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "stats")
PUBLISHED = os.path.join(ROOT, "state", "published.json")
VN = timezone(timedelta(hours=7))
V = "v25.0"
API = f"https://graph.facebook.com/{V}"
YT_SCOPES = ["https://www.googleapis.com/auth/youtube.readonly",
             "https://www.googleapis.com/auth/yt-analytics.readonly"]


def warn(msg):
    print(f"::warning::{msg}", file=sys.stderr)


# ---------- which post is which (from state/published.json) ----------

def post_index():
    """id -> {kind, label, publish_at} for every platform id we posted."""
    idx = {}
    try:
        entries = json.load(open(PUBLISHED, encoding="utf-8"))["published"]
    except Exception:
        return idx
    for e in entries:
        kind = e.get("kind")
        if kind == "batch_closed":
            continue
        if e.get("style"):
            kind = f"{kind}-{e['style']}"          # review-quiz / review-recall
        label = e.get("word") or e.get("story") or ", ".join(e.get("words", []))
        info = {"kind": kind, "label": label, "publish_at": e.get("publish_at", "")}
        for key in ("youtube_id", "facebook_id", "instagram_id"):
            if e.get(key):
                idx[e[key]] = info
    return idx


# ---------- YouTube ----------

def youtube(days, idx):
    try:
        from google.oauth2.credentials import Credentials
        from googleapiclient.discovery import build
        creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"],
                            token_uri="https://oauth2.googleapis.com/token",
                            client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
                            scopes=YT_SCOPES)
        data = build("youtube", "v3", credentials=creds, cache_discovery=False)
        ch = data.channels().list(part="snippet,statistics,contentDetails", mine=True).execute()["items"][0]
    except KeyError as e:
        warn(f"YouTube skipped: secret {e} not set"); return None
    except Exception as e:
        warn(f"YouTube skipped: {e}. If it says 'invalid_scope' or 'insufficient', run "
             "scripts/get_youtube_token.py again and update YT_REFRESH_TOKEN (see SETUP.md).")
        return None

    out = {"channel": {"title": ch["snippet"]["title"],
                       "subscribers": int(ch["statistics"].get("subscriberCount", 0)),
                       "views": int(ch["statistics"].get("viewCount", 0)),
                       "videos": int(ch["statistics"].get("videoCount", 0))},
           "videos": [], "daily": []}

    # All uploads (live counts from the Data API; Analytics lags 1-3 days)
    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, token = [], None
    while True:
        r = data.playlistItems().list(part="contentDetails", playlistId=uploads, maxResults=50, pageToken=token).execute()
        ids += [i["contentDetails"]["videoId"] for i in r["items"]]
        token = r.get("nextPageToken")
        if not token:
            break
    videos = {}
    for i in range(0, len(ids), 50):
        r = data.videos().list(part="snippet,statistics,contentDetails,status", id=",".join(ids[i:i + 50])).execute()
        for v in r["items"]:
            s = v["statistics"]
            info = idx.get(v["id"], {})
            videos[v["id"]] = {
                "id": v["id"], "title": v["snippet"]["title"],
                "kind": info.get("kind", "manual"), "label": info.get("label", ""),
                "published": v["status"].get("publishAt") or v["snippet"]["publishedAt"],
                "privacy": v["status"]["privacyStatus"],
                "duration": v["contentDetails"]["duration"],
                "views": int(s.get("viewCount", 0)), "likes": int(s.get("likeCount", 0)),
                "comments": int(s.get("commentCount", 0)),
            }

    # Watch time, retention, shares, subs per video (YouTube Analytics API)
    end = datetime.now(VN).date()
    start = end - timedelta(days=days)
    try:
        an = build("youtubeAnalytics", "v2", credentials=creds, cache_discovery=False)
        r = an.reports().query(ids="channel==MINE", startDate=str(start), endDate=str(end), dimensions="video",
                               metrics="views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,"
                                       "shares,subscribersGained",
                               sort="-views", maxResults=200).execute()
        cols = [c["name"] for c in r["columnHeaders"]]
        for row in r.get("rows", []):
            d = dict(zip(cols, row))
            v = videos.get(d["video"])
            if v:
                v.update({"watch_minutes": round(d["estimatedMinutesWatched"], 1),
                          "avg_view_seconds": d["averageViewDuration"],
                          "avg_view_percent": round(d["averageViewPercentage"], 1),
                          "shares": d["shares"], "subs_gained": d["subscribersGained"]})
        r = an.reports().query(ids="channel==MINE", startDate=str(start), endDate=str(end), dimensions="day",
                               metrics="views,estimatedMinutesWatched,subscribersGained,subscribersLost",
                               sort="day").execute()
        cols = [c["name"] for c in r["columnHeaders"]]
        out["daily"] = [dict(zip(cols, row)) for row in r.get("rows", [])]
        r = an.reports().query(ids="channel==MINE", startDate=str(start), endDate=str(end),
                               dimensions="insightTrafficSourceType", metrics="views", sort="-views").execute()
        out["traffic_sources"] = {row[0]: row[1] for row in r.get("rows", [])}
        r = an.reports().query(ids="channel==MINE", startDate=str(start), endDate=str(end),
                               dimensions="country", metrics="views", sort="-views", maxResults=10).execute()
        out["top_countries"] = {row[0]: row[1] for row in r.get("rows", [])}
    except Exception as e:
        warn(f"YouTube Analytics part skipped: {e}")

    out["videos"] = sorted(videos.values(), key=lambda v: v["published"])
    return out


# ---------- Facebook ----------

def fb_get(path, **params):
    params["access_token"] = os.environ["FB_PAGE_TOKEN"]
    r = requests.get(f"{API}/{path}", params=params, timeout=60)
    if not r.ok:
        raise RuntimeError(f"{r.status_code} {r.text[:300]}")
    return r.json()


def fb_list(path, **params):
    items, url = [], None
    d = fb_get(path, limit=100, **params)
    while True:
        items += d.get("data", [])
        url = d.get("paging", {}).get("next")
        if not url:
            return items
        d = requests.get(url, timeout=60).json()


def flat_insights(rows):
    """[{name, values:[{value}]}] -> {name: value}"""
    out = {}
    for m in rows:
        vals = m.get("values") or []
        if vals:
            out[m["name"]] = vals[-1].get("value")
        elif "total_value" in m:
            out[m["name"]] = m["total_value"].get("value")
    return out


def facebook(days, idx):
    try:
        page = os.environ["FB_PAGE_ID"]
        p = fb_get(page, fields="name,followers_count,fan_count")
    except KeyError as e:
        warn(f"Facebook skipped: secret {e} not set"); return None
    except Exception as e:
        warn(f"Facebook skipped: {e}"); return None
    out = {"page": {"name": p.get("name"), "followers": p.get("followers_count"), "likes": p.get("fan_count")},
           "videos": [], "daily": {}}

    since = int((datetime.now(timezone.utc) - timedelta(days=days)).timestamp())
    try:
        vids = fb_list(f"{page}/videos", fields="id,title,description,created_time,length,permalink_url",
                       since=since)
    except Exception as e:
        warn(f"Facebook video list skipped: {e}"); vids = []
    missing_perm = False
    for v in vids:
        info = idx.get(v["id"], {})
        row = {"id": v["id"], "kind": info.get("kind", "manual"), "label": info.get("label", ""),
               "title": v.get("title") or (v.get("description") or "")[:60],
               "published": v.get("created_time"), "length_s": v.get("length"),
               "url": v.get("permalink_url")}
        try:
            row["insights"] = flat_insights(fb_get(f"{v['id']}/video_insights").get("data", []))
        except Exception as e:
            if not missing_perm:
                warn(f"Facebook video insights not readable ({e}). Add read_insights to the Page token (SETUP.md).")
            missing_perm = True
        out["videos"].append(row)

    # Page-level daily numbers; each metric asked alone because Meta retires metric names now and then
    for metric in ("page_follows", "page_daily_follows_unique", "page_impressions_unique",
                   "page_post_engagements", "page_video_views"):
        try:
            d = fb_get(f"{page}/insights", metric=metric, period="day", since=since)
            for m in d.get("data", []):
                out["daily"][metric] = [{"day": x["end_time"][:10], "value": x["value"]} for x in m.get("values", [])]
        except Exception:
            pass
    out["videos"].sort(key=lambda v: v["published"] or "")
    return out


# ---------- Instagram ----------

IG_METRICS = ["views", "reach", "likes", "comments", "shares", "saved", "total_interactions",
              "ig_reels_avg_watch_time", "ig_reels_video_view_total_time"]


def instagram(days, idx):
    try:
        acc = fb_get(os.environ["FB_PAGE_ID"], fields="instagram_business_account").get("instagram_business_account")
        if not acc:
            return None
        ig = acc["id"]
        prof = fb_get(ig, fields="username,followers_count,media_count")
    except KeyError:
        return None
    except Exception as e:
        warn(f"Instagram skipped: {e}"); return None
    out = {"account": {"username": prof.get("username"), "followers": prof.get("followers_count"),
                       "posts": prof.get("media_count")}, "videos": []}
    cutoff = (datetime.now(timezone.utc) - timedelta(days=days)).isoformat()
    try:
        media = fb_list(f"{ig}/media", fields="id,caption,timestamp,media_product_type,like_count,comments_count,permalink")
    except Exception as e:
        warn(f"Instagram media list skipped: {e}"); return out
    missing_perm = False
    for m in media:
        if m["timestamp"] < cutoff:
            continue
        info = idx.get(m["id"], {})
        row = {"id": m["id"], "kind": info.get("kind", "manual"), "label": info.get("label", ""),
               "title": (m.get("caption") or "")[:60], "published": m["timestamp"], "url": m.get("permalink"),
               "likes": m.get("like_count"), "comments": m.get("comments_count")}
        if not missing_perm:
            try:
                row["insights"] = flat_insights(fb_get(f"{m['id']}/insights", metric=",".join(IG_METRICS)).get("data", []))
            except Exception as e:
                try:   # older posts / other types may not support every metric
                    row["insights"] = flat_insights(fb_get(f"{m['id']}/insights", metric="reach,likes,comments,shares,saved").get("data", []))
                except Exception:
                    warn(f"Instagram insights not readable ({e}). Add instagram_manage_insights to the Page token (SETUP.md).")
                    missing_perm = True
        out["videos"].append(row)
    out["videos"].sort(key=lambda v: v["published"])
    return out


# ---------- summary ----------

def n(x):
    return "" if x is None else (f"{x:,}" if isinstance(x, int) else str(x))


def secs(ms):
    return "" if not ms else f"{ms / 1000:.1f}"


def name(v):
    """Word(s) for our posts; first line of the title for posts made by hand."""
    if v.get("label"):
        return v["label"]
    t = (v.get("title") or "").splitlines()[0] if v.get("title") else ""
    return t[:40].replace("|", "/")


def summary(snap):
    L = [f"# Daily English stats", f"Updated {snap['collected_at']} (Vietnam time). Last {snap['days']} days.", ""]
    yt, fb, ig = snap.get("youtube"), snap.get("facebook"), snap.get("instagram")

    L += ["## Followers", "| Platform | Followers | Total views |", "|---|---|---|"]
    if yt: L.append(f"| YouTube | {n(yt['channel']['subscribers'])} | {n(yt['channel']['views'])} |")
    if fb: L.append(f"| Facebook | {n(fb['page']['followers'])} | |")
    if ig: L.append(f"| Instagram | {n(ig['account']['followers'])} | |")
    L.append("")

    if yt:
        L += ["## YouTube videos", "| Published | Kind | Word(s) | Views | Likes | Comm. | Avg watch (s) | Avg % watched | Subs + |",
              "|---|---|---|---|---|---|---|---|---|"]
        for v in yt["videos"]:
            L.append(f"| {v['published'][:10]} | {v['kind']} | {name(v)} | {n(v['views'])} | {n(v['likes'])} "
                     f"| {n(v['comments'])} | {n(v.get('avg_view_seconds'))} | {n(v.get('avg_view_percent'))} | {n(v.get('subs_gained'))} |")
        if yt.get("traffic_sources"):
            L += ["", "Where YouTube views come from: " +
                  ", ".join(f"{k} {v:,}" for k, v in yt["traffic_sources"].items())]
        L.append("")

    if fb:
        L += ["## Facebook videos", "| Published | Kind | Word(s) | Plays | Avg watch (s) | Reactions | Comments | Shares |",
              "|---|---|---|---|---|---|---|---|"]
        hidden = 0
        for v in fb["videos"]:
            i = v.get("insights", {})
            plays = i.get("blue_reels_play_count") or i.get("total_video_views") or 0
            avg = i.get("post_video_avg_time_watched") or i.get("total_video_avg_time_watched") or 0
            if not plays and avg and i.get("post_video_view_time"):
                plays = f"~{round(i['post_video_view_time'] / avg)}"   # no play count for these: total watch time / avg
            if not plays and not avg:
                hidden += 1; continue      # never played: unpublished copies, failed uploads
            react = sum((i.get("post_video_likes_by_reaction_type") or i.get("total_video_reactions_by_type_total") or {}).values())
            social = i.get("post_video_social_actions") or i.get("total_video_stories_by_action_type") or {}
            L.append(f"| {(v['published'] or '')[:10]} | {v['kind']} | {name(v)} | {n(plays)} | {secs(avg)} "
                     f"| {n(react)} | {n(social.get('COMMENT', 0))} | {n(social.get('SHARE', 0))} |")
        if hidden:
            L.append(f"\n({hidden} Facebook videos with no plays are not shown.)")
        L.append("")

    if ig:
        L += ["## Instagram Reels", "| Published | Kind | Word(s) | Views | Reach | Likes | Saves | Shares | Avg watch (s) |",
              "|---|---|---|---|---|---|---|---|---|"]
        for v in ig["videos"]:
            i = v.get("insights", {})
            L.append(f"| {v['published'][:10]} | {v['kind']} | {name(v)} | {n(i.get('views'))} "
                     f"| {n(i.get('reach'))} | {n(v.get('likes'))} | {n(i.get('saved'))} | {n(i.get('shares'))} "
                     f"| {secs(i.get('ig_reels_avg_watch_time'))} |")
        L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=90)
    a = ap.parse_args()
    idx = post_index()
    now = datetime.now(VN)
    snap = {"collected_at": now.strftime("%Y-%m-%d %H:%M"), "days": a.days,
            "youtube": youtube(a.days, idx), "facebook": facebook(a.days, idx), "instagram": instagram(a.days, idx)}
    if not any(snap[k] for k in ("youtube", "facebook", "instagram")):
        sys.exit("No platform could be read. Check the secrets and permissions (SETUP.md, section 2d).")
    os.makedirs(os.path.join(OUT, "history"), exist_ok=True)
    text = json.dumps(snap, indent=1, ensure_ascii=False)
    for path in (os.path.join(OUT, "latest.json"), os.path.join(OUT, "history", f"{now:%Y-%m-%d}.json")):
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    with open(os.path.join(OUT, "summary.md"), "w", encoding="utf-8") as f:
        f.write(summary(snap))
    print(summary(snap))


if __name__ == "__main__":
    main()
