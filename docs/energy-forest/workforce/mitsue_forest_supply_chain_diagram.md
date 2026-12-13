with in th block more ditribtaed vertically?
<!-- Version: v1.18 | Last modified: 2026-12-13 -->

# Mitsue Forest Supply Chain — What We Currently Have

Same shape as Rob's reference sketch, filled in with what's actually confirmed vs.
still unknown. **Solid arrow = sourced fact. Dashed arrow = unconfirmed / proposed /
future.** Downstream half (CHP → compute) is in
`../chp-technical/mitsue_forest_power_compute_loop.html` — this diagram is the
upstream half feeding it.

```mermaid
flowchart TD
    own1["Private landowners<br/>over 90% of ~7,051 ha"]
    own2["Common-use 財産区・入会 ?<br/>no Mitsue record - only Tenkawa's<br/>洞川財産区 found"]
    own3["Village-owned 村有林 ?<br/>asked Mitsue Kanko 2026-08-05,<br/>still unanswered"]

    forest["Mitsue forest ~7,051 ha<br/>sugi/hinoki, postwar plantation"]

    own1 --> forest
    own2 -.-> forest
    own3 -.-> forest

    vh["Village hall 産業建設課<br/>伐採届 = notification only, not a permit;<br/>picks operators for village-funded thinning<br/>and 村有林 (how: asked 2026-10-09)"]
    forest --> vh

    coopcrew["森林組合 field crew<br/>2 people, avg age ~33"]
    yamaguchi["Independent harvester<br/>confirmed active - 自伐型林業,<br/>協力隊 forestry division,<br/>ad hoc, owner-commissioned;<br/>sells to Misugi market;<br/>declines to be a fuel supplier"]
    tokuda["徳田林産 Tokuda Rinsan<br/>HQ 神末; 7 staff + 15 temp;<br/>buys land and timber, sells direct<br/>to mills and markets (Sakurai);<br/>Mie office 2018; no village tie found;<br/>met 2026-10-24, role TBD"]
    yamauchi["Private landowner (Yamauchi, SANSEI)<br/>15 ha parcel, kiri planting wish;<br/>possible fast start for prototype,<br/>not enough for later phases - TBD"]
    iino["飯野美創 Iino Bisou (飯野瑛司)<br/>harvester / transporter, 土屋原;<br/>met 2026-10; reportedly linked to<br/>Kimura and Yamaguchi (unconfirmed)"]
    otherindep["Other independent harvesters<br/>10+ (his estimate, unverified)"]
    miesup["Mie-side operators (Misugi) ?<br/>unverified"]
    corps["地域おこし協力隊 自伐型林業 trainees<br/>max 3-yr term - 0 hires<br/>last 2 years"]
    loan["Village machinery loan<br/>backhoe + dump truck,<br/>post-term, max 5 yr, 1,000 yen/day"]

    forest --> coopcrew
    forest --> yamaguchi
    forest -.-> tokuda
    forest -.-> yamauchi
    forest -.-> otherindep
    forest -.-> iino
    forest -.-> corps
    corps -.-> loan
    loan -.-> yamaguchi
    vh -->|"village-funded thinning"| coopcrew
    vh -.-> tokuda

    leftover["Left in the forest<br/>~66 ha/yr thinned but only<br/>~120-300 m3/yr recovered"]
    coopcrew -->|thinning| leftover

    mill["牛峠工場<br/>coop chip/dry processing centre"]
    coopcrew -->|"~120-300 m3/yr"| mill
    yamauchi -.->|"possible prototype wood - TBD"| mill

    gate["PROPOSAL: open-gate fuel yard<br/>any operator delivers C/D wood<br/>to spec at a posted gate price;<br/>coop = processor and buyer"]
    otherindep -.-> gate
    iino -.-> gate
    tokuda -.-> gate
    miesup -.-> gate
    gate -.-> mill

    machine["PROPOSAL: shared harvester pool<br/>Komatsu 901XC or 931XC trial;<br/>owner open: village, NGO or coop;<br/>equal terms for all operators"]
    machine -.-> coopcrew
    machine -.-> otherindep
    machine -.-> iino
    vh -.-> machine

    misugi["Misugi log market 西垣林業<br/>buys his logs;<br/>also supplies C/D wood (2026-12-13)"]
    yamaguchi --> misugi
    udacoop["宇陀市森林組合 Uda coop (辻本 Tsujimoto)<br/>seen buying logs at Misugi market<br/>2026-12-08 (Rob saw);<br/>own sawmill + 熱圧密 plant;<br/>volume and grades unknown"]
    misugi -->|"auction purchase"| udacoop
    bulk["Unlabelled bulk wood at Misugi<br/>looks like B/C/D grade (Rob, 2026-12-08);<br/>only a small part sold that day;<br/>destination unknown;<br/>bulk selling/buying also happens<br/>at this market (2026-12-13)"]
    misugi -.-> bulk
    marutapia["マルタピア Marutapia, Iga (Nishigaki Mie office)<br/>log market + chip affiliate, since 2021;<br/>chip buyers, volume, price unknown;<br/>~40-60 km from Mitsue (rough guess)"]
    misugi -.->|"same owner"| marutapia
    marutapia -.->|"competes for same C/D wood?"| gCD
    summit["Summit Handa Power 75 MW (半田, Aichi)<br/>CFB steam-boiler biomass plant, FIT since 2017;<br/>chips + PKS; Nishigaki is main domestic<br/>chip supplier (site not stated);<br/>Dando 分収造林 with Nishigaki, 60 yr"]
    marutapia -.->|"chips? site unverified"| summit
    tokuda -.-> sakurai["Sakurai timber market<br/>and large sawmills"]
    yamamoto["山本製材所 sawmill, 神末<br/>status and volume unknown"]
    forest -.-> yamamoto

    niwa["丹羽製材 Niwa mill<br/>existing pulp-chip buyer -<br/>wrong spec for CHP fuel;<br/>buys wood ONLY at Misugi market<br/>(Niwa-san, 2026-12-13)"]
    misugi -->|"his only wood source"| niwa

    mill --> gA["A材 sawlog ~22%"]
    mill --> gB["B材 plywood-grade ~54%<br/>contested"]
    mill --> gCD["C/D材 chip/fuel ~24%"]

    sawmkt["Sawlog market<br/>buyer unknown"]
    plymkt["Plywood/pulp buyer<br/>unknown"]
    onsen["姫石の湯 onsen<br/>already receives wood from the coop<br/>(grade and volume unverified)"]
    othersup["Other wood suppliers to the onsen ?<br/>one local view: coop cannot supply<br/>enough (not verified)"]
    chp["Future CHP fuel<br/>plant not yet built"]
    dc["AI data center, co-located<br/>pulls CHP electricity 24/7<br/>behind-the-meter, ~18 kW pilot<br/>= only ~2% of CHP output"]
    grid["Grid export via FIP<br/>Kansai T&D, market price + premium<br/>grid pre-consultation needed"]
    dry["CHP heat dries chips<br/>at 牛峠工場, feeds fuel loop"]
    compute["Compute revenue<br/>funds crew and equipment"]

    yoshino["吉野発電所 Yoshino 6.5 MW (大淀町)<br/>クリーンエナジー奈良: Nara forest coops + I・T・O;<br/>~51,000 odt/yr; far from Mitsue;<br/>split of ownership not public"]
    narafee["Nara coop channel as organiser ?<br/>HYPOTHESIS (Rob's gut feeling): charges a<br/>handling fee, like Sojitz Building Materials<br/>does for the SymEnergy plant - fee unverified"]
    sojitz["双日建材 Sojitz Building Materials<br/>president 坂下 勲; single fuel contract with<br/>SymEnergy Aritagawa plant, arranges coops<br/>and other suppliers (per Kadoma 11/25, 11/27)"]
    sojitz -.->|"organiser role, same model?"| narafee
    coopcrew -.-> narafee
    narafee -.->|"C/D wood, long haul"| yoshino
    yoshino -.->|"competes for same C/D wood"| gCD

    gA -.-> sawmkt
    gB -.-> plymkt
    gB -.-> chp
    gCD -.-> chp
    gA -.->|"wood, grade per Rob observation"| onsen
    gB -.->|"wood, grade per Rob observation"| onsen
    othersup -.-> onsen
    chp -.->|heat| dry
    chp -.->|"electricity, first call"| dc
    chp -.->|"electricity, remainder"| grid
    dc -.-> compute

    classDef known fill:#2f6f4f,stroke:#1a4530,stroke-width:1.4px,color:#ffffff
    classDef unknown fill:#4a4a4a,stroke:#999999,stroke-width:1.4px,color:#ffffff,stroke-dasharray:5 4
    classDef future fill:#3a4f7a,stroke:#22315c,stroke-width:1.4px,color:#ffffff,stroke-dasharray:5 4

    class own1,forest,coopcrew,yamaguchi,tokuda,leftover,mill,gA,gB,gCD,misugi,udacoop known
    class bulk,marutapia,summit unknown
    class own2,own3,vh,iino,otherindep,miesup,corps,loan,sawmkt,sakurai,yamamoto,plymkt,niwa,onsen,othersup,yamauchi,yoshino,narafee,sojitz unknown
    class chp,dc,grid,dry,compute,gate,machine future
```

## Open questions (this is the real answer to "what do we have")

1. **Village-owned forest (村有林)?** Asked 2026-08-05, no answer.
2. **Common-use land (財産区・入会)?** No Mitsue record; only Tenkawa confirmed.
3. **Where does wood go?** Yamaguchi to Misugi market, where Tsujimoto (Uda coop) was seen buying logs 2026-12-08; Tokuda to mills and Sakurai market (its own site); coop flows unverified.
4. **Who else is active?** 10+ independents (his estimate); 山本製材所 (神末) status unknown; Mie-side operators unverified.
5. **Does Tokuda cut inside Mitsue,** or mostly Mie and Sakurai? Asked Ohba-san 2026-10-09 (awaiting reply).
6. **How are operators chosen** for village-funded thinning and 村有林? Asked 2026-10-09.
7. **Owners:** any group or owner-intent survey results? Coop member count and forest area? Asked 2026-10-09.
8. **Coop finances:** no document seen; "coop in trouble" is a hypothesis only.
9. **Onsen wood:** which grades and volumes, and from whom besides the coop?
10. **B-grade destination** (plywood buyer or CHP fuel) sets real CHP fuel volume.
11. **Nara coop as co-partner of Yoshino (6.5 MW)?** Coops co-founded the plant but it is far from Mitsue. Does the Nara coop channel charge an organising fee (cf. 双日建材 Sojitz Building Materials, sole fuel-contract organiser for the SymEnergy Aritagawa plant; president 坂下 勲 researched 2026-11-25, no personal or fee info found; intro via Kadoma drafted in Gmail, unsent)? Gut feeling only; ask fee level, who organises, and Sojitz BM's terms (ask Sakashita-san via Kadoma-san). Also decide whether to join that channel or run our own gate yard.
12. **Proposals to test with the coop:** open-gate yard, shared harvester and who owns it.
13. **Misugi bulk wood and Marutapia chips:** what happens to the unlabelled B/C/D wood at Misugi? Who buys Marutapia's chips, where, at what price, and would they take Mitsue wood? Ask Sakurai-san / Kaiju-san.
14. **Summit Handa Power (75 MW, boiler type)?** Nishigaki is its main domestic chip supplier. Which Nishigaki site makes the chips, at what price and spec, and is there room for small-volume suppliers like Mitsue? Very different scale: our target is ~1 MWe (50 kWe prototype first), ~1/75 of Handa.

## Not shown here (separate, sourced elsewhere)

- **Onsen (姫石の湯)**: already receives wood (not heat) from the coop today. Rob's observation
  of the coop's storage suggests A and B grade; grade and volume are not documented. One local view is that the coop cannot supply enough, so the onsen also gets wood from other places (unverified; suppliers unknown). CHP heat
  cannot be piped from 牛峠工場 to the onsen, so that link is not shown.
- **Scale check**: the data center is a small load (~18 kW, about 2% of a ~1.15 MWe plant).
  Its value is stable 24/7 baseload and a high-value use for the CHP's electrons, not volume.
  Most output goes to the grid via FIP. Source: `mitsue_forest_workforce_energy_plan.md` §5.
- **Permits/authorization**: 伐採届 (owner/buyer files, 90–30 days pre-felling),
  森林経営計画 (5-yr plan, owner or coop-filed, unlocks FIT premium),
  森林経営管理制度 consignment to village (legally available, owner-intent survey
  deliberately not run per Mayor 2020) — see `mitsue_forest_permit_subsidy_fit_reference.md`.
- **Money**: 森林環境譲与税 (¥26–38M/yr) → 施業放置林整備事業 (village-funded
  40% thinning, coop-contracted, ~2,600 ha backlog) and 美しい森づくり補助金
  (50% reimbursement, NPOs eligible) — see
  `../history/council_minutes_forestry_findings.md` §2.1–2.3 and
  `mitsue_forest_permit_subsidy_fit_reference.md`.
