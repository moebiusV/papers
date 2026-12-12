# T4b. Transmission corridor cost, calculated (2026-12-12)

Source of prices: MISO Transmission Cost Estimation Guide for MTEP24 (sources/miso-transmission-cost-estimation-guide-mtep24.pdf):
500 kV single-circuit line $4.1-5.1 M/mile (Table 4.1-1), shunt reactor $24,806/MVAr (2.3-8), 500/345 kV transformer $9,336/MVA (2.3-7).
Model: calc/model.py section 8; appendix section "A Transmission Corridor".  Line capacitance from L and the speed of light, open-end
rise 1/cos(beta l) - 1, reactors sized to hold it to 5 %, circuits from the angle limit and a thermal limit, one circuit in reserve.

Result (2,000 MW, 12.5 Hz against 50 Hz, lines + reactors saved, $ million): angle limit 30 degrees: 500 km 1,300-1,600; 1,000 km 10,300-12,800;
2,000 km 41,200-51,200.  Angle limit 45 degrees: 500 km about 20; 1,000 km 5,200-6,400; 2,000 km 30,900-38,400.  Angle 60: 0 / 2,600-3,200 / 20,700-25,600.

NOT priced, and decisive: (1) series compensation of the 50 Hz lines (MISO's guide has no conventional series-capacitor price; real long 50 Hz lines
use it); (2) HVDC, the standard alternative above about 600 km (MISO's guide has HVDC prices); (3) the angle and thermal limits are assumptions.

## Addendum: series compensation and HVDC (calc/model.py section 8b)
Series capacitor: Black & Veatch / WECC 2014 $10,350/MVAr (sources/black-veatch-...pdf, Table 3-4), escalated by the ratio of the two sources' shunt-reactor
prices (MISO 24,806 / B&V 20,700) to $12,403/MVAr.  HVDC: MISO +-500 kV bipole, $2.5-3.5 M/mile line, LCC converter $479 M per end (Tables 4.1-4, 4.2-3).
Largest series compensation allowed: 50 % (ASSUMPTION).  Result, 2,000 MW: HVDC (one bipole; two for full N-1) is cheaper than every AC option at
500, 1,000 and 2,000 km in capital cost, including 12.5 Hz AC; 12.5 Hz AC saves against compensated 50 Hz AC about $0 at 500 km, $2.8-3.3 billion at 1,000 km,
$21-25 billion at 2,000 km.  Not included: HVDC converter losses, reactive support at HVDC terminals, AC substations at the ends.
