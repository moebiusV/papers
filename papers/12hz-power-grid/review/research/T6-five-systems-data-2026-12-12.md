# T6. Five systems: data gathered so far (2026-12-12)

| System | Peak (MW) | Mean / energy | Source (in sources/) |
|---|---|---|---|
| America (Lower 48) | 759,180 (record, 29 July 2025) | | eia-us-peak-demand-2025-note.txt |
| Germany | 75,600 (maximum of 2025 grid load) | 465.8 TWh, mean about 53 GW | netzprobe-germany-load-2025.txt (secondary site built from SMARD data; confirm against SMARD); bnetza-germany-market-data-2025.txt |
| Zambia | 2,204 (ZESCO system peak 2025, -4.1 % on 2024) | national generation 14,360 GWh, installed 4,119 MW (hydro 3,176) | zesco-integrated-report-2025.pdf; erb-zambia-statistical-bulletin-2025.pdf |
| Hong Kong | not found (CLP 2025 report and EMSD end-use data give no maximum demand) | | emsd-hk-energy-end-use-2025.pdf |
| Japan | 159,160 (forecast FY2025 nationwide peak, August; 157,600 temperature-adjusted FY2024) | 805.9 TWh demand 2024 (mean about 92 GW) | occto-supply-plan-fy2025.pdf; wikipedia-electricity-sector-japan.txt |

Not yet: long corridors of each system (length, MW), local energy prices, Hong Kong and Japan peaks.
Note: TenneT's page gives 27 GW for one of Germany's four transmission operators only; not used.
The chronicle recollection about Uganda: thread 225, messages 124514-124560 (distribution-level power electronics at road junctions, 5-10 year life
in heat and lightning, against 30-40 years for utility-run HVDC stations with climate control, scheduled maintenance and spare thyristors).

## Corridors found
- America: Pacific DC Intertie, 1,361 km, +-500 kV HVDC, 3,100 MW (wikipedia-pacific-dc-intertie.txt); the page notes HVDC is cheaper than AC above 500-600 km.
- Germany: SuedLink, two 2 GW +-525 kV VSC HVDC links in one corridor, about 700 km, underground, project cost about EUR 10 billion (bestpaths-suedlink.txt).
  A real-world check on the model: 700 km, 4 GW, underground cable (dearer than the overhead lines of the model).
- Japan: 50 Hz east / 60 Hz west joined by four back-to-back HVDC frequency converters (Shin Shinano, Sakuma, Minami-Fukumitsu, Higashi-Shimizu; 1.2 GW rising to 3 GW at
  Higashi-Shimizu); no corridor above about 500 km found yet (wikipedia-electricity-sector-japan.txt).  A 12 Hz Japan needs a frequency decision for each half.
- Zambia, Hong Kong: not yet found.  Energy prices for Germany, Zambia, Hong Kong, Japan: not yet found.

## New scope (the author, 2026-12-12): dense areas and edge transitions in the TCO
Dense areas: city cables and vaults (the DOE rule prices vault installation; 12 Hz units are 3-4 times heavier), cable reach (charging falls with frequency).
Edge transitions: ties to neighbouring grids at the other frequency (converters), the customer edge (the rectifier for 380 V DC, the inverter sub-panel per home),
and the generator and load conversions.  Needs per system: households, share of load in dense areas, number and size of ties.

## Update 2026-12-12 (late): the blanks filled by inference, per the author's rule
The author: "inference is fine when nothing else is available, as long as you document and record HOW you inferred something."  Every system's inputs are in
calc/model.py section 9 and in calc/results.md (inputs list), each with SOURCED or INFERRED and the working: Hong Kong's peak (population x use per head x
peak/mean ratio), Zambia's corridor (latitude difference x 111 km), households (population / persons per household), urban shares, prices (from memory, to be
sourced), the share of the peak moved over long corridors, the cross-border ties.  Results: Appendix B, Five Whole Systems.
Open: the 12 Hz price factor 2.41 and no-load factor 3.12 come from the book's 50 MVA table and are applied to every size; the book's own 500 kVA figures
(12 Hz $18,000-28,000 against imported $12,000-22,000) imply about 1.4 for small units, which would cut the distribution part of the fleet penalty.
Not priced: the transition from the existing grid, appliance conversion, and every benefit (availability, local manufacture, resilience).

## Zambia interconnectors (looked up 2026-12-12)
- SAPP's interconnector page (sapp.co.zw/interconnectors) is a map with no figures; Wikipedia's SAPP page gives no capacities.  AfDB's completion report for the
  Mozambique-Zambia 400 kV project could not be opened (the server returned an HTML page, not the PDF); not pursued past that.
- SOURCED (Enerdata, news item on the Zambian government's statement, 2026): the Zambia-Tanzania-Kenya line, 500 MW, 2,300 km, about USD 1.2 billion, targeted
  for the second quarter of 2029; it is NOT built, so it is not in the model.
- Existing ties stay INFERRED at 1,000 MW (Kariba shared with Zimbabwe, DRC, Namibia, Botswana, Malawi, Tanzania links, from memory; no sourced capacity).
  The model's Zambian chips-only result of zero is a cancellation of two inferred shares (corridor 1,000 MW x 0.5 and ties 1,000 MW x 0.5), not a finding.
