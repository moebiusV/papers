# Copper saved by a higher distribution voltage at EQUAL line loss, against the extra cost of the 12 Hz transformer that serves it.
# Equal-loss copper mass: M = n * rho * d * L^2 * P / (f * V^2 * pf^2) for n conductors carrying power P over L at loss fraction f
# (three-phase n=3 with V line-to-line and the sqrt(3) already folded in; two-conductor DC or single-phase n=2, pf=1).
# INPUTS ARE ASSUMPTIONS unless marked (book): copper price $8-10/kg (Part II); 500 kVA prices (Part II); loading, energy price: mine.
rho, d = 1.72e-8, 8960.0
def mass(n, V, L, P, f, pf=1.0): return n * rho * d * L * L * P / (f * V * V * pf * pf)
cu_lo, cu_hi = 8.0, 10.0
print("A. Street feeder to a compound transformer: P = 100 kW, L = 500 m, loss 3 %%")
cases = (("400 V three-phase (50 Hz Europe/Africa), pf 0.95", 3, 400.0, 0.95),
         ("575 V three-phase (the book's feeder), pf 0.95", 3, 575.0, 0.95),
         ("120 V single-phase drop (North America), pf 1", 2, 120.0, 1.0),
         ("240 V split-phase, pf 1 (2 conductors, equal-loss)", 2, 240.0, 1.0))
res = {}
for name, n, V, pf in cases:
    m = mass(n, V, 500.0, 100e3, 0.03, pf); res[name] = m
    print("   %-52s copper %6.0f kg  ($%5.0f-%5.0f)" % (name, m, m * cu_lo, m * cu_hi))
m400 = res[cases[0][0]]; m575 = res[cases[1][0]]; m120 = res[cases[2][0]]
print("   saving 575 V against 400 V: %.0f kg = $%.0f-%.0f; against 120 V: %.0f kg = $%.0f-%.0f" %
      (m400 - m575, (m400 - m575) * cu_lo, (m400 - m575) * cu_hi, m120 - m575, (m120 - m575) * cu_lo, (m120 - m575) * cu_hi))
print()
print("B. Inside the compound, 380 V DC bus against 400 V three-phase LV: P = 30 kW, L = 150 m, loss 3 %")
b_ac = mass(3, 400.0, 150.0, 30e3, 0.03, 0.95); b_dc = mass(2, 380.0, 150.0, 30e3, 0.03, 1.0)
print("   400 V three-phase %.0f kg, 380 V DC two-conductor %.0f kg: saving %.0f kg = $%.0f-%.0f" % (b_ac, b_dc, b_ac - b_dc, (b_ac - b_dc) * cu_lo, (b_ac - b_dc) * cu_hi))
print()
print("C. The extra cost of the 12 Hz compound transformer (100 kVA), prices extrapolated from the book's 500 kVA figures")
imp_lo, imp_hi = 12000 / 500, 22000 / 500       # imported 50/60 Hz GOES, $/kVA (book)
loc_lo, loc_hi = 18000 / 500, 28000 / 500       # local 12 Hz, copper windings, $/kVA (book)
kva = 100.0
print("   GOES $%.0f-%.0f, 12 Hz $%.0f-%.0f; extra purchase $%.0f-%.0f (at the book's own $/kVA, linear in size: ESTIMATE)" %
      (imp_lo * kva, imp_hi * kva, loc_lo * kva, loc_hi * kva, (loc_lo - imp_hi) * kva, (loc_hi - imp_lo) * kva))
nl_goes = 0.002 * kva * 1000  # W, 0.2 % no-load (typical small distribution unit; ASSUMPTION)
extra_w = nl_goes * (3.1 - 1)
for price in (50, 120):
    e = extra_w * 8.76 / 1000 * price
    print("   extra no-load loss %.0f W: $%.0f/yr at $%d/MWh; 30 years $%.0f" % (extra_w, e, price, e * 30))
print()
print("D. Net per compound (case A feeder at 400 V against 575 V, plus case B, against the extra transformer), 30 years")
sav_lo = (m400 - m575) * cu_lo + (b_ac - b_dc) * cu_lo
sav_hi = (m400 - m575) * cu_hi + (b_ac - b_dc) * cu_hi
ext_lo = max(0.0, (loc_lo - imp_hi) * kva) + extra_w * 8.76 / 1000 * 50 * 30
ext_hi = (loc_hi - imp_lo) * kva + extra_w * 8.76 / 1000 * 120 * 30
print("   copper saved (metal only) $%.0f-%.0f  against extra transformer purchase plus 30 years of extra no-load loss $%.0f-%.0f" % (sav_lo, sav_hi, ext_lo, ext_hi))
print("   per household (20): saved $%.0f-%.0f, extra $%.0f-%.0f" % (sav_lo / 20, sav_hi / 20, ext_lo / 20, ext_hi / 20))
