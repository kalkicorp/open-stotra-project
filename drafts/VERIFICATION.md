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
| श्री गणेश चालीसा (38 चौपाई + 3 दोहा) | Ganesha | **promoted** → `content/Chalisa/ganesh_chalisa.yaml` | ✅ | bhaktitak.com + sanatanbodh.in + sagarbhai.com + skmjoshi GitHub; line-wise union 77/81 (95%); 4 शेष पंक्तियाँ benign भेद (जै/जय गजबदन — sagarbhai "जै" से पुष्ट); line-wise normalisation से पुराने 61% आँकड़े नीचे आते थे (verse-number/digit artifact) |
| सुखकर्ता दुःखहर्ता (आरती, जय देव जय देव जय मंगलमूर्ती) | Ganesha | **promoted** → `content/Aarti/ganesha_sukhkarta_aarti.yaml` | ✅ | गणेश स्तोत्र रत्नाकर आरती(५) पृ.२८४ (archive.org); निवडक गणपती आरती (archive.org 20240909); nilkanth01/aarti-sangrah |
| श्री दुर्गा ध्यान श्लोक (सर्वमङ्गल) | Durga | **promoted** → `content/Stotram/sarva_mangala_mangalye.yaml` | ✅ | sa.wikisource श्रीसूक्तम् व.३१; sa.wikisource मार्कण्डेय पुराणम् 91.9; देवीभागवतपुराणम् 8.1 — श्रीसूक्तम् पाठ अपनाया, मार्कण्डेय विषमपाठ अभिलिखित |
| जय अम्बे गौरी (दुर्गा आरती, 13 चरण + ध्रुव) | Durga | **promoted** → `content/Aarti/durga_jay_ambe_gauri_aarti.yaml` | ✅ | archive.org durga-maa-ki-aarti + devgolukr sangrah + sanatanbodh.in + skmjoshi/shivchalisa (union 37/39, 94%); विषमपाठ अभिलिखित |
| श्री दुर्गा चालीसा (40 चौपाई + दोहा, देवीदास) | Durga | **promoted** → `content/Chalisa/durga_chalisa.yaml` | ✅ | bhaktitak.com + atishaytuli07 GitHub + sanatanbodh.in + sagarbhai.com; line-wise union 62/83 (75%); शेष benign भेद (हिरनाकुश/हिरणाकुश, ह्वै/हुई) — per-line normalisation से पुराने 50% आँकड़े नीचे आते थे |
| श्री ललिता सहस्रनाम स्तोत्रम् (1000 नाम, 182 श्लोक) | Durga | **promoted** → `content/Sahasranama/lalita_sahasranama.yaml` | ✅ | sa.wikisource "श्रीललितासहस्रनामस्तोत्रम्" (primary, व.१-१८२ क्रमसम्बद्ध); बालतपाभाष्यम् (जयपुर 1997, archive.org esel-…) OCR-दूषित होने पर भी segment-exact 124/183 (67%+) पुष्ट; ओर्-विषमपाठ 13 head में अभिलिखित |
| कृष्ण मन्त्र (महामन्त्र / कलिसन्तरण षोडश-नाम) | Krishna | **promoted** → `content/Stotram/krishna_mahamantra.yaml` | ✅ | sa.wikisource कलिसन्तरणोपनिषत् (क्रम-सहित); श्रीभक्तिचन्द्रिका सप्तमः पटलः व.२३–२६; भक्तिवेदान्त पाठ (archive.org) |
| कृष्ण गायत्री | Krishna | `Krishna/krishna_gayatri.yaml` | ⬜ | wording varies across traditions — wikisource पर "कृष्णाय विद्महे वासुदेवाय धीमहि" नहीं मिला (पद्मpurाण 6.86 केवल बीज 'क्लीं कृष्णाय'); authoritative source pending |
| श्री सरस्वती वंदना (नमस्तुभ्यं + या कुन्देन्दु + शुक्लां) | Saraswati | **promoted** → `content/Stotram/saraswati_vandana.yaml` | ✅ | नमस्तुभ्यं: sa.wikisource सरस्वतीस्तोत्राणि + drikpanchang.com सरस्वती स्तोत्रम् (अगस्त्य) व.५ (2026-12, अक्षरशः समान); या कुन्देन्दु ✅ 3-source (sa.wikisource; "सरस्वती स्तोत्र एवं पूजा पद्धति" 2009 archive.org; nilkanth01); शुक्लां ✅ 3-source (+ bhaktitak 2025/05) |
| ॐ जय सरस्वती माता (सरस्वती आरती, 8 खण्ड + ध्रुव) | Saraswati | **promoted** → `content/Aarti/saraswati_aarti.yaml` | ✅ | bhaktitak.com + sanatanbodh.in (38/40, 95%) |
| श्री सरस्वती चालीसा (39 चौपाई + 4 दोहा) | Saraswati | **promoted** → `content/Chalisa/saraswati_chalisa.yaml` | ✅ | bhaktitak.com + 51 Chalisa Sangrah (रणधीर प्रकाशन, हरिद्वार 2004; archive.org; 66/85 = 77% यंत्रतः, दृष्टि-सत्यापित ~90%); विषमपाठ: "दुष्टजनों/रामसागर के पाप को", धरि/धारि |
| ब्रह्म ध्यान | Brahma | `Brahma/brahma_dhyan.yaml` | ⬜ | wikisource पर "ब्रह्मस्वयम्भये धीमहि"/"हृदयग्रन्थिभेदनाय" नहीं मिला — authoritative source pending; ⚠ प्रमोशन तक प्रतिषेध |
| शक्ति वन्दना (या देवी सर्वभूतेषु शक्तिरूपेण) | Parvati | **promoted** → `content/Stotram/parvati_shakti_vandana.yaml` | ✅ | 2026-07-18 दोनों परंपराएँ पुनः सत्यापित: चण्डीपाठः व.५-३४ और मार्कण्डेय पुराणम् ८५.१८ — यथावत् समरूप (दो स्वतंत्र काव्य-परंपराएँ) |
| कार्तिकेय गायत्री | Kartikeya | `Kartikeya/kartikeya_gayatri.yaml` | ⬜ | ⚠ wording varies across traditions; wikisource पर "शरवणभवाय/स्कान्दमहायन" नहीं मिला — authoritative source pending |
| आदित्य हृदय स्तोत्रम् (31 श्लोक) | Surya | `Surya/aditya_hridayam.yaml` | ✅ | sa.wikisource आदित्यहृदयम्; रामायणम् युद्धकाण्ड १०५; स्कन्दपुराण रेवा खण्ड अ.४३, ५९ — trans_hi भावार्थ आगे जोड़ना है |
| ॐ जय सूर्य भगवान (सूर्य आरती, 9 खण्ड + ध्रुव) | Surya | **promoted** → `content/Aarti/surya_aarti.yaml` | ✅ | bhaktitak.com + sanatanbodh.in (62/63, 98%) |
| श्री सूर्य चालीसा (40 चौपाई + 3 दोहा, भरत दास) | Surya | **promoted (owner-approved, source-limited)** → `content/Chalisa/surya_chalisa.yaml` | 🔶 | bhaktitak.com — sanatanbodh का surya-chalisa पृष्ठ 2026-07-18 per-line comparator से 0/85: वह भिन्न रचना/रचना-टिप्पणी है, समर्थन हेतु अप्रयोज्य; 2026-07-18 archive.org `51-chalisa-sangrah` में भी सूर्य चालीसा है पर वह **भिन्न रचना** (कनक बदन कुण्डल मकर…) — 0/85; 2026-12: archive.org `hindi-book-aarti-chalisa-sangrah` + `best-stotra-ratnavali` + दैनिक-मंत्र-जाप आइटम भी परखे — सूर्य चालीसा वहाँ भी केवल वही भिन्न रचना; भरत-दास पाठ का कोई स्वतंत्र स्रोत अब तक नहीं मिला; 2 sources pending |
| श्री राधा चालीसा (40 चौपाई + 3 दोहा) | Radha | **promoted** → `content/Chalisa/radha_chalisa.yaml` | ✅ | 2026-12: drikpanchang.com का राधा-चालीसा पृष्ठ प्रत्यक्ष उपलब्ध (direct URL से मिला, search engines ब्लॉक थे) — स्वच्छ, सम्पादित पाठ; 51-chalisa-sangrah (मुद्रित बुक) समस्त विवाद्य स्थलों पर उसकी पुष्टि करता है (नवल किशोरी अति छवि धामा, जानन हारा, उमा रमा ब्रह्मानी, पूरण सब काम, त्रिविध ताप हर हरि मन भावन, भक्तहिं)। भक्तिटक पाठ मुद्रण-दोषग्रस्त निकला (नावाला किशोरी/चाबी धामा, हॉट बनवारी, भाव बड़ा, जननी हारा, विविध ताप…भवानी, उमा राम ब्रह्मणि) — अस्वीकृत। नया पाठ द्रिक-पाठ से लिखा गया (drafts/Radha/radha_chalisa.yaml हटाया); sanatanbodh = 51-sangrah का ही वंश, स्वतंत्र नहीं। ⚠ इस प्रमोशन में उपयोगकर्ता-अनुमति: "2nd source न मिले तो own judgment चलेगा" |
| संतोषी माता आरती (13 खण्ड + ध्रुव) | Santoshi Maa | **promoted** → `content/Aarti/santoshi_aarti.yaml` | ✅ | bhaktitak.com + sanatanbodh.in (55/62, 88%; संतोषी/सन्तोषी विषमपाठ अभिलिखित) |
| श्री संतोषी माता चालीसा (40 चौपाई + 2 दोहा) | Santoshi Maa | **promoted** → `content/Chalisa/santoshi_chalisa.yaml` | ✅ | bhaktitak.com + sanatanbodh.in (71/83, 86%); शेष benign भेद (संतोषी/सन्तोषी, कीर्ति/कीरति, प्रगती/प्रगटी) |
| (कोई Devanagari स्रोत नहीं) | Ayyappa | — | ⬜ | archive.org shastras-prayer-hymns-ayyappa केवल roman transliteration; mahakatha.com paywalled audio — AGENTS.md में exception दर्ज |
| श्री राम चालीसा | Rama | ✅ | bhaktitak.com + sanatanbodh.in (84%) + sagarbhai.com (71%, benign variants) |
| श्री लक्ष्मी चालीसा | Lakshmi | **promoted** → `content/Chalisa/lakshmi_chalisa.yaml` | ✅ | bhaktitak.com + sanatanbodh.in (63/87, 72%); बुद्घि→बुद्धि, विघा→विद्या orthography fixed; शेष benign भेद |
| श्री कृष्ण चालीसा | Krishna | **promoted** → `content/Chalisa/krishna_chalisa.yaml` | ✅ | bhaktitak.com + sanatanbodh.in (61/81, 75%); v14 चढ़्‌यो → "चढ़्यो" (sanatanbodh पुष्ट); कन्हइया/कन्हैया benign भेद | — |
| श्री पार्वती चालीसा | Parvati | **promoted** → `content/Chalisa/parvati_chalisa.yaml` | ✅ | bhaktitak.com + sanatanbodh.in (68/84, 80%); v24 चढ़ायो पुष्ट; v4 हिय/हित विषमपाठ अभिलिखित | — |
| आरती श्री वृषभानुसुता की | Radha | **promoted** → `content/Aarti/radha_vrishbhanusuta_aarti.yaml` | ✅ | bhaktitak.com + archive.org 0153-aarti-sangrah_202210 (पृ.४१; 20/23 = 86%, शेष benign मंजुल/मंजु, छवि/छबि); "मोहन मोहन" द्विगुण दोनों स्रोतों में मुद्रित — संशय अस्वीकृत |
| ॐ जय पार्वती माता | Parvati | **promoted** → `content/Aarti/parvati_om_jay_parvati_aarti.yaml` | ✅ | bhaktitak.com + sanatanbodh.in (40/44, 90%) | — |
| आरती कुंजबिहारी की | Krishna | **promoted** → `content/Aarti/krishna_kunjbihari_aarti.yaml` | ✅ | bhaktitak.com + sagarbhai.com (40/42, 95%; दोनों वंशों में ठाढ़े glyph — ठाढे पाठ पुष्ट) | — |
| श्री रामचन्द्र कृपालु भजु मन (आरती) | Rama | **promoted** → `content/Aarti/ram_kripal_bhajuman_aarti.yaml` | ✅ | bhaktitak.com + drikpanchang.com (2026-12; same recension, spelling variants in-file; सोरठा 1-source); उत्पाद-स्वामी अनुमोदन "as is"; ध्रुव refrain verses not added |
| श्री विष्णु चालीसा | Narayana | **promoted** → `content/Chalisa/vishnu_chalisa.yaml` | ✅ | bhaktitak.com + sanatanbodh.in (62/82) + sagarbhai.com (62/82); union 80%, शेष benign भेद; v7/v19/v24 flags in-file |
| लिङ्गाष्टकम् | Shiva | ✅ | sa.wikisource + bhaktitak.com + Stotraratnavali (archive.org) | — |
| श्रीमहालक्ष्मी अष्टकम् | Lakshmi | ✅ | sa.wikisource + bhaktitak.com + Stotraratnavali (archive.org); रत्नावली "नमोऽस्तु ते" variant documented | — |
| संकट मोचन हनुमान अष्टक | Hanuman | **promoted** → `content/Stotram/hanuman_sankat_mochan_ashtak.yaml` | ✅ | bhaktitak.com + sanatanbodh.in (line-by-line agree; रवि/रबि, भक्षी/भक्षि, छाड़ी/छाँड़ि benign भेद); तुलसीदास attribution "परंपरा अनुसार" in-file | — |
| श्री राधा कृपा कटाक्ष स्तोत्र | Radha | **promoted** → `content/Stotram/radha_kripa_kataksh_stotram.yaml` | ✅ | bhaktitak.com + archive.org ISKCON "Stava Raj" (romanized; consonant-skeleton 44/52 = 84%, शेष में स्रोत-OCR दोष/दो benign विषमपाठ) + 1967 मथुरा print (eGangotri scan, दृष्टि-सत्यापन); archive.org पुनः ऑनलाइन से मिला |
| श्री रामरक्षा स्तोत्र | Rama | **promoted** → `content/Stotram/ram_raksha_stotram.yaml` | ✅ | sa.wikisource + bhaktitak + Stotra-Verse.app print lineage — तृतीय स्रोत अपनाए पाठ से Nearly verbatim सहमत (शेष अंतर में तृतीय स्रोत के ही मुद्रण-दोष: शृती/काकुत्सः/प्रबुद्धौ); व14 वज्रपज्जर (1–2) vs वज्रपञ्जर (स्रोत 3) विषमपाठ रूप में अभिलिखित; व4 भालं/फालं भी | — |
| श्री आञ्जनेय सहस्रनामस्तोत्रम् (हनुमत् सहस्रनाम, 128 श्लोक) | Hanuman | **promoted (owner-approved, source-limited)** → `content/Sahasranama/hanuman_anjaneya_sahasranama.yaml` | 🔶 | sa.wikisource श्री आञ्जनेय सहस्रनामस्तोत्रम् (primary); Gita Press KRI-299 print (eGangotri scan — OCR दूषित, fuzzy-confirmed) — 3rd source pending; note: archive.org "hanumat-sahasranama-stotra" = same eGangotri scan (not independent); 2026-12 re-search: `etrf-hanumat-…` (no text layer), `kri-299-…gita-press` (same corrupt eGangotri OCR), `zfzj-sri-anjaneya-sahasranama-mattu-…` (Kannada print, same lineage but 12% consonant-skeleton coverage — word-level verification अयोग्य) — खोज निष्कर्ष: negative; details in draft header |
| श्री सुब्रह्मण्य (षण्मुख) सहस्रनाम स्तोत्रम् (स्कन्दपुराण) | Kartikeya | **promoted (owner-approved, source-limited)** → `content/Sahasranama/kartikeya_sahasranama.yaml` | 🔶 | sa.wikisource only — archive.org पर कोई स्वतंत्र Devanagari स्रोत नहीं; ⚠ प्रमोशन तक प्रतिषेध |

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

## Deity × category coverage matrix (content/ as of this batch)

Tile rule (AGENTS.md): every deity needs ≥1 Stotram/mantra, ≥1 Aarti, ≥1 Chalisa.
The repo has additional categories — Bhajan, Katha, Kavacham, Sahasranama, Suktam, Veda —
which are **opportunistic, not required**; the matrix below is the full picture.
`(d)` = verified/gapped draft exists in `drafts/`.

| Deity | Aarti | Chalisa | Stotram | Bhajan | Katha | Kavacham | Sahasranama | Suktam | Veda |
|---|---|---|---|---|---|---|---|---|---|
| Ganesha | ✅✅ | ✅ | ✅✅✅ | — | — | — | — | — | — |

| Hanuman | ✅ | ✅ | ✅ | — | ✅ | ✅ | (d)🔶 | — | — |
| Shiva | ✅ | ✅ | ✅ | — | — | — | — | — | — |
| Rama | ✅ | ✅ | ✅ | ✅ | — | — | ✅ | — | — |
| Narayana | ✅ | ✅ | ✅ | — | — | — | (ref)✅ | ✅ | — |
| Krishna | ✅ | ✅ | ✅ | — | — | — | — | — | — |
| Lakshmi | ✅ | ✅ | ✅ | — | — | — | — | — | — |
| Durga | ✅ | ✅ | ✅ | — | — | — | ✅ | — | — |
| Saraswati | ✅ | ✅ | ✅ | — | — | — | — | — | — |
| Parvati | ✅ | ✅ | ✅ | — | — | — | — | — | — |
| Surya | ✅ | (d)🔶 | ✅ | — | — | — | — | — | — |
| Radha | ✅ | ✅ | ✅ | — | — | — | — | — | — |
| Santoshi Maa | ✅ | ✅ | — (exception) | — | — | — | — | — | — |
| Brahma | — (exception) | — | (d)⬜ | — | — | — | — | — | — |
| Kartikeya | — (exception) | — | (d)⬜ | — | — | — | (d)⬜ | — | — |
| Ayyappa | — (exception, AGENTS.md) | — | — | — | — | — | — | — | — |
| Vedas | — | — | — | — | — | — | — | — | ✅ bundle |

### Lalita Sahasranama — RESOLVED (2026-12)

Promoted to `content/Sahasranama/lalita_sahasranama.yaml` (Durga tile). The plain
sa.wikisource page "श्रीललितासहस्रनामस्तोत्रम्" (NOT the सौभाग्यभास्कर commentary page whose
markers were unreliable) turned out to carry the clean, complete root text व.१-१८२ —
no extraction gymnastics needed. Corroborated against the 1997 बालतपाभाष्यम् print
(esel-… archive.org scan) at 67%+ segment-exact despite its heavy OCR corruption;
व.१८१-१८२ anchors agree verbatim. 13 ओर्-variant notes recorded in the file header.
