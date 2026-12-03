# Setup: connect YouTube and Facebook (one time, ~30–60 min)

The workflow already runs without keys: it makes the video and keeps it as a download (Actions → run → *Artifacts*).
Add the keys below and it will also upload. **Keys go only into GitHub Secrets — never into files or chats.**

GitHub → this repo → **Settings → Secrets and variables → Actions → New repository secret**

| Secret | What it is |
|---|---|
| `YT_CLIENT_ID` | Google OAuth client ID |
| `YT_CLIENT_SECRET` | Google OAuth client secret |
| `YT_REFRESH_TOKEN` | Long-lived token for your channel (from `scripts/get_youtube_token.py`) |
| `FB_PAGE_ID` | Your Facebook Page ID |
| `FB_PAGE_TOKEN` | A long-lived **Page** access token |
| `TT_CLIENT_KEY`, `TT_CLIENT_SECRET` | TikTok app keys (optional, section 2c) |
| `TT_REFRESH_TOKEN`, `TT_TOKEN_KEY` | From `scripts/get_tiktok_token.py` (optional, section 2c) |

---

## 1. YouTube

1. Go to <https://console.cloud.google.com/> → create a project, e.g. `daily-english`.
2. **APIs & Services → Library** → enable **YouTube Data API v3**.
3. **APIs & Services → OAuth consent screen** → User type **External** → fill in app name and your email.
   - Add yourself under **Test users**.
   - Then **Publish app** (switch from *Testing* to *In production*). In *Testing* mode the refresh token expires after 7 days.
   - You'll see "unverified app" warnings when you sign in — that's fine for your own use (click *Advanced → continue*).
4. **APIs & Services → Credentials → Create credentials → OAuth client ID** → type **Desktop app** → download the JSON.
5. On your computer, in this repo:
   ```bash
   pip install google-auth-oauthlib
   python scripts/get_youtube_token.py ~/Downloads/client_secret_xxx.json
   ```
   A browser opens. Sign in, and **pick the Daily English channel (Brand Account)**, not your personal channel.
   It prints the three values → add them as secrets. Then delete the downloaded JSON or keep it private.

**Important:** until Google audits your API project, YouTube may lock API uploads to **private**.
If videos stay private: either publish them by hand in YouTube Studio, or fill in the
**YouTube API Services – Audit and Quota Extension Form** (search that name; it's linked from Google's YouTube API "Quota and Compliance Audits" page) (free; takes time).

## 2. Facebook Page

1. Go to <https://developers.facebook.com/apps> → **Create app** → type **Business** (or "Other → Business").
2. Open **Graph API Explorer** (<https://developers.facebook.com/tools/explorer/>):
   - Select your app, then **User or Page → Get Page Access Token**.
   - Permissions: `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`.
   - Choose the **Daily English** page.
3. Make it **long-lived**:
   - Get a long-lived *user* token at **Access Token Debugger** (<https://developers.facebook.com/tools/debug/accesstoken/>) → *Extend Access Token*.
   - In Graph API Explorer, with that long-lived user token, call `me/accounts` → copy your page's `access_token` and `id`.
   - A page token made from a long-lived user token does not expire (until you change your password or remove the app).
4. Add `FB_PAGE_ID` and `FB_PAGE_TOKEN` as secrets.

## 2b. Instagram (optional)

Uses the same `FB_PAGE_ID` / `FB_PAGE_TOKEN` — no new secrets.

1. Your Instagram must be a **Professional** account (Business or Creator) **linked to the Facebook Page**.
2. Meta app → **Use cases → Add** → **Manage messaging & content on Instagram** → *API setup with Facebook login*.
3. Generate the Page token again with `instagram_basic` and `instagram_content_publish` added (choose the Page **and** the Instagram account in the pop-up), and update `FB_PAGE_TOKEN`.

Instagram's API can't schedule posts, so the night runs upload the Reels and **Publish Instagram**
(11:47 and 17:47 Vietnam time) publishes them. Instagram's "AI info" label is added (set `IG_AI_LABEL: "false"` in the workflow env to turn it off).


## 2c. TikTok (optional, drafts to your inbox)

TikTok only lets apps post **publicly** after a full review, so this uses the lighter
**"upload a draft"** permission: each video arrives in your TikTok app as a notification,
you open it, paste the caption and tap **Post** (about 30 seconds).

1. Have a TikTok account for Daily English (log in to it in the TikTok app on your phone).
2. Go to <https://developers.tiktok.com/> → log in → **Manage apps → Connect an app** (create an app).
   Fill in:
   - App name `Daily English uploader`, category **Education**, an icon (your channel logo).
   - Description: *Private tool that sends my own Daily English vocabulary videos to my TikTok inbox as drafts. I review and post each one myself in the TikTok app.*
   - **Terms of Service URL**: `https://phongmanh.github.io/daily-english-videos/terms.html`
   - **Privacy Policy URL**: `https://phongmanh.github.io/daily-english-videos/privacy.html`
   - Platform: **Web**, website `https://phongmanh.github.io/daily-english-videos/`
3. **Add products:**
   - **Login Kit** → Redirect URI: `https://phongmanh.github.io/daily-english-videos/tiktok-callback.html`
   - **Content Posting API** → leave **Direct Post off** (we only need Upload).
4. **Scopes:** `user.info.basic` and `video.upload`.
5. **Try it in Sandbox first** (no review needed): open the **Sandbox** tab → create a sandbox →
   add your TikTok account under **Target users**. Use the sandbox *Client key / secret* for steps 6–7.
6. **Submit for review** (top right). TikTok wants a short screen recording: show a video arriving in
   your TikTok inbox and you posting it. Review takes a few days to two weeks. After approval, run step 7
   again with the production keys.
7. On your computer:
   ```bash
   pip install requests cryptography
   python scripts/get_tiktok_token.py
   ```
   Log in with the Daily English account and allow access. Copy the code from the page into the script.
   It prints `TT_CLIENT_KEY`, `TT_REFRESH_TOKEN`, `TT_TOKEN_KEY` → add them, plus `TT_CLIENT_SECRET`, as secrets.

**Every day:** the drafts arrive when the videos are made (early morning). Post them at 12:00 / 18:00
(or whenever you like). Captions with a **Copy** button: <https://phongmanh.github.io/daily-english-videos/tiktok.html>.
TikTok allows at most **5 waiting drafts** in 24 hours: if you don't post or delete them, new ones are skipped.

## 2d. Stats (read-only, for the Collect stats run)

Uses the same secrets — you only add permissions once.

**YouTube**
1. Google Cloud → **APIs & Services → Library** → enable **YouTube Analytics API** (YouTube Data API v3 is already on).
2. **Google Auth Platform → Data Access** → add `yt-analytics.readonly` (non-sensitive, no verification). Don't add `youtube.readonly`: it needs Google's approval and isn't used.
3. Run `python scripts/get_youtube_token.py ~/Downloads/client_secret_xxx.json` again (it now asks for upload + analytics),
   sign in to the **Daily English** channel, and update `YT_REFRESH_TOKEN`. Uploads keep working with the new token.

**Facebook / Instagram**
1. Generate the Page token again (step 2) and add `read_insights` (Facebook) and `instagram_manage_insights` (Instagram)
   to the permissions you already have. Keep the old ones.
2. Make it long-lived the same way and update `FB_PAGE_TOKEN`.

Then **Actions → Collect stats → Run workflow**. It writes `stats/summary.md` (tables), `stats/latest.json`
and one file per day in `stats/history/`. If a platform lacks a permission, the run still finishes and
shows a warning saying which one to add.

## 2e. Playlist auto-add (after Google approves it)

New listening videos can go into the playlist **Luyện nghe tiếng Anh thư giãn | Relaxing English Listening**
(`PLJhOOgiw-aWE`) by themselves. That needs the `youtube.force-ssl` permission, which is **sensitive**: Google must
verify the app first. Until then the *Listening video* run says "add it by hand" (Studio → video → Playlists).
The upload token (`YT_REFRESH_TOKEN`) is not touched: the playlist uses its own token.

**A. Ask Google for verification** (Google Cloud console, project of `YT_CLIENT_ID`)
1. **Google Auth Platform → Branding**
   - App name `Daily English uploader`, support email, logo (the channel logo).
   - Home page: `https://phongmanh.github.io/daily-english-videos/`
   - Privacy policy: `https://phongmanh.github.io/daily-english-videos/privacy.html` (already lists `youtube.force-ssl`)
   - Terms: `https://phongmanh.github.io/daily-english-videos/terms.html`
   - Authorized domain: `phongmanh.github.io`. Google asks you to prove you own it: open
     [Search Console](https://search.google.com/search-console) → add the URL-prefix property
     `https://phongmanh.github.io/daily-english-videos/` → HTML-file method → put that file in `docs/` and push.
2. **Data Access → Add or remove scopes** → add `.../auth/youtube.force-ssl` → Save.
3. Google asks **why** (paste this) and for a **demo video**:
   > Daily English uploader is a private tool used only by the owner of the Daily English YouTube channel.
   > After it uploads one of the owner's own videos, it adds that video to one of the owner's own playlists
   > (playlistItems.insert, and playlistItems.list to avoid adding it twice). No other user's data is read or changed.
   > youtube.upload cannot add videos to playlists, and no narrower scope allows playlistItems.insert.
4. **Demo video** (upload to YouTube as *Unlisted*, paste the link), 1–2 minutes, screen recording:
   1. Run `python scripts/get_youtube_token.py client_secret.json --playlist` and show Google's consent page
      (the app name and the `youtube.force-ssl` line, with the browser address bar visible).
   2. Show the *Listening video* workflow on GitHub and the "Add to the listening playlist" step.
   3. Show the video appearing in the playlist on YouTube.
5. **Verification Center → Submit for verification.** It usually takes a few days to a few weeks; Google writes by email.

**B. After Google approves**
1. `python scripts/get_youtube_token.py ~/Downloads/client_secret_xxx.json --playlist` → sign in to the **Daily English** channel.
2. Add the printed `YT_PLAYLIST_REFRESH_TOKEN` as a GitHub Secret. Keep `YT_REFRESH_TOKEN` as it is.
3. Optional: a different playlist → GitHub → Settings → Variables → `YT_LISTEN_PLAYLIST` = its ID.

From then on, every *Listening video* run adds the new video to the playlist.

## 3. Test

GitHub → **Actions → Daily video → Run workflow**
- Tick **dry run** first: it only makes the video. Download it from *Artifacts* and check it.
- Then run without dry run. YouTube gets a private video scheduled for 18:00 (Vietnam); Facebook gets a scheduled Reel (or a video post for the weekly long video).

## Daily schedule

- Two posts a day, made at night (GitHub may start runs late — that's OK; backups run if one is dropped):
  - **18:00** (made ~02:37): the cycle 5 word Shorts → 1 long video → repeat. The long video takes ~10–15 min to make.
  - **12:00** (made ~03:07): a review Short with 3 words already posted — "Do you remember?" and an A/B/C quiz on alternate days.
- To post a review by hand: **Run workflow** with kind = **review**.
- Posts are recorded in `state/published.json`; the next word comes from `words/queue.json`.

## Tests running (from Dec 2026)

Based on the first stats (`stats/summary.md`):
- **Facebook: scheduled vs live** (`scripts/facebook_live.py`). Alternate days: the Reel is either scheduled by the
  night run (as before) or published live at 11:47 / 17:47 by the *Publish Instagram* run. The *Posted* column in
  `stats/summary.md` shows which. Stop with `FB_TEST=off`.
- **Vietnamese titles**: "<word> nghĩa là gì? Cách phát âm <word> chuẩn", and "<word> nghĩa là gì?" on screen from the first frame.
- **Shorter word Shorts**: ~20–25 s (was 35–41 s). The video starts with the word, no intro line.
- **More stories**: Tue, Thu and Sun at 12:00 (`STORY_DAYS` in `scripts/make_video.py`), from `stories/queue.json`.
- **Weekly long video paused** (`LONG_VIDEO=on` brings it back).

## If something breaks

- GitHub emails you when a run fails. Open the run to see which step failed.
- **Facebook token expired** → make a new one (step 2) and update `FB_PAGE_TOKEN`.
- **YouTube `invalid_grant`** → run `get_youtube_token.py` again and update `YT_REFRESH_TOKEN`.
- **Queue empty** → the scheduled Claude task adds words every 2 days when it's low; or add them by hand (see `words/README.md`).
- **To cancel a video before it goes public**: YouTube Studio → set it to private; Facebook → Meta Business Suite → Scheduled → delete.
