# Forest Register Layer Field Guide: seg19 (5条森林) Mitsue

<p align="right">Version: v1.0 | Last modified: 2026-12-27</p>

Field dictionary for the QGIS layer **seg19（5条森林） Mitsue** (EPSG:2448), plus how-to notes for highlighting a section. Written as a working reference for the project team.

> **Caveat:** this is not an official code list. The fields follow the standard Japanese 森林簿 (forest register) layout. The exact code values (1, 2, 4 and so on) come from Nara's own code table, which we have not seen. Guesses are marked with "?".

## 1. Fields in the layer itself (the polygon data)

| Field | Meaning |
|---|---|
| OBJECTID_1, OBJECTID | Internal row IDs. |
| CITY | Municipality code (19 = 御杖村 in this dataset). |
| RIN | 林班 (compartment) number. |
| SHO | 小班 letter (イ, ホ and so on, stored in half-width kana). |
| SEG | 小班 / segment number. |
| KEY_, KEY1, KEY2, LinkKey, RKEY | Composite join keys built from city, 林班, 小班 and segment. `LinkKey` joins to the register table. |
| MGN, MGN_FLG, SEL_FLG, CHK, CODE | GIS processing flags and polygon class. No forestry meaning. |
| SHINRINBO | 5 = 5条森林 (forest covered by the Forest Act Art. 5 regional plan). |
| 森林内外 | Inside or outside forest flag (0 = inside). |
| 面積 | Area in ha. |
| Shape_Leng, Shape_Area | Perimeter and area in m² (EPSG:2448). |

## 2. Fields with the `fb_KM_` prefix (joined from the 森林簿 register)

### Location and plan

| Field | Meaning |
|---|---|
| JYURITUNEN | Year the plan was established. |
| CYOSANEN | Year of the survey. |
| RYUIKI | Watershed. |
| KYUKEIKAKU | Old plan area. |
| SICYOSON | Municipality. |
| OAZA | 大字. |
| AZA | 字 (e.g. ﾎﾂｷﾖ). |
| CIBAN | Lot number (empty in this data). |
| RINPAN, SHOHAN | 林班 and 小班. |
| SEGYONO | 施業 (management) number, the same as the segment number. |
| TUUBAN | Serial number. |

### Owner

| Field | Meaning |
|---|---|
| SIMEI | Owner name. **Empty everywhere in this data.** |
| KYOYUSHA | Co-owners. |
| JYUSHO | Owner's address, as a code only. |
| SHOYUKEITAI | Ownership type (4 = private?). |
| BUNSHURIN | Profit-sharing forest. |

### Area

| Field | Meaning |
|---|---|
| ZENMENSEKI | Total area of the owner's holding (ha). |
| KOMENSEKI | Area of this 小班 (ha). |
| MENWARIAI | Area share. |
| 全面積, 個別面積 | The same two areas, in units of 0.01 ha. |

### Stand

| Field | Meaning |
|---|---|
| RINSHU | Forest type (1 = planted?). |
| SEGYOHOHO | Management method. |
| JYUSHU | Main species code (1 = sugi?, 2 = hinoki?). |
| SINRIN1–10 | Species codes in the stand. |
| NEWJYUSHU | New species code. |
| RINREIL, RINREIH, RINREIM | Stand age: low, high and main. |
| REIKYU | Age class (one class is 5 years). |
| SOMITUDO | Stocking density. |
| SHUKAKUHYO | Yield table used. |
| CIKUSEKI | Standing volume (m³). |
| SEICYORYO | Annual growth. |
| JYUKOU | Tree height (m). |
| SEIHU | Establishment status. |
| BAKIZAISEKI | Volume at harvest age. |

### Management plan

| Field | Meaning |
|---|---|
| SEGYOKEKAKU | Planned work. |
| BASAIHOHO | Felling method. |
| KOSINHOHO | Regeneration method. |
| TEKIBATU | Appropriate felling. |
| TOKUSEGYO, SEGYOTOKU_1, SEGYOTOKU_2 | Special management items. |
| SEGYOSHU | Type of work done. |
| SEGYONENDO | Year of work done. |
| IDO_CD | Change code. |
| BIKO, BIKO2, BIKO3, BIKO4 | Remarks. |

### Site and function

| Field | Meaning |
|---|---|
| DOJYO | Soil type. |
| CHISITU | Geology. |
| HHYOKO | Elevation class. |
| HKEISHA | Slope class. |
| RINDOKYORI | Distance to the nearest forest road (m). |
| TOCHI | Land productivity. |
| MOKUZAITOU | Timber production function. |
| SUIGEN | Water source protection. |
| SANCHISAIGAI | Landslide prevention. |
| SEIKATU | Living environment. |
| HOKENBUNKA, HOKENKINO | Recreation and culture functions. |
| SIZENKOEN | Natural park status. |
| SINRIN_KBN_CITY, SINRIN_KBN_KEN | Forest zoning (municipal and prefectural). |
| KOUEKI_SINRIN1–5 | Public-benefit forest categories. |
| SEGYOHOHOTOU | Management method and so on. |
| CYOJYUSINRIN, chojyugai | Wildlife damage flags. |
| 広域流域CD, 森林計画区CD | Watershed and plan area codes. |
| 森林の種類mix | Forest-type code string. |

**Past work:** SEGYOSHU and SEGYONENDO are the fields that would show past work. They are blank for 93イ-2 and 93イ-5, so the register does not record the thinning seen there in December 2026.

## 3. Field aliases in QGIS

Readable aliases were added to 47 of the layer's fields (December 2026). They show in the attribute table, the Identify panel and the Fields tab of Layer Properties. For example, `fb_KM_RINREIM` reads "Stand age (main)" and `fb_KM_CIKUSEKI` reads "Standing volume (m3)".

- Aliases are stored in the QGIS project, so the project must be saved (Ctrl+S) to keep them.
- Raw field names are unchanged. Expressions and filters still use the original names, such as `"RIN"`.
- The aliases carry the interpretations above, so codes need confirming against Nara's code table.
- Not aliased: the internal IDs, the shape fields and the SINRIN1–10 species columns.

## 4. Highlighting a section in QGIS

**By expression (quickest)**

1. Press **Ctrl+F3** (Select Features by Expression).
2. Enter: `"RIN"=93 AND "SHO"='ｲ' AND "SEG" IN (2,5)`
3. Click **Select Features**. The polygons turn yellow.
4. Press **Ctrl+J** to zoom to the selection.
5. Press **Ctrl+Alt+A** to deselect.

Use the half-width `ｲ` in the expression, because that is how the layer stores it.

**By clicking:** use the **Select Features** tool (yellow arrow in the toolbar) and click the polygon. Hold Shift to add more.

**To make it stand out**

- **Selection colour:** Project > Properties > General > Selection color.
- **Permanent highlight:** Layer Properties > Symbology > **Rule-based**, with the rule `"RIN"=93 AND "SHO"='ｲ' AND "SEG" IN (2,5)`. Give it a red outline and no fill.
- **Labels:** in Labeling, set the value to `"RIN"||"SHO"||'-'||"SEG"`.

## 5. Related

- Printout for the village office (93イ-2, イ-5): `/home/rob/Documents/Mitsue/Mitsue Village Project AI data center/docs/maps/harvest_area_93i_for_oba-san_2026-12-25.pdf`
