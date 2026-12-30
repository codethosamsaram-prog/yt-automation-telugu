"""Does every `quote` in a script's proof table really stand on one of its source pages? (2026-12-24)

    python research/quote_check.py barbarika        (a name in boards/queue/, or a path to a board)

Reads web pages, PDFs and the full text of archive.org books. Per quote: the share of its 3-word groups found on the best
single source. OK = 75%+; CHECK = look by hand (old-book scan spelling and "..." cuts give 50-74%; a quote stitched from
several pages scores low too); UNREADABLE = no source could be opened by a program. Read-only: it changes no board.
"""
import concurrent.futures as cf
import html
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import requests

H = {"User-Agent": "Mozilla/5.0"}


def words(s: str) -> list[str]:
    s = re.sub(r"(?<=\w)[-\u00ac\xad]\s+(?=[a-z])", "", s)   # words cut at a line end in scans
    return re.sub(r"[\W_]+", " ", html.unescape(s).replace("\xad", "").replace("\u00ac", "").lower()).split()


def groups(w: list[str]) -> list[tuple]:
    return [tuple(w[i:i + 3]) for i in range(len(w) - 2)]


def page(u: str) -> set | None:
    try:
        m = re.search(r"archive\.org/details/([^/?#]+)", u)
        if m:
            files = requests.get(f"https://archive.org/metadata/{m[1]}/files", timeout=15, headers=H).json().get("result", [])
            # the scan's own text is garbage on some items while the PDF's is good: read both
            txt = [f["name"] for f in files if f["name"].endswith("_djvu.txt")][:1]
            txt += [f["name"] for f in sorted(files, key=lambda f: int(f.get("size", 0))) if f["name"].lower().endswith(".pdf")
                    and int(f.get("size", 0)) < 60_000_000][:1]
            parts = [page(f"https://archive.org/download/{m[1]}/{requests.utils.quote(n)}") for n in txt]
            return set().union(*[x for x in parts if x]) or None
        r = requests.get(u, timeout=40, headers=H)
        if r.status_code != 200:
            return None
        if r.content[:4] == b"%PDF":
            with tempfile.TemporaryDirectory() as d:   # pdftotext ships with Git for Windows and poppler-utils
                pdf = Path(d) / "a.pdf"
                pdf.write_bytes(r.content)
                text = subprocess.run(["pdftotext", "-enc", "UTF-8", str(pdf), "-"], capture_output=True, timeout=50).stdout.decode("utf-8", "ignore")
        else:
            r.encoding = r.apparent_encoding if "charset" not in r.headers.get("content-type", "") and len(r.content) < 2_000_000 else r.encoding
            text = r.text
            if "<html" in text[:3000].lower():   # never on plain book text: a stray "<" in a scan would eat whole pages
                text = re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", text))
        return set(groups(words(text))) or None
    except Exception:   # a page that can't be read is reported, never counted as proof
        return None


def share(g: list[tuple], c: dict, pages: dict) -> float:
    """The part of a quote found on its best single source; 0 when none could be read."""
    return max((sum(x in pages[u] for x in g) / len(g) for u in c["sources"] if pages[u]), default=0)


def main(name: str) -> dict:
    path = Path(name) if name.endswith(".json") else Path(__file__).resolve().parents[1] / "boards" / "queue" / f"{name}.json"
    board = json.loads(path.read_text(encoding="utf-8"))
    claims = board.get("claims", [])
    urls = {u for c in claims for u in c["sources"]}
    # document / news cards show a source's words on screen: every line must stand on one of the board's pages
    claims += [{"quote": q, "sources": sorted(urls), "at": f"screen text, beat {n}"} for n, b in enumerate(board.get("beats", []))
               for q in ((b.get("scene") or {}).get("fact") or {}).get("paragraphs", [])]
    with cf.ThreadPoolExecutor(6) as ex:
        pages = dict(zip(urls, ex.map(page, urls)))
        again = [u for u in pages if pages[u] is None]   # big book downloads make small pages time out: one more try
        pages.update(zip(again, ex.map(page, again)))
        # 2026-12-31: Nature and others now and then answer a program with an empty page (4 quotes missing, 0 a few minutes later, nothing
        # changed): the pages of missing quotes are read again. The quote must still stand there word for word.
        for wait in (20, 45):
            weak = sorted({u for c in claims if (g := groups(words(c.get("quote", "")))) and share(g, c, pages) < .75 for u in c["sources"]})
            if not weak:
                break
            time.sleep(wait)
            for u, p in zip(weak, ex.map(page, weak)):
                pages[u] = (pages[u] or set()) | (p or set()) or None
    count = {"OK": 0, "CHECK": 0, "UNREADABLE": 0, "no quote": 0}
    for i, c in enumerate(claims):
        g = groups(words(c.get("quote", "")))
        if not g:
            count["no quote"] += 1
            continue
        best = max((sum(x in pages[u] for x in g) / len(g) for u in c["sources"] if pages[u]), default=None)
        state = "UNREADABLE" if best is None else "OK" if best >= .75 else "CHECK"
        count[state] += 1
        if state != "OK":
            missed = sum(pages[u] is None for u in c["sources"])
            print(f"{state} [{c.get('at', i)}] {'' if best is None else f'{best:.0%} '}({missed}/{len(c['sources'])} sources unread) {c['quote'][:120]}")
    print("==", path.stem, count)
    return count


if __name__ == "__main__":
    main(sys.argv[1])
