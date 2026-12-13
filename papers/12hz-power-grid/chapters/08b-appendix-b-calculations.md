# {{c:id02040}} — Calculations: Showing the Work

## {{s:id02041}} — How to Read This Appendix

Every calculated figure in this volume comes from one script, `calc/model.py`, which keeps each input with its source and regenerates these pages. An input marked ASSUMPTION is ours and awaits a source; the others come from the chapters or from a named outside source. Change an input and every result follows.

## {{s:id02042}} — Core Loss per Kilogram

Total core loss is the hysteresis loss plus the classical eddy-current loss, *P*_e = π²*f*²*B*²*d*² / (6ρ*D*), with frequency *f*, peak flux *B*, sheet thickness *d*, resistivity ρ and density *D*. At 12 Hz and 1.4 T:

| Sheet | Eddy loss (W/kg) | Hysteresis (W/kg) | Total (W/kg) |
|:---|:---|:---|:---|
| IF 0.5 mm | 0.113 | 0.40-0.60 | 0.51-0.71 |
| IF 0.8 mm | 0.290 | 0.40-0.60 | 0.69-0.89 |
| NOES 0.35 mm (3% Si) | 0.016 | 0.36-0.49 | 0.37-0.50 |
| NOES 0.50 mm (3% Si) | 0.032 | 0.36-0.49 | 0.39-0.52 |
| NOES 0.65 mm (2% Si) | 0.085 | 0.36-0.49 | 0.44-0.57 |

The 0.27 mm grain-oriented sheet of a 60 Hz unit loses 0.85 W/kg at 1.7 T (Part IV). Against it the eddy term falls with the square of the frequency: 16 times from 50 Hz to 12.5 Hz and 25 times from 60 Hz to 12 Hz.

## {{s:id02043}} — One 50 MVA Unit over Thirty Years

No-load loss is core mass times loss per kilogram (the book's Part IV table gives 25 kW for the GOES unit and 78 kW for the IF-sheet unit; the other two are scaled from them by loss per kilogram and core mass). Full-load loss adds 180 kW (GOES) or 310 kW (12 Hz) of winding loss. Losses over 30 years use the energy prices and loadings below; the winding loss goes as the square of the loading.

| Unit | No-load (kW) | Full-load (kW) | Efficiency | Price ($ million) |
|:---|:---|:---|:---|:---|
| GOES 60 Hz | 25 | 205 | 99.59 % | 1.20-2.20 |
| IF 12 Hz | 78 | 388 | 99.23 % | 3.00-5.20 |
| NOES 12 Hz | 53 | 363 | 99.28 % | 3.04-5.35 |
| NOES 60 Hz | 102 | 282 | 99.44 % | 1.08-2.18 |
| IF 16.7 Hz | 94 | 378 | 99.25 % | 2.63-4.58 |

Total cost over 30 years (price at the middle of its range, plus the cost of the losses, undiscounted), and its difference from the GOES unit at 60 Hz, in $ million:

| Energy price, loading | GOES 60 Hz | IF 12 Hz | NOES 12 Hz | NOES 60 Hz | IF 16.7 Hz |
|:---|:---|:---|:---|:---|:---|
| $40/MWh, 50% | 2.4 (+0.0) | 5.7 (+3.3) | 5.6 (+3.1) | 3.2 (+0.7) | 5.3 (+2.9) |
| $40/MWh, 70% | 2.9 (+0.0) | 6.5 (+3.6) | 6.4 (+3.5) | 3.6 (+0.7) | 6.1 (+3.2) |
| $85/MWh, 50% | 3.3 (+0.0) | 7.6 (+4.3) | 7.1 (+3.9) | 4.9 (+1.6) | 7.3 (+4.0) |
| $85/MWh, 70% | 4.2 (+0.0) | 9.2 (+5.0) | 8.8 (+4.6) | 5.9 (+1.6) | 8.8 (+4.6) |

Total cost over 60 years (price at the middle of its range, plus the cost of the losses, undiscounted), and its difference from the GOES unit at 60 Hz, in $ million:

| Energy price, loading | GOES 60 Hz | IF 12 Hz | NOES 12 Hz | NOES 60 Hz | IF 16.7 Hz |
|:---|:---|:---|:---|:---|:---|
| $40/MWh, 50% | 3.2 (+0.0) | 7.4 (+4.2) | 6.9 (+3.8) | 4.7 (+1.5) | 7.1 (+3.9) |
| $40/MWh, 70% | 4.1 (+0.0) | 8.9 (+4.9) | 8.5 (+4.4) | 5.6 (+1.5) | 8.5 (+4.4) |
| $85/MWh, 50% | 4.8 (+0.0) | 11.0 (+6.2) | 10.0 (+5.2) | 8.2 (+3.4) | 11.0 (+6.2) |
| $85/MWh, 70% | 6.8 (+0.0) | 14.4 (+7.6) | 13.4 (+6.6) | 10.1 (+3.4) | 14.0 (+7.3) |

## {{s:id02044}} — Conductor: Copper, Aluminum and Voltage

For a given power *P* carried a length *l* at a loss fraction *f*, the conductor mass is *M* = *n*ρ*D**l*²*P* / (*f**V*²cos²φ), with *n* conductors, so it falls as the square of the voltage. Aluminum for the same resistance has 1.64 times the area and 0.49 times the mass of copper, and 0.12 to 0.22 times its metal cost. A feeder of 100 kW over 500 m at 3 % loss needs:

| Supply | Copper | Aluminum |
|:---|:---|:---|
| 400 V three-phase | 2668 kg, $21345-26681 | 1318 kg, $3296-4614 |
| 575 V three-phase | 1291 kg, $10330-12912 | 638 kg, $1595-2233 |
| 240 V split-phase | 4459 kg, $35674-44593 | 2203 kg, $5508-7711 |

## {{s:id02045}} — Transmission Limits

The steady-state stability limit of a line is *P* = *V*² / *X*, with reactance *X* = 2π*fLl*; the Ferranti rise at the open end goes as *f*² (anchored on 16.1 % at 50 Hz for the line below); the critical length of a cable goes as 1/*f* (anchored on 83 km at 50 Hz). For a 500 km, 500 kV line with 1 mH/km:

| Frequency | Stability limit (MW) | Ferranti rise | Cable critical length |
|:---|:---|:---|:---|
| 50 Hz | 1592 | 16.10 % | 83 km |
| 12.5 Hz | 6366 | 1.01 % | 332 km |
| 60 Hz | 1326 | 23.18 % | 69 km |
| 12 Hz | 6631 | 0.93 % | 346 km |
| 16.7 Hz | 4765 | 1.80 % | 249 km |

## {{s:id02046}} — Pole Transformers against the Compound Transformer

For twenty North American homes the 60 Hz design uses four 25 kVA pole transformers and the 12 Hz design one 100 kVA compound transformer with a rectifier. Retail prices of one unit, from the same seller, give the price of one 100 kVA unit against four 25 kVA units; the 12 Hz unit is priced at the 60 Hz unit times the 50 MVA price ratio of 2.41, plus the rectifier.

| Item | Value |
|:---|:---|
| four 25 kVA, 60 Hz: price, retail | 31328-56128 $ |
| one 100 kVA, 60 Hz: price, retail, and share of four | 13172-27707 (42%-49%) $ |
| one 100 kVA, 12 Hz compound: price with rectifier | 32318-68973 $ (60 Hz price x 2.41 + rectifier) |
| compound against four pole units: difference, same seller | +3% to +23%  |
| no-load loss: four pole units; compound at 12 Hz | 400 W; 852 W (12 Hz x 3.12) |
| extra no-load loss over 30 years: cost at the two energy prices | 4749-10091 $ |

## {{s:id02047}} — A Whole System: Every Transformer per 1,000 MW of Peak Load

A system is the sum of its transformers, so this section counts them. For 1000 MW of peak load every megawatt crosses one transmission transformer (500 MVA), one substation transformer (50 MVA) and one distribution transformer (500 kVA, 100 kVA or 25 kVA, split by the shares in the inputs). The number of units of a size is the peak load through that size, divided by the power factor and the loading, divided by the size. The price, no-load loss and load loss of a 60 Hz GOES unit of each size lie on a power law through two sourced points (a 100 kVA retail unit and the 50 MVA unit of the first section); each 12 Hz option multiplies them by its factors from the first section. Totals are $ million, undiscounted, with the difference from the 60 Hz GOES system in brackets.

Loading 50 %:

| Size | Units | GOES 60 Hz unit price ($) | no-load per unit (kW) |
|:---|:---|:---|:---|
| 500 MVA (transmission autotransformer) | 4 | $8746283 | 133.29 |
| 50 MVA (substation) | 42 | $1700000 | 25.00 |
| 500 kVA (distribution, pad-mount) | 2105 | $64224 | 0.88 |
| 100 kVA (distribution, pole) | 6316 | $20440 | 0.27 |
| 25 kVA (distribution, pole) | 16842 | $7624 | 0.10 |

Loading 70 %:

| Size | Units | GOES 60 Hz unit price ($) | no-load per unit (kW) |
|:---|:---|:---|:---|
| 500 MVA (transmission autotransformer) | 3 | $8746283 | 133.29 |
| 50 MVA (substation) | 30 | $1700000 | 25.00 |
| 500 kVA (distribution, pad-mount) | 1504 | $64224 | 0.88 |
| 100 kVA (distribution, pole) | 4511 | $20440 | 0.27 |
| 25 kVA (distribution, pole) | 12030 | $7624 | 0.10 |

System total over 30 years, $ million:

| Energy price, loading | GOES 60 Hz | IF 12 Hz | NOES 12 Hz | NOES 60 Hz | IF 16.7 Hz |
|:---|:---|:---|:---|:---|:---|
| $40/MWh, 50% | 663 (+0) | 1589 (+925) | 1545 (+882) | 865 (+202) | 1477 (+814) |
| $40/MWh, 70% | 535 (+0) | 1241 (+706) | 1210 (+674) | 679 (+144) | 1152 (+617) |
| $85/MWh, 50% | 846 (+0) | 2016 (+1171) | 1893 (+1047) | 1297 (+452) | 1943 (+1097) |
| $85/MWh, 70% | 735 (+0) | 1666 (+931) | 1578 (+843) | 1058 (+323) | 1594 (+859) |

System total over 60 years, $ million:

| Energy price, loading | GOES 60 Hz | IF 12 Hz | NOES 12 Hz | NOES 60 Hz | IF 16.7 Hz |
|:---|:---|:---|:---|:---|:---|
| $40/MWh, 50% | 825 (+0) | 1969 (+1144) | 1854 (+1029) | 1249 (+424) | 1891 (+1066) |
| $40/MWh, 70% | 713 (+0) | 1619 (+906) | 1537 (+824) | 1016 (+303) | 1545 (+832) |
| $85/MWh, 50% | 1190 (+0) | 2824 (+1634) | 2550 (+1360) | 2115 (+924) | 2822 (+1632) |
| $85/MWh, 70% | 1112 (+0) | 2469 (+1357) | 2273 (+1161) | 1773 (+660) | 2428 (+1316) |

The same system with maintenance and a spares inventory added (their inputs are assumptions, marked in the inputs). Maintenance is 1.0 % of the purchase price a year; spares are held as a share of the purchase price (60 Hz units of 50 MVA and above 5 %, 12 Hz and 16.7 Hz units of 50 MVA and above 33 %, the three single-phase tanks plus one spare of the book, distribution units 2 %). Totals in $ million, undiscounted, difference from the 60 Hz GOES system in brackets:

System total with maintenance and spares over 30 years:

| Energy price, loading | GOES 60 Hz | IF 12 Hz | NOES 12 Hz | NOES 60 Hz | IF 16.7 Hz |
|:---|:---|:---|:---|:---|:---|
| $40/MWh, 50% | 827 (+0) | 2057 (+1231) | 2024 (+1197) | 1022 (+195) | 1889 (+1063) |
| $40/MWh, 70% | 652 (+0) | 1576 (+924) | 1552 (+900) | 791 (+139) | 1447 (+794) |
| $85/MWh, 50% | 1009 (+0) | 2485 (+1476) | 2372 (+1363) | 1454 (+445) | 2355 (+1346) |
| $85/MWh, 70% | 852 (+0) | 2001 (+1149) | 1920 (+1068) | 1170 (+318) | 1888 (+1036) |

System total with maintenance and spares over 60 years:

| Energy price, loading | GOES 60 Hz | IF 12 Hz | NOES 12 Hz | NOES 60 Hz | IF 16.7 Hz |
|:---|:---|:---|:---|:---|:---|
| $40/MWh, 50% | 1139 (+0) | 2800 (+1661) | 2704 (+1565) | 1550 (+411) | 2622 (+1483) |
| $40/MWh, 70% | 937 (+0) | 2213 (+1275) | 2144 (+1207) | 1231 (+294) | 2067 (+1130) |
| $85/MWh, 50% | 1504 (+0) | 3656 (+2151) | 3400 (+1896) | 2416 (+911) | 3553 (+2049) |
| $85/MWh, 70% | 1337 (+0) | 3063 (+1726) | 2880 (+1544) | 1988 (+651) | 2951 (+1614) |

## {{s:id02048}} — A Transmission Corridor: Circuits, Reactors and Terminal Transformers

A 2000 MW corridor, with one circuit in reserve, is built for each frequency. The number of circuits is the transfer divided by the power one circuit carries, the smaller of the thermal limit and the stability limit at the angle limit (*V*² / *X*, sin of the angle, with *X* = 2π*fLl*). The open-end voltage rise is 1/cos(*βl*) − 1 with *β* = 2π*f*/*c*, and shunt reactors are sized to hold it to the limit in the inputs. Line and reactor prices are MISO's. The first number is the cost of the lines and reactors in $ million, the second the saving against the line at the grid's present frequency (50 Hz for 12.5 and 16.7 Hz, 60 Hz for 12 Hz).

| Length | Frequency | MW per circuit | Circuits | Reactor share of charging | Lines and reactors ($ million) | Saving ($ million) |
|:---|:---|:---|:---|:---|:---|:---|
| 500 km | 50 Hz | 796 | 4 | 65 % | 5123-6366 |  |
| 500 km | 60 Hz | 663 | 5 | 76 % | 6418-7972 |  |
| 500 km | 12.5 Hz | 1732 | 3 | 0 % | 3821-4753 | 1302-1613 |
| 500 km | 12 Hz | 1732 | 3 | 0 % | 3821-4753 | 2597-3218 |
| 500 km | 16.7 Hz | 1732 | 3 | 0 % | 3821-4753 | 1302-1613 |
| 1000 km | 50 Hz | 398 | 7 | 91 % | 17972-22321 |  |
| 1000 km | 60 Hz | 332 | 8 | 94 % | 20576-25547 |  |
| 1000 km | 12.5 Hz | 1592 | 3 | 0 % | 7643-9507 | 10329-12814 |
| 1000 km | 12 Hz | 1658 | 3 | 0 % | 7643-9507 | 12934-16040 |
| 1000 km | 16.7 Hz | 1191 | 3 | 22 % | 7648-9512 | 10324-12810 |
| 2000 km | 50 Hz | 199 | 12 | 98 % | 61652-76565 |  |
| 2000 km | 60 Hz | 166 | 14 | 98 % | 72051-89449 |  |
| 2000 km | 12.5 Hz | 796 | 4 | 65 % | 20409-25380 | 41243-51185 |
| 2000 km | 12 Hz | 829 | 4 | 62 % | 20407-25378 | 51644-64071 |
| 2000 km | 16.7 Hz | 596 | 5 | 80 % | 25534-31748 | 36117-44817 |

## {{s:id02049}} — The Corridor with Series Compensation and with HVDC

The AC line of each frequency is built with the series compensation that makes it cheapest, up to the largest the inputs allow. The series capacitor is sized to carry the circuit's rating: *P*² *X*c / *V*². HVDC is a ±500 kV bipole of 2000 MW, with a line-commutated converter at each end, from MISO's prices; it is the same at any frequency, and is shown with one bipole and with two (full N-1). All costs are lines, reactors, capacitors and converters in $ million.

| Length | AC at | Compensation | Circuits | MW per circuit | AC cost | HVDC, one bipole | HVDC, two bipoles |
|:---|:---|:---|:---|:---|:---|:---|:---|
| 500 km | 50 Hz | 25 % | 3 | 1061 | 3849-4781 | 1735-2045 | 3469-4091 |
| 500 km | 60 Hz | 35 % | 3 | 1020 | 3861-4793 | 1735-2045 | 3469-4091 |
| 500 km | 12.5 Hz | 0 % | 3 | 1732 | 3821-4753 | 1735-2045 | 3469-4091 |
| 500 km | 12 Hz | 0 % | 3 | 1732 | 3821-4753 | 1735-2045 | 3469-4091 |
| 500 km | 16.7 Hz | 0 % | 3 | 1732 | 3821-4753 | 1735-2045 | 3469-4091 |
| 1000 km | 50 Hz | 45 % | 4 | 723 | 10284-12770 | 2511-3133 | 5023-6266 |
| 1000 km | 60 Hz | 35 % | 5 | 510 | 12869-15976 | 2511-3133 | 5023-6266 |
| 1000 km | 12.5 Hz | 0 % | 3 | 1592 | 7643-9507 | 2511-3133 | 5023-6266 |
| 1000 km | 12 Hz | 0 % | 3 | 1658 | 7643-9507 | 2511-3133 | 5023-6266 |
| 1000 km | 16.7 Hz | 0 % | 3 | 1191 | 7648-9512 | 2511-3133 | 5023-6266 |
| 2000 km | 50 Hz | 45 % | 7 | 362 | 35976-44676 | 4065-5308 | 8130-10615 |
| 2000 km | 60 Hz | 45 % | 8 | 301 | 41184-51126 | 4065-5308 | 8130-10615 |
| 2000 km | 12.5 Hz | 25 % | 3 | 1061 | 15313-19042 | 4065-5308 | 8130-10615 |
| 2000 km | 12 Hz | 20 % | 3 | 1036 | 15310-19038 | 4065-5308 | 8130-10615 |
| 2000 km | 16.7 Hz | 45 % | 3 | 1083 | 15337-19065 | 4065-5308 | 8130-10615 |

The corridor as a total cost of ownership, in two versions: version 1 is capital cost plus the cost of HVDC converter losses (every input sourced); version 2 adds maintenance (1.0 % of capital cost a year) and spares (5 % of the price of converters, reactors and capacitors), whose inputs are assumptions. Mid-range of the cost ranges, $ million; energy price and loading are the two extremes of the inputs. AC line losses are not included on either side.

| Length | Years | Energy price, loading | AC 50 Hz, v1 | AC 12.5 Hz, v1 | HVDC one bipole, v1 | AC 50 Hz, v2 | AC 12.5 Hz, v2 | HVDC one bipole, v2 |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| 500 km | 30 | $40/MWh, 50% | 4315 | 4287 | 2048 | 5611 | 5574 | 2663 |
| 500 km | 30 | $85/MWh, 70% | 4315 | 4287 | 2359 | 5611 | 5574 | 2974 |
| 500 km | 60 | $40/MWh, 50% | 4315 | 4287 | 2205 | 6906 | 6860 | 3387 |
| 500 km | 60 | $85/MWh, 70% | 4315 | 4287 | 2828 | 6906 | 6860 | 4010 |
| 1000 km | 30 | $40/MWh, 50% | 11527 | 8575 | 2980 | 14990 | 11147 | 3874 |
| 1000 km | 30 | $85/MWh, 70% | 11527 | 8575 | 3291 | 14990 | 11147 | 4186 |
| 1000 km | 60 | $40/MWh, 50% | 11527 | 8575 | 3137 | 18448 | 13720 | 4879 |
| 1000 km | 60 | $85/MWh, 70% | 11527 | 8575 | 3760 | 18448 | 13720 | 5501 |
| 2000 km | 30 | $40/MWh, 50% | 40326 | 17178 | 4844 | 52439 | 22332 | 6298 |
| 2000 km | 30 | $85/MWh, 70% | 40326 | 17178 | 5155 | 52439 | 22332 | 6609 |
| 2000 km | 60 | $40/MWh, 50% | 40326 | 17178 | 5002 | 64537 | 27485 | 7861 |
| 2000 km | 60 | $85/MWh, 70% | 40326 | 17178 | 5624 | 64537 | 27485 | 8484 |

The converter losses of the HVDC link are a running cost the capital figures leave out: 0.5 to 1 % of the rated power at each of the two stations. Cost of the losses of one bipole, $ million:

| Years | Energy price, loading | Converter losses |
|:---|:---|:---|
| 30 | $40/MWh, 50% | 105-210 |
| 30 | $40/MWh, 70% | 147-294 |
| 30 | $85/MWh, 50% | 223-447 |
| 30 | $85/MWh, 70% | 313-625 |
| 60 | $40/MWh, 50% | 210-420 |
| 60 | $40/MWh, 70% | 294-589 |
| 60 | $85/MWh, 50% | 447-894 |
| 60 | $85/MWh, 70% | 625-1251 |

## {{s:id02050}} — Five Whole Systems

Each system is rebuilt for 12 or 12.5 Hz and compared with itself at its present frequency. The figure for each cost block is the difference, in $ million, over the period shown, undiscounted: positive means the 12 Hz system costs more. The blocks are the transformer fleet (section 7 scaled to the peak load), the long corridors (each built as the cheaper of AC and HVDC, section 8b; the corridor cost scales linearly with the power carried), the extra vault cost of the bigger transformers in dense areas (DOE vault costs), the converters at ties with neighbouring grids, and the customer edge (rectifier and inverter sub-panel per household). Version 1 has sourced inputs only in the cost of losses; version 2 adds maintenance and spares. How each input was obtained, sourced or inferred, is recorded in the inputs list of the generated results.

| System | Years | Case | Fleet | Corridors | Dense areas | Ties | Customer edge | Total v1 | Total v2 |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| America | 30 | $40/MWh, 50% | 702611 | 0 | 46538 | 9865 | 9180 | 768194 | 1015939 |
| America | 30 | $85/MWh, 70% | 706760 | 0 | 33242 | 16965 | 9180 | 766147 | 943735 |
| America | 60 | $40/MWh, 50% | 868140 | 0 | 46538 | 13460 | 9180 | 937319 | 1362031 |
| America | 60 | $85/MWh, 70% | 1029890 | 0 | 33242 | 27661 | 9180 | 1099973 | 1404503 |
| Germany | 30 | $86/MWh, 50% | 88923 | -55 | 4408 | 15964 | 2768 | 112008 | 138875 |
| Germany | 30 | $170/MWh, 70% | 102558 | -162 | 3149 | 31543 | 2768 | 139855 | 159757 |
| Germany | 60 | $86/MWh, 50% | 124363 | -55 | 4408 | 24779 | 2768 | 156262 | 202625 |
| Germany | 60 | $170/MWh, 70% | 166913 | -162 | 3149 | 55936 | 2768 | 228604 | 262969 |
| Zambia | 30 | $25/MWh, 50% | 1860 | -6 | 76 | 374 | 135 | 2437 | 3227 |
| Zambia | 30 | $40/MWh, 70% | 1555 | -6 | 54 | 496 | 135 | 2234 | 2824 |
| Zambia | 60 | $25/MWh, 50% | 2160 | -6 | 76 | 472 | 135 | 2836 | 4197 |
| Zambia | 60 | $40/MWh, 70% | 1997 | -6 | 54 | 717 | 135 | 2896 | 3917 |
| Hong Kong | 30 | $120/MWh, 50% | 10892 | 0 | 598 | 1496 | 182 | 13169 | 15981 |
| Hong Kong | 30 | $180/MWh, 70% | 11253 | 0 | 427 | 2537 | 182 | 14399 | 16463 |
| Hong Kong | 60 | $120/MWh, 50% | 16125 | 0 | 598 | 2442 | 182 | 19348 | 24202 |
| Hong Kong | 60 | $180/MWh, 70% | 18464 | 0 | 427 | 4524 | 182 | 23597 | 27167 |
| Japan | 30 | $85/MWh, 50% | 186341 | 0 | 10946 | 0 | 3780 | 201068 | 252904 |
| Japan | 30 | $160/MWh, 70% | 207944 | 0 | 7819 | 0 | 3780 | 219543 | 256569 |
| Japan | 60 | $85/MWh, 50% | 260085 | 0 | 10946 | 0 | 3780 | 274811 | 363710 |
| Japan | 60 | $160/MWh, 70% | 335461 | 0 | 7819 | 0 | 3780 | 347060 | 410559 |

Scenario B: the same systems with a 12 Hz distribution unit (500 kVA and smaller) priced at 1.4 times its 60 Hz unit, the ratio the book's own 500 kVA figures give (the other sizes keep the 50 MVA ratio; losses unchanged). Differences in $ million; fleet and totals:

| System | Years | Case | Fleet, A | Fleet, B | Total v1, B | Total v2, B |
|:---|:---|:---|:---|:---|:---|:---|
| America | 30 | $40/MWh, 50% | 702611 | 400970 | 466553 | 617774 |
| America | 30 | $85/MWh, 70% | 706760 | 491302 | 550689 | 659331 |
| America | 60 | $40/MWh, 50% | 868140 | 566500 | 635678 | 873373 |
| America | 60 | $85/MWh, 70% | 1029890 | 814433 | 884515 | 1055462 |
| Germany | 30 | $86/MWh, 50% | 88923 | 58885 | 81970 | 99225 |
| Germany | 30 | $170/MWh, 70% | 102558 | 81102 | 118400 | 131436 |
| Germany | 60 | $86/MWh, 50% | 124363 | 94325 | 126224 | 153964 |
| Germany | 60 | $170/MWh, 70% | 166913 | 145458 | 207148 | 228211 |
| Zambia | 30 | $25/MWh, 50% | 1860 | 984 | 1562 | 2071 |
| Zambia | 30 | $40/MWh, 70% | 1555 | 930 | 1608 | 1998 |
| Zambia | 60 | $25/MWh, 50% | 2160 | 1284 | 1961 | 2778 |
| Zambia | 60 | $40/MWh, 70% | 1997 | 1371 | 2270 | 2904 |
| Hong Kong | 30 | $120/MWh, 50% | 10892 | 7714 | 9990 | 11785 |
| Hong Kong | 30 | $180/MWh, 70% | 11253 | 8983 | 12129 | 13466 |
| Hong Kong | 60 | $120/MWh, 50% | 16125 | 12947 | 16169 | 19053 |
| Hong Kong | 60 | $180/MWh, 70% | 18464 | 16194 | 21326 | 23489 |
| Japan | 30 | $85/MWh, 50% | 186341 | 123103 | 137829 | 169429 |
| Japan | 30 | $160/MWh, 70% | 207944 | 162774 | 174373 | 196944 |
| Japan | 60 | $85/MWh, 50% | 260085 | 196846 | 211573 | 261265 |
| Japan | 60 | $160/MWh, 70% | 335461 | 290291 | 301890 | 337384 |

The customer edge in the whole-system totals. The main case is turnover with no premium (0 times): legacy appliances are replaced in the ordinary course by ones that run on 380 V DC, at no extra price, and the present grid pays nothing at its edge either. The other rows charge a premium for the replacement, equal to 0, 0.5, 1, 2, 4 times the sub-panel the first design used (midpoint $450; the premium is not sourced, so the multiples show how much it matters); 1 time is the cost of the inverter sub-panel. The 12 Hz edge has no silicon in any of these, so the embargo tables do not change between them. Differences from the present-frequency system, $ million:

| System | Years | Case | Replacement | Total v1, A | Total v2, A | Total v1, B | Total v2, B |
|:---|:---|:---|:---|:---|:---|:---|:---|
| America | 30 | $40/MWh, 50% | 0x | 768194 | 1015939 | 466553 | 617774 |
| America | 30 | $40/MWh, 50% | 0.5x | 798794 | 1046539 | 497153 | 648374 |
| America | 30 | $40/MWh, 50% | 1x | 829394 | 1077139 | 527753 | 678974 |
| America | 30 | $40/MWh, 50% | 2x | 890594 | 1138339 | 588953 | 740174 |
| America | 30 | $40/MWh, 50% | 4x | 1012994 | 1260739 | 711353 | 862574 |
| America | 30 | $85/MWh, 70% | 0x | 766147 | 943735 | 550689 | 659331 |
| America | 30 | $85/MWh, 70% | 0.5x | 796747 | 974335 | 581289 | 689931 |
| America | 30 | $85/MWh, 70% | 1x | 827347 | 1004935 | 611889 | 720531 |
| America | 30 | $85/MWh, 70% | 2x | 888547 | 1066135 | 673089 | 781731 |
| America | 30 | $85/MWh, 70% | 4x | 1010947 | 1188535 | 795489 | 904131 |
| America | 60 | $40/MWh, 50% | 0x | 937319 | 1362031 | 635678 | 873373 |
| America | 60 | $40/MWh, 50% | 0.5x | 967919 | 1392631 | 666278 | 903973 |
| America | 60 | $40/MWh, 50% | 1x | 998519 | 1423231 | 696878 | 934573 |
| America | 60 | $40/MWh, 50% | 2x | 1059719 | 1484431 | 758078 | 995773 |
| America | 60 | $40/MWh, 50% | 4x | 1182119 | 1606831 | 880478 | 1118173 |
| America | 60 | $85/MWh, 70% | 0x | 1099973 | 1404503 | 884515 | 1055462 |
| America | 60 | $85/MWh, 70% | 0.5x | 1130573 | 1435103 | 915115 | 1086062 |
| America | 60 | $85/MWh, 70% | 1x | 1161173 | 1465703 | 945715 | 1116662 |
| America | 60 | $85/MWh, 70% | 2x | 1222373 | 1526903 | 1006915 | 1177862 |
| America | 60 | $85/MWh, 70% | 4x | 1344773 | 1649303 | 1129315 | 1300262 |
| Germany | 30 | $86/MWh, 50% | 0x | 112008 | 138875 | 81970 | 99225 |
| Germany | 30 | $86/MWh, 50% | 0.5x | 121233 | 148100 | 91195 | 108450 |
| Germany | 30 | $86/MWh, 50% | 1x | 130458 | 157325 | 100420 | 117675 |
| Germany | 30 | $86/MWh, 50% | 2x | 148908 | 175775 | 118870 | 136125 |
| Germany | 30 | $86/MWh, 50% | 4x | 185808 | 212675 | 155770 | 173025 |
| Germany | 30 | $170/MWh, 70% | 0x | 139855 | 159757 | 118400 | 131436 |
| Germany | 30 | $170/MWh, 70% | 0.5x | 149080 | 168982 | 127625 | 140661 |
| Germany | 30 | $170/MWh, 70% | 1x | 158305 | 178207 | 136850 | 149886 |
| Germany | 30 | $170/MWh, 70% | 2x | 176755 | 196657 | 155300 | 168336 |
| Germany | 30 | $170/MWh, 70% | 4x | 213655 | 233557 | 192200 | 205236 |
| Germany | 60 | $86/MWh, 50% | 0x | 156262 | 202625 | 126224 | 153964 |
| Germany | 60 | $86/MWh, 50% | 0.5x | 165487 | 211850 | 135449 | 163189 |
| Germany | 60 | $86/MWh, 50% | 1x | 174712 | 221075 | 144674 | 172414 |
| Germany | 60 | $86/MWh, 50% | 2x | 193162 | 239525 | 163124 | 190864 |
| Germany | 60 | $86/MWh, 50% | 4x | 230062 | 276425 | 200024 | 227764 |
| Germany | 60 | $170/MWh, 70% | 0x | 228604 | 262969 | 207148 | 228211 |
| Germany | 60 | $170/MWh, 70% | 0.5x | 237829 | 272194 | 216373 | 237436 |
| Germany | 60 | $170/MWh, 70% | 1x | 247054 | 281419 | 225598 | 246661 |
| Germany | 60 | $170/MWh, 70% | 2x | 265504 | 299869 | 244048 | 265111 |
| Germany | 60 | $170/MWh, 70% | 4x | 302404 | 336769 | 280948 | 302011 |
| Zambia | 30 | $25/MWh, 50% | 0x | 2437 | 3227 | 1562 | 2071 |
| Zambia | 30 | $25/MWh, 50% | 0.5x | 2887 | 3677 | 2012 | 2521 |
| Zambia | 30 | $25/MWh, 50% | 1x | 3337 | 4127 | 2462 | 2971 |
| Zambia | 30 | $25/MWh, 50% | 2x | 4237 | 5027 | 3362 | 3871 |
| Zambia | 30 | $25/MWh, 50% | 4x | 6037 | 6827 | 5162 | 5671 |
| Zambia | 30 | $40/MWh, 70% | 0x | 2234 | 2824 | 1608 | 1998 |
| Zambia | 30 | $40/MWh, 70% | 0.5x | 2684 | 3274 | 2058 | 2448 |
| Zambia | 30 | $40/MWh, 70% | 1x | 3134 | 3724 | 2508 | 2898 |
| Zambia | 30 | $40/MWh, 70% | 2x | 4034 | 4624 | 3408 | 3798 |
| Zambia | 30 | $40/MWh, 70% | 4x | 5834 | 6424 | 5208 | 5598 |
| Zambia | 60 | $25/MWh, 50% | 0x | 2836 | 4197 | 1961 | 2778 |
| Zambia | 60 | $25/MWh, 50% | 0.5x | 3286 | 4647 | 2411 | 3228 |
| Zambia | 60 | $25/MWh, 50% | 1x | 3736 | 5097 | 2861 | 3678 |
| Zambia | 60 | $25/MWh, 50% | 2x | 4636 | 5997 | 3761 | 4578 |
| Zambia | 60 | $25/MWh, 50% | 4x | 6436 | 7797 | 5561 | 6378 |
| Zambia | 60 | $40/MWh, 70% | 0x | 2896 | 3917 | 2270 | 2904 |
| Zambia | 60 | $40/MWh, 70% | 0.5x | 3346 | 4367 | 2720 | 3354 |
| Zambia | 60 | $40/MWh, 70% | 1x | 3796 | 4817 | 3170 | 3804 |
| Zambia | 60 | $40/MWh, 70% | 2x | 4696 | 5717 | 4070 | 4704 |
| Zambia | 60 | $40/MWh, 70% | 4x | 6496 | 7517 | 5870 | 6504 |
| Hong Kong | 30 | $120/MWh, 50% | 0x | 13169 | 15981 | 9990 | 11785 |
| Hong Kong | 30 | $120/MWh, 50% | 0.5x | 13776 | 16589 | 10598 | 12393 |
| Hong Kong | 30 | $120/MWh, 50% | 1x | 14384 | 17196 | 11205 | 13000 |
| Hong Kong | 30 | $120/MWh, 50% | 2x | 15599 | 18411 | 12420 | 14215 |
| Hong Kong | 30 | $120/MWh, 50% | 4x | 18029 | 20841 | 14850 | 16645 |
| Hong Kong | 30 | $180/MWh, 70% | 0x | 14399 | 16463 | 12129 | 13466 |
| Hong Kong | 30 | $180/MWh, 70% | 0.5x | 15007 | 17071 | 12737 | 14074 |
| Hong Kong | 30 | $180/MWh, 70% | 1x | 15614 | 17678 | 13344 | 14681 |
| Hong Kong | 30 | $180/MWh, 70% | 2x | 16829 | 18893 | 14559 | 15896 |
| Hong Kong | 30 | $180/MWh, 70% | 4x | 19259 | 21323 | 16989 | 18326 |
| Hong Kong | 60 | $120/MWh, 50% | 0x | 19348 | 24202 | 16169 | 19053 |
| Hong Kong | 60 | $120/MWh, 50% | 0.5x | 19955 | 24810 | 16777 | 19661 |
| Hong Kong | 60 | $120/MWh, 50% | 1x | 20563 | 25417 | 17384 | 20268 |
| Hong Kong | 60 | $120/MWh, 50% | 2x | 21778 | 26632 | 18599 | 21483 |
| Hong Kong | 60 | $120/MWh, 50% | 4x | 24208 | 29062 | 21029 | 23913 |
| Hong Kong | 60 | $180/MWh, 70% | 0x | 23597 | 27167 | 21326 | 23489 |
| Hong Kong | 60 | $180/MWh, 70% | 0.5x | 24204 | 27774 | 21934 | 24096 |
| Hong Kong | 60 | $180/MWh, 70% | 1x | 24812 | 28382 | 22541 | 24704 |
| Hong Kong | 60 | $180/MWh, 70% | 2x | 26027 | 29597 | 23756 | 25919 |
| Hong Kong | 60 | $180/MWh, 70% | 4x | 28457 | 32027 | 26186 | 28349 |
| Japan | 30 | $85/MWh, 50% | 0x | 201068 | 252904 | 137829 | 169429 |
| Japan | 30 | $85/MWh, 50% | 0.5x | 213668 | 265504 | 150429 | 182029 |
| Japan | 30 | $85/MWh, 50% | 1x | 226268 | 278104 | 163029 | 194629 |
| Japan | 30 | $85/MWh, 50% | 2x | 251468 | 303304 | 188229 | 219829 |
| Japan | 30 | $85/MWh, 50% | 4x | 301868 | 353704 | 238629 | 270229 |
| Japan | 30 | $160/MWh, 70% | 0x | 219543 | 256569 | 174373 | 196944 |
| Japan | 30 | $160/MWh, 70% | 0.5x | 232143 | 269169 | 186973 | 209544 |
| Japan | 30 | $160/MWh, 70% | 1x | 244743 | 281769 | 199573 | 222144 |
| Japan | 30 | $160/MWh, 70% | 2x | 269943 | 306969 | 224773 | 247344 |
| Japan | 30 | $160/MWh, 70% | 4x | 320343 | 357369 | 275173 | 297744 |
| Japan | 60 | $85/MWh, 50% | 0x | 274811 | 363710 | 211573 | 261265 |
| Japan | 60 | $85/MWh, 50% | 0.5x | 287411 | 376310 | 224173 | 273865 |
| Japan | 60 | $85/MWh, 50% | 1x | 300011 | 388910 | 236773 | 286465 |
| Japan | 60 | $85/MWh, 50% | 2x | 325211 | 414110 | 261973 | 311665 |
| Japan | 60 | $85/MWh, 50% | 4x | 375611 | 464510 | 312373 | 362065 |
| Japan | 60 | $160/MWh, 70% | 0x | 347060 | 410559 | 301890 | 337384 |
| Japan | 60 | $160/MWh, 70% | 0.5x | 359660 | 423159 | 314490 | 349984 |
| Japan | 60 | $160/MWh, 70% | 1x | 372260 | 435759 | 327090 | 362584 |
| Japan | 60 | $160/MWh, 70% | 2x | 397460 | 460959 | 352290 | 387784 |
| Japan | 60 | $160/MWh, 70% | 4x | 447860 | 511359 | 402690 | 438184 |


The silicon-free alternative for the legacy appliances: a DC motor-generator set per household, a 3 kW permanent-magnet DC motor on the 380 V bus (through a series resistor and starter) driving a single-phase alternator. Capital $2127 (alternator $873 sourced at retail, motor inferred, plus 20 % for base and starter) against the $450 sub-panel; it passes 600 kWh a year at 65 % efficiency, so each household pays the energy lost, and brushes cost $50 every 5 years. It has no silicon, so there is no exposure in an embargo. Difference from the present-frequency system, $ million, total v1 (capital and energy lost) and v2 (with brush service), scenario A; the share column is the households that need one:

| System | Years | Case | Share | Total v1, A | Total v2, A |
|:---|:---|:---|:---|:---|:---|
| America | 30 | $40/MWh, 50% | 1 | 1110215 | 1398760 |
| America | 30 | $40/MWh, 50% | 0.25 | 853699 | 1111645 |
| America | 30 | $85/MWh, 70% | 1 | 1167485 | 1385873 |
| America | 30 | $85/MWh, 70% | 0.25 | 866481 | 1054269 |
| America | 60 | $40/MWh, 50% | 1 | 1332066 | 1838378 |
| America | 60 | $40/MWh, 50% | 0.25 | 1036006 | 1481118 |
| America | 60 | $85/MWh, 70% | 1 | 1613354 | 1999484 |
| America | 60 | $85/MWh, 70% | 0.25 | 1228318 | 1553248 |
| Germany | 30 | $86/MWh, 50% | 1 | 233397 | 272564 |
| Germany | 30 | $86/MWh, 50% | 0.25 | 142355 | 172297 |
| Germany | 30 | $170/MWh, 70% | 1 | 294625 | 326826 |
| Germany | 30 | $170/MWh, 70% | 0.25 | 178548 | 201524 |
| Germany | 60 | $86/MWh, 50% | 1 | 311826 | 382789 |
| Germany | 60 | $86/MWh, 50% | 0.25 | 195153 | 247666 |
| Germany | 60 | $170/MWh, 70% | 1 | 450928 | 509894 |
| Germany | 60 | $170/MWh, 70% | 0.25 | 284185 | 324700 |
| Zambia | 30 | $25/MWh, 50% | 1 | 7176 | 8566 |
| Zambia | 30 | $25/MWh, 50% | 0.25 | 3622 | 4561 |
| Zambia | 30 | $40/MWh, 70% | 1 | 7263 | 8454 |
| Zambia | 30 | $40/MWh, 70% | 0.25 | 3491 | 4232 |
| Zambia | 60 | $25/MWh, 50% | 1 | 8060 | 10620 |
| Zambia | 60 | $25/MWh, 50% | 0.25 | 4142 | 5802 |
| Zambia | 60 | $40/MWh, 70% | 1 | 8701 | 10922 |
| Zambia | 60 | $40/MWh, 70% | 0.25 | 4347 | 5669 |
| Hong Kong | 30 | $120/MWh, 50% | 1 | 22053 | 25675 |
| Hong Kong | 30 | $120/MWh, 50% | 0.25 | 15390 | 18405 |
| Hong Kong | 30 | $180/MWh, 70% | 1 | 24853 | 27727 |
| Hong Kong | 30 | $180/MWh, 70% | 0.25 | 17013 | 19279 |
| Hong Kong | 60 | $120/MWh, 50% | 1 | 31372 | 37846 |
| Hong Kong | 60 | $120/MWh, 50% | 0.25 | 22354 | 27613 |
| Hong Kong | 60 | $180/MWh, 70% | 1 | 38761 | 43951 |
| Hong Kong | 60 | $180/MWh, 70% | 0.25 | 27388 | 31363 |
| Japan | 30 | $85/MWh, 50% | 1 | 366324 | 434960 |
| Japan | 30 | $85/MWh, 50% | 0.25 | 242382 | 298418 |
| Japan | 30 | $160/MWh, 70% | 1 | 425507 | 479333 |
| Japan | 30 | $160/MWh, 70% | 0.25 | 271034 | 312260 |
| Japan | 60 | $85/MWh, 50% | 1 | 486203 | 608702 |
| Japan | 60 | $85/MWh, 50% | 0.25 | 327659 | 424958 |
| Japan | 60 | $160/MWh, 70% | 1 | 639867 | 736967 |
| Japan | 60 | $160/MWh, 70% | 0.25 | 420262 | 492161 |


The embargo table for each edge design. The present 60 Hz grid has no sub-panel and no edge cost, because nothing changes at its customers. The 12 Hz design changes the supply, so its legacy appliances need a provision, a transition cost that turnover reduces to nothing over time (design 0, no premium) and that new-build areas do not pay at all. Each design is shown with its extra cost over the present grid (total v1, scenario A, 30 years, low case, $ million), the saving of 12 Hz in a 5-year embargo, and the yearly probability of an event at which that saving repays the extra cost:

| System | Edge design | Extra cost | Chips only, saving | break-even | Blockade, saving | break-even |
|:---|:---|:---|:---|:---|:---|:---|
| America | inverter sub-panel in every home (the first design) | 829394 | -1905010 | never | -977010 | never |
| America | passive-only, 0x the sub-panel, turnover with no premium | 768194 | 851799 | 3.0 % | 1779799 | 1.4 % |
| America | passive-only, 0.5x the sub-panel | 798794 | 851799 | 3.1 % | 1779799 | 1.5 % |
| America | passive-only, 1x the sub-panel | 829394 | 851799 | 3.2 % | 1779799 | 1.6 % |
| America | passive-only, 2x the sub-panel | 890594 | 851799 | 3.5 % | 1779799 | 1.7 % |
| America | passive-only, 4x the sub-panel | 1012994 | 851799 | 4.0 % | 1779799 | 1.9 % |
| America | DC motor-generator set, 100 % of households | 1110215 | 851799 | 4.3 % | 1779799 | 2.1 % |
| America | DC motor-generator set, 25 % of households | 853699 | 851799 | 3.3 % | 1779799 | 1.6 % |
| Germany | inverter sub-panel in every home (the first design) | 130458 | -176623 | never | -26223 | never |
| Germany | passive-only, 0x the sub-panel, turnover with no premium | 112008 | 270170 | 1.4 % | 420570 | 0.9 % |
| Germany | passive-only, 0.5x the sub-panel | 121233 | 270170 | 1.5 % | 420570 | 1.0 % |
| Germany | passive-only, 1x the sub-panel | 130458 | 270170 | 1.6 % | 420570 | 1.0 % |
| Germany | passive-only, 2x the sub-panel | 148908 | 270170 | 1.8 % | 420570 | 1.2 % |
| Germany | passive-only, 4x the sub-panel | 185808 | 270170 | 2.3 % | 420570 | 1.5 % |
| Germany | DC motor-generator set, 100 % of households | 233397 | 270170 | 2.9 % | 420570 | 1.8 % |
| Germany | DC motor-generator set, 25 % of households | 142355 | 270170 | 1.8 % | 420570 | 1.1 % |
| Zambia | inverter sub-panel in every home (the first design) | 3337 | 10792 | 1.0 % | 21544 | 0.5 % |
| Zambia | passive-only, 0x the sub-panel, turnover with no premium | 2437 | 17568 | 0.5 % | 28320 | 0.3 % |
| Zambia | passive-only, 0.5x the sub-panel | 2887 | 17568 | 0.5 % | 28320 | 0.3 % |
| Zambia | passive-only, 1x the sub-panel | 3337 | 17568 | 0.6 % | 28320 | 0.4 % |
| Zambia | passive-only, 2x the sub-panel | 4237 | 17568 | 0.8 % | 28320 | 0.5 % |
| Zambia | passive-only, 4x the sub-panel | 6037 | 17568 | 1.1 % | 28320 | 0.7 % |
| Zambia | DC motor-generator set, 100 % of households | 7176 | 17568 | 1.4 % | 28320 | 0.8 % |
| Zambia | DC motor-generator set, 25 % of households | 3622 | 17568 | 0.7 % | 28320 | 0.4 % |
| Hong Kong | inverter sub-panel in every home (the first design) | 14384 | -38025 | never | -25225 | never |
| Hong Kong | passive-only, 0x the sub-panel, turnover with no premium | 13169 | 0 | never | 12800 | 3.4 % |
| Hong Kong | passive-only, 0.5x the sub-panel | 13776 | 0 | never | 12800 | 3.6 % |
| Hong Kong | passive-only, 1x the sub-panel | 14384 | 0 | never | 12800 | 3.7 % |
| Hong Kong | passive-only, 2x the sub-panel | 15599 | 0 | never | 12800 | 4.1 % |
| Hong Kong | passive-only, 4x the sub-panel | 18029 | 0 | never | 12800 | 4.7 % |
| Hong Kong | DC motor-generator set, 100 % of households | 22053 | 0 | never | 12800 | 5.7 % |
| Hong Kong | DC motor-generator set, 25 % of households | 15390 | 0 | never | 12800 | 4.0 % |
| Japan | inverter sub-panel in every home (the first design) | 226268 | -399262 | never | -264862 | never |
| Japan | passive-only, 0x the sub-panel, turnover with no premium | 201068 | 0 | never | 134400 | 5.0 % |
| Japan | passive-only, 0.5x the sub-panel | 213668 | 0 | never | 134400 | 5.3 % |
| Japan | passive-only, 1x the sub-panel | 226268 | 0 | never | 134400 | 5.6 % |
| Japan | passive-only, 2x the sub-panel | 251468 | 0 | never | 134400 | 6.2 % |
| Japan | passive-only, 4x the sub-panel | 301868 | 0 | never | 134400 | 7.5 % |
| Japan | DC motor-generator set, 100 % of households | 366324 | 0 | never | 134400 | 9.1 % |
| Japan | DC motor-generator set, 25 % of households | 242382 | 0 | never | 134400 | 6.0 % |


Transport and installation of the large units. The totals above price what a transformer costs to buy and to run; they do not carry the cost of moving it to its site. The DOE puts logistics and transport at 3 to 20 percent of the price of a large power transformer, and a one-piece unit needs heavy haulers, route studies, permits and often special rail cars. The 12 Hz units weigh 3.95 times as much, so shipped at the same rate per tonne they cost 3.95 times as much to move; the book's modular design ships ordinary flatbed loads, which should cost less per tonne, by an amount that is not sourced, so three rates are shown (0.25, 0.4, 1 of the heavy-haul rate per tonne). Site assembly of the modules is added at 2 % of the 12 Hz price. The 500 MVA and 50 MVA tiers are the only ones counted; distribution units go by ordinary truck in both grids. Extra cost of the 12 Hz system over the present one from this item alone, $ million, low and high DOE share, added to the totals above:

| System | DOE share | 12 Hz freight at 0.25 of heavy-haul rate | 12 Hz freight at 0.4 of heavy-haul rate | 12 Hz freight at 1 of heavy-haul rate |
|:---|:---|:---|:---|:---|
| America | low | 3939 | 5402 | 11253 |
| America | high | 3832 | 10365 | 36496 |
| Germany | low | 392 | 538 | 1121 |
| Germany | high | 382 | 1032 | 3634 |
| Zambia | low | 11 | 16 | 33 |
| Zambia | high | 11 | 30 | 106 |
| Hong Kong | low | 42 | 57 | 119 |
| Hong Kong | high | 40 | 109 | 385 |
| Japan | low | 826 | 1132 | 2359 |
| Japan | high | 803 | 2173 | 7651 |


12 Hz AC straight to the house, with no compound rectifier and no DC bus. The rectifier ($68 a home) goes, and so does the DC bus that lets solar and batteries connect without inverters (not priced). What comes in its place is a cost the DC bus avoided: appliances that cannot run on 12 Hz (motors, switching supplies without enough hold-up capacitance, lighting that flickers, small linear transformers) have no mass-market 12 Hz version, so the replacement carries a premium, and a share of a household's appliances needs it at a set cost of $1485 (the book's own 15 % to 40 % of Part V). If households make their own 12 Hz adjustments and adaptations at no cost to the system (0 %, the author's assumption, the same one the DC bus makes at turnover), the saving is the rectifier alone; the cost moves to the households and is not counted as a system cost. Extra cost over the main case, total v1, $ million, scenario A, any period (a one-off cost; negative is a saving):

| System | 0 % of appliances replaced | 15 % of appliances replaced | 40 % of appliances replaced |
|:---|:---|:---|:---|
| America | -9180 | 21114 | 71604 |
| Germany | -2768 | 6365 | 21586 |
| Zambia | -135 | 310 | 1053 |
| Hong Kong | -182 | 419 | 1422 |
| Japan | -3780 | 8694 | 29484 |

## {{s:id02054}} — What Would Parity Take?

The question: is there a setting of the model at which the 12 Hz transformer fleet costs no more than the 60 Hz fleet, before any value is put on resilience or access. Per 1,000 MW of peak, 30 and 60 years, IF 12 Hz against grain-oriented 60 Hz, scenario A, in $ million: the extra purchase price, the extra no-load loss, and the extra load loss, and the price factor the whole fleet would need (held with its losses as modelled) to equal the 60 Hz fleet. A factor below 1 means that even a free-of-charge premium is not enough: the 12 Hz unit would have to be cheaper than the 60 Hz one to repay its extra losses.

| Loading | Price | Years | Extra purchase | Extra no-load loss | Extra load loss | Price factor needed (now 2.41) |
|:---|:---|:---|:---|:---|:---|:---|
| 50 % | $40/MWh | 30 | 707 | 153 | 65 | 0.56 |
| 50 % | $40/MWh | 60 | 707 | 306 | 130 | 0.13 |
| 50 % | $85/MWh | 30 | 707 | 325 | 138 | 0.08 |
| 50 % | $85/MWh | 60 | 707 | 651 | 276 | -0.85 |
| 70 % | $40/MWh | 30 | 505 | 109 | 91 | 0.44 |
| 70 % | $40/MWh | 60 | 505 | 219 | 182 | -0.12 |
| 70 % | $85/MWh | 30 | 505 | 232 | 193 | -0.19 |
| 70 % | $85/MWh | 60 | 505 | 465 | 387 | -1.38 |

Where the extra cost sits, by size of unit (50 %% loading, $40/MWh, 30 years, per 1,000 MW, $ million): purchase / no-load loss / load loss.

| Unit | Purchase | No-load loss | Load loss |
|:---|:---|:---|:---|
| 500 MVA | 52 | 13 | 9 |
| 50 MVA | 101 | 23 | 14 |
| 500 kVA | 191 | 41 | 17 |
| 100 kVA | 182 | 38 | 13 |
| 25 kVA | 181 | 37 | 11 |

One setting that does move it: aluminum windings at distribution (the book prices a 12 Hz 500 kVA with aluminum at 0.88 of the imported unit, and aluminum's resistivity makes the load loss 1.58 times higher). Extra cost of the whole 1,000 MW fleet over 30 years, $ million, scenario C (aluminum 12 Hz at 500 kVA and smaller, against copper 60 Hz):

| Loading | Price | Scenario A | Scenario C |
|:---|:---|:---|:---|
| 50 % | $40/MWh | 925 | 381 |
| 50 % | $85/MWh | 1171 | 690 |
| 70 % | $40/MWh | 706 | 356 |
| 70 % | $85/MWh | 931 | 670 |

## {{s:id02055}} — Two Apples-to-Apples Comparisons

The 12 Hz design is compared with two other systems, separately. First, with the present 60 Hz grid: both deliver electricity to the same customers, and each row counts the same blocks in both (transformer fleet, long corridors, ties, dense-area vaults, customer edge), with the present grid paying nothing at its edge or ties because nothing there changes for it. Second, with the proposed all-DC grid of Part III, which replaces every transformer with a solid-state transformer or converter (price per kVA from the book's 500 kVA figure and the MISO converter, efficiency per stage from the book's table, life 10 to 20 years, ties as silicon converters, no rectifier because DC arrives, customer edge the same turnover as the main case, corridors the same cheapest-of-AC-or-HVDC as the present grid). To keep the like-for-like, the transformers of the present and 12 Hz grids are replaced at the DOE's mean life of 32 years, so a 60-year period carries one replacement of each; the book's claim of aging immunity for IF steel is not credited. Extra cost over the present 60 Hz system, $ million, version 1 / version 2, scenario A:

| System | Years | Case | 12 Hz v1 | 12 Hz v2 | All-DC v1 | All-DC v2 | All-DC minus 12 Hz, v1 |
|:---|:---|:---|:---|:---|:---|:---|:---|
| America | 30 | $40/MWh, 50% | 768194 | 1015939 | 3242163 | 4519808 | 2473969 |
| America | 30 | $85/MWh, 70% | 766147 | 943735 | 3415659 | 4328263 | 2649512 |
| America | 60 | $40/MWh, 50% | 937319 | 1362031 | 6478866 | 8912097 | 5541547 |
| America | 60 | $85/MWh, 70% | 1099973 | 1404503 | 6825858 | 8563880 | 5725885 |
| Germany | 30 | $86/MWh, 50% | 112008 | 138875 | 421657 | 548886 | 309649 |
| Germany | 30 | $170/MWh, 70% | 139855 | 159757 | 517337 | 608215 | 377482 |
| Germany | 60 | $86/MWh, 50% | 156262 | 202625 | 837087 | 1079391 | 680825 |
| Germany | 60 | $170/MWh, 70% | 228604 | 262969 | 1028448 | 1201522 | 799844 |
| Zambia | 30 | $25/MWh, 50% | 2437 | 3227 | 8793 | 12502 | 6356 |
| Zambia | 30 | $40/MWh, 70% | 2234 | 2824 | 7630 | 10279 | 5396 |
| Zambia | 60 | $25/MWh, 50% | 2836 | 4197 | 17346 | 24410 | 14510 |
| Zambia | 60 | $40/MWh, 70% | 2896 | 3917 | 15020 | 20066 | 12125 |
| Hong Kong | 30 | $120/MWh, 50% | 13169 | 15981 | 51561 | 65024 | 38392 |
| Hong Kong | 30 | $180/MWh, 70% | 14399 | 16463 | 56479 | 66096 | 42079 |
| Hong Kong | 60 | $120/MWh, 50% | 19348 | 24202 | 102643 | 128283 | 83295 |
| Hong Kong | 60 | $180/MWh, 70% | 23597 | 27167 | 112479 | 130793 | 88882 |
| Japan | 30 | $85/MWh, 50% | 201068 | 252904 | 865797 | 1133651 | 664729 |
| Japan | 30 | $160/MWh, 70% | 219543 | 256569 | 1022160 | 1213485 | 802617 |
| Japan | 60 | $85/MWh, 50% | 274811 | 363710 | 1731593 | 2241713 | 1456782 |
| Japan | 60 | $160/MWh, 70% | 347060 | 410559 | 2044320 | 2408691 | 1697260 |

## {{s:id02056}} — A Bottom-Up Price

The book prices a 12 Hz 50 MVA unit at 2.41 times the 60 Hz unit. A bottom-up price shows how much of that the materials explain. The 60 Hz unit has 28 t of grain-oriented core steel ($3000 to $6000 a tonne, the book's) and the 12 Hz unit 105 t of IF steel ($800 to $1050 a tonne): the two cores cost about the same, because the 12 Hz steel is almost four times the mass at about a fifth of the price. The windings and the tank do not net out: the copper mass grows with the core (3.75 times) and the tank, oil and structure with the 3/4 power of it (2.69 times). The rest of the price (labour, test, bushings, cooling, margin) is taken from the 60 Hz unit's price after its materials are subtracted, and scaled by a factor for the 12 Hz unit.

| End of range | GOES materials ($ million) | 12 Hz materials | Rest of the GOES price | Rest-of-price factor needed to match the book's price | 12 Hz over 60 Hz at rest x1 | 12 Hz over 60 Hz at rest x1.5 | 12 Hz over 60 Hz at rest x2 |
|:---|:---|:---|:---|:---|:---|:---|:---|
| low | 0.22 | 0.55 | 0.98 | 2.49 | 1.28 | 1.69 | 2.10 |
| high | 0.36 | 0.76 | 1.84 | 2.41 | 1.18 | 1.60 | 2.02 |

Read against the book's 2.41 times: the materials alone raise the price by a smaller factor, so most of the book's premium is the part of the price that is not materials (first-article design, low volume, labour and margin), which may fall with volume or be set by the market rather than by physics. Scenario D applies the bottom-up factor at every size of unit, with the losses as modelled. Extra cost of the whole 1,000 MW fleet over 30 years, $ million:

| Loading | Price | Scenario A (2.41 times) | D, rest x1 (price factor) | D, rest x1.5 (price factor) | D, rest x2 (price factor) |
|:---|:---|:---|:---|:---|:---|
| 50 % | $40/MWh | 925 | 333 (1.23) | 541 (1.64) | 748 (2.06) |
| 50 % | $85/MWh | 1171 | 579 (1.23) | 786 (1.64) | 993 (2.06) |
| 70 % | $40/MWh | 706 | 283 (1.23) | 431 (1.64) | 579 (2.06) |
| 70 % | $85/MWh | 931 | 508 (1.23) | 656 (1.64) | 804 (2.06) |

## {{s:id02057}} — The Core-Steel Trade-Off

A lower flux density in the core costs more steel, copper and tank and buys a lower no-load loss, since loss per kilogram goes as the flux density squared while the core mass rises only as its inverse to the 3/4 power. Starting from the bottom-up price of the 50 MVA unit (the non-material part of its price scaled by 1, 1.5, 2), the table gives the fleet's extra cost over the 60 Hz fleet for each flux density, per 1,000 MW over 30 years in $ million, at 50 % loading and $40/MWh and at 70 % loading and $85/MWh. The price factor and the loss factors at each flux density are in the results. The 12 Hz unit as priced runs at 1.4 T.

| Rest x | Case | 0.4 T | 0.5 T | 0.6 T | 0.7 T | 0.8 T | 0.9 T | 1.0 T | 1.1 T | 1.2 T | 1.3 T | 1.4 T | Best |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| 1 | 50 %, $40 | 354 | 307 | 281 | 269 | 266 | 269 | 276 | 287 | 300 | 316 | 333 | 0.8 T: 266 |
| 1 | 70 %, $85 | 166 | 170 | 188 | 215 | 249 | 286 | 327 | 370 | 414 | 461 | 508 | 0.4 T: 166 |
| 1.5 | 50 %, $40 | 561 | 514 | 489 | 477 | 473 | 476 | 483 | 494 | 508 | 523 | 541 | 0.8 T: 473 |
| 1.5 | 70 %, $85 | 314 | 318 | 336 | 363 | 397 | 434 | 475 | 518 | 563 | 609 | 656 | 0.4 T: 314 |
| 2 | 50 %, $40 | 769 | 722 | 696 | 684 | 681 | 683 | 691 | 702 | 715 | 731 | 748 | 0.8 T: 681 |
| 2 | 70 %, $85 | 462 | 466 | 484 | 512 | 545 | 582 | 623 | 666 | 711 | 757 | 804 | 0.4 T: 462 |

Price factor, no-load factor and load-loss factor of the 50 MVA unit at each flux density (rest x1):

| B | Price factor | No-load factor | Load-loss factor |
|:---|:---|:---|:---|
| 0.4 T | 1.82 | 0.65 | 0.67 |
| 0.5 T | 1.67 | 0.86 | 0.80 |
| 0.6 T | 1.57 | 1.08 | 0.91 |
| 0.7 T | 1.49 | 1.31 | 1.02 |
| 0.8 T | 1.43 | 1.55 | 1.13 |
| 0.9 T | 1.38 | 1.80 | 1.24 |
| 1.0 T | 1.34 | 2.05 | 1.34 |
| 1.1 T | 1.31 | 2.31 | 1.44 |
| 1.2 T | 1.28 | 2.57 | 1.53 |
| 1.3 T | 1.25 | 2.84 | 1.63 |
| 1.4 T | 1.23 | 3.12 | 1.72 |

## {{s:id02058}} — The Combined Case

Three levers together: a lower flux density (1.0 T and 0.8 T against the book's 1.4 T), aluminum windings at the distribution sizes (the same resistance as copper at 0.16 of the cost; the winding is larger and its volume is not priced), and the non-material part of the price brought down to 1, 1.5, 2 times the 60 Hz unit's. The fleet's extra cost over 1,000 MW and 30 years, $ million, against a copper 60 Hz fleet (the comparison the book makes) and against a 60 Hz fleet that also uses aluminum windings at distribution (the like-for-like comparison). A figure at or below zero is parity or better:

| Rest x | B | 50%, $40: against copper | against aluminum | 70%, $85: against copper | against aluminum |
|:---|:---|:---|:---|:---|:---|
| 1 | 1.4 T | 251 | 273 | 449 | 465 |
| 1 | 1.0 T | 171 | 192 | 251 | 267 |
| 1 | 0.8 T | 141 | 163 | 160 | 175 |
| 1.5 | 1.4 T | 458 | 480 | 597 | 613 |
| 1.5 | 1.0 T | 378 | 400 | 400 | 415 |
| 1.5 | 0.8 T | 349 | 370 | 308 | 323 |
| 2 | 1.4 T | 666 | 688 | 745 | 761 |
| 2 | 1.0 T | 585 | 607 | 548 | 563 |
| 2 | 0.8 T | 556 | 578 | 456 | 471 |

## {{s:id02059}} — Parity Results in One Table

Every route to cost parity tried in this appendix, as the extra cost of the 12 Hz transformer fleet over the 60 Hz fleet, per 1,000 MW over 30 years, in $ million (zero is parity; the fleet only, with no resilience value, edge, tie or transport cost). Two cases of loading and energy price: 50 % and $40/MWh, and 70 % and $85/MWh. The percentage column divides by the cost of the 60 Hz fleet itself over the same 30 years (purchase plus losses), which is $663 million in the first case and $735 million in the second.

| Route | Section | 50 %, $40 | % of 60 Hz fleet | 70 %, $85 | % of 60 Hz fleet | Basis |
|:---|:---|:---|:---|:---|:---|:---|
| The book's prices (12 Hz unit 2.41 times) | 14 | 925 | 139% | 931 | 127% | sourced |
| Aluminum windings at distribution (12 Hz aluminum against 60 Hz copper) | 14 | 381 | 57% | 670 | 91% | scenario C; aluminum price sourced, copper share inferred |
| Bottom-up price, non-material part x1 | 16 | 333 | 50% | 508 | 69% | inferred shares |
| Bottom-up price, non-material part x2 | 16 | 748 | 113% | 804 | 109% | inferred shares |
| Bottom-up price x1 and flux density 1.0 T | 17 | 276 | 42% | 327 | 44% | inferred loss law |
| Bottom-up price x1 and flux density 0.8 T | 17 | 266 | 40% | 249 | 34% | inferred loss law |
| Bottom-up price x1 and the lowest flux density tried (0.4 T) | 17 | 354 | 53% | 166 | 23% | inferred loss law; far outside the book's design |
| Combined: x1, 1.0 T, aluminum at distribution (against copper 60 Hz) | 18 | 171 | 26% | 251 | 34% | all three levers |
| Combined: x1, 0.8 T, aluminum at distribution (against copper 60 Hz) | 18 | 141 | 21% | 160 | 22% | all three levers |
| Combined: x1, 0.8 T, aluminum at distribution (against aluminum 60 Hz) | 18 | 163 | 25% | 175 | 24% | like for like |
| Combined: x2, 0.8 T, aluminum at distribution (against copper 60 Hz) | 18 | 556 | 84% | 456 | 62% | the non-material part at the upper value |

No row reaches zero. The transformer fleet alone does not reach parity in any case tried; what remains is paid back, where it is paid back, by the resilience, embargo and lead-time results of this appendix, not by the fleet's own cost.

## {{s:id02060}} — The 12 Hz Solar and Battery Inverter

A household solar or battery system needs an inverter to put power on the grid, at 60 Hz now and at 12 Hz in a 12 Hz grid. A retail 5 kW hybrid inverter costs CAD 3000 (about $432 a kilowatt); a 6 kW system is 2592 dollars of inverter. At 12 Hz the single-phase ripple energy is five times larger, so the capacitors and filter inductors are five times larger and the price rises; no 12 Hz product exists, so the premium is inferred: none, 1.60 times (capacitors only) or 2.00 times (capacitors and magnetics). Two edge designs: a direct 12 Hz AC edge, where each house keeps an inverter that now outputs 12 Hz, and the 380 V DC bus, where the panels feed the bus through an MPPT controller costing 421 dollars (a bus unit might cost twice that) and one shared 12 Hz inverter per 20 homes exports the surplus (50 percent coincident). Extra cost over 60 Hz inverters, $ million:

| System | Households with solar | 60 Hz inverters in place | Direct 12 Hz AC: none / capacitors / and magnetics | 380 V DC bus: controller 1x / 2x |
|:---|:---|:---|:---|:---|
| America | 6000000 | 15552 | 0 / 9331 / 15552 | -583 / 1944 |
| Germany | 4800000 | 12442 | 0 / 7465 / 12442 | -467 / 1555 |
| Zambia | 10000 | 26 | 0 / 16 / 26 | -1 / 3 |
| Hong Kong | 10000 | 26 | 0 / 16 / 26 | -1 / 3 |
| Japan | 3000000 | 7776 | 0 / 4666 / 7776 | -292 / 972 |

Against the extra cost of the whole system (America 768194, Germany 112008, Japan 201068 $ million, 30 years, low case, section 9) the direct edge's 12 Hz output premium is 1.2, 6.7 and 2.3 percent at its middle value. The 380 V DC bus is roughly neutral: the charge controller costs a fifth of an inverter, but the shared exporting 12 Hz inverter costs about as much as the household inverters it replaces, so the result is a small saving or a small cost depending on the controller's price.

## {{s:id02061}} — Parity With Everything Counted

The generous case, with every reasonable assumption taken in the 12 Hz grid's favour: the fleet as in the combined case (the non-material part of the price equal to 60 Hz's, a flux density of 0.8 T, aluminum windings at distribution, against a copper 60 Hz fleet); transport and installation at the lowest rate tried (the modules on ordinary flatbeds at a quarter of the heavy-haul rate) and the lowest DOE share; the customer edge as direct 12 Hz AC with households adapting at their own cost (no rectifier and no DC bus, the 0 %% case of section 13; this is the one assumption that removes a cost the 380 V DC bus design carries); corridors, dense-area vaults and ties as modelled; each system's lower energy price and 50 %% loading; 30 years. Against that cost, the benefits: the ordinary-year transformer wait that the 12 Hz grid avoids by building locally (a certain saving, in every year), and, for the chance of a five-year event, the saving per event of a chips-only embargo, a GOES embargo and a blockade. The last three columns give the yearly probability of such an event at which the 12 Hz grid breaks even ($ million):

| System | Fleet | Transport | Corridors, vaults, ties | Gross extra | Wait saved over 30 years | Net extra | Saving per event: chips / GOES / blockade | Break-even yearly probability: chips / GOES / blockade |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| America | 107194 | 3939 | 56403 | 167536 | 0 | 167536 | 851799 / 742400 / 1779799 | 0.7 % / 0.8 % / 0.3 % |
| Germany | 15159 | 392 | 20317 | 35868 | 0 | 35868 | 270170 / 120320 / 420570 | 0.4 % / 1.0 % / 0.3 % |
| Zambia | 269 | 11 | 443 | 723 | 20160 | -19437 | 17568 / 8602 / 28320 | none needed / none needed / none needed |
| Hong Kong | 1955 | 42 | 2094 | 4091 | 0 | 4091 | 0 / 10240 / 12800 | never / 1.3 % / 1.1 % |
| Japan | 31709 | 826 | 10946 | 43481 | 0 | 43481 | 0 / 107520 / 134400 | never / 1.3 % / 1.1 % |

A net extra at or below zero means the 12 Hz grid costs no more than the present one even with no event at all. Everywhere else the table says how likely a five-year event must be for the 12 Hz grid to pay for itself; the book's case is that a blockade or a steel embargo is more likely than that over thirty years.

## {{s:id02062}} — Data Centers and Rapid Expansion

Where a grid must grow quickly, as American data-center demand is making it, the transformer wait is a cost of its own: every megawatt waiting for a transformer is a megawatt of data center not yet earning. The wait for the two high-voltage tiers a campus connects through is 1.38 years shorter at 50 MVA (24 months imported against 7.5 months built locally at 12 Hz) and 2.00 years shorter at 500 MVA (36 against 12 months). The extra cost of the 12 Hz transformers at those two tiers is $213 million per gigawatt over 30 years at the book's prices and $60 million per gigawatt in the generous case. The value of a megawatt energized a year earlier is inferred ($1/2/5 million per megawatt-year: colocation rents at the low end, compute at the high end), and so is the growth of the load (4/8/12 GW a year, from memory of the 2024 national laboratory report; neither is sourced yet). Value of the avoided wait per gigawatt connected, $ million, against the extra cost per gigawatt:

| Tier waited for | Avoided wait (years) | Value per MW-year ($ million) | Value of the wait avoided, per GW | Extra cost per GW, book prices | Extra cost per GW, generous | Value over generous cost | Break-even value per MW-year, book / generous ($ million) |
|:---|:---|:---|:---|:---|:---|:---|:---|
| 50 MVA | 1.38 | 1 | 1375 | 213 | 60 | 23 times | 0.15 / 0.04 |
| 50 MVA | 1.38 | 2 | 2750 | 213 | 60 | 46 times | 0.15 / 0.04 |
| 50 MVA | 1.38 | 5 | 6875 | 213 | 60 | 114 times | 0.15 / 0.04 |
| 500 MVA | 2.00 | 1 | 2000 | 213 | 60 | 33 times | 0.11 / 0.03 |
| 500 MVA | 2.00 | 2 | 4000 | 213 | 60 | 67 times | 0.11 / 0.03 |
| 500 MVA | 2.00 | 5 | 10000 | 213 | 60 | 166 times | 0.11 / 0.03 |

At 8 GW a year the value of the avoided wait in a year's additions is $22000 to $32000 million at the middle value of a megawatt-year, against an extra cost of $481 to $1703 million. Three limits: the benefit exists only for load that connects through 12 Hz substations (a data center on a 12 Hz grid needs its own conversion; its 380 V DC power architecture is the natural match, but no source has been read for that), the generation and the lines must also be ready or the transformer is not the bottleneck, and the book's wait for the local workshop (6 to 9 months) is the book's claim, not a delivery record.

The same premium measured two ways that fit a data center. First against the cost of the 60 Hz transformers it replaces at those two tiers (per gigawatt, 30 years, 50 % loading, $40/MWh: purchase $108 million, no-load loss $17 million, load loss $33 million, total $158 million). Second against the cost of the data center itself, at $8/10/12 million per megawatt of IT load (inferred), which is $8/10/12 billion a gigawatt before the computing equipment:

| Premium | Extra cost per GW ($ million) | Share of the 60 Hz transformers at these tiers | Share of the data center, at $8/10/12 million per MW |
|:---|:---|:---|:---|
| Book prices | 213 | 134 % | 2.7 % / 2.1 % / 1.8 % |
| Generous case | 60 | 38 % | 0.8 % / 0.6 % / 0.5 % |

On the transformers the premium is 38 to 134 % of their cost, but of the data center it serves it is 1.8 to 2.7 % at book prices and 0.5 to 0.8 % in the generous case, and the connection arrives 1.4 to 2.0 years earlier.

## {{s:id02051}} — Resilience and the Transformer Wait

Two costs the totals leave out. First, the wait for a replacement transformer: in an ordinary year a failed unit leaves its customers dark until it is replaced. The fraction of the load dark on average is the failure rate times the wait, times the share of a failed unit's load that goes dark at its tier. Second, a supply-chain breakdown or war that cuts imports for D years and silicon for D plus one: the present-frequency grid lets failed transformers accumulate and loses its HVDC corridors, while the 12 Hz grid rebuilds transformers locally and has no silicon in its backbone, its ties (rotary) or, in the main case, its customers' appliances (turnover). Energy not served is valued at the gross domestic product per kilowatt-hour consumed. Every input here is inferred and its working is in the inputs list; the probability of an event is not assumed, the break-even probability is computed instead.

Zambia in an ordinary year, with a failure rate of 3 % (three times the fleet average):

| Replacement | Load dark on average | Energy not served (GWh a year) | Cost ($ million a year) | 30 years ($ million) |
|:---|:---|:---|:---|:---|
| imported, no spares | 4.95 % | 711 | 1386 | 41580 |
| imported, with 3 % spares | 2.40 % | 345 | 672 | 20160 |
| built locally at 12 Hz, 3 % spares | 0.00 % | 0 | 0 | 0 |

The same wait for all five systems (failure rate 1 %, Zambia 3 %; the waits are the book's and the DOE's, the same everywhere, which flatters countries with a home transformer industry; the value of lost load is each country's GDP per kWh). Cost in $ million a year, and the saving of 12 Hz, built locally, over imported units with spares, over 30 years against the extra cost of the 12 Hz system (total v1, scenario A and B, low case):

| System | Imported, no spares | Imported, 3 % spares | Built locally at 12 Hz | Saving over 30 years | Extra cost v1, A and B, 30 years | Repays? |
|:---|:---|:---|:---|:---|:---|:---|
| America | 478500 | 0 | 0 | 0 | 768194 and 466553 | no |
| Germany | 77550 | 0 | 0 | 0 | 112008 and 81970 | no |
| Zambia | 1386 | 672 | 0 | 20160 | 2437 and 1562 | yes |
| Hong Kong | 6600 | 0 | 0 | 0 | 13169 and 9990 | no |
| Japan | 69300 | 0 | 0 | 0 | 201068 and 137829 | no |

Read the table with care: at a 1 % failure rate, 3 % spares cover every wait of up to three years, so a system that holds them has no wait, and the cost of the wait is then the cost of the spares (already in total v2). The saving column compares 12 Hz units with no spares against imported units with spares, so a negative figure means only that the spares buy the wait off more cheaply than the 12 Hz system's extra cost does; it does not count the spares' purchase price. Zambia's 3 % failure rate is the case spares cannot cover.

The customer edge against embargo. The main case is turnover with no premium; the 12 Hz grid has no silicon at the edge beyond passive diode bridges and no exposure in an embargo. A premium for the replacement, as a multiple of the inverter sub-panel ($450 midpoint) the first design used, is not sourced and is shown from none to four times. The first column is the extra cost of the 12 Hz system, total v1, scenario A, low case, 30 years, adjusted; the break-even is the yearly probability of a 5-year event at which the saving repays it.

| System | Replacement cost against the sub-panel | Extra cost v1 ($ million) | Break-even, chips only | Break-even, blockade |
|:---|:---|:---|:---|:---|
| America | 0x | 768194 | 3.0 % | 1.4 % |
| America | 0.5x | 798794 | 3.1 % | 1.5 % |
| America | 1x | 829394 | 3.2 % | 1.6 % |
| America | 2x | 890594 | 3.5 % | 1.7 % |
| America | 4x | 1012994 | 4.0 % | 1.9 % |
| Germany | 0x | 112008 | 1.4 % | 0.9 % |
| Germany | 0.5x | 121233 | 1.5 % | 1.0 % |
| Germany | 1x | 130458 | 1.6 % | 1.0 % |
| Germany | 2x | 148908 | 1.8 % | 1.2 % |
| Germany | 4x | 185808 | 2.3 % | 1.5 % |
| Zambia | 0x | 2437 | 0.5 % | 0.3 % |
| Zambia | 0.5x | 2887 | 0.5 % | 0.3 % |
| Zambia | 1x | 3337 | 0.6 % | 0.4 % |
| Zambia | 2x | 4237 | 0.8 % | 0.5 % |
| Zambia | 4x | 6037 | 1.1 % | 0.7 % |
| Hong Kong | 0x | 13169 | never | 3.4 % |
| Hong Kong | 0.5x | 13776 | never | 3.6 % |
| Hong Kong | 1x | 14384 | never | 3.7 % |
| Hong Kong | 2x | 15599 | never | 4.1 % |
| Hong Kong | 4x | 18029 | never | 4.7 % |
| Japan | 0x | 201068 | never | 5.0 % |
| Japan | 0.5x | 213668 | never | 5.3 % |
| Japan | 1x | 226268 | never | 5.6 % |
| Japan | 2x | 251468 | never | 6.2 % |
| Japan | 4x | 301868 | never | 7.5 % |

Zambia's chips-only result if its ties had been built as silicon converters instead of the book's rotary sets, against the capacity of the ties and the share of them that is imports it depends on (this table is kept to show how much the design choice is worth). Saving of the 12 Hz system per event in $ million, without / with the inverter sub-panel; positive favours 12 Hz. The corridor stays at 1,000 MW.

| Ties (MW) | Dependence | 3 years | 5 years |
|:---|:---|:---|:---|
| 500 | 0.25 | 6125 / 2975 | 13176 / 6400 |
| 500 | 0.5 | 4083 / 933 | 8784 / 2008 |
| 500 | 0.75 | 2042 / -1108 | 4392 / -2384 |
| 1000 | 0.25 | 4083 / 933 | 8784 / 2008 |
| 1000 | 0.5 | 0 / -3150 | 0 / -6776 |
| 1000 | 0.75 | -4083 / -7233 | -8784 / -15560 |
| 1500 | 0.25 | 2042 / -1108 | 4392 / -2384 |
| 1500 | 0.5 | -4083 / -7233 | -8784 / -15560 |
| 1500 | 0.75 | -10209 / -13359 | -21960 / -28736 |

The wait for silicon in an ordinary year, where capacity is short and waits for silicon run 2 times the waits for transformers (the author's premise: chips and valves take longer to come back than steel). Present grid: its HVDC corridors lose half their flow while a converter station waits 72 months for parts, two stations a bipole, failure rate 0.01 a year. 12 Hz grid: the customer inverter modules, 6 months; the ties are rotary and the backbone has no silicon. Cost in $ million a year:

| System | Load dark, present (HVDC) | Load dark, 12 Hz with the sub-panel (main case: none) | Cost, present | Cost, 12 Hz with the sub-panel |
|:---|:---|:---|:---|:---|
| America | 0.32 % | 0.31 % | 94084 | 88813 |
| Germany | 0.63 % | 0.31 % | 29841 | 14394 |
| Zambia | 2.72 % | 0.61 % | 762 | 172 |
| Hong Kong | 0.00 % | 0.31 % | 0 | 1225 |
| Japan | 0.00 % | 0.31 % | 0 | 12863 |

Silicon back after one year (the first model) against 2 years (main), saving of 12 Hz in a 5-year chips-only embargo with the inverter sub-panel, $ million:

| System | 1 year | 2 years |
|:---|:---|:---|
| America | -1282525 | -1905010 |
| Germany | -118910 | -176623 |
| Zambia | 7631 | 10792 |
| Hong Kong | -25600 | -38025 |
| Japan | -268798 | -399262 |

Steel embargoes. Grain-oriented steel (GOES) is the easier one to embargo: about a dozen mills in the world make it, and a country without one has no other source. Non-oriented steel (NOES) is made in most industrial countries and other grades can stand in. The model lets an embargo cut 80 % of a GOES supply and 30 % of a NOES supply (both inferred). A GOES embargo hits the present grid, whose transformers are grain-oriented; the 12 Hz grid built of IF sheet is not touched, since IF steel is ordinary automotive sheet. A NOES embargo does not touch the present grid, and is priced against the 12 Hz grid built of NOES instead of IF steel, the variant of section 2; its cost is the extra capital of IF over NOES. Saving per event in $ million, and the yearly probability at which one event repays the extra cost over 30 years (total v1, low case):

| System | Embargo | Saving, 3 years | Saving, 5 years | Extra cost over 30 years | Break-even a year, 3 / 5 years |
|:---|:---|:---|:---|:---|:---|
| America | GOES embargo (against the present grid) | 0 | 742400 | 768194 | never / 3.4 % |
| America | NOES embargo (IF 12 Hz against NOES 12 Hz) | 0 | 278400 | 33235 | never / 0.4 % |
| Germany | GOES embargo (against the present grid) | 0 | 120320 | 112008 | never / 3.1 % |
| Germany | NOES embargo (IF 12 Hz against NOES 12 Hz) | 0 | 45120 | 9470 | never / 0.7 % |
| Zambia | GOES embargo (against the present grid) | 2150 | 8602 | 2437 | 3.8 % / 0.9 % |
| Zambia | NOES embargo (IF 12 Hz against NOES 12 Hz) | 806 | 3226 | 38 | 0.2 % / 0.0 % |
| Hong Kong | GOES embargo (against the present grid) | 0 | 10240 | 13169 | never / 4.3 % |
| Hong Kong | NOES embargo (IF 12 Hz against NOES 12 Hz) | 0 | 3840 | 1484 | never / 1.3 % |
| Japan | GOES embargo (against the present grid) | 0 | 107520 | 201068 | never / 6.2 % |
| Japan | NOES embargo (IF 12 Hz against NOES 12 Hz) | 0 | 40320 | 19655 | never / 1.6 % |

The first model gave the locally built 12 Hz grid no spares while the imported grid held 3 %, which is unequal (total v2 prices spares for both). Saving of 12 Hz in a 5-year steel and transformer embargo, with no spares at the 12 Hz grid (first model) and with equal spares (main), $ million:

| System | No spares at 12 Hz | Equal spares |
|:---|:---|:---|
| America | 215083 | 928000 |
| Germany | 34858 | 150400 |
| Zambia | 8687 | 10752 |
| Hong Kong | 2967 | 12800 |
| Japan | 31150 | 134400 |

Supply chains break in several ways, so three embargoes are priced: chips only (the way the United States cut GPUs to China), steel and transformers only, and a blockade of everything. Silicon fails at the rate in the inputs, with spares, from the first day, so equipment dies slowly and is not replaced. In the present grid the silicon that matters is its HVDC corridors; in the 12 Hz grid there is none in the main case, because the ties are rotary converters and the customer edge is turnover with no inverter; the first design, an inverter sub-panel in every home, is shown as a variant; relays and controls are in both and cancel. The saving of the 12 Hz system per event is the energy not served in the present system minus that in the 12 Hz system, at the value of lost load; the break-even probability is the extra cost over 30 years (total v1, scenarios A and B, low case) divided by 30 times the saving, a year; a negative saving never repays.

| System | Embargo | Value of lost load ($/kWh) | Saving per event, 3 years ($ million) | 5 years | Break-even probability a year, A, 3 / 5 years | B, 3 / 5 years |
|:---|:---|:---|:---|:---|:---|:---|
| America | silicon embargo (chips only) | 6.9 | 350016 | 851799 | 7.3 % / 3.0 % | 4.4 % / 1.8 % |
| America | steel and transformer embargo | 6.9 | 0 | 928000 | never / 2.8 % | never / 1.7 % |
| America | blockade (everything) | 6.9 | 350016 | 1779799 | 7.3 % / 1.4 % | 4.4 % / 0.9 % |
| Germany | silicon embargo (chips only) | 10.1 | 111017 | 270170 | 3.4 % / 1.4 % | 2.5 % / 1.0 % |
| Germany | steel and transformer embargo | 10.1 | 0 | 150400 | never / 2.5 % | never / 1.8 % |
| Germany | blockade (everything) | 10.1 | 111017 | 420570 | 3.4 % / 0.9 % | 2.5 % / 0.6 % |
| Zambia | silicon embargo (chips only) | 1.9 | 8167 | 17568 | 1.0 % / 0.5 % | 0.6 % / 0.3 % |
| Zambia | steel and transformer embargo | 1.9 | 2688 | 10752 | 3.0 % / 0.8 % | 1.9 % / 0.5 % |
| Zambia | blockade (everything) | 1.9 | 10855 | 28320 | 0.7 % / 0.3 % | 0.5 % / 0.2 % |
| Hong Kong | silicon embargo (chips only) | 9.8 | 0 | 0 | never / never | never / never |
| Hong Kong | steel and transformer embargo | 9.8 | 0 | 12800 | never / 3.4 % | never / 2.6 % |
| Hong Kong | blockade (everything) | 9.8 | 0 | 12800 | never / 3.4 % | never / 2.6 % |
| Japan | silicon embargo (chips only) | 5.2 | 0 | 0 | never / never | never / never |
| Japan | steel and transformer embargo | 5.2 | 0 | 134400 | never / 5.0 % | never / 3.4 % |
| Japan | blockade (everything) | 5.2 | 0 | 134400 | never / 5.0 % | never / 3.4 % |

The same embargoes with the first design, an inverter sub-panel in every home (silicon exposure at the edge), instead of turnover. Saving per event, $ million:

| System | Embargo | 3 years | 5 years | Break-even a year, A, 5 years |
|:---|:---|:---|:---|:---|
| America | silicon embargo (chips only) | -782795 | -1905010 | never |
| America | steel and transformer embargo | 0 | 928000 | 2.8 % |
| America | blockade (everything) | -782795 | -977010 | never |
| Germany | silicon embargo (chips only) | -72577 | -176623 | never |
| Germany | steel and transformer embargo | 0 | 150400 | 2.5 % |
| Germany | blockade (everything) | -72577 | -26223 | never |
| Zambia | silicon embargo (chips only) | 5017 | 10792 | 0.8 % |
| Zambia | steel and transformer embargo | 2688 | 10752 | 0.8 % |
| Zambia | blockade (everything) | 7705 | 21544 | 0.4 % |
| Hong Kong | silicon embargo (chips only) | -15625 | -38025 | never |
| Hong Kong | steel and transformer embargo | 0 | 12800 | 3.4 % |
| Hong Kong | blockade (everything) | -15625 | -25225 | never |
| Japan | silicon embargo (chips only) | -164062 | -399262 | never |
| Japan | steel and transformer embargo | 0 | 134400 | 5.0 % |
| Japan | blockade (everything) | -164062 | -264862 | never |

## {{s:id02052}} — Wargaming the HVDC Corridor

The attacks on the book's transformers are already worked out (Part IV). The same exercise on a long HVDC link is not meant to solve its weaknesses; it notes where the 12 Hz alternative is better placed and where it is not. Corridor: 2,000 MW over 1000 km, the model's middle case. HVDC is one +-500 kV bipole; the 12.5 Hz AC alternative is the cheapest compensated design of section 8b (3 circuits of about 1592 MW, one a spare).

Counted from the model: one AC circuit is 80 % of the corridor's rating, but the spare circuit takes up the loss of any one, so a single hit loses no delivery; it takes 3 circuit hits to bring delivery below half. One hit on an HVDC station loses the whole bipole, or 50 % if only one pole is hit; two pole hits or one station hit cut it. Restoration, inferred inputs: a converter transformer or valve hall, 18 to 36 months from abroad; an AC tower or span, 0.25 to 1.0 month; the silicon in the converter (valves and controls) 72 months, 2 times the transformer wait of its tier.

| Attack | Against the HVDC link | Against the 12.5 Hz AC corridor | Who is better placed |
|:---|:---|:---|:---|
| Rifle or bomb at a converter station | One site carries all 2,000 MW; hit the valve hall or a converter transformer and the flow is gone for the replacement time above | The end substations carry everything, as the converter stations do, but they hold several standard transformers that the book already hardens and rebuilds locally, so no one hit takes the flow | 12 Hz |
| Rifle at a tower or conductor | Few, tall structures; repair is quick but each tower carries both poles | Many towers, one circuit each; any one loss is covered by the spare | 12 Hz for continuity, HVDC for fewer structures to guard |
| Drone or sniper at the transformers (Metcalf) | The converter transformers are special-order, one per pole | Standard units, a rebuilt unit in months from local steel (book Part IV) | 12 Hz |
| Embargo of chips (GPU style) | Valves, controls and spares are silicon; a converter that fails is not replaced; the link decays as parts die | No silicon in the transformation path; relays and meters are silicon in both and cancel | 12 Hz |
| Cyberattack on firmware or the control system | Converter controls are software at both ends and have been the subject of published attacks (inferred; no source yet) | The line and transformers have no firmware; the protection relays do, as in any grid | 12 Hz on the path, equal on the relays |
| Electromagnetic pulse or severe geomagnetic storm | Solid-state valves and control electronics are the exposed parts | Quasi-DC currents saturate transformer cores in both; a 12 Hz core is no better protected, but it has no electronics to lose | Not settled; inferred, no source yet |
| Loss of a spare-parts supplier | A handful of vendors build converters; the link waits on them | Standard transformer and line parts; a dozen mills for the steel | 12 Hz |
| Quick rerouting after a hit | Power is controlled in milliseconds, and a bipole survives on one pole | AC flows follow the network and may overload the remaining circuits | HVDC |
| Number of structures to guard per MW | One line of two conductors | About 3 lines of three conductors | HVDC |

In balance: HVDC is better at steering power and at a smaller footprint, and costs less in capital (section 8b). The 12 Hz corridor is better where the attacker's aim is the longest outage: it has no single target that carries the whole flow, and what it needs to rebuild is steel, copper and bolts that can be had at home, where a converter needs silicon and a foreign factory. How the corridor ranks in an attack depends on which of these the attacker picks, and the 12 Hz corridor's advantage grows with the share of the attack that goes after silicon and imports.

## {{s:id02053}} — Every Variant Tested

Each row is a setting of the model that was run. The main case is the one the tables above lead with; the others are shown beside it so no result stands on a single choice, and a variant that was set aside is kept here with the reason. Where a variant is a table above it is named by its section.

| Dimension | Settings run | Main case | Why the others were run | Where shown |
|:---|:---|:---|:---|:---|
| Transformer price of a 12 Hz unit | 2.41 times at every size (A); 1.4 times for 500 kVA and smaller, 2.41 above (B) | A, with B beside it | the book's own 500 kVA figures imply about 1.4 | 5 whole systems, scenario B |
| Evaluation period | 30 years, 60 years | both | the author's request | every table |
| Loading and energy price | 50 % and 70 % loading, each with its own price | both ends | sources give ranges, not a point | every table |
| Cost basis | version 1 (sourced only); version 2 (maintenance 0.5-1.5 % a year, spares 5 %, 33.3 %, 2 %, 5 % of price) | both | the inferred part is shown separately | whole system; corridor; five systems |
| Core steel and unit | GOES 60 Hz, IF 12 Hz, NOES 12 Hz, NOES 60 Hz, IF 16.7 Hz | IF 12 Hz | cost and loss of each alternative | one 50 MVA unit |
| Corridor length | 500 km, 1000 km, 2000 km | all | cost depends strongly on length | corridor |
| Corridor design | AC at 50, 60, 12, 12.5, 16.7 Hz without and with series compensation up to 50 %; HVDC one bipole; HVDC two bipoles | the cheapest of each | the choice depends on length | corridor, with compensation and HVDC |
| HVDC converter loss | 0.5 % and 1 % per station | both | the literature gives a range | converter-loss table |
| Ties with neighbouring grids | rotary converters at $0.275 million per MW with 3 % loss (main); silicon back-to-back converters at the MISO price (tested first, set aside) | rotary | the book's design is rotary; the first model wrongly priced silicon | set-aside table below; Zambia table |
| Silicon at the customer edge | turnover with no premium (main, the author 2026-12-12); inverter sub-panel for legacy appliances (8.75 % of load, the first design); passive-only edge with the replacement cost at 0, 0.5, 1, 2, 4 times the sub-panel; a silicon-free DC motor-generator set per household (all households, or a quarter) | main | the chips-only result turns on it | resilience tables; passive-only edge and DC motor-generator set in the whole-system totals |
| Silicon waits | silicon returns after imports in 1 year (first model) and 2 years (main); replacement waits 2 times the transformer wait of the tier | 2 years | the author: silicon waits are longer than transformer waits | silicon wait tables |
| Silicon failure and spares | life 14 years (Zambia 7.1), 10 % spares; events of 3 and 5 years | as stated | inferred; the break-even probability is shown instead of a guessed probability of an event | resilience tables |
| Embargo type | silicon embargo (chips only); steel and transformer embargo; blockade (everything); GOES embargo (cuts 80 % of the supply); NOES embargo (cuts 30 %) | all three | supply chains break in several ways | resilience tables |
| Transformer failure and spares | 1 % a year (Zambia 3 %); no spares, 3 % spares, built locally at 12 Hz with no spares (first model) and with equal spares (main) | all three | shows when spares cover the wait | transformer wait |
| Zambia's ties | 500, 1,000 and 1,500 MW; dependence 0.25, 0.5 and 0.75 (if built as silicon) | table | the capacity is not sourced | Zambia table |
| Transport and installation | DOE share of price 3-20 % (500 MVA), 3-10 % (50 MVA); 12 Hz freight at 0.25, 0.4, 1 of the heavy-haul rate per tonne; site assembly 2 % | none (not in the main totals) | the author asked whether moving and installing the units was counted; it was not | transport table |
| Customer edge: 12 Hz AC to the house | no rectifier, no DC bus; 0, 15, 40 % of appliances replaced at a premium | none (variant) | the author asked how the cost changes | direct AC table |
| Parity | extra purchase, no-load and load loss by unit size; the price factor at which the totals are equal; aluminum windings at distribution (scenario C) | all | the author asked whether any setting reaches cost parity | What Would Parity Take? |
| Two apples-to-apples comparisons | 12 Hz against present 60 Hz; the proposed all-DC grid (SSTs at every stage) against present 60 Hz; the two compared | both shown | the author: 12 Hz against the present system, then separately against the proposed DC system | Two Apples-to-Apples Comparisons |
| Bottom-up price | materials of the 50 MVA unit (steel, copper, tank and oil) with the rest of the price scaled by 1, 1.5, 2 times; scenario D applies the result at every size | none (the book's 2.41 times stays main) | the author asked for a bottom-up price to look for parity | A Bottom-Up Price |
| Flux density of the 12 Hz core | 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4 T; non-material part of the price x1, 1.5, 2 | 1.4 T (the book) | the author asked for the core-steel trade-off | The Core-Steel Trade-Off |
| Combined case | flux density 1.4, 1.0 and 0.8 T; aluminum windings at distribution (against copper and against aluminum 60 Hz); non-material part x1, 1.5, 2 | none (variant) | the author asked for the three levers together | The Combined Case |
| Parity summary | every parity route of sections 14, 16, 17 and 18 in one table | none (a summary) | the author asked for all parity results in one table | Parity Results in One Table |
| Solar and battery inverter | 12 Hz output premium none / capacitors / capacitors and magnetics; direct AC edge and 380 V DC bus | none (variant) | the author asked for the 12 Hz solar inverter to be priced | The 12 Hz Solar and Battery Inverter |
| Parity, everything counted | generous fleet (x1, 0.8 T, aluminum), transport at the lowest rate, ordinary-year wait saved, three five-year events | none (summary) | the author: with the resilience and transport stories in hand, parity with every reasonable assumption in our favour | Parity With Everything Counted |
| Data centers | new load 4/8/12 GW a year; value of an earlier megawatt 1/2/5 $ million per MW-year; the 50 MVA and 500 MVA tiers | none (variant) | the author asked about rapid expansion for data centers | Data Centers and Rapid Expansion |
| HVDC wargame | 1000 km corridor; 3 AC circuits; attacks listed in the table | one case | the author: note where 12 Hz wins | wargame |

Sections of the model with no row above: none (every section that produced results has a row, or is a single case of its own).

All cases run, by section, read from the results the script produced (603 rows):

| Section | Cases |
|:---|:---|
| 1 core loss at 12 Hz, 1.4 T | 7 cases: IF 0.5 mm; IF 0.8 mm; NOES 0.35 mm (3% Si); NOES 0.50 mm (3% Si); NOES 0.65 mm (2% Si); GOES 0.27 mm 50/60 Hz 1.7 T; eddy ratio |
| 2 one 50 MVA unit | 26 cases: no-load loss; GOES 60 Hz; IF 12 Hz; NOES 12 Hz; NOES 60 Hz; IF 16.7 Hz; GOES 60 Hz, $40/MWh, 50% loading; IF 12 Hz, $40/MWh, 50% loading; NOES 12 Hz, $40/MWh, 50% loading; NOES 60 Hz, $40/MWh, 50% loading; IF 16.7 Hz, $40/MWh, 50% loading; GOES 60 Hz, $40/MWh, 70% loading ... |
| 2b total over 30 years against GOES at 60 Hz | 20 cases: $40/MWh, 50% loading: GOES 60 Hz; $40/MWh, 50% loading: IF 12 Hz; $40/MWh, 50% loading: NOES 12 Hz; $40/MWh, 50% loading: NOES 60 Hz; $40/MWh, 50% loading: IF 16.7 Hz; $40/MWh, 70% loading: GOES 60 Hz; $40/MWh, 70% loading: IF 12 Hz; $40/MWh, 70% loading: NOES 12 Hz; $40/MWh, 70% loading: NOES 60 Hz; $40/MWh, 70% loading: IF 16.7 Hz; $85/MWh, 50% loading: GOES 60 Hz; $85/MWh, 50% loading: IF 12 Hz ... |
| 2b total over 60 years against GOES at 60 Hz | 20 cases: $40/MWh, 50% loading: GOES 60 Hz; $40/MWh, 50% loading: IF 12 Hz; $40/MWh, 50% loading: NOES 12 Hz; $40/MWh, 50% loading: NOES 60 Hz; $40/MWh, 50% loading: IF 16.7 Hz; $40/MWh, 70% loading: GOES 60 Hz; $40/MWh, 70% loading: IF 12 Hz; $40/MWh, 70% loading: NOES 12 Hz; $40/MWh, 70% loading: NOES 60 Hz; $40/MWh, 70% loading: IF 16.7 Hz; $85/MWh, 50% loading: GOES 60 Hz; $85/MWh, 50% loading: IF 12 Hz ... |
| 3 windings and feeders | 6 cases: aluminum for the same resistance; feeder 100 kW, 500 m, 3 % loss: 400 V three-phase; feeder 100 kW, 500 m, 3 % loss: 575 V three-phase; feeder 100 kW, 500 m, 3 % loss: 240 V split-phase; feeder 100 kW, 500 m, 3 % loss: 120 V single-phase; 500 kVA unit |
| 4 transmission, 500 km 500 kV | 5 cases: 50 Hz; 12.5 Hz; 60 Hz; 12 Hz; 16.7 Hz |
| 5 compound bus | 3 cases: 10-50 kW; 10-50 kW, 20 homes; 100 kW (extrapolated, ESTIMATE) |
| 6 pole units | 6 cases: four 25 kVA, 60 Hz; one 100 kVA, 60 Hz; one 100 kVA, 12 Hz compound; compound against four pole units; no-load loss; extra no-load loss over 30 years |
| 7 system | 22 cases: power laws through the two sourced points; check: 25 kVA from the power law; peak 1000 MW, 50% loading: 500 MVA (transmission autotransformer); peak 1000 MW, 50% loading: 50 MVA (substation); peak 1000 MW, 50% loading: 500 kVA (distribution, pad-mount); peak 1000 MW, 50% loading: 100 kVA (distribution, pole); peak 1000 MW, 50% loading: 25 kVA (distribution, pole); peak 1000 MW, 50% loading: GOES 60 Hz; peak 1000 MW, 50% loading: IF 12 Hz; peak 1000 MW, 50% loading: NOES 12 Hz; peak 1000 MW, 50% loading: NOES 60 Hz; peak 1000 MW, 50% loading: IF 16.7 Hz ... |
| 7b system total over 30 years | 20 cases: peak 1000 MW, $40/MWh, 50% loading: GOES 60 Hz; peak 1000 MW, $40/MWh, 50% loading: IF 12 Hz; peak 1000 MW, $40/MWh, 50% loading: NOES 12 Hz; peak 1000 MW, $40/MWh, 50% loading: NOES 60 Hz; peak 1000 MW, $40/MWh, 50% loading: IF 16.7 Hz; peak 1000 MW, $85/MWh, 50% loading: GOES 60 Hz; peak 1000 MW, $85/MWh, 50% loading: IF 12 Hz; peak 1000 MW, $85/MWh, 50% loading: NOES 12 Hz; peak 1000 MW, $85/MWh, 50% loading: NOES 60 Hz; peak 1000 MW, $85/MWh, 50% loading: IF 16.7 Hz; peak 1000 MW, $40/MWh, 70% loading: GOES 60 Hz; peak 1000 MW, $40/MWh, 70% loading: IF 12 Hz ... |
| 7b system total over 60 years | 20 cases: peak 1000 MW, $40/MWh, 50% loading: GOES 60 Hz; peak 1000 MW, $40/MWh, 50% loading: IF 12 Hz; peak 1000 MW, $40/MWh, 50% loading: NOES 12 Hz; peak 1000 MW, $40/MWh, 50% loading: NOES 60 Hz; peak 1000 MW, $40/MWh, 50% loading: IF 16.7 Hz; peak 1000 MW, $85/MWh, 50% loading: GOES 60 Hz; peak 1000 MW, $85/MWh, 50% loading: IF 12 Hz; peak 1000 MW, $85/MWh, 50% loading: NOES 12 Hz; peak 1000 MW, $85/MWh, 50% loading: NOES 60 Hz; peak 1000 MW, $85/MWh, 50% loading: IF 16.7 Hz; peak 1000 MW, $40/MWh, 70% loading: GOES 60 Hz; peak 1000 MW, $40/MWh, 70% loading: IF 12 Hz ... |
| 8 corridor 2000 MW, 500 km | 8 cases: 50 Hz; 60 Hz; 12.5 Hz; 12 Hz; 16.7 Hz; 12.5 Hz against 50 Hz; 12 Hz against 60 Hz; 16.7 Hz against 50 Hz |
| 8 corridor 2000 MW, 1000 km | 8 cases: 50 Hz; 60 Hz; 12.5 Hz; 12 Hz; 16.7 Hz; 12.5 Hz against 50 Hz; 12 Hz against 60 Hz; 16.7 Hz against 50 Hz |
| 8 corridor 2000 MW, 2000 km | 8 cases: 50 Hz; 60 Hz; 12.5 Hz; 12 Hz; 16.7 Hz; 12.5 Hz against 50 Hz; 12 Hz against 60 Hz; 16.7 Hz against 50 Hz |
| 8 corridor terminal transformers | 4 cases: 50% loading, IF 12 Hz; 50% loading, IF 16.7 Hz; 70% loading, IF 12 Hz; 70% loading, IF 16.7 Hz |
| 8b corridor 2000 MW, 500 km | 6 cases: 50 Hz AC, best series compensation; 60 Hz AC, best series compensation; 12.5 Hz AC, best series compensation; 12 Hz AC, best series compensation; 16.7 Hz AC, best series compensation; HVDC +-500 kV bipole |
| 8b corridor 2000 MW, 1000 km | 6 cases: 50 Hz AC, best series compensation; 60 Hz AC, best series compensation; 12.5 Hz AC, best series compensation; 12 Hz AC, best series compensation; 16.7 Hz AC, best series compensation; HVDC +-500 kV bipole |
| 8b corridor 2000 MW, 2000 km | 6 cases: 50 Hz AC, best series compensation; 60 Hz AC, best series compensation; 12.5 Hz AC, best series compensation; 12 Hz AC, best series compensation; 16.7 Hz AC, best series compensation; HVDC +-500 kV bipole |
| 8b converter losses, one bipole | 8 cases: over 30 years, $40/MWh, 50% loading; over 30 years, $40/MWh, 70% loading; over 30 years, $85/MWh, 50% loading; over 30 years, $85/MWh, 70% loading; over 60 years, $40/MWh, 50% loading; over 60 years, $40/MWh, 70% loading; over 60 years, $85/MWh, 50% loading; over 60 years, $85/MWh, 70% loading |
| TCO | 1 cases: inputs |
| 9 system America | 4 cases: 30 years, $40/MWh, 50% loading; 30 years, $85/MWh, 70% loading; 60 years, $40/MWh, 50% loading; 60 years, $85/MWh, 70% loading |
| 9 system Germany | 4 cases: 30 years, $86/MWh, 50% loading; 30 years, $170/MWh, 70% loading; 60 years, $86/MWh, 50% loading; 60 years, $170/MWh, 70% loading |
| 9 system Zambia | 4 cases: 30 years, $25/MWh, 50% loading; 30 years, $40/MWh, 70% loading; 60 years, $25/MWh, 50% loading; 60 years, $40/MWh, 70% loading |
| 9 system Hong Kong | 4 cases: 30 years, $120/MWh, 50% loading; 30 years, $180/MWh, 70% loading; 60 years, $120/MWh, 50% loading; 60 years, $180/MWh, 70% loading |
| 9 system Japan | 4 cases: 30 years, $85/MWh, 50% loading; 30 years, $160/MWh, 70% loading; 60 years, $85/MWh, 50% loading; 60 years, $160/MWh, 70% loading |
| 10 resilience America | 6 cases: silicon embargo (chips only), 3 years; silicon embargo (chips only), 5 years; steel and transformer embargo, 3 years; steel and transformer embargo, 5 years; blockade (everything), 3 years; blockade (everything), 5 years |
| 10 resilience Germany | 6 cases: silicon embargo (chips only), 3 years; silicon embargo (chips only), 5 years; steel and transformer embargo, 3 years; steel and transformer embargo, 5 years; blockade (everything), 3 years; blockade (everything), 5 years |
| 10 resilience Zambia | 6 cases: silicon embargo (chips only), 3 years; silicon embargo (chips only), 5 years; steel and transformer embargo, 3 years; steel and transformer embargo, 5 years; blockade (everything), 3 years; blockade (everything), 5 years |
| 10 resilience Hong Kong | 6 cases: silicon embargo (chips only), 3 years; silicon embargo (chips only), 5 years; steel and transformer embargo, 3 years; steel and transformer embargo, 5 years; blockade (everything), 3 years; blockade (everything), 5 years |
| 10 resilience Japan | 6 cases: silicon embargo (chips only), 3 years; silicon embargo (chips only), 5 years; steel and transformer embargo, 3 years; steel and transformer embargo, 5 years; blockade (everything), 3 years; blockade (everything), 5 years |
| 10 Zambia transformer wait | 3 cases: imported, no spares; imported, with 3 % spares; built locally at 12 Hz, 3 % spares |
| 10 transformer wait, ordinary year | 5 cases: America; Germany; Zambia; Hong Kong; Japan |
| 10 Zambia tie sensitivity | 18 cases: 3 years, ties 500 MW, dependence 0.25; 3 years, ties 500 MW, dependence 0.5; 3 years, ties 500 MW, dependence 0.75; 3 years, ties 1000 MW, dependence 0.25; 3 years, ties 1000 MW, dependence 0.5; 3 years, ties 1000 MW, dependence 0.75; 3 years, ties 1500 MW, dependence 0.25; 3 years, ties 1500 MW, dependence 0.5; 3 years, ties 1500 MW, dependence 0.75; 5 years, ties 500 MW, dependence 0.25; 5 years, ties 500 MW, dependence 0.5; 5 years, ties 500 MW, dependence 0.75 ... |
| 10 variant: ties as silicon converters | 5 cases: America; Germany; Zambia; Hong Kong; Japan |
| 10 silicon wait, ordinary year | 5 cases: America; Germany; Zambia; Hong Kong; Japan |
| 10 variant: silicon return lag | 5 cases: America; Germany; Zambia; Hong Kong; Japan |
| 10 steel embargo America | 2 cases: 3 years; 5 years |
| 10 steel embargo Germany | 2 cases: 3 years; 5 years |
| 10 steel embargo Zambia | 2 cases: 3 years; 5 years |
| 10 steel embargo Hong Kong | 2 cases: 3 years; 5 years |
| 10 steel embargo Japan | 2 cases: 3 years; 5 years |
| 10 variant: spares of the local-build grid | 5 cases: America; Germany; Zambia; Hong Kong; Japan |
| 12 transport | 10 cases: America, low; America, high; Germany, low; Germany, high; Zambia, low; Zambia, high; Hong Kong, low; Hong Kong, high; Japan, low; Japan, high |
| 13 direct AC | 15 cases: America, share 0; America, share 0.15; America, share 0.4; Germany, share 0; Germany, share 0.15; Germany, share 0.4; Zambia, share 0; Zambia, share 0.15; Zambia, share 0.4; Hong Kong, share 0; Hong Kong, share 0.15; Hong Kong, share 0.4 ... |
| 14 parity | 12 cases: 50% loading, $40/MWh, 30 years; 50% loading, $40/MWh, 60 years; 50% loading, $85/MWh, 30 years; 50% loading, $85/MWh, 60 years; 70% loading, $40/MWh, 30 years; 70% loading, $40/MWh, 60 years; 70% loading, $85/MWh, 30 years; 70% loading, $85/MWh, 60 years; scenario C, aluminum at distribution, 50% loading, $40/MWh; scenario C, aluminum at distribution, 50% loading, $85/MWh; scenario C, aluminum at distribution, 70% loading, $40/MWh; scenario C, aluminum at distribution, 70% loading, $85/MWh |
| 15 all-DC system America | 4 cases: 30 years, $40/MWh, 50% loading; 30 years, $85/MWh, 70% loading; 60 years, $40/MWh, 50% loading; 60 years, $85/MWh, 70% loading |
| 15 all-DC system Germany | 4 cases: 30 years, $86/MWh, 50% loading; 30 years, $170/MWh, 70% loading; 60 years, $86/MWh, 50% loading; 60 years, $170/MWh, 70% loading |
| 15 all-DC system Zambia | 4 cases: 30 years, $25/MWh, 50% loading; 30 years, $40/MWh, 70% loading; 60 years, $25/MWh, 50% loading; 60 years, $40/MWh, 70% loading |
| 15 all-DC system Hong Kong | 4 cases: 30 years, $120/MWh, 50% loading; 30 years, $180/MWh, 70% loading; 60 years, $120/MWh, 50% loading; 60 years, $180/MWh, 70% loading |
| 15 all-DC system Japan | 4 cases: 30 years, $85/MWh, 50% loading; 30 years, $160/MWh, 70% loading; 60 years, $85/MWh, 50% loading; 60 years, $160/MWh, 70% loading |
| 16 bottom-up 50 MVA unit | 8 cases: low end, rest of price x1; low end, rest of price x1.5; low end, rest of price x2; low end; high end, rest of price x1; high end, rest of price x1.5; high end, rest of price x2; high end |
| 16 scenario D | 12 cases: 50% loading, $40/MWh, rest x1; 50% loading, $40/MWh, rest x1.5; 50% loading, $40/MWh, rest x2; 50% loading, $85/MWh, rest x1; 50% loading, $85/MWh, rest x1.5; 50% loading, $85/MWh, rest x2; 70% loading, $40/MWh, rest x1; 70% loading, $40/MWh, rest x1.5; 70% loading, $40/MWh, rest x2; 70% loading, $85/MWh, rest x1; 70% loading, $85/MWh, rest x1.5; 70% loading, $85/MWh, rest x2 |
| 17 flux density | 39 cases: rest x1, B 0.4 T; rest x1, B 0.5 T; rest x1, B 0.6 T; rest x1, B 0.7 T; rest x1, B 0.8 T; rest x1, B 0.9 T; rest x1, B 1.0 T; rest x1, B 1.1 T; rest x1, B 1.2 T; rest x1, B 1.3 T; rest x1, B 1.4 T; rest x1.5, B 0.4 T ... |
| 18 combined case | 18 cases: rest x1, B 1.4 T, 50% loading, $40/MWh; rest x1, B 1.4 T, 70% loading, $85/MWh; rest x1, B 1.0 T, 50% loading, $40/MWh; rest x1, B 1.0 T, 70% loading, $85/MWh; rest x1, B 0.8 T, 50% loading, $40/MWh; rest x1, B 0.8 T, 70% loading, $85/MWh; rest x1.5, B 1.4 T, 50% loading, $40/MWh; rest x1.5, B 1.4 T, 70% loading, $85/MWh; rest x1.5, B 1.0 T, 50% loading, $40/MWh; rest x1.5, B 1.0 T, 70% loading, $85/MWh; rest x1.5, B 0.8 T, 50% loading, $40/MWh; rest x1.5, B 0.8 T, 70% loading, $85/MWh ... |
| 19 solar inverter America | 3 cases: installed base; direct 12 Hz AC edge; 380 V DC bus |
| 19 solar inverter Germany | 3 cases: installed base; direct 12 Hz AC edge; 380 V DC bus |
| 19 solar inverter Zambia | 3 cases: installed base; direct 12 Hz AC edge; 380 V DC bus |
| 19 solar inverter Hong Kong | 3 cases: installed base; direct 12 Hz AC edge; 380 V DC bus |
| 19 solar inverter Japan | 3 cases: installed base; direct 12 Hz AC edge; 380 V DC bus |
| 20 parity, everything counted | 5 cases: America; Germany; Zambia; Hong Kong; Japan |
| 21 data centers | 5 cases: 50 MVA tier, book prices; 500 MVA tier, book prices; 50 MVA tier, generous prices; 500 MVA tier, generous prices; 60 Hz transformers, the two high-voltage tiers, per GW |
| 11 wargame | 3 cases: 12.5 Hz AC corridor, 1000 km; HVDC bipole; restoration |

The set-aside variant, ties as silicon converters. Saving of the 12 Hz system in a 5-year chips-only embargo, with and without the inverter sub-panel, and the capital that the silicon ties would cost against the rotary ones ($ million; negative capital means the silicon ties were cheaper):

| System | With sub-panel | Without sub-panel | Capital of silicon ties minus rotary |
|:---|:---|:---|:---|
| America | -2378116 | 378693 | -809 |
| Germany | -1054675 | -607882 | -923 |
| Zambia | -6776 | 0 | -36 |
| Hong Kong | -92346 | -54321 | -71 |
| Japan | -399262 | 0 | +0 |

