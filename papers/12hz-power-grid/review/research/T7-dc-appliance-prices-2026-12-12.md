# T7: prices of DC and inverter appliances (looked up 2026-12-12)

Why: the passive-only edge replaces the legacy-appliance inverter sub-panel with appliances that run on 380 V DC.  Its cost per household was unsourced.

Sources saved in review/research/sources/:
- canadianoffgrid-dc-fridges-2026-12-12.txt: DC (12/24 V solar) refrigerators, CAD: 6 cu ft 1,549; 7.5 cu ft 1,499; 9 cu ft 1,899; 10 cu ft 1,649-2,249; 10.3 cu ft 2,149; 14 cu ft 2,699.
- kitchenchampions-inverter-microwave-2026-12-12.txt: Toshiba EM131A5C-BS standard 1,000 W USD 148.99 (Amazon listing); Panasonic NN-SN65KB inverter USD 279.95; Panasonic NN-SE985S inverter USD 468.94.

What these do and do not show:
- The DC fridges run on 12/24 V, not 380 V; there is no mass-market 380 V DC appliance range in the sources found.  They show the premium of a DC-native refrigerator over a mains one, not the price of a 380 V unit.
- An ordinary refrigerator price was not sourced; INFERRED CAD 800-1,500 from memory, so the DC premium is about CAD 700-1,200.
- Inverter microwaves cost USD 130-320 more than a standard one, but an inverter microwave still takes AC; whether it accepts 340-380 V DC at its input is not sourced (INFERRED: its rectifier and DC link would, from memory of the circuit).
- INFERRED legacy set per household: microwave premium about USD 200 + refrigerator premium about USD 1,000 + one more appliance ~ USD 300 = about 1,500, against a sub-panel midpoint of USD 450: 3.3 times.  The model therefore shows 0.5, 1, 2 and 4 times.

## DC motor-generator set (looked up 2026-12-12)
- SOURCED: a 3 kW single-phase brushless alternator, 220 V 50 Hz, CAD 1,212 on Amazon.ca (sources/amazonca-3kw-alternator-2026-12-12.txt); a marketplace guide quotes EUR 35 to EUR 3,060 for 3 kW 220 V alternators (sources/alibaba-3kw-alternator-guide-2026-12-12.txt; too wide to use).
- NOT FOUND: a retail price for a 3 kW 220 V permanent-magnet DC motor.  The Parvalux PM3 page (sources/parvalux-pm3-2026-12-12.txt) carries no price and is a smaller motor.  INFERRED USD 600-1,200 from memory.
- INFERRED: 20 % for base and starter; efficiency 65 % (motor about 80 %, alternator 80-85 %); 600 kWh a year through the set; brush service USD 50 every 5 years; CAD 0.72 USD.
- Result: capital about USD 2,130 against USD 450 for the inverter sub-panel (4.7 times), and each household pays for the energy lost.
