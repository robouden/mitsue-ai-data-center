`Mitsue_NAIST_Seminar_v0.16.pptx` / `.pdf` = v0.15 with less text on Rob's slides 10-19: long small-print paragraphs cut to one short line or removed; new bar chart on slide 16 (¥/kWh grid vs AI compute). James's slides untouched. Build: `python3 src/edit_v016.py` (from v0.15). Check in PowerPoint (chart styling rendered in LibreOffice only).

`Mitsue_NAIST_Seminar_v0.15.pptx` / `.pdf` = v0.14 + new slide 17 "Community and learning" (after AI data center), short text plus pictures: old school photo, app screenshot, rice-field forest photo, and a Forest→Wood→Energy→AI→Learning strip. Local AI for the village office; students map trees with trees.mitsue.it (AI species help = idea, not built). 20 slides. Build: `python3 src/add_edu_v015.py` (from v0.14). Sources: docs/governance/mitsue_village_office_local_ai_onepager.md, docs/field-survey/mitsue_school_tree_survey_proposal.md. Open: confirm school proposal status before the talk.

`Mitsue_NAIST_Seminar_v0.14.pptx` / `.pdf` = v0.13 + new slide 16 "AI data center" (Rob's part, after Energy): same kWh is ¥30-40 as grid power vs ¥190-650 as compute (6-20x gross), steady 24/7 customer, FIT/FIP tariff risk (the ¥40 FIT can change; plants of 1 MW or more are FIP-only), plus an honest caveat (6-20x is gross; break-even utilisation ~45-70% after GPU capex; pilot DC ~18 kW = ~2% of plant). 19 slides; counters and progress bar updated. Build: `python3 src/add_dc_v014.py`. Sources: docs/energy-forest/economics/mitsue_fit_grid_check.md, docs/strategy/mitsue_revenue_model_jp.md §1a. Open: confirm FY2026 biomass FIT/FIP figures before the talk.

`Mitsue_NAIST_Seminar_v0.12.pptx` / `.pdf` = v0.11 + closing slide: OMU logo replaced by Osaka University logo (Tanaka and Dome are Osaka University), Inochi Forum logo added. Build: `python3 src/edit_v012.py` (from v0.11). Logos from Wikimedia Commons / inochi-forum.org.

<p align="right">Version: v0.10 | Last modified: 2026-12-10</p>

`Mitsue_NAIST_Seminar_v0.13.pptx` / `.pdf` = v0.12 minus the Osaka University logo on the closing slide (Tanaka declined permission, 2026-12-10); remaining logos re-spaced. Build: `python3 src/edit_v013.py`. Do not re-add.

# NAIST seminar, 13 Jan 2027: slide deck

## v0.10 (current): 18 slides

`Mitsue_NAIST_Seminar_v0.10.pptx` / `.pdf` = v0.9 + new slide 8 "Hello! I'm Rob" (mirrors James's hello slide; newborn 1958 photo restored; caption "We are all born without clothes..."), so the James to Rob handover is explicit. James's last slide now says "Now over to Rob". Rob's old slides 8-17 are now 9-18; counters, "→ ROB · n" tags, notes and the progress bar (18 trees) updated. Build: `python3 src/add_intro_v010.py` (from v0.9). Open: Rob to edit the three bullets on slide 8 (draft wording); James's slide 4 text overflows in the LibreOffice render (his file, check in PowerPoint).

## v0.9

`Mitsue_NAIST_Seminar_v0.9.pptx` = v0.8 + biodiversity emphasis requested by James (3 Dec): plantation (few species, little food) vs mixed native broadleaf, on slides 9, 11, 12 plus speaker notes. Build: `python3 src/edit_v09.py`. Open: James to supply a citable biodiversity comparison and Totman page refs; the village deer/boar budget (~¥5M/yr) in the slide 9 notes is unverified.

## v0.8

`Mitsue_NAIST_Seminar_v0.8.pptx` / `.pdf` = v0.7 + more trees, OMU and NAIST logos on slide 17. Build: `python3 src/add_logos_v08.py` (from v0.7). Logos from the official websites.
Open: get permission to use the logos (more trees especially).

## v0.7: one combined talk, 17 slides

`Mitsue_NAIST_Seminar_v0.7.pptx` / `.pdf`. 1 joint title, 2-7 James, 8-16 Rob, 17 shared closing (James's question returns).
Shared style: James's washi paper, painted mountains, kanji stamps, framed photos; v0.6 fonts, italic headlines and graphics; growing-forest progress bar.
Build: `python3 src/restyle_jh.py` (fonts on James's file), then `python3 src/build_deck_v07.py`. Rebuilding overwrites hand edits in v0.7.
The PDF preview was rendered in LibreOffice.

Open: forest cover 88% (slide 6) vs ~93% (slide 8); check James's 86% "ready to harvest"; James to approve slide 7 handover line and the speaker links on slides 2-6; update speaker-note hand-off cues.

The sections below describe v0.6 and earlier.


Working deck for the 40-minute NAIST seminar. **20 slides: James Hill 1–10 (history), Rob Oudendijk 11–20.** The two presenters refer to each other's slides (tags like `→ ROB · 12`, `← JAMES · 9`, and `ASK` prompts), so the talk is a conversation. Hand-off cues are in the speaker notes. Kinjo-san is not presenting (decided 2026-11-09).

## Files

| File | What |
|---|---|
| `Mitsue_NAIST_Seminar_v0.6.pptx` | **Current deck (20 slides). Edit this.** |
| `Mitsue_NAIST_Seminar_v0.6.pdf` | Quick-look preview. Rendered with substitute fonts, so spacing differs from PowerPoint |
| `Mitsue_NAIST_Seminar_v0.5.*` (29 slides, has the cut slides: precedents, range sliders, push/pull diagram), `v0.4.*`, `v0.3.*`, `v0.2.*`, `v0.1.*` | Earlier versions (kept for roll-back) |
| `src/build_deck_v06.py` | Script that generated v0.6 (older scripts kept next to it) (python-pptx). Reference only once the pptx is hand-edited |
| `src/img/` | Photos used (from the project funding deck; check rights and who is shown before the talk). `rob_born_1958_upscaled.jpg` = Rob's newborn photo, upscaled by Rob to 1184×608 (original: `rob_born_1958.jpg`), OK'd by Rob for the public repo |

## Look

Same as the website mitsue.it: cream paper, deep green, clay accent; headlines in **Cormorant Garamond** with an italic emphasis, body in **IBM Plex Sans**, labels in **IBM Plex Mono**, Japanese in **Noto Serif JP**. These are free Google Fonts: **install them before opening the deck**, or PowerPoint substitutes other fonts and the layout shifts.
Palette (hex): paper `F5F1EA`, ink `1C1C1A`, deep green `1F3423`, green `39553F`, clay `9D6F48`, rule `D8D2C5`.

## Structure

**James (1–10):** 1 title and who is talking · 2 three centuries in one strip · 3 tenure and the Yoshino method · 4 Kan/Min · 5 Goryōrin · 6 cutover crisis · 7 postwar plans · 8 two curves cross · 9 seeds and the price crash · 10 the 1958 hinge (Rob's newborn photo).
**Rob (11–20):** 11 today · 12 three problems · 13 thinning wood left in the forest · 14 the idea (pull, don't push) · 15 what a tree is worth + replant · 16 first numbers and four unknowns · 17 energy sizing · 18 homework + open questions · 19 where we stand · 20 closing slogan + Q&A.
Charts on slides 6 and 8 are **schematic, not data**: James to replace with real series. Precedents (Tenkawa, Aizu, Buena Vista, IIJ Matsue) are now in the speaker notes of slide 14.

Terracotta-outlined "STILL RESEARCHING" tags mark slides where we show work in progress on purpose. All money figures are placeholders from model v1.2, not a forecast.

## Versioning (roll back and forward)

- One file per version: `Mitsue_NAIST_Seminar_v<major>.<minor>.pptx`. Never overwrite an older version's file: save under the new name, commit, tag.
- `v0.x` = drafts, `v1.0` = first version shown to NAIST, `v1.x` = fixes after review.
- Commit message `NAIST deck vX.Y: <what changed>`; tag `naist-deck-vX.Y` (`git tag`, then `git push --tags`). Roll back with `git checkout naist-deck-v0.1 -- decks/naist_2027-01-13/`.
- Update the version in the slide header text and in this README.

## Open items for v0.7

- [ ] James: rework history slides 1–10 (real planted-area vs firewood/charcoal series; price series for slide 9)
- [x] v0.3: newborn photo of Rob on the 1958 slide (10), approved by Rob
- [x] v0.6: cut from 29 to 20 slides (10 + 10) with cross-references between the presenters
- [x] v0.4: Rob's comment under it: "We are all born without clothes. We are all the same. Humans."
- [x] v0.5: upscaled newborn photo (Rob)
- [ ] Rob: photo rights/captions for the team photo (slide 13) and the school photo (v0.5 only)
- [ ] One verified sentence per precedent in the speaker notes of slide 14
- [ ] Refresh the open-questions table (slide 18) right before the talk
- [ ] Japanese version: decide bilingual slides or separate deck
