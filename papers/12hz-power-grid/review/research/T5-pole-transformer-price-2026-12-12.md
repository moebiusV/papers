# T5. Price of a 25 kVA pole-mount transformer (2026-12-12)

Why: Part II compares four 25 kVA pole units (one per five homes) with one 100 kVA 12 Hz compound
transformer.  review/figures/copper.py section E assumed $1,500-2,500 a pole unit "from memory".

Found (retail prices, one unit, in stock; saved in sources/):
- Beaver Electrical (Canadian distributor): Hitachi 25 kVA, 7200/14400 to 120/240 V, 60 Hz, aluminum
  windings, pole mount, 418 lb: $7,832.00 (site shows no currency; the Canadian address and CSA C802.1
  suggest CAD).
- Larson Electronics (US reseller): 25 kVA pole mount, 14400/24940Y to 120/240 V, copper, DOE 2016:
  $14,031.77.  Typical losses on the page: no-load 100 W, full-load 294 W, total 394 W, efficiency 98.95 %.
- Not found: a utility's own purchase price (PG&E's unit cost guides list only 75 kVA and up as
  installed interconnection costs; DOE's 2024 final rule keeps unit prices in its technical support
  document, not in the rule; the Newfoundland Power response CA-NP-238 is gone, 404).

Consequences for the calculation:
1. A pole unit is $313-561 per kVA at retail, against $24-44 per kVA for the book's 50 MVA unit.  The
   book's $/kVA cannot be scaled to a 100 kVA compound transformer; copper.py section E does exactly
   that (loc_lo * 100 + 550), so the compound price is too low.  It needs a 100 kVA price on the same
   retail basis.
2. Utilities buy by the thousand, well under retail; the pole price to use is a utility purchase price
   (not found), and both sides must be priced on the same basis.
3. No-load loss of a 25 kVA unit is 100 W (0.4 %), not the 75 W (0.3 %) assumed.
