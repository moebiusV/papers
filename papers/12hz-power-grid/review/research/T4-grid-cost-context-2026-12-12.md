# T4: the cost of the whole grid against the transformers (started 2026-12-12)

Asked by the author: does the book put the dearer 12 Hz transformer in perspective against the cost of the whole grid, and what is the net
saving or loss of going to 12 Hz ("transformer isn't the only cost of a grid")?

## What the book has (grep of all chapters, 2026-12-12)
Nothing: no breakdown of grid cost into lines, substations, transformers, switchgear, compensation, generation; no net saving or loss.
Part III prices the DC alternative and Part V has transition costs for the Canadian pilot, but no figure sets the 2.4 times transformer
price against a corridor or a national grid.

## Found so far (sources/)
- EIA, 2019 (eia-2021-distribution-spending.txt): US major utilities spent $57.4 billion on distribution, of which $31.4 billion capital;
  40 % of the capital went to lines (23 % underground, 17 % overhead).  Transformers are inside the rest; no share given.
- CoBank, 2026 (cobank-2026-grid-spending.txt): US utility investment above $200 billion a year; $104 billion on distribution in 2025,
  87 % of it in four categories: poles and fixtures, conductors, transformers, station equipment.  No transformer share.
- DOE 2024 (T1 sources): lead times of large units, 36 months commonly quoted.

## Not yet found
A source that gives the transformer share of transmission or distribution capital cost (a utility cost book such as the EIA/NREL
cost guides, or MISO/CAISO unit-cost guides).  Needed for the denominator.

## The two sides of a net figure (to be modelled, each input sourced)
Saved by 12 Hz: intermediate switching stations, series compensation and shunt reactors on long lines (stability limit and Ferranti
rise: noes/compute.py section 7), parallel circuits for the same power (a 1,000 km 500 kV circuit has a stability limit of about 796 MW at
50 Hz and 3,183 MW at 12.5 Hz, so 2,000 MW takes three circuits at 50 Hz and one at 12.5 Hz), HVDC converter stations where AC reaches,
cable reach (330 km against 83 km), less line loss only where skin effect matters (about 1-2 %).
Added by 12 Hz: transformers about 2.4 times the price and about 2 to 4 times the no-load loss (D36), converters at every tie, new
vacuum breakers and larger CTs, generators for non-hydro plant (none possible above 750 rpm: the book's own limit), rotary or static converters
for thermal plant, inverter sub-panels for legacy appliances, the transition itself.

## Found in the chronicle database (2026-12-12): the earlier discussion of the offset
Thread 231, "Power grid redesign at 12Hz" (March 2026; messages 244-275): the author's own words, message 258: "core material cost ... specify
it is transformers that are 1.5x more, but much much faster and easier to source, build and repair, while allowing replacement with
cheaper noes/goes systems. however, that is just the transformers, what about all the copper saved in the wiring?  the natural evolution,
convert a bit at a time, definitely a good feature."  Then message 272: the copper savings and the electrical transmission efficiency
improvements are to be mentioned.  The assistant's notes in that session (messages 259-268): the 1.5x is the core material only (five times
the iron at a quarter of the price per tonne); the offset is (1) copper saved by distributing at 600 V, since I2R goes as 1/V2, (2) the
service-entrance transformer eliminated, (3) speed of sourcing, building and repair, (4) transmission efficiency, (5) conversion one
region at a time.  NO NUMBER was ever put on the net: it was argued, not computed.  The book keeps only the line-loss ratios (2.07x against
400 V, about 23x against 120 V) and one sentence in Part II ("distribution copper savings help offset the heavier transformer mass").
Still to compute: copper mass of a feeder at equal loss (goes as 1/V2) against the extra transformer cost, per kilometre and per household.

## Computed (2026-12-12): copper saved at equal loss against the extra transformer cost (review/figures/copper.py, copper.out)
Equal-loss copper mass M = n x rho x d x L^2 x P / (f x V^2 x pf^2), so it goes as 1/V^2.  Inputs are my ASSUMPTIONS except the book's
copper price ($8-10/kg) and its 500 kVA prices ($18-28k local 12 Hz, $12-22k imported 50/60 Hz).
- Street feeder, 100 kW over 500 m at 3 % loss: 400 V three-phase 2,668 kg of copper; 575 V 1,291 kg; saving 1,377 kg = $11,000-13,800
  (metal only).  Against a 120 V single-phase drop the saving is 16.5 t, but nobody would build that drop; the fair base is 400 V.
- Inside the compound, 30 kW over 150 m: 380 V DC saves only 24 kg ($190-240) against 400 V three-phase.
- Extra cost of a 100 kVA 12 Hz compound transformer: purchase -$800 to +$3,200 (at the book's $/kVA, linear in size: estimate), plus
  extra no-load loss 420 W (assuming a 0.2 % GOES unit and 3.1 times that) = $5,500-13,200 over 30 years at $50-120/MWh.
- Net per compound: copper saved $11,200-14,000 against extra transformer $5,500-16,400; per household (20) saved $560-700, extra
  $276-822.  So the feeder copper roughly offsets the extra transformer in this case, within a wide uncertainty.
Not counted: installed cable, trench and pole cost (the metal is only part of it); the eliminated service-entrance transformers; thermal
limits (a feeder is often ampacity-limited, not loss-limited); the GOES transformers the baseline also needs; any feeder shorter or longer
than 500 m (the saving goes as L squared, so a 250 m feeder saves a quarter).
