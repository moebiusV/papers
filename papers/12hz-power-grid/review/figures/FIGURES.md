# FIGURES: the canonical numbers of the 12 Hz book

Computed 2026-12-12 by the assistant (D10, R4: "you will be the one to calculate and determine them as best you can").
Every working is in `compute.py` (output in `compute.out`); every "book now" count is by grep over the chapter files.
Status: the author answered the form on 2026-12-12 (`../figures-answers-2026-12-12.json`, rulings D23 to D34 in `../LEDGER.md`).
The table below is the PROPOSAL as put to him; the section 'Decided' after it is what now governs.  Rule R5: every figure states its
circumstances and carries its calculation.  Nothing in the chapters has been changed yet; the values reach them only through the
chapter reviews.

| # | Figure | Proposed canonical value | Working | The book now says | Where | Kind |
|---|---|---|---|---|---|---|
| 1 | Recovery claim ("40x") | not a single figure: see the form | 6-18 months against 1-14 days is 13x to 550x; 40x is 12 months against 9 days; Metcalf 27 days and Moore County about 4 days are already inside 1-14 days | "6-18 months to 1-14 days, 40x" | I, IV (4, 24, 776, 1224), V (525) | decision |
| 2 | Baseline lead time, large unit, no spare | 2.5 to 4 years | market surveys cited in Part II (128 weeks average; 2.8-4.0 years for EHV step-up units) | 2.5-4 years (I, II); 6-18 months (III 304, IV 145, 264, 675, 750); "weeks to months" (III 51, 318); three years (Foreword) | I-IV | decision |
| 3 | Mass, 12 Hz IF against 60 Hz GOES | 3.3 to 3.9 times (core and copper); whole installed unit about 3.2 times (2.6 to 3.9) | scaling (f0/f1)^(3/4) = 3.34 at equal flux, x1.157 for 1.7 T falling to 1.4 T = 3.87 (60 to 12 Hz); 50 to 12.5 Hz: 2.83 and 3.27; table: core 105/28 = 3.75, core+copper 131/40 = 3.27, total 210-250 t / 65-80 t | 3.4-4.5 (IV, 7 places), 3.5-4.0 (II 69), 3.0-3.5 and 3.5-4.5 (VI 84, 295) | II, III, IV, VI | decision |
| 4 | Unit first cost against GOES | about 2.4 times (50 MVA: $3.0-5.2 M against $1.2-2.2 M); ester fluid is 6 to 17 % of the new unit | 4.1/1.7 = 2.41; 0.3/5.2 to 0.5/3.0 | "5-10 %" (IV 26), "8-12 %" (IV 1063), +140 % (IV table) | IV | decision |
| 5 | No-load loss, 50 MVA | 78 kW against 25 kW: 3.1 times | table values | "matches 50 Hz GOES" (per kilogram only), eight times | I, II, IV | decision |
| 6 | Core loss, IF sheet, 12 Hz, 1.4 T | 0.56 to 0.89 W/kg at 0.6 to 0.8 mm | eddy (pi^2 d^2 B^2 f^2 / 6 rho D): 0.163 (0.6 mm), 0.290 (0.8 mm); hysteresis 0.40-0.60 from coercivity 45-90 A/m (rectangular-loop bound 0.38-0.77); classical eddy only, no excess loss | 0.56-0.89 (II, IV text), 0.65-0.85 (IV table), 0.55-0.90 (VI); sheet 0.5-0.8 mm (I, II, IV 513, VI) and 0.6-0.8 (IV calc) | II, IV, VI | decision |
| 7 | Efficiency at rated load | 99.2 % (50 MVA) to 99.35 % (100 MVA unit); 60 Hz GOES 99.6 % | 50000/(50000 + 78 + 310) = 99.23 %; 100000/(100000 + 138 + 520) = 99.35 %; GOES 99.59 % | 99.5 % (III), 99.2-99.5 % (III 81), 98.5-99.4 % per stage, 99.22 % (IV) | III, IV | decision |
| 8 | Stability limit, 500 km 500 kV line | 1,592 MW at 50 Hz, 6,631 MW at 12 Hz (ratio 4 to 5) | V^2/(2 pi f L l) with L = 1.0 mH/km | 796 and 3,316 MW (half), ratio 4.17-5x | II 63, III | correction |
| 9 | Ferranti rise, same line | 16.1 % at 50 Hz, 0.93 % at 12 Hz, 1.0 % at 12.5 Hz | the 16.1 % scaled by (f/50)^2 | 0.82 % at 12 Hz | II 64 | correction |
| 10 | Eddy-loss reduction from the grid frequency | 16 times from 50 to 12.5 Hz, 25 times from 60 to 12 Hz | square of the frequency ratio | "17-25x" (II), "16-25x" (Foreword, done) | II, III | correction |
| 11 | Compound bus cost | $550 to $2,150; $28 to $108 per household (20) | 300+100+150 and 1,500+250+400 | $550-$2,250; $30-$115 | II 125, III 256 | correction |
| 12 | Peak voltage, 335 V line to neutral | AC peak 474 V (473.8); DC bus 472.4 V after two diode drops | 335 x sqrt(2); less 1.4 V | both values used, never explained together | II, III, V, VI | wording |
| 13 | Compound size | 20 households (10 to 30 buildings), 10 to 50 kW | 20 x 0.5-2.5 kW | 10-50 kW, 20 households (II); 10-30 buildings, 10-100 kW (III, VI) | II, III, VI | decision |
| 14 | Installer training | 2 to 4 weeks; winder 3 to 6 months | most frequent (I, II, III 411, VI) | also 1-2 weeks (III 206), two weeks (II 173) | I, II, III, VI | decision |
| 15 | GOES mills | "about a dozen", until a counted list exists | the list in II names ten countries but cannot be counted to 13 | thirteen (Foreword, I, II, Conclusion), a dozen (VI 319) | all | research |

Deferred to the Parts that carry them: the Phase 0/1/2/3 naming (Part V), customer-delivery model (V and Appendix A),
efficiency chain in III, SST and DC-alternative figures.  Not computed because they need sources, not arithmetic: mill count,
Kariba levels, PAYG default rates, the BIOTEMP test, the patent number.


## Decided (2026-12-12): the value to use, and the circumstance and working that go with it

| Figure | Use | Circumstance and working to state beside it |
|---|---|---|
| Recovery | 1-14 days for the ester unit; no multiple anywhere (D23) | Metcalf 27 days and Moore County about 4 days beside it, each with its circumstance (see the T1 table). The ester unit's 1 to 14 days still needs its own derivation in Part IV: repair in place (refill, valve isolation, patch) against replacement from a spare (3 to 4 weeks, DOE 2024). |
| Lead time | 12-18 months for producing a new large unit (D35: the 6-month end had no source and no calculation); every use says which case | 12-18 months: production of a new 330-750 kV unit, Ukrainian government 2026; under one year: a utility's own order before COVID; 36 months commonly quoted, up to 60: new large unit, US market 2024 (DOE); 3 to 4 weeks: replacement from a spare. Parts I and II's 2.5 to 4 years is a different case (new large power or step-up unit, market surveys): both stay, each with its case. |
| Mass | 3.5-4.0 times for the core steel (Part II, 105 t / 28 t = 3.75); 3.3 to 3.9 for core and copper; about 3.2 (2.6-3.9) for the installed unit (D25) | Scaling (f0/f1)^(3/4) = 3.34 (60 to 12 Hz at equal flux) times 1.157 for 1.7 T falling to 1.4 T = 3.87. Part IV's 3.4-4.5 has no support above about 3.9 and is restated per context. |
| Cost | the unit about 2.4 times a GOES unit ($3.0-5.2 M against $1.2-2.2 M, 50 MVA); the ester fluid alone a premium of $2-5 per litre over mineral oil on 90,000-115,000 litres, that is $180,000-$575,000, 6-17 % of the new unit (D26) | The "5-10 %" and "8-12 %" are both this fluid share; give one value with its working in both places. |
| No-load loss | matches per kilogram; the unit has about three times the no-load loss (78 kW against 25 kW at 50 MVA) in Parts I and II (D27) | Table of Part IV. |
| Core loss | 0.51 to 0.89 W/kg for 0.5 to 0.8 mm sheet at 12 Hz, 1.4 T (D28) | Hysteresis 0.40-0.60 (coercivity 45-90 A/m) plus classical eddy 0.113 (0.5 mm), 0.163 (0.6 mm), 0.290 (0.8 mm): totals 0.51-0.71, 0.56-0.76, 0.69-0.89. The Part IV table's 0.65-0.85 and "0.6-0.8 mm" change to fit. Excess (anomalous) loss is not in these numbers. |
| Efficiency | 99.2 % at 50 MVA, 99.35 % at 100 MVA (single-phase unit of a 300 MVA bank); 60 Hz GOES 99.6 % (D29) | Rated load, unity power factor, from the Part IV table. Part III's 99.5 % and class ranges are replaced by these, each with its size. |
| Stability, Ferranti, ratios, bus cost, peak | the five corrections of question 8, all applied (D30) | 1,592 and 6,631 MW (4 to 5 times); 0.93 % at 12 Hz, 1.0 % at 12.5; 16 times from 50 Hz and 25 times from 60 Hz; $550-$2,150 and $28-$108 per household for 10-50 kW; 474 V AC peak, 472.4 V DC bus. |
| Compound | 10-30 buildings, 10-100 kW (D31) | Cost re-worked at the book's own dollars per kilowatt (second secondary $30/kW, diodes $10 to $5/kW, fusing and enclosure $15 to $8/kW): 100 kW is about $3,000 + $500 + $800 = $4,300. ESTIMATE, extrapolated; per building about $55 (10 kW, 10 buildings) to $143 (100 kW, 30 buildings). Part II's $550-$2,150 stays for the 10-50 kW case. |
| Training | installers 2-4 weeks, winders 3-6 months (D32) | |
| GOES mills | "about a dozen" now (D33) | A counted list to be researched (T2). |
