"""Build the Kaftor va-Feraḥ reader: docs/part-NN.html per translated part, docs/index.html, docs/work.json.

  py -3.13 -I scripts/build_site.py

Hebrew: checked pages data/he/vV_pNNN.txt, line for line as printed, with marks:
  '@ N'      the printed page number (first line)
  '# text'   a heading, one unit each ('#+ text' joins multi-line headings)
  blank line a paragraph break (paragraphs run on across pages)
  '---'      the footnote rule: lines after it are the page's footnotes, each starting 'N)'
English: data/en/part-NN.en.txt, one block per Hebrew unit, blank lines between; data/en/part-NN.fn.en.txt, one block
per footnote ('N) ...'), in order; ⚠n uncertain, explained in part-NN.notes.json."""
import html
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import cite  # noqa: E402  (citations -> Sefaria links: openseforim/kit, module oskit.cite)

DOCS = ROOT / "docs"
e = html.escape
TOK = re.compile(r"\{page:(v[12]_p\d{3})\}")

PARTS = C.PARTS
CALLS = {}    # (page stem, printed call number) -> sequential number 1..K within the part
PRINTED = {}  # page file -> printed page number (from first line '@ N')

from oskit import oslib  # noqa: E402  # the shared build kit (openseforim/kit, module oskit.oslib)
HEAD = oslib.HEAD
read_blocks, italics = oslib.read_blocks, oslib.italics


def split_spec(spec):
    """'v1_p113' -> ('v1_p113', '', 0); 'v1_p113+1' / 'v1_p128-1' -> split at kth blank line."""
    m = re.match(r"(v[12]_p\d{3})(?:([+-])(\d+))?$", spec)
    return m.group(1), m.group(2) or "", int(m.group(3) or 0)


def page_label(stem):
    return PRINTED.get(stem) or stem.split("_p")[1].lstrip("0")


def fmt_he(text, stem_for_calls):
    return oslib.fmt_he(text, TOK, page_label, C.scan_url, C.SCAN_NAME)


def toc_html():
    # Use the same progress statement as the main site and retire a planned
    # chapter as soon as its first installment appears.
    status = C.WORK["status_label"].split(" · ")[-1].replace(" complete", " are complete")
    pending = [
        f"Chapter {chapter} ({topic})"
        for chapter, topic in C.PLANNED_TOPICS.items()
        if not any(title.startswith(f"Chapter {chapter} ") for title, _, _ in PARTS.values())
    ]
    for chapter, topic in C.PLANNED_TOPICS.items():
        status = status.replace(f"Chapter {chapter} is in progress",
                                f"Chapter {chapter} ({topic}) is in progress through Part {max(PARTS)}")
    note = status.rstrip(".") + "."
    if pending:
        note += " The translation will also cover " + " and ".join(pending) + "."
    return '<p class="about-link"><a href="places.html">Place index (sites, borders, and Arabic identifications) →</a></p>\n' + oslib.toc_parts(PARTS, None) + f'<p class="toc-note">{e(note)}</p>'


def index_page(counts):
    oslib.index_page(ROOT, DOCS, C, toc_html())


def background_page():
    oslib.background_page(ROOT, DOCS, C)


def places_page():
    """docs/places.html: index of places and site identifications across all translated parts."""
    import places_index as pi
    if not pi.PLACES.exists():
        return
    parts = {k: read_blocks(ROOT / "data" / "en" / f"part-{k:02d}.en.txt") for k in sorted(PARTS)}
    ents = pi.load()
    hits = pi.find(ents, parts)
    body = pi.page(ents, hits, lambda p, r: (f"part-{p:02d}.html#u{r}", str(r)))
    n = sum(1 for x in ents if hits[x["id"]])
    n_refs = sum(len(hits[x["id"]]) for x in ents)
    page = HEAD.format(title=f"Place index — {C.SHORT}") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Place index</span></nav>
<p class="title-he" lang="he" dir="rtl">{C.TITLE_HE}</p>
<h1>Place index</h1>
<p class="sub">Biblical, rabbinic, and medieval Arabic place names across Chapters 6–9, 11, 16, and 47 (Transjordan)</p>
<details class="about"><summary>About this index</summary>
<p class="meta">{n} places and {n_refs} row links matched across Parts 1–{max(PARTS)}. Identifications and Arabic names summarize what Estori and Luncz state in the text; numbers link to the row in each part (footnotes are not searched).</p>
</details>
{pi.STYLE}
</header>
<article class="names">
{body}
</article>
<footer><nav class="crumb foot" aria-label="Parts"><span><a href="index.html">All parts</a></span></nav></footer>
</body>
</html>
"""
    (DOCS / "places.html").write_text(page, encoding="utf-8")
    print(f"wrote docs/places.html: {n} places, {n_refs} references")


def work_json():
    oslib.work_json(DOCS, C.WORK)


def parse_pages(stems):
    """Units (('h'|'p', text)) and footnotes ((page stem, seq_str, text)) of a run of checked pages."""
    units, notes, para = [], [], []
    # Luncz prints footnote calls as 1), 2) inside the line (never preceded by '(' like folio notes)
    call = re.compile(r"(?:^|(?<=[א-ת\u0591-\u05C7׳״'\"“”„),.:;?!\]]))\s?(\d{1,2})\)")
    seq = 0
    pending = {}  # orig_num -> seq, for a call near the bottom whose footnote lands on the next page
    cur = None
    CALLS.clear()
    for spec in stems:
        stem, mode, kth = split_spec(spec)
        local = {}
        raw_lines = (ROOT / "data" / "he" / f"{stem}.txt").read_text(encoding="utf-8").splitlines()
        if raw_lines and raw_lines[0].startswith("@"):
            PRINTED[stem] = raw_lines[0][1:].strip()
            raw_lines = raw_lines[1:]
        body, fn = raw_lines, []
        if "---" in [l.strip() for l in raw_lines]:
            k = [l.strip() for l in raw_lines].index("---")
            body, fn = raw_lines[:k], raw_lines[k + 1:]
        if mode:
            breaks = [i for i, l in enumerate(body) if not l.strip() and any(x.strip() for x in body[:i])]
            cut = breaks[kth - 1] if kth else 0  # -0 retains only a carried note, +0 the full body
            body = body[:cut] if mode == "-" else body[cut:]
            if mode == "+":
                cur = None  # do not append into a footnote that belonged to the prior part
        first = True
        for l in body:
            s = l.strip()

            def _num(m):
                nonlocal seq
                orig = m.group(1)
                if orig in local:
                    return f"⟦{local[orig]}⟧"
                seq += 1
                local[orig] = seq
                pending[orig] = seq
                CALLS[(stem, orig)] = seq
                return f"⟦{seq}⟧"

            s = call.sub(_num, s)
            lead = re.match(r"⟦\d+⟧\s*", s)
            if lead and para:
                para[-1] += lead.group(0).strip()
                s = s[lead.end():]
            if first and s:
                s = f"{{page:{stem}}} " + s
                first = False
            if not s:
                if para:
                    units.append(("p", " ".join(para)))
                    para = []
            elif s.startswith("#+") and units and units[-1][0] == "h" and not para:
                units[-1] = ("h", units[-1][1] + " " + s[2:].strip())
            elif s.lstrip("{}page:v_0123456789 ").startswith("#"):
                if para:
                    units.append(("p", " ".join(para)))
                    para = []
                tok = re.match(r"(\{page:[^}]+\}\s*)?#\s*(.*)", s)
                units.append(("h", (tok.group(1) or "") + tok.group(2)))
            else:
                para.append(s)

        if mode != "-":  # if '-' cut off the end of this page, keep only calls inside the '-' half? handled below
            pass
        for l in fn:
            s = l.strip()
            m = re.match(r"^(\d{1,2})[\)\]]\s*(.*)", s)
            if m:
                orig = m.group(1)
                if orig in local:
                    nseq = local[orig]
                    pending.pop(orig, None)
                    cur = [stem, str(nseq), m.group(2)]
                    notes.append(cur)
                elif orig in pending:
                    nseq = pending.pop(orig)
                    cur = [stem, str(nseq), m.group(2)]
                    notes.append(cur)
                else:
                    if mode:
                        cur = None
                        continue
                    sys.exit(f"{stem}: footnote {orig} has no call in the text")
            elif cur and s:
                if first and mode == "-" and kth == 0:
                    cur[2] += f" {{page:{stem}}}"
                    first = False
                cur[2] += " " + s
    if para:
        units.append(("p", " ".join(para)))
    return units, notes


def fmt_en(text, before="", seen_fn=None):
    text = cite.link_outside_osv(italics(e(text, quote=False)), before)
    text = re.sub(r"\[([^\]]+)\]", r'<span class="ref">[\1]</span>', text)
    if seen_fn is None:
        text = re.sub(r"\{(\d{1,3})\}", r'<sup class="fn" id="fnref-\1"><a href="#fn-\1">\1</a></sup>', text)
    else:
        def _fnref(m):
            n = m.group(1)
            if n in seen_fn:
                return f'<sup class="fn"><a href="#fn-{n}">{n}</a></sup>'
            seen_fn.add(n)
            return f'<sup class="fn" id="fnref-{n}"><a href="#fn-{n}">{n}</a></sup>'
        text = re.sub(r"\{(\d{1,3})\}", _fnref, text)
    return re.sub(r"\s*⚠(\d+)", r' <a class="warn" href="#n\1" id="r\1" title="uncertain rendering">⚠\1</a>', text)


def part_page(num):
    title, subtitle, stems = PARTS[num]
    units, notes = parse_pages(stems)
    en = read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.en.txt")
    fn_en = read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.fn.en.txt")
    warn = json.loads((ROOT / "data" / "en" / f"part-{num:02d}.notes.json").read_text(encoding="utf-8"))
    if len(units) != len(en) or len(notes) != len(fn_en):
        sys.exit(f"part {num}: Hebrew {len(units)} units / {len(notes)} footnotes, English {len(en)} / {len(fn_en)}")
    for stem in dict.fromkeys(split_spec(s)[0] for s in stems):
        if not (DOCS / "scans" / f"{stem}.jpg").exists():
            sys.exit(f"part {num}: no page image docs/scans/{stem}.jpg; run scripts/make_scans.py")
    rows, cur, seen_fn = [], None, set()
    for i, ((kind, h), x) in enumerate(zip(units, en), 1):
        cls = "row head" if kind == "h" else "row"
        starts = [m.group(1) for m in TOK.finditer(h)]
        pg = ([cur] if cur and not h.startswith("{page:") else []) + starts
        cur = starts[-1] if starts else cur
        nums = [page_label(p) for p in pg]
        lab = f"row {i}, " + (f"p. {nums[0]}" if len(nums) == 1 else f"pp. {nums[0]}–{nums[-1]}")
        rows.append(
            f'<div class="{cls}" id="u{i}" data-label="{lab}"><a class="ln" href="#u{i}">{i}</a>'
            f'<p class="en">{fmt_en(x, seen_fn=seen_fn)}</p><p class="he" lang="he" dir="rtl">{fmt_he(h, None)}</p></div>'
        )
        # Luncz repeats the same call on p. 310 without repeating its note.
        if num == 50 and "¹)" in h:
            rows[-1] = rows[-1].replace("¹)", '<sup class="fn"><a href="#fn-2">2</a></sup>').replace(
                "[See note 2.]", '<sup class="fn" id="fnref-2b"><a href="#fn-2">2</a></sup>')
    fnrows = []
    for (stem, n, h), x in zip(notes, fn_en):
        end = TOK.findall(h)
        label = f"pp. {page_label(stem)}–{page_label(end[-1])}" if end else f"p. {page_label(stem)}"
        x = re.sub(r"^\d+\)\s*", "", x)
        fnrows.append(
            f'<div class="row fnrow" id="fn-{n}" data-label="note {n} ({label})">'
            f'<a class="ln back" href="#fnref-{n}" title="Back to the text">{n}<span aria-hidden="true"> ↩</span></a>'
            f'<p class="en">{fmt_en(x)} <a class="fnback" href="#fnref-{n}">↩ back to the text</a></p>'
            f'<p class="he" lang="he" dir="rtl">{fmt_he(h, None) if end else e(h, quote=False)} '
            f'<span class="fnpage">({label})</span></p></div>'
        )
        if num == 50 and str(n) == "2":
            fnrows[-1] = fnrows[-1].replace("↩ back to the text</a>", '↩ back to the text</a> <a class="fnback" href="#fnref-2b">↩ second call</a>')
    marks = set(re.findall(r"⚠(\d+)", " ".join(en + fn_en)))
    if marks - set(warn):
        sys.exit(f"part {num}: notes missing for ⚠{sorted(marks - set(warn))}")
    warn_rows = "\n".join(
        f'<li id="n{k}"><a href="#r{k}">⚠{k}</a> <span lang="he" dir="rtl" class="he-inline">{e(v["he"])}</span>'
        f' — {cite.link(italics(e(v["note"], quote=False)))}</li>'
        for k, v in warn.items()
    )
    pages = ", ".join(page_label(s) for s in dict.fromkeys(split_spec(x)[0] for x in stems))
    page = HEAD.format(title=f"{e(title)} — {C.SHORT}") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Part {num}</span></nav>
<p class="title-he" lang="he" dir="rtl">{C.TITLE_HE}</p>
<h1>{e(title)}</h1>
<p class="sub">{e(subtitle)}</p>
<details class="about"><summary>About this text</summary>
<p class="meta">Pp. {pages} ({C.EDITION}). Rows follow headings and topic breaks in the text; Luncz's footnotes follow
the text, numbered in order per part. Boxes marked "p. N" in the Hebrew show where a printed page begins; they link to
{C.SCAN_NAME}, and the <b>Scan</b> button at the top shows the page beside the text. References in
<span class="ref">[gray brackets]</span> are the translator's. <a class="warn" href="#notes">⚠</a> marks an uncertain
rendering. The Hebrew was checked against the scan line by line; spelling and abbreviations are as printed.</p>
</details>
</header>
<main class="prose">
{chr(10).join(rows)}
{(chr(10) + '<h2 class="fnhead">' + C.NOTES_HEAD + '</h2>' + chr(10) + chr(10).join(fnrows)) if fnrows else ""}
</main>
<footer id="notes">
{('<h2>Uncertain renderings</h2>' + chr(10) + '<ul class="notes">' + chr(10) + warn_rows + chr(10) + '</ul>') if warn_rows else ''}
<nav class="crumb foot" aria-label="Parts"><span><a href="index.html">All parts</a></span></nav>
</footer>
</body>
</html>
"""
    (DOCS / f"part-{num:02d}.html").write_text(page, encoding="utf-8")
    print(f"wrote docs/part-{num:02d}.html: {len(units)} units, {len(notes)} footnotes")
    return len(units)


def main():
    DOCS.mkdir(exist_ok=True)
    counts = {k: part_page(k) for k in sorted(PARTS)}
    index_page(counts)
    background_page()
    places_page()
    work_json()


if __name__ == "__main__":
    main()
    oslib.postbuild(C.WORK["slug"], DOCS)
