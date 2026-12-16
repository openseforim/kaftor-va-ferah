"""Place index across translated parts: match curated entities in data/index/places.json.

Run alone to check coverage and hit counts:
  py -3.13 -I scripts/places_index.py
"""
import json
import re
import sys
import unicodedata
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLACES = ROOT / "data" / "index" / "places.json"

REGIONS = [
    ("jerusalem", "Jerusalem and the Temple Mount"),
    ("judah", "Judah, Benjamin, and the South"),
    ("samaria-coast", "Samaria and the Coastal Plain"),
    ("galilee", "Galilee, the Jezreel Valley, and the Jordan Valley"),
    ("north-syria", "Northern Borders and Syria"),
    ("transjordan", "Transjordan (East of the Jordan)"),
    ("islands-abroad", "Mediterranean Islands and Distant Lands"),
]

# Strip explicit scripture/rabbinic citations like "Judges 11:17", "Jeremiah 48:2", "Daniel 2:32"
# before matching place names so biblical/book titles aren't misread as place mentions.
CITE_NOISE = re.compile(
    r"\b(?:I{1,2}\s+)?(?:Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|Samuel|Kings|"
    r"Chronicles|Ezra|Nehemiah|Esther|Job|Psalms?|Proverbs|Ecclesiastes|Song of Songs|Isaiah|"
    r"Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|"
    r"Zephaniah|Haggai|Zechariah|Malachi)\s+\d+(?::\d+(?:[–-]\d+)?)?",
)


def load():
    ents = json.loads(PLACES.read_text(encoding="utf-8"))
    ids = [x["id"] for x in ents]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        sys.exit(f"places.json: duplicate ids {sorted(dup)}")
    valid_regions = {r for r, _ in REGIONS}
    for x in ents:
        if x.get("region") not in valid_regions:
            sys.exit(f"places.json: unknown region {x.get('region')!r} on {x['id']}")
        x["_rx"] = []
        for p in x["patterns"]:
            rx, at = (p, None) if isinstance(p, str) else (p["rx"], p.get("at"))
            x["_rx"].append((re.compile(rf"(?<![\w']){rx}(?![\w])"), at))
    return ents


def in_scope(at, part, row):
    return at is None or str(part) in at or f"{part}.{row}" in at


def clean_prose(text):
    text = re.sub(r"\[[^\]]+\]", " ", text)
    return CITE_NOISE.sub(" ", text)


def matches(ents, part, row, text):
    """Non-overlapping longest-match-wins (start, end, id) in one paragraph row (1-based)."""
    cleaned = clean_prose(text)
    ms = []
    for x in ents:
        for rx, at in x["_rx"]:
            if in_scope(at, part, row):
                for m in rx.finditer(cleaned):
                    ms.append((m.start(), m.end(), x["id"]))
    ms.sort(key=lambda m: (m[0], -(m[1] - m[0])))
    out, end = [], -1
    for s, t, i in ms:
        if s >= end:
            end = t
            out.append((s, t, i))
    return out


def find(ents, parts):
    """parts: {part_num: [English unit blocks]}. Returns {entity_id: [(part_num, row_1based)]}."""
    hits = {x["id"]: [] for x in ents}
    for part, blocks in parts.items():
        for row, text in enumerate(blocks, 1):
            for _, _, i in matches(ents, part, row, text):
                if (part, row) not in hits[i]:
                    hits[i].append((part, row))
    return hits


def sortkey(name):
    n = unicodedata.normalize("NFD", name).encode("ascii", "ignore").decode().lower()
    return re.sub(r"^(?:the |mount |wadi |sea of |pool of |cave of |tomb of |valley of |brook of )", "", n)


def page(ents, hits, anchor):
    """anchor(part, row) -> (href, label). Returns the body HTML for docs/places.html."""
    out, jump = [], []
    for reg, label in REGIONS:
        items = []
        for x in sorted((x for x in ents if x["region"] == reg), key=lambda x: sortkey(x["name"])):
            hs = hits[x["id"]]
            if not hs:
                continue
            by_part = {}
            for p, r in hs:
                by_part.setdefault(p, []).append(anchor(p, r))
            links = " · ".join(
                f'<span class="ip">Part {p}: '
                + ", ".join(f'<a href="{h}">{l}</a>' for h, l in v) + "</span>"
                for p, v in sorted(by_part.items())
            )
            he = f' <span class="he-place" lang="he" dir="rtl">{e(x["he"])}</span>' if x.get("he") else ""
            note = f' <span class="desc">{e(x["note"])}</span>' if x.get("note") else ""
            items.append(f'<li id="{e(x["id"])}"><b>{e(x["name"])}</b>{he}{note}<div class="hits">{links}</div></li>')
        if not items:
            continue
        jump.append(f'<a href="#r-{reg}">{e(label)}</a> ({len(items)})')
        out.append(
            f'<h2 id="r-{reg}">{e(label)} <span class="cnt">({len(items)})</span></h2>\n'
            f'<ul class="idx">\n' + "\n".join(items) + "\n</ul>"
        )
    return '<p class="toc">' + " · ".join(jump) + "</p>\n" + "\n".join(out)


STYLE = """<style>
.toc { font: .9rem system-ui, sans-serif; line-height: 1.7; }
ul.idx { list-style: none; padding: 0; margin: .4em 0 1.6em; }
ul.idx li { padding: 8px 0; border-bottom: 1px solid var(--rule); }
ul.idx li:target { background: var(--hl); }
ul.idx .he-place { color: var(--muted); font-size: 1.05rem; margin-left: .25em; }
ul.idx .desc { color: var(--muted); font-size: .92em; display: block; margin-top: 1px; }
ul.idx .hits { font: .85rem system-ui, sans-serif; margin-top: 3px; line-height: 1.55; }
ul.idx .ip { display: inline; }
h2 .cnt { color: var(--muted); font-weight: 400; font-size: .8em; }
</style>"""


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.path.insert(0, str(ROOT / "scripts"))
    import config as C
    from oskit import oslib
    parts = {
        k: oslib.read_blocks(ROOT / "data" / "en" / f"part-{k:02d}.en.txt")
        for k in sorted(C.PARTS)
    }
    ents = load()
    hits = find(ents, parts)
    empty = [x["id"] for x in ents if not hits[x["id"]]]
    print(f"{len(ents)} places, {sum(len(v) for v in hits.values())} hits, {len(empty)} empty: {empty}")
    for reg, lab in REGIONS:
        c = sum(1 for x in ents if x["region"] == reg and hits[x["id"]])
        print(f"  {lab}: {c} places")
