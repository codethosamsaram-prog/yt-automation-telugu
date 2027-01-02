"""Facebook Reels: our own Shorts for people who are not on YouTube (outside-YouTube research, 2026-12-23).

Facebook recommends Reels to people who do not follow a Page, so this is the free place with the most new viewers.
Nothing happens until the owner has made a Page and saved the secrets FB_PAGE_ID + FB_PAGE_TOKEN:

    python -m ytauto.facebook setup     # the owner runs this once: asks for the keys, saves them on GitHub, prints none
    python -m ytauto.facebook post      # promote.yml, every hour: at most one Reel per run
    python -m ytauto.facebook check     # is the key fine, which Page is it?

Only Shorts that are already PUBLIC on YouTube (the owner's "Yes, publish" stays the gate), only from renders since
2026-12-24 (artifact "shorts-<run>"; older Shorts had broken Telugu letters). Until 2026-12-29 4 a day, 3 hours apart; since then 10 a day,
one per hourly run, 07-23 IST, the extra Shorts too (owner: "do more than 8 and post on both facebook and youtube"). Facebook allows 30 a day.
Owner 2026-12-29 ("do it"): also our most watched older Shorts, one a day, on top of the 4: data/facebook_best.json, in its order
(cut again with correct letters by recut.yml).
Owner 2027-01-02 ("yes do it"), test for 4 days (TEST_DAYS): 6 Reels a day in all, spread over 14-22 IST, because 15 of 18 Reels posted before
13:15 since 30 December got only 4-32 views and 1 of 15 after 14:00. YouTube stays at 10 a day. After the test the old rule returns by itself.
For good: ISRO and India's own achievements go first (the two hits, 65K and 29K views), and the text asks to follow the Page.
Every Reel carries Facebook's own "made with AI" mark.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import date, datetime, timedelta
from pathlib import Path

from . import settings

API = "https://graph.facebook.com/v27.0"
STATE = settings.ROOT / "data" / "facebook.json"
BEST = settings.ROOT / "data" / "facebook_best.json"
REPO = os.getenv("GITHUB_REPOSITORY", "codethosamsaram-prog/yt-automation-telugu")
PER_DAY, GAP_H, HOURS = 10, 0.75, range(7, 23)
TEST_DAYS = (date(2027, 1, 2), date(2027, 1, 5))   # first and last day
TEST_PER_DAY, TEST_HOURS, TEST_STEP_MIN = 6, range(14, 22), 80   # the older hit counts too; Reel n not before 14:00 + n x 80 minutes
INDIA = re.compile(r"chandrayaan|gaganyaan|vyommitra|\bisro|matsya 6000|mangalyaan|aditya.?l1|shubhanshu|\bindia(?:ns?)?\b|చంద్రయాన్|గగన్.?యాన్|ఇస్రో|ఇండియా|భారత్", re.I)


def india_first(items) -> list[dict]:
    """ISRO and India's own achievements before the rest; otherwise the order stays."""
    return sorted(items, key=lambda f: not INDIA.search(f.get("title", "")))


def text(title: str, full_url: str) -> str:
    te = title.replace("#Shorts", "").split("|")[0].strip()
    en = title.replace("#Shorts", "").split("|")[1].strip() if "|" in title else ""
    return f"{te}\n{en}\n\n👍 ఇలాంటి కథలు రోజూ చూడాలంటే ఈ పేజీని ఫాలో అవ్వండి\nFollow this Page for a new story every day\n\nపూర్తి కథ YouTube లో, ఛానెల్: TeluguDiscoverX\nFull story on YouTube, channel: TeluguDiscoverX\n{full_url}\n\n🔔 ఇలాంటి కథలు ఇంకా కావాలంటే, YouTube లో సబ్‌స్క్రైబ్ చేసుకోండి\nSubscribe on YouTube for more stories like this\n\n#Telugu #TeluguStories #TeluguFacts".replace("\n\n\n", "\n\n")


def pick(files: list[dict], public: set[str], state: dict, now: datetime, best: list[dict] = ()) -> dict | None:
    """The next Short to post, or None. `files` = every Short with a stored file, newest render first. `best` = older hits: the first one
    not posted yet goes out once a day, before the new ones, and does not use up one of their places."""
    posted = state.get("posted", {})
    times = [datetime.fromisoformat(p["at"]) for p in posted.values()]
    hits = {b["video_id"] for b in best}
    today = [k for k, p in posted.items() if datetime.fromisoformat(p["at"]).date() == now.date()]
    files, best = india_first(files), india_first(best)
    test = TEST_DAYS[0] <= now.date() <= TEST_DAYS[1]
    if test:
        opens = now.replace(hour=TEST_HOURS[0], minute=0, second=0, microsecond=0) + timedelta(minutes=TEST_STEP_MIN * len(today))
        if len(today) >= TEST_PER_DAY or now < opens:
            return None
    if now.hour not in (TEST_HOURS if test else HOURS) or (times and now - max(times) < timedelta(hours=GAP_H)):
        return None
    if not hits & set(today):
        hit = next((b for b in best if b["video_id"] in public and b["video_id"] not in posted), None)
        if hit:
            return hit
    if len(set(today) - hits) >= PER_DAY:
        return None
    return next((f for f in files if f["video_id"] in public and f["video_id"] not in posted), None)


def _gh(*args: str) -> str:
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True, encoding="utf-8").stdout


def _files(limit: int = 12) -> list[dict]:
    """Shorts files kept by render.yml. The list (shorts.json) sits in its own tiny artifact, so nothing big is loaded."""
    arts = json.loads(_gh("api", f"repos/{REPO}/actions/artifacts?per_page=100"))["artifacts"]
    lists = [a for a in arts if a["name"].startswith("shortslist-") and not a["expired"]][:limit]
    out = []
    for a in lists:
        with tempfile.TemporaryDirectory() as d:
            _gh("run", "download", str(a["workflow_run"]["id"]), "-R", REPO, "-n", a["name"], "-D", d)
            for s in json.loads((Path(d) / "shorts.json").read_text(encoding="utf-8")):
                out.append({**s, "run": a["workflow_run"]["id"], "artifact": a["name"].replace("shortslist-", "shorts-")})
    return out


def extras(items: list[dict]) -> list[dict]:
    """The extra Shorts (ytauto/extra.py) in the form of _files(), in the order they were uploaded."""
    return [{"video_id": i["video_id"], "title": i.get("upload_title") or i["title"], "file": i["file"], "full_url": f"https://youtu.be/{i['full']}",
             "run": i["cut_run"], "artifact": f"extra-{i['number']}"} for i in items if i.get("video_id") and i.get("file") and i.get("cut_run")]


def _call(method: str, url: str, **kw) -> dict:
    import requests
    try:
        r = requests.request(method, url, timeout=180, **kw)
    except requests.RequestException as exc:   # its text can hold the address with the keys in it: never show it
        raise RuntimeError(f"Facebook did not answer ({type(exc).__name__})") from None
    d = r.json() if r.content else {}
    if r.status_code >= 400 or "error" in d:
        e = d.get("error", {})
        raise RuntimeError(f"Facebook said {r.status_code}: {e.get('message', '')[:200]} (code {e.get('code')})")
    return d


def upload(path: Path, page: str, token: str, title: str, desc: str, before_publish=lambda reel: None) -> str:
    """The three steps of the Reels API: start, send the file, publish. Returns the Reel's id."""
    head = {"Authorization": f"OAuth {token}"}
    vid = _call("POST", f"{API}/{page}/video_reels", headers=head, json={"upload_phase": "start"})["video_id"]
    data = path.read_bytes()
    _call("POST", f"https://rupload.facebook.com/video-upload/v27.0/{vid}", data=data,
          headers={**head, "offset": "0", "file_size": str(len(data)), "Content-Type": "application/octet-stream"})
    before_publish(vid)
    _call("POST", f"{API}/{page}/video_reels", headers=head, data={
        "video_id": vid, "upload_phase": "finish", "video_state": "PUBLISHED", "title": title[:90], "description": desc,
        "is_ai_generated": "true"})
    return vid


def own_copy(short: Path) -> Path:
    """The copy that says FOLLOW instead of SUBSCRIBE (shorts.page_copy), when the Short has one."""
    mine = short.with_name(f"fb_{short.name}")
    return mine if mine.exists() else short


def post() -> int:
    page, token = os.getenv("FB_PAGE_ID", "").strip(), os.getenv("FB_PAGE_TOKEN", "").strip()
    if not page or not token:
        print("[facebook] no Page key yet: nothing to do")
        return 0
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    promo = json.loads((settings.ROOT / "data" / "promote.json").read_text(encoding="utf-8"))
    now = datetime.now(settings.TZ)
    best = json.loads(BEST.read_text(encoding="utf-8")) if BEST.exists() else []
    from . import extra
    s = pick(_files() + extras(extra.load()), set(promo.get("public_shorts") or []), state, now, best)
    if not s:
        print("[facebook] nothing to post now")
        return 0

    def note(reel: str) -> None:   # saved BEFORE publishing: a lost answer must never post the same Reel twice
        state.setdefault("posted", {})[s["video_id"]] = {"reel": reel, "at": now.isoformat(timespec="minutes")}
        STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")

    with tempfile.TemporaryDirectory() as d:
        _gh("run", "download", str(s["run"]), "-R", REPO, "-n", s["artifact"], "-D", d)
        reel = upload(own_copy(Path(d) / s["file"]), page, token, s["title"].split("|")[0].strip(), text(s["title"], s["full_url"]), note)
    print(f"[facebook] Reel {reel} posted ({s['title'][:50]})")
    return 0


def numbers() -> dict:
    """{"followers": n, "reels": {reel: views}} for every Reel we posted; one that Facebook refuses is left out."""
    page, head = os.environ["FB_PAGE_ID"].strip(), {"Authorization": f"OAuth {os.environ['FB_PAGE_TOKEN'].strip()}"}
    posted = json.loads(STATE.read_text(encoding="utf-8")).get("posted", {}) if STATE.exists() else {}
    out = {"followers": int(_call("GET", f"{API}/{page}", params={"fields": "followers_count"}, headers=head)["followers_count"]), "reels": {}}
    for p in list(posted.values())[-150:]:
        try:
            out["reels"][p["reel"]] = int(_call("GET", f"{API}/{p['reel']}", params={"fields": "views"}, headers=head).get("views", 0))
        except RuntimeError as exc:
            print(f"[facebook] no views for {p['reel']}: {exc}")
    return out


def check(page: str = "", token: str = "") -> int:
    page, token = page or os.getenv("FB_PAGE_ID", ""), token or os.getenv("FB_PAGE_TOKEN", "")
    d = _call("GET", f"{API}/{page}", params={"fields": "name,followers_count"}, headers={"Authorization": f"OAuth {token}"})
    print(f"[facebook] Page: {d.get('name')}, followers: {d.get('followers_count')}")
    return 0


def setup() -> int:
    """The owner types the keys in their own window. They go straight to GitHub's secret store and are never printed."""
    from getpass import getpass
    app = input("App ID: ").strip()
    secret = getpass("App secret (you will not see it while typing): ").strip()
    short = getpass("User token from the Graph API Explorer (hidden too): ").strip()
    long_ = _call("GET", f"{API}/oauth/access_token", params={"grant_type": "fb_exchange_token", "client_id": app,
                                                            "client_secret": secret, "fb_exchange_token": short})["access_token"]
    pages = _call("GET", f"{API}/me/accounts", params={"fields": "id,name,access_token"},
                  headers={"Authorization": f"OAuth {long_}"}).get("data", [])
    if not pages:
        print("No Page found for this token. Tick your Page when Facebook asks, then try again.")
        return 1
    for k, p in enumerate(pages):
        print(f"  {k + 1}. {p['name']}")
    while True:
        n = input(f"Which Page (number 1-{len(pages)})? Then press Enter: ").strip()
        if n.isdigit() and 1 <= int(n) <= len(pages):
            break
        print("Please type only the number in front of your Page.")
    p = pages[int(n) - 1]
    if not p.get("access_token"):
        print("Facebook gave no key for this Page. Make a new token with pages_show_list, pages_read_engagement and pages_manage_posts ticked.")
        return 1
    print("Saving, please wait...")
    # the owner's own GitHub login: the GH_TOKEN in .env may not write secrets (403, 26 Dec)
    login = {k: v for k, v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
    for name, value in (("FB_PAGE_ID", p["id"]), ("FB_PAGE_TOKEN", p["access_token"])):
        got = subprocess.run(["gh", "secret", "set", name, "-R", REPO], input=value, text=True, capture_output=True, env=login)
        if got.returncode:
            print(f"NOT SAVED ({name}): {got.stderr.strip()[:200]}")
            return 1
    print("DONE. Both keys are saved. The robot posts the next public Short within a few hours.")
    try:
        check(p["id"], p["access_token"])
    except RuntimeError as exc:
        print(f"Saved, but the test said: {exc}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit({"post": post, "check": check, "setup": setup}[sys.argv[1] if len(sys.argv) > 1 else "post"]())
    except RuntimeError as exc:
        print(f"[facebook] NOT DONE. {exc}")
        raise SystemExit(1) from None
