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
