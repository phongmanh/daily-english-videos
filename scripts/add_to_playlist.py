"""Add one of the channel's own videos to one of its own playlists.

Needs the youtube.force-ssl permission, which needs Google's verification. It uses its OWN token
(YT_PLAYLIST_REFRESH_TOKEN), so the upload token (YT_REFRESH_TOKEN) never asks for that permission.
Get the token only after Google has approved the scope: SETUP.md section 2e.

Needs env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_PLAYLIST_REFRESH_TOKEN
Usage: python scripts/add_to_playlist.py VIDEO_ID --playlist PLAYLIST_ID
"""
import argparse, os, sys, time
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

SCOPE = "https://www.googleapis.com/auth/youtube.force-ssl"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video_id")
    ap.add_argument("--playlist", required=True)
    a = ap.parse_args()
    creds = Credentials(None, refresh_token=os.environ["YT_PLAYLIST_REFRESH_TOKEN"],
                        token_uri="https://oauth2.googleapis.com/token",
                        client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
                        scopes=[SCOPE])
    yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
    have = yt.playlistItems().list(part="snippet", playlistId=a.playlist, videoId=a.video_id, maxResults=1).execute()
    if have.get("items"):
        print(f"Already in playlist {a.playlist}")
        return
    body = {"snippet": {"playlistId": a.playlist, "resourceId": {"kind": "youtube#video", "videoId": a.video_id}}}
    for tries in range(5):
        try:
            yt.playlistItems().insert(part="snippet", body=body).execute()
            print(f"Added https://youtu.be/{a.video_id} to https://www.youtube.com/playlist?list={a.playlist}")
            return
        except HttpError as e:
            # A just-uploaded video can be briefly "not found" while YouTube processes it.
            if e.resp.status in (404, 409, 500, 503) and tries < 4:
                time.sleep(20 * (tries + 1)); continue
            raise


if __name__ == "__main__":
    try:
        main()
    except KeyError as e:
        print(f"Missing secret {e}. See SETUP.md section 2e.", file=sys.stderr); sys.exit(1)
