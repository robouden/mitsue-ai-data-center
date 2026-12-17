Shaku Myōening I ike to hae commit and push
ole text to english..
<!-- Version: v1.2 | Last modified: 2026-12-11 -->

# Tracked vs. Wheeled Harvesters — Road Construction Impact & Options for Mitsue

## The core tradeoff

Wheeled harvesters (Ponsse, Komatsu Forest, Logset, Rottne) need **more** road/trail
preparation, not less: they require graded, compacted surfaces for traction and stability
and are generally limited to ~30% slope. Tracked machines have lower ground pressure and
higher breakout force, so they can work steeper slopes (~40%) on rougher, less-prepared
ground — which is why Japan's steep terrain favours excavator-based (tracked) harvesters
over European wheeled designs.

Sources: [USDA FS chassis configurations](https://www.fs.usda.gov/forestmanagement/equipment-catalog/chassis-config.shtml),
[MDPI steep-terrain harvesting study](https://www.mdpi.com/1999-4907/14/7/1430)

## Options for Mitsue (least road construction first)

1. **Excavator-based tracked harvester** — small (7–13t) short-tail-swing excavator base +
   stroke-feed harvester head (KESLA 16RH/20SH, or Log Max/Waratah equivalents). Japan's
   dominant pattern: the swing-boom base fells/processes/loads without wide graded roads,
   just narrow skid trails. Domestic base machines: Hitachi (ZX75US-3, ZX135USL-7),
   Komatsu, Yanmar. ([hitachicm.com/jp](https://www.hitachicm.com/jp/ja/products/industry/forestry/),
   [Kesla](https://kesla.com/en/products/category/forestry))

2. **Iwafuji (イワフジ工業)** — Japanese domestic maker building harvesters purpose-designed
   for Japan's steep, narrow-road conditions. Worth checking against the project's
   domestic-maker preference (see [[feedback_domestic_biomass_maker]] — same logic for
   forestry machinery as for CHP). ([iwafuji.co.jp](https://www.iwafuji.co.jp/products/forestry_harvester))

3. **Tower-yarder + excavator-processor combo** (Shimane Pref. model) — for slopes too
   steep even for tracked excavators: cable yarding pulls logs to a landing where the
   excavator-based harvester processes them, avoiding any new road into the stand at all.
   ([MDPI steep-terrain study](https://www.mdpi.com/1999-4907/14/7/1430))

## Sample models by maker

| Maker | Base machine / model | Head system | Link |
|---|---|---|---|
| Hitachi | ZX75US-3 short-tail-swing excavator | KESLA 20SH-II (stroke) | [japan.hitachi-kenki.co.jp](https://japan.hitachi-kenki.co.jp/products/industry/forestry/harvester-processor/) |
| Komatsu | PC138US-11 / PC170LC-11 | C93 harvester head (JP-tuned, 40° head tilt-down for steep ground) | [komatsu.jp newsroom](https://www.komatsu.jp/ja/newsroom/2026/20260305_1) |
| Komatsu | PC138US-11 | S92 knife-carrier head (bent-log tolerant) | [kcsj.komatsu](https://kcsj.komatsu/products/special/forestry/01) |
| Komatsu | PC78US-11 / PC120-11 / PC138US-11 | harvester/processor-ready base only | [kcsj.komatsu](https://kcsj.komatsu/products/special/forestry/02) |
| Sumitomo | SH135X-7 (any maker's head mountable) | — | [forest-journal.jp](https://forest-journal.jp/tools/29048/) |
| Kobelco | forestry excavator range | — | [kobelco-kenki.co.jp](https://www.kobelco-kenki.co.jp/products/environment/forest/) |
| Yanmar | forestry excavator lineup, proportional grapple control | — | [yanmar.com](https://www.yanmar.com/jp/construction/solution/forestry/) |
| Iwafuji (domestic, head-only maker) | GPH-25, GPH-45A (harvester); GP-25V, GP-35B/T (processor) | mounts on 3rd-party excavator base | [iwafuji.co.jp](https://www.iwafuji.co.jp/products/forestry_harvester) |
| Nippon Cat (Caterpillar dealer JP) | excavator-based forestry range | — | [nipponcat.co.jp](https://www.nipponcat.co.jp/products/work/forestry/) |
| HSM (Germany, non-domestic) | HSM 405 H2/H3/H4 8WD wheeled harvester, **has winch** (per Rob); price ~US$200,000 per Rob (video below says US$212,000; not on HSM page) | integrated crane (Crane_405H) | [hsm-forest.net](https://www.hsm-forest.net/harvester.html) |

Note: Komatsu and Sumitomo/Kobelco/Yanmar are excavator-base makers, not head makers — same
pattern as Hitachi+KESLA. Iwafuji is the closest to a fully domestic head maker, comparable
in role to KESLA but Japan-made.

## Relation to Komatsu/Logset/Vimek outreach

Komatsu Forest, Logset, and Vimek (see [[project_komatsu_ctl_outreach]] and
`docs/outreach/mitsue_email_logset_vimek_outreach.md`) are wheeled/CTL trial-site
outreach targets — useful for equipment donation/trial partnerships, but their machines
are the higher-road-requirement option. If road construction cost/impact is the binding
constraint, the excavator-based tracked route (option 1/2 above) should be the primary
recommendation, with wheeled CTL kept as a secondary/flatter-terrain option.

## Large wheeled harvesters: "10 Most Powerful Forest Harvesters" video

Source: Mostop, ["10 Most POWERFUL Forest Harvesters in the World"](https://www.youtube.com/watch?v=JX0S3NfJIbY)
(2024-03-06). Figures are from the narration, transcribed locally from Rob's audio file
(speech-to-text, so model names and a few numbers may be mis-heard). It is a compilation
video, not manufacturer data; verify before quoting externally. kW = hp x 0.7457 (approx).
Prices appear for only 3 of 10 machines; no other cost data given. All are large wheeled
clear-fell/late-thinning machines (higher road requirement, see above), not tracked.

| # | Machine (origin) | Engine | Crane (lift / reach) | Other | Price (video) |
|---|---|---|---|---|---|
| 1 | Sampo-Rosenlew HR 86 (Finland), 8-wheel | AGCO Power 74 LFTN, 260 hp (~194 kW) | Mesera 240H, 240 kNm / 10.3-11.1 m | ~21 t | >US$200,000 |
| 2 | **HSM 405 (Germany), 8-wheel** | Volvo Penta, 340 hp (~254 kW) | Mesera M280 V110, 280 kNm lift, 65 kNm slew / 11 m, 260 deg | Waratah or Log Max heads; logs to 25 in; no winch mentioned | **US$212,000** |
| 3 | John Deere 1470G (USA), 6-wheel | PowerTech Plus 6090 (hp garbled in transcript, unverified) | CH9, 225 kNm lift, 59 kNm slew / 11 m, 220 deg | H415 head, self-leveling cab | US$249,000 |
| 4 | Prosilva S6 (Finland), 6-wheel | Cummins B6 Stage V (hp not given) | Kesla 18 series / 11 m | Hydrostatic drive, small turning radius; Waratah/Log Max heads | n/a |
| 5 | Komatsu 951 (Sweden), 6-wheel | 6-cyl turbo, 280 hp (~209 kW) | 270H, 275 kNm lift, 60 kNm slew / 10 m | Top speed 14 mph; Komatsu's largest | n/a |
| 6 | Tigercat 1185 (Canada) | FPT N67 Tier 4F, 308 hp (~230 kW) | 357 kNm lift, 62 kNm slew / 9 m | 34 t; 6 mph; stated good traction on steep slopes; cab rotates with crane | n/a |
| 7 | Logset 12 HGTE Hybrid (Finland) | Hybrid, electric boost up to 510 hp (~380 kW) | Mesera 285H, 280 kNm / 9.7 m | Cuts running cost and emissions | n/a |
| 8 | Ecolog 688 (Sweden), 8-wheel | Volvo Penta, 286 hp (~213 kW) | 270 kNm / 11.5 m | Built for steep terrain, low ground pressure; Ecolog 661 head; cab rotates 350 deg | n/a |
| 9 | **Ponsse Bear (Finland)** | 320 hp (~239 kW) | C6 sliding boom, 310 kNm / 10 m | **Assist winch for traction**; head cuts logs to 29 in; 11 mph | n/a |
| 10 | Rottne H21 (Sweden) | 6-cyl Tier 4, 305 hp (~227 kW) | RK 250 tilting base, 325 kNm / 11 m | Crane above bogie for stability; suspended cab | n/a |

Takeaways for Mitsue:
- **HSM 405 price:** the video says US$212,000, Rob noted ~US$200,000. Use ~US$200-212k pending an HSM quote.
- **Winch:** only the Ponsse Bear is stated to have an assist winch in this video. HSM's winch (per Rob) is not confirmed by the video or the HSM page; ask HSM.
- **Fit:** none are Japanese-made, all are 6-8 wheel machines of 20-34 t with 240-357 kNm cranes sized for clear-fell. That is oversized for Mitsue's small steep-slope thinning, which supports the excavator-based tracked options above.
- **Power for CHP/DC use:** machine engine power (194-380 kW) is diesel traction power, irrelevant to the CHP fuel/electricity calculations.
