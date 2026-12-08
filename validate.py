#!/usr/bin/env python3
"""
Open Stotra Project — content & asset validator.

Validates the YAML schema, uniqueness and cross-reference rules documented in
README.md / AGENTS.md. Runs locally and in CI (.github/workflows/validate.yml).

Usage:
    python3 validate.py            # validate content/ and drafts/
    python3 validate.py --quiet    # only print problems, not per-file OKs

Exit codes: 0 = OK (warnings allowed), 1 = errors found, 2 = environment problem.
"""

import argparse
import os
import re
import sys
from collections import Counter

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML is required. Install with: pip install pyyaml")
    sys.exit(2)

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_DIRS = ["content", "drafts"]

SINGLE_REQUIRED = ["id", "deity", "category", "title", "author", "verses"]
SINGLE_ALLOWED = set(SINGLE_REQUIRED) | {"tags"}
BUNDLE_META_REQUIRED = ["id", "deity", "category", "title", "author", "parts"]
BUNDLE_META_ALLOWED = set(BUNDLE_META_REQUIRED) | {"tags"}
VERSE_REQUIRED = ["vId", "text"]
VERSE_ALLOWED = set(VERSE_REQUIRED) | {"label", "trans_hi"}
# Categories whose content requires a per-verse Hindi translation (trans_hi).
TRANS_HI_REQUIRED_CATEGORIES = {"Veda", "Suktam", "Kavacham", "Stotram"}
VID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9_]*$")

errors = []
warnings = []
notes = []


def err(path, msg):
    errors.append(f"[ERROR] {path}: {msg}")


def warn(path, msg):
    warnings.append(f"[WARN ] {path}: {msg}")


def note(msg):
    notes.append(f"[NOTE ] {msg}")


def load_yaml(path):
    try:
        with open(path, encoding="utf-8") as f:
            return yaml.safe_load(f), None
    except yaml.YAMLError as e:
        err(path, f"YAML parse error: {e}")
        return None, e
    except OSError as e:
        err(path, f"cannot read file: {e}")
        return None, e


def rel(path):
    return os.path.relpath(path, ROOT)


def validate_verses(path, verses, owner, category=None):
    """owner: the file the verses logically belong to (bundle meta or itself).
    category: the work's category, used for the trans_hi requirement."""
    if not isinstance(verses, list) or not verses:
        err(path, "'verses' must be a non-empty list")
        return
    # trans_hi is required for new content in certain categories. Drafts are always
    # 'new content'; content/ is grandfathered (legacy files without translations).
    enforce_trans_hi = category in TRANS_HI_REQUIRED_CATEGORIES and "drafts" in rel(path).split(os.sep)[:1]
    for i, v in enumerate(verses):
        where = f"{rel(path)} verses[{i}]"
        if not isinstance(v, dict):
            err(path, f"verse {i}: must be a mapping")
            continue
        for field in VERSE_REQUIRED:
            if field not in v:
                err(where, f"missing required field '{field}'")
            elif not isinstance(v[field], str) or not v[field].strip():
                err(where, f"'{field}' must be a non-empty string")
        if "label" in v:
            if not isinstance(v["label"], str) or not v["label"].strip():
                warn(where, "'label' present but empty — omit the key entirely instead")
        if "trans_hi" in v and (not isinstance(v["trans_hi"], str) or not v["trans_hi"].strip()):
            err(where, "'trans_hi' present but empty — every verse needs a Hindi translation")
        elif enforce_trans_hi and "trans_hi" not in v:
            err(where, f"category '{category}' requires 'trans_hi' (Hindi translation) on every verse")
        for key in v:
            if key not in VERSE_ALLOWED:
                warn(where, f"unknown field '{key}' in verse (allowed: {sorted(VERSE_ALLOWED)})")
        vId = v.get("vId")
        if isinstance(vId, str):
            if not VID_PATTERN.match(vId):
                warn(where, f"vId '{vId}' does not match ^[a-z0-9][a-z0-9_]*$ (lowercase, underscores)")
            vids_seen[vId] += 1
            vids_sources.setdefault(vId, []).append(rel(owner))


ids_seen = {}
vids_seen = Counter()  # vId -> count; duplicate detection in main()
vids_sources = {}
bundle_parts = set()  # absolute paths of bundle part files (validated via _meta.yaml)
asset_keys_seen = set()
content_deities = set()
content_categories = set()


def check_metadata(path, data, required, allowed, is_bundle):
    """Shared id/deity/category/title/author validation. Returns True if ok."""
    ok = True
    if not isinstance(data, dict):
        err(path, "top level must be a mapping")
        return False
    for field in required:
        if field not in data:
            err(path, f"missing required field '{field}'")
            ok = False
    for key in data:
        if key not in allowed:
            warn(path, f"unknown top-level field '{key}' (allowed: {sorted(allowed)})")
    for field in ["id", "deity", "category", "title", "author"]:
        if field in data and (not isinstance(data[field], str) or not data[field].strip()):
            err(path, f"'{field}' must be a non-empty string")
            ok = False
    if "tags" in data and not (isinstance(data["tags"], list)
                               and all(isinstance(t, str) and t.strip() for t in data["tags"])):
        warn(path, "'tags' should be a list of non-empty strings")

    doc_id = data.get("id")
    if isinstance(doc_id, str):
        if doc_id in ids_seen:
            err(path, f"id '{doc_id}' already used by {ids_seen[doc_id]} — ids must be globally unique")
        else:
            ids_seen[doc_id] = rel(path)
    for field, sink in [("deity", content_deities), ("category", content_categories)]:
        val = data.get(field)
        if isinstance(val, str) and val.strip():
            sink.add(val)
    return ok


def validate_part(path, bundle_dir, category=None):
    data, e = load_yaml(path)
    if e is not None:
        return
    if not isinstance(data, dict):
        err(path, "bundle part file must be a mapping")
        return
    for key in data:
        if key != "verses":
            warn(path, f"bundle part file should contain only 'verses' — unexpected key '{key}' "
                       f"(metadata belongs in _meta.yaml)")
    validate_verses(path, data.get("verses"), bundle_dir, category=category)


def validate_bundle(path, bundle_dir):
    data, e = load_yaml(path)
    if e is not None:
        return
    if not check_metadata(path, data, BUNDLE_META_REQUIRED, BUNDLE_META_ALLOWED, True):
        return
    parts = data.get("parts")
    if not isinstance(parts, list) or not parts:
        err(path, "'parts' must be a non-empty list")
        return
    seen_files = set()
    for i, part in enumerate(parts):
        where = f"{rel(path)} parts[{i}]"
        if not isinstance(part, dict) or "file" not in part:
            err(where, "each part needs a 'file' field")
            continue
        fname = part["file"]
        if not isinstance(fname, str) or not fname.strip():
            err(where, "'file' must be a non-empty string")
            continue
        if fname in seen_files:
            err(where, f"part file '{fname}' listed twice")
            continue
        seen_files.add(fname)
        if "label" not in part or not isinstance(part.get("label"), str) or not part["label"].strip():
            warn(where, "part has no non-empty 'label'")
        part_path = os.path.join(bundle_dir, fname)
        if not os.path.isfile(part_path):
            err(where, f"part file '{fname}' not found next to _meta.yaml")
        else:
            bundle_parts.add(os.path.abspath(part_path))
            validate_part(part_path, path, category=data.get("category"))
    # any yaml in the bundle dir not listed as a part
    for fname in sorted(os.listdir(bundle_dir)):
        if fname.endswith((".yaml", ".yml")) and fname != "_meta.yaml" and fname not in seen_files:
            warn(bundle_dir, f"'{fname}' is inside a bundle directory but not listed in parts")


def validate_single(path):
    data, e = load_yaml(path)
    if e is not None:
        return
    if not check_metadata(path, data, SINGLE_REQUIRED, SINGLE_ALLOWED, False):
        return
    validate_verses(path, data.get("verses"), path, category=data.get("category"))


def validate_data_dir(dirpath):
    abs_dir = os.path.join(ROOT, dirpath)
    if not os.path.isdir(abs_dir):
        note(f"{dirpath}/ not present — skipping")
        return
    for dirpath_rel, dirnames, filenames in os.walk(abs_dir):
        dirnames.sort()
        filenames.sort()
        names = set(filenames)
        if "_meta.yaml" in names:
            validate_bundle(os.path.join(dirpath_rel, "_meta.yaml"), dirpath_rel)
            names.discard("_meta.yaml")
        for fname in filenames:
            full = os.path.join(dirpath_rel, fname)
            if not fname.endswith((".yaml", ".yml")):
                if not fname.endswith(".md"):  # markdown is docs, not content
                    warn(dirpath_rel, f"'{fname}' is not a YAML file — only .yaml/.yml are treated as content")
                continue
            if fname == "_meta.yaml":
                continue
            if os.path.abspath(full) in bundle_parts:  # validated via its _meta.yaml
                continue
            validate_single(full)


def validate_assets():
    path = os.path.join(ROOT, "assets.yaml")
    if not os.path.isfile(path):
        err("assets.yaml", "missing")
        return
    data, e = load_yaml(path)
    if e is not None:
        return
    if not isinstance(data, dict):
        err("assets.yaml", "top level must be a mapping")
        return
    for section in ["categories", "deities"]:
        entries = data.get(section)
        if not isinstance(entries, list):
            err("assets.yaml", f"'{section}' must be a list")
            continue
        seen = Counter()
        for i, entry in enumerate(entries):
            where = f"assets.yaml {section}[{i}]"
            if not isinstance(entry, dict) or "key" not in entry:
                err(where, "each entry needs a 'key' field")
                continue
            key = entry["key"]
            if not isinstance(key, str) or not key.strip():
                err(where, "'key' must be a non-empty string")
                continue
            seen[key] += 1
            asset_keys_seen.add(key)
            for field in entry:
                if field not in ("key", "nameHindi", "image"):
                    warn(where, f"unknown field '{field}' (allowed: key, nameHindi, image)")
            if "nameHindi" in entry and (not isinstance(entry["nameHindi"], str) or not entry["nameHindi"].strip()):
                warn(where, "'nameHindi' present but empty — omit it rather than guessing a translation")
            if "image" in entry:
                img = entry["image"]
                if not isinstance(img, str) or not img.strip():
                    warn(where, "'image' present but empty — omit it instead")
                elif not os.path.isfile(os.path.join(ROOT, img)):
                    err(where, f"image file '{img}' does not exist")
        for key, count in seen.items():
            if count > 1:
                err("assets.yaml", f"key '{key}' appears {count} times in {section} — keys must be unique")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quiet", action="store_true", help="only print problems and summary")
    args = parser.parse_args()

    for d in DATA_DIRS:
        validate_data_dir(d)
    validate_assets()

    # duplicates
    for vId, files in vids_sources.items():
        if vids_seen[vId] > 1:
            err("vId", f"'{vId}' used {vids_seen[vId]} times: {', '.join(files)} — vIds must be globally unique")

    # cross-reference content values against assets.yaml
    for kind, values in [("deity", content_deities), ("category", content_categories)]:
        for value in sorted(values):
            if value not in asset_keys_seen:
                warn("content", f"{kind} '{value}' has no matching key in assets.yaml "
                                f"(app will fall back to placeholder)")
    # reverse check: asset keys with no content yet (informational)
    used = content_deities | content_categories
    for key in sorted(asset_keys_seen - used):
        note(f"assets.yaml key '{key}' has no content using it yet (harmless)")

    if not args.quiet:
        print(f"Checked: {len(ids_seen)} ids, {len(vids_seen)} vIds, "
              f"{len(asset_keys_seen)} asset keys, "
              f"{len(content_deities)} deities, {len(content_categories)} categories")
        for line in notes:
            print(line)
    for line in warnings:
        print(line)
    for line in errors:
        print(line)
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s), {len(notes)} note(s)")
    if errors:
        print("VALIDATION FAILED")
        sys.exit(1)
    print("VALIDATION OK")
    sys.exit(0)


if __name__ == "__main__":
    main()