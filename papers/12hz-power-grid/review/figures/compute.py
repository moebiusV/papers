#!/usr/bin/env python3
"""Canonical figures for the 12 Hz book, recomputed from first principles and from the book's own reference table.
Run:  python3 -I review/figures/compute.py     (prints every working; FIGURES.md quotes this output)"""
from math import pi, sqrt

print("== 1. Eddy-current and core loss of IF sheet at 12 Hz, 1.4 T (classical eddy: P = pi^2 d^2 B^2 f^2 / (6 rho D))")
rho, D, B, f = 1.3e-7, 7870.0, 1.4, 12.0
for d in (0.5e-3, 0.6e-3, 0.8e-3):
    print("   d = %.1f mm: eddy %.3f W/kg" % (d * 1e3, pi**2 * d**2 * B**2 * f**2 / (6 * rho * D)))
print("   hysteresis, rectangular-loop upper bound 4 Hc Bm f / D, Hc 45-90 A/m: %.2f to %.2f W/kg (book: 0.40-0.60)" % tuple(4 * hc * B * f / D for hc in (45, 90)))
print("   total, book's ranges: 0.40+0.16 = 0.56 to 0.60+0.29 = 0.89 W/kg; the book's table says 0.65-0.85 (a design range)")

print("\n== 2. Eddy-loss ratios (loss goes as f squared at equal thickness, resistivity and flux)")
for a, b in ((50, 12.5), (60, 12), (50, 12), (60, 12.5), (16.7, 12.5), (16.7, 12)):
    print("   %.1f Hz -> %.1f Hz: %.2f times lower" % (a, b, (a / b) ** 2))

print("\n== 3. Efficiency from the book's own reference table (Part IV), at rated load, unity power factor")
for name, mva, nl, ll in (("60 Hz GOES, 50 MVA", 50, 25, 180), ("12 Hz IF, 50 MVA", 50, 78, 310), ("12 Hz IF, 100 MVA single-phase unit", 100, 138, 520)):
    P = mva * 1000.0
    print("   %-38s no-load %4d kW, load %4d kW: efficiency %.2f %%   (no-load loss ratio to the 50 MVA GOES unit: %.2f)" % (name, nl, ll, 100 * P / (P + nl + ll), nl / 25.0 * (50.0 / mva)))

print("\n== 4. Mass ratio, 12 Hz IF against 60 Hz GOES")
print("   scaling law, mass ~ (f0/f1)^(3/4) at equal flux and current density: 60->12 Hz %.2f, 50->12.5 Hz %.2f" % (5**0.75, 4**0.75))
print("   with the flux density falling from 1.7 T to 1.4 T, a further (1.7/1.4)^(3/4) = %.3f: 60->12 Hz %.2f, 50->12.5 Hz %.2f" % ((1.7 / 1.4)**0.75, 5**0.75 * (1.7 / 1.4)**0.75, 4**0.75 * (1.7 / 1.4)**0.75))
print("   Part IV table: core 105/28 = %.2f; copper 26/12 = %.2f; core+copper 131/40 = %.2f; ester 90-115 kL / 30 kL = %.1f-%.1f; total installed 210-250 t / 65-80 t = %.2f-%.2f (midpoints %.2f)" % (105/28, 26/12, 131/40, 90/30, 115/30, 210/80, 250/65, 230/72.5))
print("   Part IV text: 50 kVA 850-1200 kg against 250-350 kg = %.2f-%.2f" % (850/250, 1200/350))

print("\n== 5. First cost (Part IV table, 50 MVA): $3.0-5.2 M against $1.2-2.2 M")
print("   ratio at the ends: %.2f and %.2f; midpoints 4.1/1.7 = %.2f (that is +%.0f %%)" % (3.0/1.2, 5.2/2.2, 4.1/1.7, (4.1/1.7 - 1) * 100))
print("   ester fluid premium $0.3-0.5 M on $3.0-5.2 M: %.0f %% to %.0f %% of the new unit (the text says 8-12 %%)" % (100*0.3/5.2, 100*0.5/3.0))

print("\n== 6. Recovery ratios.  Baselines in days; 6-18 months = %d-%d days" % (6*30.4, 18*30.4))
for nm, base in (("6-18 months", (183, 548)), ("12 months", (365, 365)), ("2.5-4 years", (913, 1461)), ("Metcalf 27 days", (27, 27)), ("Moore County ~4.2 days", (4.2, 4.2))):
    for nn, ester in (("1-14 days", (1, 14)), ("1-3 days", (1, 3)), ("1-2 weeks", (7, 14))):
        print("   %-24s against ester %-10s: %6.1f x to %6.1f x   (midpoints %.1f x)" % (nm, nn, base[0]/ester[1], base[1]/ester[0], (sum(base)/2)/(sum(ester)/2)))
print("   the book's 40 x is 12 months against about %.1f days" % (365/40.0))

print("\n== 7. 500 km, 500 kV line, L = 1.0 mH/km: steady-state stability limit P = V1 V2 / X, X = 2 pi f L l")
for ff in (50, 60, 12, 12.5):
    X = 2 * pi * ff * 1.0e-3 * 500
    print("   %5.1f Hz: X = %6.1f ohm, P = %6.0f MW" % (ff, X, 500e3**2 / X / 1e6))
print("   ratios: 50/12 = %.2f, 50/12.5 = %.2f, 60/12 = %.2f (the book states 796 and 3,316 MW: half the values above)" % (50/12, 50/12.5, 60/12))
print("   Ferranti: dV/V ~ (1/2)(beta l)^2, beta l scaling with f; the book's 16.1 %% at 50 Hz gives %.2f %% at 12 Hz, %.2f %% at 12.5 Hz (book: 0.82 %%)" % (16.1*(12/50)**2, 16.1*(12.5/50)**2))

print("\n== 8. Peak voltage and bus: 335 V line-to-neutral")
print("   AC peak 335 x sqrt2 = %.1f V; DC after two diode drops (1.4 V) = %.1f V; 30 %% sag (306 V in the book): %.1f V" % (335*sqrt(2), 335*sqrt(2)-1.4, 306*sqrt(2)-1.4))

print("\n== 9. Compound-bus cost (Part II): second secondary $300-1,500 + diodes $100-250 + fusing and enclosure $150-400")
lo, hi = 300+100+150, 1500+250+400
print("   total $%d-$%d (the book says $550-$2,250); per household over 20: $%.0f-$%.0f (the book says $30-$115)" % (lo, hi, lo/20, hi/20))
