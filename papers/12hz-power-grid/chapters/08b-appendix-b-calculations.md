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

Total cost over 30 years (price at the middle of its range, plus the cost of the losses), and its difference from the GOES unit at 60 Hz, in $ million:

| Energy price, loading | GOES 60 Hz | IF 12 Hz | NOES 12 Hz | NOES 60 Hz |
|:---|:---|:---|:---|:---|
| $50/MWh, 50% | 2.6 (+0.0) | 6.1 (+3.5) | 5.9 (+3.3) | 3.6 (+0.9) |
| $50/MWh, 70% | 3.2 (+0.0) | 7.1 (+3.9) | 6.9 (+3.7) | 4.1 (+0.9) |
| $120/MWh, 50% | 3.9 (+0.0) | 9.0 (+5.1) | 8.3 (+4.4) | 6.3 (+2.4) |
| $120/MWh, 70% | 5.3 (+0.0) | 11.4 (+6.1) | 10.7 (+5.4) | 7.6 (+2.4) |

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

