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
| America | 30 | $40/MWh, 50% | 702611 | 0 | 46538 | 9865 | 70380 | 829394 | 1077139 |
| America | 30 | $85/MWh, 70% | 706760 | 0 | 33242 | 16965 | 70380 | 827347 | 1004935 |
| America | 60 | $40/MWh, 50% | 868140 | 0 | 46538 | 13460 | 70380 | 998519 | 1423231 |
| America | 60 | $85/MWh, 70% | 1029890 | 0 | 33242 | 27661 | 70380 | 1161173 | 1465703 |
| Germany | 30 | $86/MWh, 50% | 88923 | -55 | 4408 | 15964 | 21218 | 130458 | 157325 |
| Germany | 30 | $170/MWh, 70% | 102558 | -162 | 3149 | 31543 | 21218 | 158305 | 178207 |
| Germany | 60 | $86/MWh, 50% | 124363 | -55 | 4408 | 24779 | 21218 | 174712 | 221075 |
| Germany | 60 | $170/MWh, 70% | 166913 | -162 | 3149 | 55936 | 21218 | 247054 | 281419 |
| Zambia | 30 | $25/MWh, 50% | 1860 | -6 | 76 | 374 | 1035 | 3337 | 4127 |
| Zambia | 30 | $40/MWh, 70% | 1555 | -6 | 54 | 496 | 1035 | 3134 | 3724 |
| Zambia | 60 | $25/MWh, 50% | 2160 | -6 | 76 | 472 | 1035 | 3736 | 5097 |
| Zambia | 60 | $40/MWh, 70% | 1997 | -6 | 54 | 717 | 1035 | 3796 | 4817 |
| Hong Kong | 30 | $120/MWh, 50% | 10892 | 0 | 598 | 1496 | 1397 | 14384 | 17196 |
| Hong Kong | 30 | $180/MWh, 70% | 11253 | 0 | 427 | 2537 | 1397 | 15614 | 17678 |
| Hong Kong | 60 | $120/MWh, 50% | 16125 | 0 | 598 | 2442 | 1397 | 20563 | 25417 |
| Hong Kong | 60 | $180/MWh, 70% | 18464 | 0 | 427 | 4524 | 1397 | 24812 | 28382 |
| Japan | 30 | $85/MWh, 50% | 186341 | 0 | 10946 | 0 | 28980 | 226268 | 278104 |
| Japan | 30 | $160/MWh, 70% | 207944 | 0 | 7819 | 0 | 28980 | 244743 | 281769 |
| Japan | 60 | $85/MWh, 50% | 260085 | 0 | 10946 | 0 | 28980 | 300011 | 388910 |
| Japan | 60 | $160/MWh, 70% | 335461 | 0 | 7819 | 0 | 28980 | 372260 | 435759 |

Scenario B: the same systems with a 12 Hz distribution unit (500 kVA and smaller) priced at 1.4 times its 60 Hz unit, the ratio the book's own 500 kVA figures give (the other sizes keep the 50 MVA ratio; losses unchanged). Differences in $ million; fleet and totals:

| System | Years | Case | Fleet, A | Fleet, B | Total v1, B | Total v2, B |
|:---|:---|:---|:---|:---|:---|:---|
| America | 30 | $40/MWh, 50% | 702611 | 400970 | 527753 | 678974 |
| America | 30 | $85/MWh, 70% | 706760 | 491302 | 611889 | 720531 |
| America | 60 | $40/MWh, 50% | 868140 | 566500 | 696878 | 934573 |
| America | 60 | $85/MWh, 70% | 1029890 | 814433 | 945715 | 1116662 |
| Germany | 30 | $86/MWh, 50% | 88923 | 58885 | 100420 | 117675 |
| Germany | 30 | $170/MWh, 70% | 102558 | 81102 | 136850 | 149886 |
| Germany | 60 | $86/MWh, 50% | 124363 | 94325 | 144674 | 172414 |
| Germany | 60 | $170/MWh, 70% | 166913 | 145458 | 225598 | 246661 |
| Zambia | 30 | $25/MWh, 50% | 1860 | 984 | 2462 | 2971 |
| Zambia | 30 | $40/MWh, 70% | 1555 | 930 | 2508 | 2898 |
| Zambia | 60 | $25/MWh, 50% | 2160 | 1284 | 2861 | 3678 |
| Zambia | 60 | $40/MWh, 70% | 1997 | 1371 | 3170 | 3804 |
| Hong Kong | 30 | $120/MWh, 50% | 10892 | 7714 | 11205 | 13000 |
| Hong Kong | 30 | $180/MWh, 70% | 11253 | 8983 | 13344 | 14681 |
| Hong Kong | 60 | $120/MWh, 50% | 16125 | 12947 | 17384 | 20268 |
| Hong Kong | 60 | $180/MWh, 70% | 18464 | 16194 | 22541 | 24704 |
| Japan | 30 | $85/MWh, 50% | 186341 | 123103 | 163029 | 194629 |
| Japan | 30 | $160/MWh, 70% | 207944 | 162774 | 199573 | 222144 |
| Japan | 60 | $85/MWh, 50% | 260085 | 196846 | 236773 | 286465 |
| Japan | 60 | $160/MWh, 70% | 335461 | 290291 | 327090 | 362584 |

## {{s:id02051}} — Resilience and the Transformer Wait

Two costs the totals leave out. First, the wait for a replacement transformer: in an ordinary year a failed unit leaves its customers dark until it is replaced. The fraction of the load dark on average is the failure rate times the wait, times the share of a failed unit's load that goes dark at its tier. Second, a supply-chain breakdown or war that cuts imports for D years and silicon for D plus one: the present-frequency grid lets failed transformers accumulate and loses its HVDC corridors, while the 12 Hz grid rebuilds transformers locally but loses its silicon ties and the customer inverters. Energy not served is valued at the gross domestic product per kilowatt-hour consumed. Every input here is inferred and its working is in the inputs list; the probability of an event is not assumed, the break-even probability is computed instead.

Zambia in an ordinary year, with a failure rate of 3 % (three times the fleet average):

| Replacement | Load dark on average | Energy not served (GWh a year) | Cost ($ million a year) | 30 years ($ million) |
|:---|:---|:---|:---|:---|
| imported, no spares | 4.95 % | 711 | 1386 | 41580 |
| imported, with 3 % spares | 2.40 % | 345 | 672 | 20160 |
| built locally at 12 Hz | 1.47 % | 212 | 413 | 12390 |

The same wait for all five systems (failure rate 1 %, Zambia 3 %; the waits are the book's and the DOE's, the same everywhere, which flatters countries with a home transformer industry; the value of lost load is each country's GDP per kWh). Cost in $ million a year, and the saving of 12 Hz, built locally, over imported units with spares, over 30 years against the extra cost of the 12 Hz system (total v1, scenario A and B, low case):

| System | Imported, no spares | Imported, 3 % spares | Built locally at 12 Hz | Saving over 30 years | Extra cost v1, A and B, 30 years | Repays? |
|:---|:---|:---|:---|:---|:---|:---|
| America | 478500 | 0 | 142583 | -4277500 | 829394 and 527753 | no |
| Germany | 77550 | 0 | 23108 | -693250 | 130458 and 100420 | no |
| Zambia | 1386 | 672 | 413 | 7770 | 3337 and 2462 | yes |
| Hong Kong | 6600 | 0 | 1967 | -59000 | 14384 and 11205 | no |
| Japan | 69300 | 0 | 20650 | -619500 | 226268 and 163029 | no |

Read the table with care: at a 1 % failure rate, 3 % spares cover every wait of up to three years, so a system that holds them has no wait, and the cost of the wait is then the cost of the spares (already in total v2). The saving column compares 12 Hz units with no spares against imported units with spares, so a negative figure means only that the spares buy the wait off more cheaply than the 12 Hz system's extra cost does; it does not count the spares' purchase price. Zambia's 3 % failure rate is the case spares cannot cover.

Passive-only edge. The sub-panel is left out: legacy appliances are replaced by 380 V DC ones, so the 12 Hz grid has no silicon at the edge beyond passive diode bridges and no exposure in an embargo. The replacement cost per household is not sourced; the model takes it equal to the inverter sub-panel it replaces ($450 midpoint) and shows half and double. The first column is the extra cost of the 12 Hz system, total v1, scenario A, low case, 30 years, adjusted; the break-even is the yearly probability of a 5-year event at which the saving repays it.

| System | Replacement cost against the sub-panel | Extra cost v1 ($ million) | Break-even, chips only | Break-even, blockade |
|:---|:---|:---|:---|:---|
| America | 0.5x | 798794 | 4.6 % | 3.4 % |
| America | 1x | 829394 | 4.8 % | 3.5 % |
| America | 2x | 890594 | 5.2 % | 3.8 % |
| Germany | 0.5x | 121233 | 2.2 % | 1.9 % |
| Germany | 1x | 130458 | 2.4 % | 2.0 % |
| Germany | 2x | 148908 | 2.7 % | 2.3 % |
| Zambia | 0.5x | 2887 | 0.8 % | 0.5 % |
| Zambia | 1x | 3337 | 0.9 % | 0.5 % |
| Zambia | 2x | 4237 | 1.1 % | 0.7 % |
| Hong Kong | 0.5x | 13776 | never | 15.5 % |
| Hong Kong | 1x | 14384 | never | 16.2 % |
| Hong Kong | 2x | 15599 | never | 17.5 % |
| Japan | 0.5x | 213668 | never | 22.9 % |
| Japan | 1x | 226268 | never | 24.2 % |
| Japan | 2x | 251468 | never | 26.9 % |

Zambia's chips-only result if its ties had been built as silicon converters instead of the book's rotary sets, against the capacity of the ties and the share of them that is imports it depends on (this table is kept to show how much the design choice is worth). Saving of the 12 Hz system per event in $ million, without / with the inverter sub-panel; positive favours 12 Hz. The corridor stays at 1,000 MW.

| Ties (MW) | Dependence | 3 years | 5 years |
|:---|:---|:---|:---|
| 500 | 0.25 | 3600 / 1749 | 9317 / 4526 |
| 500 | 0.5 | 2400 / 549 | 6211 / 1420 |
| 500 | 0.75 | 1200 / -651 | 3106 / -1686 |
| 1000 | 0.25 | 2400 / 549 | 6211 / 1420 |
| 1000 | 0.5 | 0 / -1851 | 0 / -4791 |
| 1000 | 0.75 | -2400 / -4252 | -6211 / -11003 |
| 1500 | 0.25 | 1200 / -651 | 3106 / -1686 |
| 1500 | 0.5 | -2400 / -4252 | -6211 / -11003 |
| 1500 | 0.75 | -6000 / -7852 | -15529 / -20320 |

Supply chains break in several ways, so three embargoes are priced: chips only (the way the United States cut GPUs to China), steel and transformers only, and a blockade of everything. Silicon fails at the rate in the inputs, with spares, from the first day, so equipment dies slowly and is not replaced. In the present grid the silicon that matters is its HVDC corridors; in the 12 Hz grid it is only the customer inverter sub-panels, because the ties are rotary converters with no silicon; relays and controls are in both and cancel. The saving of the 12 Hz system per event is the energy not served in the present system minus that in the 12 Hz system, at the value of lost load; the break-even probability is the extra cost over 30 years (total v1, scenarios A and B, low case) divided by 30 times the saving, a year; a negative saving never repays.

| System | Embargo | Value of lost load ($/kWh) | Saving per event, 3 years ($ million) | 5 years | Break-even probability a year, A, 3 / 5 years | B, 3 / 5 years |
|:---|:---|:---|:---|:---|:---|:---|
| America | silicon embargo (chips only) | 6.9 | -405797 | -1282525 | never / never | never / never |
| America | steel and transformer embargo | 6.9 | -427750 | 215083 | never / 12.9 % | never / 8.2 % |
| America | blockade (everything) | 6.9 | -833547 | -1067442 | never / never | never / never |
| Germany | silicon embargo (chips only) | 10.1 | -37624 | -118910 | never / never | never / never |
| Germany | steel and transformer embargo | 10.1 | -69325 | 34858 | never / 12.5 % | never / 9.6 % |
| Germany | blockade (everything) | 10.1 | -106949 | -84051 | never / never | never / never |
| Zambia | silicon embargo (chips only) | 1.9 | 2949 | 7631 | 3.8 % / 1.5 % | 2.8 % / 1.1 % |
| Zambia | steel and transformer embargo | 1.9 | 1449 | 8687 | 7.7 % / 1.3 % | 5.7 % / 0.9 % |
| Zambia | blockade (everything) | 1.9 | 4398 | 16318 | 2.5 % / 0.7 % | 1.9 % / 0.5 % |
| Hong Kong | silicon embargo (chips only) | 9.8 | -8100 | -25600 | never / never | never / never |
| Hong Kong | steel and transformer embargo | 9.8 | -5900 | 2967 | never / 16.2 % | never / 12.6 % |
| Hong Kong | blockade (everything) | 9.8 | -14000 | -22633 | never / never | never / never |
| Japan | silicon embargo (chips only) | 5.2 | -85049 | -268798 | never / never | never / never |
| Japan | steel and transformer embargo | 5.2 | -61950 | 31150 | never / 24.2 % | never / 17.4 % |
| Japan | blockade (everything) | 5.2 | -146999 | -237648 | never / never | never / never |

The same embargoes with the customer inverter sub-panel left out (no legacy appliances on inverters, so the 12 Hz system has no silicon exposure at all). Saving per event, $ million:

| System | Embargo | 3 years | 5 years | Break-even a year, A, 5 years |
|:---|:---|:---|:---|:---|
| America | silicon embargo (chips only) | 181446 | 573463 | 4.8 % |
| America | steel and transformer embargo | -427750 | 215083 | 12.9 % |
| America | blockade (everything) | -246304 | 788547 | 3.5 % |
| Germany | silicon embargo (chips only) | 57550 | 181889 | 2.4 % |
| Germany | steel and transformer embargo | -69325 | 34858 | 12.5 % |
| Germany | blockade (everything) | -11775 | 216747 | 2.0 % |
| Zambia | silicon embargo (chips only) | 4800 | 12423 | 0.9 % |
| Zambia | steel and transformer embargo | 1449 | 8687 | 1.3 % |
| Zambia | blockade (everything) | 6249 | 21110 | 0.5 % |
| Hong Kong | silicon embargo (chips only) | 0 | 0 | never |
| Hong Kong | steel and transformer embargo | -5900 | 2967 | 16.2 % |
| Hong Kong | blockade (everything) | -5900 | 2967 | 16.2 % |
| Japan | silicon embargo (chips only) | 0 | 0 | never |
| Japan | steel and transformer embargo | -61950 | 31150 | 24.2 % |
| Japan | blockade (everything) | -61950 | 31150 | 24.2 % |

## {{s:id02052}} — Wargaming the HVDC Corridor

The attacks on the book's transformers are already worked out (Part IV). The same exercise on a long HVDC link is not meant to solve its weaknesses; it notes where the 12 Hz alternative is better placed and where it is not. Corridor: 2,000 MW over 1000 km, the model's middle case. HVDC is one +-500 kV bipole; the 12.5 Hz AC alternative is the cheapest compensated design of section 8b (3 circuits of about 1592 MW, one a spare).

Counted from the model: one AC circuit is 80 % of the corridor's rating, but the spare circuit takes up the loss of any one, so a single hit loses no delivery; it takes 3 circuit hits to bring delivery below half. One hit on an HVDC station loses the whole bipole, or 50 % if only one pole is hit; two pole hits or one station hit cut it. Restoration, inferred inputs: a converter transformer or valve hall, 18 to 36 months from abroad; an AC tower or span, 0.25 to 1.0 month.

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
| Transformer price of a 12 Hz unit | 2.41 times at every size (A); 1.4 times for 500 kVA and smaller, 2.41 above (B) | A, with B beside it | the book's own 500 kVA figures imply about 1.4 | five whole systems, scenario B |
| Evaluation period | 30 and 60 years | both | the author's request | one unit; whole system; five systems |
| Loading and energy price | 50 % at the low price; 70 % at the high price | both ends | sources give ranges, not a point | every table |
| Cost basis | version 1 (sourced only); version 2 (with maintenance and spares, inferred) | both | the inferred part is shown separately | whole system; corridor; five systems |
| Core steel | grain-oriented 60 Hz; IF steel 12 Hz; non-oriented 12 Hz and 60 Hz; IF steel 16.7 Hz | IF steel 12 Hz | cost and loss of each alternative | one unit |
| Corridor length | 500, 1,000 and 2,000 km | all | cost depends strongly on length | corridor |
| Corridor design | AC at 50, 60, 12, 12.5, 16.7 Hz without and with series compensation; HVDC one bipole; HVDC two bipoles | the cheapest of each | the choice depends on length | corridor, with compensation and HVDC |
| HVDC converter loss | 0.5 % and 1.0 % per station | both | the literature gives a range | converter-loss table |
| Ties with neighbouring grids | rotary converters at the book's price and an inferred 3 % loss (main); silicon back-to-back converters at the MISO price (tested first, set aside) | rotary | the book's design is rotary; the first model wrongly priced silicon | table below and the Zambia table |
| Silicon at the customer edge | inverter sub-panel for legacy appliances (main); sub-panel left out; passive-only edge with the replacement cost at half, equal and double the sub-panel | main | the chips-only result turns on it | resilience tables |
| Silicon failure and spares | life 15 years (Zambia 7.5), 10 % spares; events of 3 and 5 years; silicon returning a year after imports | as stated | inferred; the break-even probability is shown instead of a guessed probability of an event | resilience tables |
| Embargo type | chips only; steel and transformers only; everything | all three | supply chains break in several ways | resilience tables |
| Transformer failure and spares | 1 % a year (Zambia 3 %); no spares, 3 % spares, built locally at 12 Hz | all three | shows when spares cover the wait | transformer wait |
| Zambia's ties | 500, 1,000 and 1,500 MW; dependence 0.25, 0.5 and 0.75 (for silicon ties) | table | the capacity is not sourced | Zambia table |

The set-aside variant, ties as silicon converters. Saving of the 12 Hz system in a 5-year chips-only embargo, with and without the inverter sub-panel, and the capital that the silicon ties would cost against the rotary ones ($ million; negative capital means the silicon ties were cheaper):

| System | With sub-panel | Without sub-panel | Capital of silicon ties minus rotary |
|:---|:---|:---|:---|
| America | -1601038 | 254950 | -809 |
| Germany | -710047 | -409249 | -923 |
| Zambia | -4791 | 0 | -36 |
| Hong Kong | -62171 | -36571 | -71 |
| Japan | -268798 | 0 | +0 |

