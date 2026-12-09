#!/usr/bin/env python3
"""Generate content/ YAML files from scraped bhaktibharat JSON, per mapping.json.

mapping.json: {slug: {
  "action": "import" | "skip",
  "reason": "..."            (required for skip; logged)
  "deity": "...",            (required for import)
  "category": "...",         (default: section; Mantra->Stotram)
  "author": "...",           (default: "Traditional")
  "filename": "...",         (default: <deity>_<work>.yaml snake-cased; must be unique)
  "prefix": "abc",           (vId prefix, globally unique)
  "title": "...",            (optional override)
  "drop_first_verses": N     (drop N leading verses, e.g. site intro prose)
}}

Usage: python3 generate_bb.py [--apply] [section ...]
Without --apply, dry-run: prints planned actions.
"""
import json, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRAPE = os.path.join(REPO, "drafts/bb_pipeline/scrape")
DEDUP = os.path.join(REPO, "drafts/bb_pipeline/dedup.json")
MAPPING = os.path.join(REPO, "drafts/bb_pipeline/mapping.json")
TODAY = "2026-12-09"

SECTION_CATEGORY = {"Aarti": "Aarti", "Chalisa": "Chalisa", "Katha": "Katha", "Mantra": "Stotram"}


def snake(s):
    s = re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")
    return s


def yaml_quote(s):
    return json.dumps(s, ensure_ascii=False)


WM_WORDS = r"(?:लिरिक्स|मंत्र|अष्टकम्|अष्टकम|वंदना|स्तोत्र|स्तुति|आरती|चालीसा|चाळीसा|स्तवन|गीत)"
WM_STANDALONE = re.compile(rf"भक्तिभारत(?:\s*{WM_WORDS})?\s*$")
WM_PREFIX = re.compile(rf"^भक्तिभारत(?:\s*{WM_WORDS})?\s*")


def clean_text(t):
    """Strip bhaktibharat.com watermark lines/fragments from verse text."""
    out = []
    for line in t.split("\n"):
        if WM_STANDALONE.search(line):
            continue
        line = WM_PREFIX.sub("", line)
        if line.strip():
            out.append(line)
    return "\n".join(out)


BOILER_HEADERS = [
    re.compile(r"^श्री गणेश आरती\s*$"),
    re.compile(r"^श्री गणेशाय नमः\s*!?\s*$"),
    re.compile(r"^जय श्री हरि\s*!?\s*$"),
    re.compile(r"^श्री खाटू श्याम जी कथा\s*$"),
    re.compile(r"^.{0,80}?का महत्त्व\s*:?\s*$"),
    re.compile(r"^.{0,80}?की पौराणिक कथा\s*:?\s*$"),
    re.compile(r"^.{0,80}?व्रत कथा\s*!?\s*$"),
    re.compile(r"^.{0,80}?माहात्म्य\s*\?\s*$"),
]


def strip_boiler_header(lines):
    """Drop a fused site heading line (first line of the first verse), if any."""
    if len(lines) > 1 and any(b.match(lines[0].strip()) for b in BOILER_HEADERS):
        return lines[1:]
    return lines


def build_yaml(rec, m):
    category = m.get("category") or SECTION_CATEGORY[rec["section"]]
    title = m.get("title") or rec["title"] or ""
    title = title.rstrip("! ").strip()
    prefix = m["prefix"]
    verses_out = []
    vn = rn = 0
    drop_last = m.get("drop_last_verses", 0)
    keep = rec["verses"][: len(rec["verses"]) - drop_last] if drop_last else rec["verses"]
    for i, v in enumerate(keep):
        if i < m.get("drop_first_verses", 0):
            continue
        label = v.get("label")
        if label == "ध्रुव":
            rn += 1
            vid = f"{prefix}_r{rn}"
        else:
            vn += 1
            vid = f"{prefix}_v{vn}"
        text = clean_text(v["text"])
        if m.get("strip_header_lines") and i == m.get("drop_first_verses", 0):
            text = "\n".join(strip_boiler_header(text.split("\n")))
        lines = [f'  - vId: {yaml_quote(vid)}']
        if label:
            lines.append(f'    label: {yaml_quote(label)}')
        lines.append(f'    text: {yaml_quote(text)}')
        verses_out.append("\n".join(lines))
    stem = m.get("filename") or snake(f'{m["deity"]}_{rec["slug"]}')
    if not stem.endswith(".yaml"):
        stem += ".yaml"
    header = (
        f"# STATUS: 🔶 SINGLE SOURCE — bhaktibharat.com/{rec['section'].lower()}/{rec['slug']}"
        f" (text adopted as published, {TODAY}).\n"
        "# Added on product-owner approval with a single source; no second independent source verified yet.\n"
        "# Source-site spellings/punctuation kept as published. Needs a second-source check when available.\n"
    )
    doc = (
        header
        + f'id: {yaml_quote(stem[:-5] + "_001")}\n'
        + f'deity: {yaml_quote(m["deity"])}\n'
        + f'category: {yaml_quote(category)}\n'
        + f'title: {yaml_quote(title)}\n'
        + f'author: {yaml_quote(m.get("author", "Traditional"))}\n'
        + f'tags: {json.dumps([rec["slug"].replace("-", " ")], ensure_ascii=False)}\n'
        + "verses:\n"
        + "\n".join(verses_out)
        + "\n"
    )
    return os.path.join(REPO, "content", category, stem), doc


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    apply = "--apply" in sys.argv
    sections = args or ["Aarti", "Chalisa", "Mantra", "Katha"]
    mapping = json.load(open(MAPPING, encoding="utf-8"))
    dedup = json.load(open(DEDUP, encoding="utf-8")) if os.path.exists(DEDUP) else {}
    planned, skipped, problems = [], [], []
    used_files, used_prefix = set(), set()
    for f in os.listdir(os.path.join(REPO, "content")):
        pass
    # collect existing filenames/prefixes to avoid clashes
    import glob
    for p in glob.glob(os.path.join(REPO, "content/**/*.yaml"), recursive=True):
        used_files.add(os.path.basename(p))
    for v in glob.glob(os.path.join(REPO, "content/**/*.yaml"), recursive=True):
        try:
            import yaml
            d = yaml.safe_load(open(v, encoding="utf-8"))
            for verse in (d or {}).get("verses", []) or []:
                vid = verse.get("vId", "")
                used_prefix.add(vid.rsplit("_v", 1)[0].rsplit("_r", 1)[0])
        except Exception:
            pass
    for section in sections:
        d = os.path.join(SCRAPE, section)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith(".json"):
                continue
            slug = fn[:-5]
            rec = json.load(open(os.path.join(d, fn), encoding="utf-8"))
            m = mapping.get(slug)
            dd = dedup.get(slug, {})
            if dd.get("dup_of"):
                skipped.append((slug, f"exact duplicate of {dd['dup_of']}"))
                continue
            if not m:
                problems.append((slug, "no mapping entry"))
                continue
            if m.get("action") == "skip":
                skipped.append((slug, m.get("reason", "skipped")))
                continue
            if m.get("action") == "bundle":
                skipped.append((slug, "bundle: " + m.get("bundle", "")))
                continue
            if m.get("action") != "import":
                problems.append((slug, f"unknown action {m.get('action')}"))
                continue
            stem_guess = m.get("filename") or snake(f'{m["deity"]}_{slug}') + ".yaml"
            if stem_guess in used_files:
                problems.append((slug, f"filename clash {stem_guess}"))
                continue
            if m["prefix"] in used_prefix:
                problems.append((slug, f"vId prefix clash {m['prefix']}"))
                continue
            path, doc = build_yaml(rec, m)
            used_files.add(os.path.basename(path))
            used_prefix.add(m["prefix"])
            planned.append((path, doc))
            if apply:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8") as f:
                    f.write(doc)
    if apply:
        for path, _ in planned:
            print("WROTE", os.path.relpath(path, REPO))
    else:
        for path, _ in planned:
            print("PLAN ", os.path.relpath(path, REPO))
    print(f"\nplanned={len(planned)} skipped={len(skipped)} problems={len(problems)}")
    for s, why in skipped:
        print("SKIP", s, "|", why)
    for s, why in problems:
        print("PROBLEM", s, "|", why)


if __name__ == "__main__":
    main()