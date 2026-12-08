# AGENTS.md — Rules for Contributing to the Open Stotra Project

This repo is the **static data backend** for the **Manas** Android devotional reading app
(`com.kalkicorp.manas`). There is no server or API here — apps consume the YAML files directly.
The full schema spec lives in `README.md`; this file captures the project conventions and
decisions so contributors (human or AI) follow them consistently.

## Repository layout

```
content/       <- ALL text data. Any depth/organization is allowed.
assets.yaml    <- category/deity display metadata (key -> Hindi caption + image path)
images/
  categories/  <- one photo per category key
  deities/     <- one photo per deity key
docs/          <- GitHub Pages site for the Manas app (not content)
```

## Hard rules (never violate)

1. **`vId` is immutable and globally unique.** Consuming apps key bookmarks off `vId`, never
   array position. Never regenerate, renumber, or reuse a `vId` — even when correcting a
   verse's text. Uniqueness spans the entire repo *and* the entire bundle (across all part
   files), e.g. `av_k1_v1`, `av_k2_v1`.
2. **`id` is globally unique** across the whole repo.
3. **Discovery is by field value, never by path.** Apps read `deity`/`category` from the YAML
   fields (or a bundle's `_meta.yaml`), never from folder names. Folder structure is purely
   organizational — reorganizing is always safe, but never rely on it for metadata.
4. **Assets match by exact string.** Every `category`/`deity` value used in content must match
   a `key` in `assets.yaml` character-for-character (e.g. `"Narayana"` not `"narayana"`).
   A key with no entry/image simply falls back to the app's placeholder — content may ship
   without art, but never guess a `nameHindi` translation; omit it.
5. **Required fields per single-item file:** `id`, `deity`, `category`, `title`, `author`,
   `verses[]` (each verse: `vId`, `text`; optional `label`; use `\n` for line breaks within a
   verse). Omit `label` entirely when it doesn't apply — don't use empty strings.
6. **Bundles:** a directory containing `_meta.yaml` is a bundle. `_meta.yaml` holds all
   metadata plus a `parts:` list (`file` + `label`); part files contain only `verses:`.
7. **License:** CC BY-NC 4.0 — non-commercial only, reserved for the open-source community and
   the Manas app. Do not add licensing-incompatible material or suggest commercial reuse.
8. **Verse text accuracy.** Devanagari texts must come from a verifiable source; never
   reproduce stotrams from memory where errors are likely. When in doubt, structure the file
   and mark verse text for human verification rather than guessing. Diacritics (Vedic
   stress marks etc.) must be preserved exactly as in the source.

## Content selection & population rules

1. **Two-source verification (third is nice-to-have).** Every verse's text must be verified
   against at least **two independent sources** before the content ships — "independent"
   means genuinely distinct textual lineages (two archive.org scans of the same eGangotri
   edition do **not** count as two). A third source is good to have and strengthens the
   record, but is not a blocker. Record the sources used, with per-source match statistics,
   as a comment at the top of the file. When sources disagree, adopt the most-practiced
   reading, record the other as a documented variant, and never silently pick one.
   For Vedic/scholarly texts (Veda, Suktam) prefer a critical/scholarly edition as one of
   the sources. Never ship text verified against fewer than two sources.
2. **Pick what devotees actually read.** Prefer widely-used devotional content over obscure
   texts. Coverage priority: content that appears in daily nitya-karma, festival calendars,
   and common prayer books. **Every deity tile should aim for category coverage**: at least
   one stotra/mantra, one aarti (the aarti devotees actually sing — e.g. for Ganesha:
   “जय गणेश देवा” and “जय देव जय देव जय मंगल मूर्ति”), **and one chalisa**. Most deities have
   a widely-known chalisa; source it the same way (≥2 independent sources) and add it even when other
   categories already cover the deity. If a deity genuinely has no traditional chalisa, note
   that explicitly in the deity's section of this file before omitting it.
3. **Keep works reasonably sized.** A single work should be **no more than ~100 pages**. Reference
   benchmark: the Hanuman Chalisa (43 verses) is a good target length for a typical work.
   Longer liturgies (e.g. Aditya Hridayam, Kavachams, long stotrams) ship as excerpts of
   the most-read sections, clearly labelled, or as bundles with labelled parts.
4. **Keep aarti structure intact.** See the Aarti rules below.
5. **Hindi translations (`trans_hi`).** Optional in every category, but when a `verses[].trans_hi`
   field is present it must be an accurate, non-empty Hindi translation — verified like the
   verse text itself. Hindi only; no other translation languages. Omit the key entirely rather
   than leaving it empty or guessing. The project (backend side) commits to providing
   translations for the **Veda, Suktam, Kavacham and Stotram** categories — treat those as a
   curation priority, not a validator-enforced rule. Keep translations faithful and readable:
   prose Hindi, not literal word-gloss.

### Aarti rules (apply to every `category: "Aarti"` file)

1. **Never omit or collapse the refrain.** Aartis are sung with a repeating refrain (ध्रुव).
   Include **every refrain repetition** as its own verse entry — its own `vId` (e.g. `jga_r2`,
   `sda_r3`) and `label: "ध्रुव"` — in sung order. The app renders verses in array order, so the
   YAML must mirror the sung form exactly.
2. **Product-owner canonical source wins.** When the product owner supplies a reference page
   (e.g. livehindustan.com, mahakatha.com), adopt its text, wording and structure verbatim.
3. **Record variants, not just variants-of-truth.** Aartis are oral; spellings and stanza order
   differ across printings. Pick one canonical text, note the attested variants of other
   sources in the file-header comment, and cite all sources (≥3, per rule 1).
4. **Language is kept as traditionally sung** (हिंदी / मराठी / etc.) — do not transliterate or
   translate the sung text itself; `trans_hi` (if added) is an extra field, never a replacement.

## Deity taxonomy conventions

`deity` is a **user-facing tile**, not a theological classification — pick the name devotees
would search for and tap.

- **Split avatars from the main deity when devotional content differs:**
  - Formal/Vedic Vaishnava texts (Sahasranama, Upanishads, Sukta, Vishnu stotrams) → `Narayana`
  - Avatar-specific devotional content (Krishna aarti/Ashtakam/bhajans/kathas, Rama kathas,
    Venkateswara forms etc.) → the avatar's own key (`Krishna`, `Rama`, ...)
- **Use the name devotees use.** "Narayana", not "Vishnu" (repo decision, commit `30b51e8`);
  "Shiva", "Hanuman", etc.
- Any new deity string is valid — it just becomes its own tile. But add it to `assets.yaml`
  (caption and/or image optional) so the app renders it properly.
- Existing keys: Aarti, Chalisa, Veda, Bhajan, Stotram, Sahasranama, Suktam, Kavacham, Katha
  (categories); Hanuman, Shiva, Rama, Narayana, Lakshmi, Durga, Ganesha, Vedas (deities).

## Checklist for adding a new work

1. Create the YAML under `content/<Category>/` (single file) or a bundle directory with
   `_meta.yaml` (multi-part works like the Vedas).
2. Choose globally unique `id` and `vId`s with a stable prefix scheme (e.g. `ka_v1`, `ka_v2`).
3. Use exact existing `deity`/`category` strings where possible; only introduce new ones
   deliberately (see taxonomy above).
4. Optionally add `tags: [...]` for search (some existing files have this; it's not in the
   required schema but is an established convention).
5. Add any new `category`/`deity` key to `assets.yaml` (`nameHindi` and `image` optional).
6. Place photography at `images/categories/<key>.jpg` or `images/deities/<key>.jpg` per
   `images/README.md` sourcing guidance (full-color photos, not icon art).
7. Sanity-check: run `python3 validate.py` (repo root) — it enforces schema, globally unique
   `id`/`vId`s, bundle integrity, asset-key cross-references and image paths. CI runs the same
   script on every push/PR via `.github/workflows/validate.yml`, so a failing commit is blocked.

## Content roadmap (agreed 2024)

Tier 1 deity gaps: **Krishna** (avatar-specific content), **Saraswati**, **Ganesha** (tile
exists, no content yet), **Durga** (tile exists, no content yet), **Brahma**, **Parvati/Sati**.
Tier 2: Karthikeya/Murugan, Radha, Surya, Santoshi Maa, Ayyappa. Tier 3 (Vedic set): Agni,
Indra, Vayu, Varuna, Yama, Kubera, Ashvini Kumaras, Chandra.

### Per-deity coverage notes & exceptions

- **Ayyappa** — no traditional **chalisa** exists in the chalisa genre; Ayyappa devotion is
carried by Malayalam/Sanskrit stotras (Suprabatham, Harivarasanam, Mani Kanda Sthuthi,
Ayyappa Kavacham). Omission of a chalisa for this tile is therefore deliberate. As of this
writing no verified **Devanagari** text source is reachable from the standard lookup channels
(archive.org scans are roman transliterations; mahakatha.com audio is paywalled); content
stays out of `content/` until a Devanagari-attested source is found.
- **Krishna tile** — mahamantra is live in `content/`. A 40-verse श्री कृष्ण चालीसा (सुन्दरदास)
exists and is drafted (`drafts/Krishna/krishna_chalisa.yaml`, 🔶 single source); the earlier
note claiming no Krishna chalisa genre exists was wrong — corrected after sourcing.
- **Saraswati** — श्री सरस्वती चालीसा (modern, widely sung) is drafted; ancient chalisa unknown.
- **Santoshi Maa** — no classical stotra or Vedic mantra exists: Santoshi Mata is a modern folk
  deity (1970s–80s), her corpus is the aarti + chalisa only. A "श्री संकटा अष्टकम" on
  bhaktitak.com was inspected and rejected (Hindi-prose-corrupted text, glyph damage). Tile ships
  aarti + chalisa; the ≥1 stotra rule is waived for this tile only.
- **Brahma** — no aarti/chalisa sung tradition exists for Brahma (no temple-worship liturgy);
  tile carries the Brahma-dhyan draft (⚠ unverified, not promotable yet).
- **Kartikeya** — aarti/chalisa genres not attested in any consulted source yet; tile carries the
  Kartikeya-Gayatri draft (⬜ unattested). Re-check when sourcing resumes.