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
