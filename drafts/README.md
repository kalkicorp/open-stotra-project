# Drafts — Verification Workflow

Files here follow the same schema as `content/` but are **not yet verified** against
authoritative sources (per AGENTS.md rule: never ship verse text from memory without
verification).

## To promote a draft into `content/`

1. **Verify every verse against THREE independent authoritative sources** (per AGENTS.md).
   Record the sources as a comment at the top of the file before promoting.
2. Verify the `trans_hi` Hindi translations against the same sources (optional field, but
   when present it must be accurate; Veda/Suktam/Kavacham/Stotram content is a translation
   priority for the project).
3. Fix the file in place — keep `vId`s unchanged once promoted.
4. Move the file to `content/` (folder placement is free — discovery is by field value).
5. Run `python3 validate.py` (repo root) — must pass with 0 errors before promoting.

## Current drafts

| File | Deity | Status |
|---|---|---|
| `Krishna/krishna_mahamantra.yaml` | Krishna | high confidence, verify punctuation |
| `Krishna/krishna_gayatri.yaml` | Krishna | high confidence, verify |
| `Saraswati/saraswati_namosthuthe.yaml` | Saraswati | high confidence, verify |
| `Ganesha/vakratunda_mahakaya.yaml` | Ganesha | high confidence, verify |
| `Durga/sarva_mangala_mangalye.yaml` | Durga | high confidence; excerpt (1 of 21 shlokas) |
| `Brahma/brahma_dhyan.yaml` | Brahma | high confidence, verify |
| `Parvati/parvati_shakti_vandana.yaml` | Parvati | high confidence, verify |
| `Kartikeya/kartikeya_gayatri.yaml` | Kartikeya | ⚠ wording varies across traditions — needs careful checking |

## To be sourced (not drafted — no reliable text available without a source)

- **Krishna** — Damodarashtakam, Aarti Kunj Bihari Ki, Bhajavad Gita stotrams
- **Saraswati** — full "Ya Kundendu" vandana (6 shlokas), Saraswati Gayatri
- **Ganesha** — full "ॐ जय गणेश" aarti, Ganesha Atharvasirsha
- **Durga** — remaining Devimahatmya dhyan shlokas, "ॐ जय अम्बे गौरी" aarti
- **Brahma** — any standard Brahma stotra
- **Parvati** — Parvati stuti / Shailaputri
- **Kartikeya** — Kanda Shashti Kavacham (excerpt), Supratim stotra
- **Radha** — no standard short text identified; source an Ashtakam or defer
- **Surya** — Aditya Hridayam (35 shlokas), verify Surya Gayatri
- **Santoshi Maa** — "यक्ष्ये रक्षामि त्वा हिंसे..." mantra (full form)
- **Ayyappa** — Ayyappa dhyan shloka / Kavacham excerpt

Note: `assets.yaml` already has entries for all new deity keys (Radha, Surya,
Santoshi Maa, Ayyappa included) — extra entries are harmless until matching content
ships; tiles only appear for deity values actually used in `content/`.