<p align="right">Version: v1.3 | Last modified: 2026-12-29</p>

# Fuel wood price: what is standard, and what can Mitsue offer?

Desk calculation. Prices and costs are planning placeholders, not quotes. No funding is committed.

## 1. Short answer (we chip ourselves)

- **Offer about ¥6,000 per fresh tonne for logs delivered to our yard.** With ¥1,800/t for our own chipping, the chips cost us about ¥7,800/t.
- **Highest log price before the plant loses money:** about ¥6,600 at ¥32/kWh and ¥11,800 at ¥40/kWh.
- **A data center can add a bonus:** up to about ¥1,000/t if 10 servers run 70% full at list price. At 50% full there is nothing extra to share.
- **¥40/kWh is not secured.** It is the FY2026 FIT rate (under 2,000 kW). From FY2027 biomass of 50 kW and above is FIP-only, and a Mitsue plant is unlikely to be certified before April 2027.

## 2. What is the standard price?

| Reference | Price as published | About per fresh tonne | Basis |
|---|---|---|---|
| Mitsue wood shipped to 県森連 (FY2022, 241 t) | ¥3,000/t | ¥3,000 | Village report; wet/dry and delivery terms not checked |
| C/D wood, "earlier" (gendai.media, 2023-08) | ¥5,000-6,000/t | ¥5,000-6,000 | Basis not stated |
| C/D wood, Miyazaki (same) | ~¥8,500/t | ~¥8,500 | Basis not stated |
| C/D wood, Kagoshima (same) | over ¥10,000/t | over ¥10,000 | Basis not stated |
| Kinki delivered chip, thinning origin (JWBA, FY2024 Q3) | ¥18,714 per oven-dry t | ~¥9,400 (50% moisture) to ~¥11,200 (40%) | Delivered chips |
| Assumption behind the FIT rate | ¥12,000/t | ¥12,000 | Chips at 35-40% moisture |

The article quotes a Miyazaki forestry company director. It does not say whether the price is for logs or chips, or at which gate. If it is a log price, add about ¥1,800/t for chipping (METI cost build-up).

## 3. Plant and system results by fuel price

Same model as `kiri_sugi_integrated_system_model_2026-11-03.xlsx` (v1.2): 0.75 MWe, 9,300 fresh t/yr, 25% efficiency, 50% grant (unconfirmed), 6% loan over 15 years, owners get 30% of sawlog net. Here **one price is paid for all fuel**. "CHP" is after loan payments; "system" adds sawlog sales and replanting. ¥M/yr.

| Fuel price, ¥/fresh t | CHP at ¥32 | System at ¥32 | CHP at ¥40 | System at ¥40 |
|---|---|---|---|---|
| Old model (¥8,000 and ¥4,000 residue) | +15 | +45 | +63 | +93 |
| 3,000 | +51 | +80 | +99 | +128 |
| 5,500 | +27 | +57 | +75 | +105 |
| **8,500** | **-1** | **+29** | **+47** | **+77** |
| 10,000 | -15 | +15 | +33 | +63 |
| 10,300 (¥8,500 + chipping) | -17 | +12 | +31 | +60 |
| 12,000 | -33 | -4 | +15 | +44 |

**Highest price before a loss (¥/fresh t):**

| Stand volume | CHP ¥32 | System ¥32 | CHP ¥40 | System ¥40 |
|---|---|---|---|---|
| 600 m³/ha (model) | 8,400 | 11,600 | 13,600 | 16,700 |
| 317 m³/ha (village plan) | 8,400 | 7,300 | 13,600 | 12,400 |

At the village plan's stand volume the plant is 0.59 MWe, and at ¥8,500 the system is **-¥9M at ¥32** and **+¥29M at ¥40**.

A plant that only pays because sawlog profits cover its losses is fragile. Use the CHP column when setting a price.

## 4. What the data center adds

Per 8×H200 server: ¥53M, ~10 kW, ¥30.4M/yr at list price and 100% use, 20% running cost (from the revenue model). Capital is charged here at 6% over 6 years (¥10.8M/yr), which is stricter than the straight-line figure used earlier. The lost power sale is deducted.

**Extra per fresh tonne if all the gain from 10 servers (¥530M) went to fuel suppliers:**

| Use of servers | List price, ¥32 | List price, ¥40 | Long-term price (-39%), ¥32 |
|---|---|---|---|
| 50% | -1,500 | -2,300 | -6,600 |
| 70% | +3,700 | +2,900 | -3,400 |
| 90% | +8,900 | +8,100 | -300 |

- Sharing about a third of the 70% case gives the **~¥1,000/t bonus**.
- Cooling power, building and network costs beyond the 20% are not included.
- Customers for this compute are not confirmed.

## 5. The 1 MWe plant (Arida-scaled)

Capex ~¥1.8B without grant, 11,000 t/yr, 7,400 MWh/yr, staff and maintenance ¥40M/yr. Simple payback in years (no interest):

| FIP income ¥/kWh | Fuel ¥5,500 | Fuel ¥8,500 | Fuel ¥10,300 |
|---|---|---|---|
| 30 | 15 | 20 | 26 |
| 35 | 11 | 14 | 17 |
| 40 | 9 | 11 | 13 |

The 50 kWe prototype earns about ¥16M/yr at ¥40 and pays about ¥8.5M for ~1,000 fresh t at ¥8,500, before staff, maintenance and capital. It remains a learning step.

## 6. Our own chipping, and the offer to suppliers

Plant results after loan payments by log price (¥M/yr). Chipping at ¥1,800/t is the METI average; ¥3,000/t is our own stress case. We have no quote for either.

| Log price, ¥/fresh t | ¥32, chip 1,800 | ¥32, chip 3,000 | ¥40, chip 1,800 | ¥40, chip 3,000 |
|---|---|---|---|---|
| 3,000 | +34 | +23 | +82 | +71 |
| 5,000 | +15 | +4 | +63 | +52 |
| **6,000** | **+6** | **-5** | **+54** | **+43** |
| 6,700 | -1 | -12 | +47 | +36 |
| 8,500 | -17 | -29 | +31 | +19 |
| 10,000 | -31 | -43 | +17 | +5 |

- At 9,300 t/yr, ¥1,800/t is about ¥17M/yr. A 10-20 t/h chipper (¥5-30M in the workforce plan) has enough capacity on paper.
- Do not plan on the 牛峠工場 chipper: it belongs to the coop, and that relationship has ended.
- Chip at the plant yard, so chips need no second truck haul.
- Gasifiers need dry chips, so plan covered storage and drying with CHP heat.

Suggested terms:

1. Posted yard price of **¥6,000/fresh t of logs**, the same for everyone, reviewed yearly.
2. A **year-end bonus of up to ¥1,000/t**, paid only from actual data center profit.
3. Do not announce any price until the FIP income level, a maker quote and a chipper quote are known.

### Japanese chippers for up to 1 MWe

Need: about 11,000-13,000 fresh t/yr, so about 10 t/h at 5 hours a day, 240 days a year (estimate).

| Maker and model | Type | Capacity as listed | Fit |
|---|---|---|---|
| 富士鋼業 (Shizuoka) King Chipper KCN480T | Stationary electric disc | 22 t/h max, logs to 45 cm, P32 chips | **First choice to quote** |
| 富士鋼業 SL1060R | Stationary electric drum | 30 t/h max, logs to 45 cm, P45 chips | Also enough |
| 三蓉エンジニアリング SDC-600 / SDC-800 | Drum | Not published | Ask |
| 諸岡 (Ibaraki) MC series | Self-propelled; also MC-2500T stationary | On request | Ask if a mobile unit is wanted |
| 大橋 (Saga) GSC2500DC (made to order) | Self-propelled, logs to 45 cm | Not published | Ask |
| 大橋 GS401D | Small self-propelled | 4 t/h max, logs to 20 cm | Too small |

- Listed capacities are maxima; real output is lower.
- The JWBA list is dated 2019-05; confirm current models. No list prices were found.
- 富士鋼業: 054-643-3211, eigyou@fujikogyo.co.jp (from the 2019 JWBA list).
- The fuel-chipper table in `mitsue_chp_maker_shortlist.md` was corrected to match (v1.11): GS133GH / GS152GH are too small.

Sources: [JWBA cutting chippers (2019)](https://jwba.or.jp/database/list-chipper/) · [富士鋼業 King Chipper](http://www.fujikogyo.co.jp/product/productinfo/kingchipper/) · [三蓉 SDC](https://premium.ipros.jp/biomass-hasaiki/product/detail/2000251191/) · [大橋 self-propelled range](https://www.ohashi-inc.com/products/tag08/) · [諸岡](https://product.morooka.co.jp/)

## 7. To check

- FY2027 FIP base price for unused wood (METI price committee).
- A quote for a fuel chipper, and real running cost per tonne.
- Whether the article's figures are logs or chips, and fresh or dry.
- Current C/D price from 県森連 or the Uda coop.
- The model spreadsheet still uses ¥32/kWh and the old fuel prices; it has not been changed.

## Sources

- [gendai.media, page 4](https://gendai.media/articles/-/113552?page=4)
- [METI FY2026 FIT/FIP prices](https://www.meti.go.jp/press/2025/03/20260319004/20260319004.html)
- [FIP-only from FY2027 (Biomass Industrial Society Network)](https://mail.npobin.net/research/data/229thTomari.pdf)
- Chip prices and costs: [nara_biomass_plants_vs_mitsue_fuel_2026-11-19.md](nara_biomass_plants_vs_mitsue_fuel_2026-11-19.md) and its research files
- Server figures: [mitsue_revenue_model_jp.md](../../strategy/mitsue_revenue_model_jp.md)
