# Nara Biomass Plants vs. a Mitsue Plant: Fuel, Distance, Labour

<p align="right">Version: v0.4 | Last modified: 2026-11-19</p>

**Status: DRAFT for coop / plant conversations. Distances are straight-line (road = estimate). Every number is tagged FACT (sourced), ESTIMATE (our arithmetic), or UNKNOWN.**

Raw research files: [plants.csv](nara_need_research/plants.csv) · [supply.md](nara_need_research/supply.md) · [labor_transport.md](nara_need_research/labor_transport.md) .

## 1. Bottom line

1. **Demand is far bigger than local supply.** Wood-chip plants within ~50 km of Mitsue burn ~565,000 t/yr (mixed bases, part waste wood/imports). Nara's whole roundwood harvest is only 98,000 m³ (2023, down from 141,000 in 2015). The Yoshino plant alone reports 50,894 odt (oven-dry t) in 2023, so plants already import wood across prefecture lines.
2. **So the justification is not "unused fuel nobody wants".** It is **"cut haul distance and capture the margin, in a region short of logs"**. Mitsue wood now goes to 県森連 at ~¥3,000/t (241 t, FY2022) while Kinki delivered chip is ~¥18,700/odt (FY2024 Q3).
3. **Fuel is not the binding limit; harvesting labour and roads are.** Sustainable C+D potential within 20 km is ~27–45k m³/yr, but realised harvest is ~3k m³/yr.
4. **Sizing (updated v0.2):** 50 kWe prototype first; **~1 MWe is the target plant**, justified by the Arida River benchmark in section 9. A 1 MWe plant needs ~13,000 m³/yr (13% of Nara's harvest) and 8–15 forestry FTE, so it only works with a 20–30 km catchment and a crew that is 4–7× today's.

## 2. Plants near Mitsue (Mitsue ≈ 34.52N, 136.18E)

| Plant | kW | Fuel demand t/yr | Straight / road km | Note |
|---|---|---|---|---|
| Yoshino (Clean Energy Nara), Ōyodo | 6,500 | 72,000 green (FACT) | 41 / ~56 | 2015; ~12 on-site + ~50 forestry jobs |
| Woody Biomass Gojo | 10,000 | ~120,000 (basis UNKNOWN) | 49 / ~66 | Started 2024-03 |
| BPS Ikoma Kitatawara | 9,980 | ~100,000 (basis UNKNOWN) | 47 / ~64 | 2025-04; Nara-wood share UNKNOWN |
| Taki Bio Power No.1 + No.2 (Mie) | 6,750 + 1,990 | ~75,000 + ~30,000 | 39 / ~52 | |
| Mie Enewood, BPT, Power Aid (Matsusaka) | 5,800 + 2,000 + UNK | ~84,600 + ~30,000 + ~28,000 | 33 / ~44 | Power Aid mostly non-forest |
| Green Energy Tsu | 20,100 | PKS 110k + domestic chips 25k | 36 / ~49 | Mostly imported PKS |
| Ibuki (Shiga) | 3,550 | ~24,000 | 89 / ~120 | Mostly construction waste |
| Gobo (Wakayama) / Maizuru | 50,000 / 6,800 | ~200,000 / UNK | 118 / 128 | Imported pellets / plywood offcuts |

Sums: Nara three = ~292,000 t/yr; Mie wood-chip plants = ~273,000 t/yr; **~565,000 t/yr within 50 km** (ESTIMATE; bases mixed, forest-origin share much lower). Source URLs per row are in plants.csv. No power plant found at Nabari/Iga.

## 3. Fuel a Mitsue plant needs (ESTIMATE)

Assumptions: 8,000 h/yr, 25% net electrical efficiency, 4.4 MWh/odt, 2.2 m³ logs per odt, 0.83 green t/m³.

| Size | Fuel odt/yr | Logs m³/yr | Green t/yr | vs Nara harvest (98k m³) |
|---|---|---|---|---|
| 50 kWe | ~360 | ~800 | ~660 | 0.8% |
| 500 kWe | ~3,640 | ~8,000 | ~6,600 | 8% |
| 1 MWe | ~7,270 | ~16,000 | ~13,300 | 16% |

Cross-check: Kōriyama 50 kWe example ~330 t/yr; workforce plan ~1.2 MWe = 24,000 m³ ([mitsue_forest_workforce_energy_plan.md](/home/rob/Documents/Mitsue/Mitsue Village Project AI data center/docs/energy-forest/workforce/mitsue_forest_workforce_energy_plan.md)). Small gasifiers need dry chips (10–15% moisture).

## 4. Fuel available (C+D / residue, ESTIMATE: 24% C+D share, 60–80 yr rotation)

| Radius | Plantation ha | Realised today m³/yr | Sustainable potential m³/yr | Supports |
|---|---|---|---|---|
| 10 km | ~9.6k | 1.4k | 11–19k | 0.6–1.0 MWe |
| 20 km | ~22k | 3.2k | 27–45k | 1.35–2.25 MWe |
| 30 km | ~44k | 6.2k | 53–88k | 2.7–4.4 MWe |

Radius shares are our guesses, not GIS-measured. Mitsue itself: 7,010 ha forest, 6,228 ha plantation (87–88% aged 51+); thinning plan 121.8 ha/yr but actual ~65–70 ha/yr, only 27.8 ha/yr with extraction. **Realised supply covers the 50 kWe pilot (~800 m³) but not 500 kWe (8,000 m³).**

## 5. Transport

- Typical economic haul 35–50 km; transport ¥1,000–2,000/t at that range (FFPRI/METI). Our own arithmetic ~¥30–40/t·km (no source).
- Mitsue → Yoshino ~56 km road: right at the limit, ~¥2,000/t. Mitsue-site plant, 0–15 km: ~¥500/t.
- **Saving per t ≈ ¥1,200–1,600** (ESTIMATE): 500 kWe ≈ ¥8–11M/yr; 1 MWe ≈ ¥16–22M/yr. Real but modest; it does not carry the project alone.
- Delivered cost build-up (METI, per fresh t): extraction ¥3,823 + log transport ¥2,761 + chipping ¥1,812 + chip transport ¥2,793 ≈ ¥11,000/t. FIT assumes ¥12,000/t chips.

## 6. Labour

- Nara forestry workers: 5,371 (1975) → 959 (2015) → **814 (2020)**; average age 55; 34 new entrants (2022). Pay ~¥3.61M/yr (national 2022).
- Productivity: 3.3–4.2 m³/person-day typical; 7–8 with harvester+forwarder. Cost ¥6,000–7,700/m³ mechanised vs ¥15,800 not.
- Mitsue crew today: **2 people** (~1,200–1,600 m³/yr).

| Size | Logs m³/yr | Person-days @4 / @7.5 | FTE (220 d) |
|---|---|---|---|
| 50 kWe | ~800 | 200 / 110 | ~1 / ~0.5 |
| 500 kWe | ~8,000 | 2,000 / 1,080 | ~9 / ~5 |
| 1 MWe | ~16,000 | 4,050 / 2,160 | ~18 / ~10 |

Plus plant staff: 50 kWe ≈ 1 person-day/day plus a contracted chief electrical engineer; 500 kWe–1 MWe plant staffing UNKNOWN (Yoshino 6.5 MW ≈ 12). **Labour, not wood, is the gate: 500 kWe needs 3–5× today's crew.**

## 7. Justification and what to ask

**Case for a Mitsue plant:** (a) region is log-short and plant demand is rising (Gojo 2024, Ikoma 2025); (b) Mitsue wood travels 55+ km or sells at ¥3,000/t; (c) mature 87%-aged stands = large standing stock; (d) jobs: 500 kWe ≈ 5–9 forestry + 2–3 plant jobs (ESTIMATE).

**Case against / risks:** competing buyers pay more and are bigger; Mitsue labour ~2 people; only ~30% of Nara thinned area is hauled out; FIP-only ≥1 MW.

**Ask the coops/plants:**
1. Yoshino/I・T・O: catchment, ¥/t paid, green vs dry basis, share from Mitsue/Uda.
2. 県森連 / council: C/D ¥/t, delivery rules, Mitsue volumes.
3. Gojo / Ikoma: fuel basis, Nara-origin share.
4. Mitsue/Uda coops: 伐採届 counts, extractable m³, crew plans.

## 8. Gaps (do before quoting externally)

- Nara 林業統計 and municipal harvest/C-D volumes (pref.nara.jp returns 403: download manually); Mie tables.
- METI FIT public list to confirm plant capacities and status; JWBA 2024 survey PDF (pdftotext).
- Road distances via routing tool; GIS-measured radius areas; Nabari.
- Nara day-wage and productivity; sourced truck ¥/t·km; staffing for 500 kWe–1 MWe.
- Gojo/Ikoma/Yoshino fuel basis (green vs dry) and Yoshino's non-Nara share.

## 9. Justification benchmark: Arida River Biomass (有田川バイオマス), Wakayama — SymEnergy

("Agakawa" read as Arida-gawa. If you meant a different plant, tell me.) The closest operating analogue to a Mitsue ~1 MWe plant, in a similar forest region.

| Item | Arida River (FACT unless noted) | Mitsue ~1 MWe (ESTIMATE) |
|---|---|---|
| Output | 900 kW (2 × 450 kW URBAS gasification CHP) | ~990 kW (FIT cap) or ~1.15 MW (FIP) |
| Fuel | ~10,000 t/yr chips, 100% Wakayama unused wood (green/dry basis not stated) | ~11,000 t/yr ≈ 13,000 m³ logs |
| Electricity | ~6,700 MWh/yr (~1,600 households), 31% electrical, ≤82% total with heat | ~7,400 MWh/yr |
| Total project cost | ~¥1.7 billion (loans: JFC, Kiyo Bank, plus silent partnerships) | ~¥1.9 billion (scaled; UNKNOWN) |
| Revenue | FIT ¥40/kWh reported (Nikkei) ≈ ¥268M/yr | **FIP (no FIT), per plan:** ¥30–40/kWh ≈ ¥220–300M/yr on export, plus AI-compute hosting (section 10) |
| Heat | Chip drying at adjacent yard + hot-spring (かなや明恵峡温泉) | Chip drying + compute/onsen: needs site decision |
| Owners | 有田川バイオマス: local forestry firm 原見林業 + construction firm 川口建設 (60–66%), SymEnergy 34–40%; Chubu Electric, JR West Innovations as silent partners; open-call local investment | Model for a local op-co + coop/forestry partner |
| Start | Completed 2022-10-13; ~8,000 h/yr operation | |
| Jobs | "New employment" stated, no figure | 8–15 forestry + 3–5 plant (ESTIMATE) |

Sibling: Ikuno-Ginzan (Asago, Hyogo), 900 kW, 100% local unused wood, FIT start 2024-07. SymEnergy plans to spread the "900–1,000 kW local-production model" nationally (2023 release).

### The argument for 1 MWe, in five lines
1. **It exists and runs:** two 900 kW local-wood gasification plants, ~10,000 t/yr each, financed with bank debt and local equity.
2. **Scale:** 1 MWe is where fuel logistics and operators are shared across enough kWh; 50 kWe cannot carry a chip-dryer, staff, or a grid connection.
3. **Fuel is a catchment, not a village:** Arida takes prefecture-wide wood. Mitsue's equivalent is the 20–30 km ring (Mitsue + Soni + Uda + Nabari + Misugi): sustainable potential 27–88k m³/yr vs 13k m³ needed (15–50%).
4. **Gap it fills:** Mitsue wood now sells ~¥3,000/t or travels 55+ km; local chip at ~¥11,000/t delivered stays in the region (Nara has 5,371 → 814 forestry workers; local demand revives jobs).
5. **Heat + compute** raises revenue per tonne above a power-only plant (Arida: 31% → ≤82% with heat).

### Where Arida does NOT transfer (say this before others do)
- **FIT vs FIP (biggest; the Mitsue plan is already FIP + AI datacenter, not FIT):** Arida got FIT (<1,000 kW). Per [mitsue_fit_grid_check.md](/home/rob/Documents/Mitsue/Mitsue Village Project AI data center/docs/energy-forest/economics/mitsue_fit_grid_check.md), ≥1,000 kW is FIP-only in FY2026, and **from FY2027 the FIP-only floor drops to ≥50 kW**. A project certified after that likely gets no ¥40 FIT even at 900 kW. Revenue must be modelled on FIP (volatile) and verified with METI. UNVERIFIED here.
- **Supplier base:** Arida's co-owner 原見林業 is a private forestry firm, not a coop. Mitsue's analogue is a private harvester (see section 11), not the coop: the plant op-co buys from several suppliers and the Mitsue coop is at most one of them.
- **Equipment:** Arida uses Austrian URBAS; project rule is a Japanese maker. WegscheidEntrenco (Ikuno-Ginzan) went insolvent 2026-04-30. Maker selection is open.
- **Capex ~¥1.7–1.9B vs ¥0 committed:** debt service on ¥1.7B for ~15 yr is roughly ¥120–150M/yr (ESTIMATE, ~2% rate), against ¥220–300M revenue minus ~¥110–120M fuel (10–11k t × ¥11k): thin, so FIP level and heat/compute revenue decide viability.
- **Labour:** Arida's forestry labour supply is not documented in sources found. The "2 workers" figure is the Mitsue coop crew only; Tokuda Rinsan and other firms add UNKNOWN capacity (section 11).

### Gaps / next steps
- Arida visit (draft request: [aritagawa_biomass_visit_request_2026-10-23.md](/home/rob/Documents/Mitsue/Mitsue Village Project AI data center/docs/outreach/aritagawa_biomass_visit_request_2026-10-23.md), NOT sent) — ask: green vs dry t, supplier count/radius, ¥/t, uptime, staff count, real capex, debt terms.
- Confirm FY2027 FIT/FIP rules with METI/enecho.
- Sources: [Nikkei 2021](https://project.nikkeibp.co.jp/ms/atcl/19/news/00001/01821/?ST=msb) · [Nikkei 2022](https://project.nikkeibp.co.jp/ms/atcl/19/news/00001/02876/?ST=msb) · [SymEnergy plant page](https://www.symenergy.co.jp/service/area_energy/aritagawa/) · [SymEnergy 2023 release](https://symenergy.co.jp/app/uploads/2023/04/230421_%E3%80%90%E3%83%97%E3%83%AC%E3%82%B9%E3%83%AA%E3%83%AA%E3%83%BC%E3%82%B9%E3%80%91900kW%E3%83%90%E3%82%A4%E3%82%AA%E3%83%9E%E3%82%B9-%E3%82%AC%E3%82%B9%E5%8C%96%E7%99%BA%E9%9B%BB%E3%83%A2%E3%83%87%E3%83%AB%E3%81%AE%E6%99%AE%E5%8F%8A%E3%82%92%E5%8A%A0%E9%80%9F_SymEnergy_fin.pdf) · [en-try fund page](https://www.en-try.jp/funds/93)

## 10. Payback: CHP alone vs. with the AI datacenter (v0.3)

Plan basis (from [mitsue_revenue_model_jp.md](/home/rob/Documents/Mitsue/Mitsue Village Project AI data center/docs/strategy/mitsue_revenue_model_jp.md)): FIP, not FIT; AI compute as the high-value use of the kWh; stated payback **10–18 yr**.

**Scope warning:** the repo's 10–18 yr is on **¥200–290M (Phases 1–3 by Year 5)**, net ¥10–32M/yr. It does **not** include a ~¥1.7–1.9B 1 MWe CHP (Arida-scaled, UNKNOWN). Decide which capex the 10–18 yr is meant to cover before quoting it with a 1 MWe plant.

### A. 1 MWe CHP alone, FIP export (ESTIMATE; ~7,400 MWh/yr)

| Case | FIP ¥/kWh | Revenue | Fuel (11,000 t, ¥11–12k/t) | Staff + O&M (ASSUMED ¥30–50M) | Net/yr | Simple payback on ¥1.8B |
|---|---|---|---|---|---|---|
| Good | 40 | ¥296M | ¥120M | ¥30M | ¥146M | ~12 yr |
| Middle | 35 | ¥259M | ¥127M | ¥40M | ¥92M | ~20 yr |
| Poor | 30 | ¥222M | ¥135M | ¥50M | ¥37M | ~49 yr |

Grants (e.g. GX地域共創) would shorten these; amount UNKNOWN. **CHP alone reaches 10–18 yr only in the good case**, so the datacenter has to carry the rest.

### B. Datacenter increment, using the repo's own inputs (§1a)

Per 8×H200 server (~10 kW, ~87,600 kWh/yr, ¥53M): list price ¥30.4M/yr at 100% utilisation, opex 20%, depreciation ¥53M over 6 yr (¥8.8M/yr), vs ¥3.07M/yr if the same kWh were exported on FIP.

| Utilisation @ list | Net after depreciation | Gain vs FIP export |
|---|---|---|
| 49% | ¥3.1M | ¥0 (breakeven) |
| 70% | ¥8.2M | **+¥5.1M per server** |
| 100% | ¥15.4M | +¥12.3M per server |

At the −39% long-term-contract price it breaks even only at ~80% utilisation (6-yr depreciation) and never with 4-yr depreciation.

### What this means for the argument
- **The "much higher return" depends on utilisation and price, not power.** Fuel and the CHP are fixed cost; each server adds ~¥5–12M/yr only above ~50–70% utilisation at list price. The open question in the revenue model (how much HIGHRESO actually takes) is still the swing factor.
- **Ten servers (~100 kW)** at 70% list ≈ +¥51M/yr, enough to move the middle case (¥92M → ¥143M net, ~13 yr). That needs ~¥530M of GPU capex, which is separate from the CHP.
- **The plan's current DC is ~18 kW (≈2% of output), so ~98% of the 1 MWe still sells at FIP.** For the 1 MWe plant to be justified by the datacenter, the DC must grow ≥10× from the 18 kW anchor, or the plant stands on FIP alone (~12–49 yr).
- Not yet verified: staffing/O&M, true capex, FIP premium level, Kansai grid headroom.

## 11. Supply model: multi-supplier, coop not the anchor (v0.4)

Direction (Rob, 2026-11-19): the plant does not depend on the Mitsue coop; the coop can be one supplier alongside Tokuda-san and others. This matches Arida (private forestry firm as local co-owner/supplier) and Yoshino (council + several coops + I・T・O).

| Supplier | Role | Known / UNKNOWN |
|---|---|---|
| 株式会社徳田林産 (Tokuda Hiroshi), 神末, Mitsue | Local harvester; candidate anchor supplier or co-owner (Arida's 原見林業 role) | Crew size, machines, m³/yr, ¥/t: UNKNOWN. Not yet contacted per [people_register.md](/home/rob/Documents/Mitsue/Mitsue Village Project AI data center/docs/private/people_register.md) |
| SANSEI / Yamauchi (own 15 ha parcel) | Landowner self-harvest; one-off clear-cut volumes | Volume/timing UNKNOWN |
| Uda forest coop | Neighbour supplier (Uda 13.6k ha plantation) | Tiny (5 staff); capacity UNKNOWN |
| Mitsue coop | Optional supplier at the same price/rules as others | Relationship paused; no exclusivity |
| Private owners / village-hall referrals | Spot volume via 伐採届 | UNKNOWN |

**Design rules (ESTIMATE, to test with suppliers):**
- Buy at the plant gate on a posted ¥/t and moisture/size spec, same for everyone (Yoshino council model), so no single supplier can hold the plant hostage.
- No supplier above ~40% of the ~11,000 t/yr (~4,400 t ≈ 5,300 m³); target 3+ suppliers.
- Plant op-co owns the chipper/dryer, so that supply is wood in, chips out.
- Avoid coop-style membership entanglements: contract per delivery or per year.

**Implication for the numbers:** the 13,000 m³/yr need must be covered by supplier crews that are mostly unknown. Priority question for Tokuda-san: his crew, machines, current m³/yr, and what share could go to chip fuel instead of A/B-grade sawlogs (only low-grade C/D is fuel; ~24% of a thinning).
