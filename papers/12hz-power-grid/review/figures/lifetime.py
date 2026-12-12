# Lifetime cost of one 50 MVA transformer over 30 years: purchase price plus the cost of its own losses.
# Inputs: Part IV table (prices, no-load and load losses); NOES no-load from noes.py (ESTIMATE); loading and energy price are ASSUMPTIONS.
units = {  # name: (price low, price high in $M, no-load kW, full-load copper+stray kW)
    "60 Hz GOES":   (1.2, 2.2, 25.0, 180.0),
    "12 Hz IF":     (3.0, 5.2, 78.0, 310.0),
    "12 Hz NOES":   (3.0 + 0.037, 5.2 + 0.147, 51.0, 310.0),
}
years = 30
print("loss energy per year, MWh (no-load runs 8,760 h; load loss goes as loading squared)")
for load in (0.5, 0.7):
    print(" loading %d %%:" % (load * 100), {n: round((u[2] + u[3] * load ** 2) * 8.76) for n, u in units.items()})
print()
for price in (50, 120):
    for load in (0.5, 0.7):
        print("energy $%d/MWh, loading %d %%  (30 yr, undiscounted), $ million" % (price, load * 100))
        for n, (lo, hi, nl, ll) in units.items():
            e = (nl + ll * load ** 2) * 8.76 * price * years / 1e6
            print("   %-11s purchase %.1f-%.1f  + losses %.2f  = lifetime %.1f-%.1f" % (n, lo, hi, e, lo + e, hi + e))
print()
# discounted at 5 %
r = 0.05; af = (1 - (1 + r) ** -years) / r
print("annuity factor at 5 %%: %.2f (so discounted losses are %.0f %% of the undiscounted)" % (af, 100 * af / years))
