#!/usr/bin/env python3
"""Build multi-part Katha bundles from scraped bhaktibharat JSON.

- kartik-mas-mahatmya-katha-adhyaya-1..35  -> content/Katha/kartik_mas_matmya_katha/
- purushottam-mas-mahatmya-katha (+intro) & -adhyaya-1..30 -> content/Katha/purushottam_mas_matmya_katha/
Part files contain only `verses:`; metadata lives in _meta.yaml. vIds: kmk{N}_v{k} / pmm{N}_v{k}.
"""
import json, os, sys, re

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from generate_bb import clean_text, strip_boiler_header, yaml_quote, SCRAPE, TODAY, REPO

D = os.path.join(SCRAPE, "Katha")

DEVA = {"०":"0","१":"1","२":"2","३":"3","४":"4","५":"5","६":"6","७":"7","८":"8","९":"9"}
def dev2dig(s):
    return "".join(DEVA.get(c, c) for c in s)

def part_verses(rec, prefix, strip_first=False):
    out, vn, rn = [], 0, 0
    for i, v in enumerate(rec["verses"]):
        text = clean_text(v["text"])
        if strip_first and i == 0:
            text = "\n".join(strip_boiler_header(text.split("\n")))
        label = v.get("label")
        if label == "ध्रुव":
            rn += 1
            vid = f"{prefix}_r{rn}"
        else:
            vn += 1
            vid = f"{prefix}_v{vn}"
        lines = [f'  - vId: {yaml_quote(vid)}']
        if label:
            lines.append(f'    label: {yaml_quote(label)}')
        lines.append(f'    text: {yaml_quote(text)}')
        out.append("\n".join(lines))
    return "\n".join(out)

STATUS = (
    "# STATUS: 🔶 SINGLE SOURCE — bhaktibharat.com/katha (text adopted as published, {t}).\n"
    "# Added on product-owner approval with a single source; no second independent source verified yet.\n"
    "# Source-site spellings/punctuation kept as published. Needs a second-source check when available.\n"
)

def build_bundle(dir_name, bundle_id, title, parts):
    """parts: list of (label, rec, vId-prefix, strip_first)"""
    d = os.path.join(REPO, "content/Katha", dir_name)
    os.makedirs(d, exist_ok=True)
    part_list = []
    for n, (label, rec, prefix, strip_first) in enumerate(parts, 1):
        fname = f"part_{n:02d}.yaml"
        with open(os.path.join(d, fname), "w", encoding="utf-8") as f:
            f.write("verses:\n" + part_verses(rec, prefix, strip_first) + "\n")
        part_list.append((fname, label))
    meta = STATUS.format(t=TODAY)
    meta += f'id: {yaml_quote(bundle_id)}\n'
    meta += f'deity: "Narayana"\n'
    meta += f'category: "Katha"\n'
    meta += f'title: {yaml_quote(title)}\n'
    meta += 'author: "Traditional"\n'
    meta += f'tags: {json.dumps([bundle_id.replace("-", " ")], ensure_ascii=False)}\n'
    meta += "parts:\n"
    for fname, label in part_list:
        meta += f'  - file: {yaml_quote(fname)}\n    label: {yaml_quote(label)}\n'
    with open(os.path.join(d, "_meta.yaml"), "w", encoding="utf-8") as f:
        f.write(meta)
    print(f"BUNDLE {dir_name}: {len(part_list)} parts")

def adhyaya_slug(base, n):
    return f"{base}-adhyaya-{n}"

# --- Kartik mas mahatmya: 35 adhyayas ---
kartik_parts = []
for n in range(1, 36):
    rec = json.load(open(os.path.join(D, adhyaya_slug("kartik-mas-mahatmya-katha", n) + ".json"), encoding="utf-8"))
    kartik_parts.append((f"अध्याय {n}", rec, f"kmk{n}", False))
build_bundle("kartik_mas_matmya_katha", "kartik-mas-mahatmya-katha", "कार्तिक मास माहात्म्य कथा", kartik_parts)

# --- Purushottam mas mahatmya: intro + 30 adhyayas ---
intro = json.load(open(os.path.join(D, "purushottam-mas-mahatmya-katha.json"), encoding="utf-8"))
pur_parts = [("प्रस्तावना", intro, "pmm0", True)]
for n in range(1, 31):
    rec = json.load(open(os.path.join(D, adhyaya_slug("purushottam-mas-mahatmya-katha", n) + ".json"), encoding="utf-8"))
    pur_parts.append((f"अध्याय {n}", rec, f"pmm{n}", False))
build_bundle("purushottam_mas_matmya_katha", "purushottam-mas-mahatmya-katha", "पुरुषोत्तम मास माहात्म्य कथा", pur_parts)