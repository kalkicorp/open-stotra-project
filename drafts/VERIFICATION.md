# Verification tracker

Per AGENTS.md, every work in `drafts/` must be verified against **three independent
authoritative sources** before promotion to `content/`. Each verse's sources are also
recorded as a comment at the top of its draft file.

Status legend:
- ✅ **3-source verified** — three sources agree; ready for promotion once CI passes
- 🔶 **1–2 sources** — partially verified, needs more sources
- ⬜ **unverified** — drafted from contributor knowledge, not yet checked anywhere

| Work | Deity | File | Status | Sources |
|---|---|---|---|---|
| वक्रतुण्ड मन्त्र (Vakra Tunda Mantra) | Ganesha | **promoted** → `content/Stotram/ganesha_vakratunda.yaml` | ✅ | Stotra Ratnavali (archive.org); Śāradā Pīṭha Śṛṅgerī Gaṇeśa Pūjā Vidhi (archive.org); sa.wikisource प्रात:स्मरणम् |
| गणेश गायत्री | Ganesha | **promoted** → `content/Stotram/ganesha_gayatri.yaml` | ✅ | sa.wikisource गणपत्यथर्वशीर्षोपनिषत् व.८; sa.wikisource गणपत्यथर्वशीर्षम् व.८; गणेश स्तोत्र रत्नाकर (archive.org, citing गपअशृ८) |
| जय गणेश जय गणेश देवा (आरती) | Ganesha | **promoted** → `content/Aarti/ganesha_jay_ganesh_aarti.yaml` | ✅ | canonical per product owner: livehindustan.com; + Ratnakar पृ.२८०, nilkanth01, devgolukr, मानव विकास पुस्तिका (variants documented in-file) |
| श्री गणपति नमस्कार | Ganesha | `Ganesha/ganesha_ganapati_namaskara.yaml` | ✅ | Ratnakar (text + its own Hindi trans_hi); livehindustan.com (व.२–३); sa.wikisource ब्रह्मवैवर्तपुराण गणपतिखण्ड ४४ |
| श्री गणेश चालीसा (38 चौपाई + 3 दोहा) | Ganesha | `Ganesha/ganesh_chalisa.yaml` | 🔶 | bhaktitak.com (clean, canonical); archive.org print scan (same lineage); GitHub PDF corroboration — needs 2 independent sources before promotion |
| सुखकर्ता दुःखहर्ता (आरती, जय देव जय देव जय मंगलमूर्ती) | Ganesha | **promoted** → `content/Aarti/ganesha_sukhkarta_aarti.yaml` | ✅ | गणेश स्तोत्र रत्नाकर आरती(५) पृ.२८४ (archive.org); निवडक गणपती आरती (archive.org 20240909); nilkanth01/aarti-sangrah |
| श्री दुर्गा ध्यान श्लोक (सर्वमङ्गल) | Durga | `Durga/sarva_mangala_mangalye.yaml` | ✅ | sa.wikisource श्रीसूक्तम् व.३१; sa.wikisource मार्कण्डेय पुराणम् 91.9; देवीभागवतपुराणम् 8.1 — श्रीसूक्तम् पाठ अपनाया, मार्कण्डेय विषमपाठ अभिलिखित |
| जय अम्बे गौरी (दुर्गा आरती, 13 चरण + ध्रुव) | Durga | `Durga/durga_jay_ambe_gauri_aarti.yaml` | 🔶 | archive.org durga-maa-ki-aarti (scan); devgolukr/hindi-aarti-sangrah (clean) — एक पंक्ति विषमपाठ अभिलिखित; 3rd source pending |
| श्री दुर्गा चालीसा (40 चौपाई + दोहा, देवीदास) | Durga | `Durga/durga_chalisa.yaml` | 🔶 | bhaktitak.com (full); atishaytuli07/hanuman-durga-chalisa (matches); printed sangrah pending |
| कृष्ण मन्त्र (महामन्त्र) | Krishna | `Krishna/krishna_mahamantra.yaml` | ⬜ | — |
| कृष्ण गायत्री | Krishna | `Krishna/krishna_gayatri.yaml` | ⬜ | wording varies across traditions — verify carefully |
| सरस्वती नमोस्तुभ्यम् | Saraswati | `Saraswati/saraswati_namosthuthe.yaml` | ⬜ | — |
| ब्रह्म ध्यान | Brahma | `Brahma/brahma_dhyan.yaml` | ⬜ | — |
| शक्ति वन्दना | Parvati | `Parvati/parvati_shakti_vandana.yaml` | ⬜ | — |
| कार्तिकेय गायत्री | Kartikeya | `Kartikeya/kartikeya_gayatri.yaml` | ⬜ | ⚠ wording varies across traditions |

## Source lookup notes (what works from a terminal)

- **archive.org** — full scanned books with downloadable Devanagari text
  (`https://archive.org/metadata/<id>/files` → `*_djvu.txt`). OCR is imperfect; treat as
  corroboration, not the sole authority.
- **sa.wikisource.org / hi.wikisource.org** — MediaWiki API works:
  `action=query&list=search` + `action=parse&page=…&prop=wikitext`.
- **GitHub** — repo search API works; several aarti/stotra apps carry full Devanagari
  texts (e.g. `nilkanth01/aarti-sangrah` content.json — 78 items incl. Ramraksha Stotra,
  Ganpaty Atharvashirsha, Ganesh aartis). Corroboration-grade, not sole authority.
- Blocked from terminal: sanskritdocuments.org, wisdomlib.org, stotrastotram*.com,
  duckduckgo/bing search pages. Gita Press texts require manual check.
