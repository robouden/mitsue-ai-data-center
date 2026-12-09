<p align="right">Version: v1.0 | Last modified: 2026-12-07</p>

# Sand battery: storing heat instead of electricity (reference note)

## Idea
Store energy as **heat in sand** instead of as electricity in lithium batteries. Charge it with surplus CHP power, cheap grid power or solar. When the CHP stops (planned or not), the sand keeps sending heat to the **onsen** and other heat users.

Why it matters: when a gasification CHP stops without warning, the onsen next to it loses its heat. That is a known complaint at an operating Japanese CHP plant (details in the private note [aritagawa_onsen_heat_setup_and_outages_2026-12-03.md](/home/rob/Documents/Mitsue/Mitsue%20Village%20Project%20AI%20data%20center/docs/private/aritagawa_onsen_heat_setup_and_outages_2026-12-03.md)). A sand battery between the CHP and the onsen would cover those gaps.

## Reference plant: Polar Night Energy, Kankaanpää (Finland)
Source: https://polarnightenergy.com/reference/worlds-first-sand-battery/ (read 2026-12-07)

| Item | Value |
|---|---|
| Customer | Vatajankoski (energy utility), Kankaanpää, Western Finland |
| In operation | since 2022 ("world's first" commercial sand battery) |
| Heating power | 200 kW |
| Storage capacity | 8 MWh |
| Medium | ~100 t of sand in a steel container |
| Size | ~4 m wide × 7 m high |
| Use | district heating; also raises data-server waste heat from 60 °C to 75–100 °C |
| Charging | own or grid electricity, mainly at low spot prices |
| Overall efficiency | ~60–75% (better in larger units) |
| Operating hours | >8,000 h/yr |
| Design life | 30+ years |

Not stated on the page: storage temperature and how long heat is held.

## Fit for Mitsue / partner sites
- **Onsen backup:** 8 MWh at 200 kW is about 40 h of heat at full output. That would cover most CHP stops. The onsen should still keep its existing boiler.
- **AI data center link:** the reference plant already boosts server waste heat. DC waste heat (~30–60 °C) could be lifted to onsen temperatures the same way.
- **Electricity vs heat:** storing heat is cheaper per kWh than lithium batteries and does not wear out from cycling. It does not give back electricity. The DC still needs grid or battery backup for power.
- **Open questions:** Japanese makers or agents; price per MWh; permits (heat storage near an onsen); whether to charge it from CHP power or put CHP heat in directly.
