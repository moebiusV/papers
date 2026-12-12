# NOES (non-oriented electrical steel) at 12 Hz against IF sheet and 60 Hz GOES, one 50 MVA unit.
# Every NOES input below is an ESTIMATE from engineering practice, not a datasheet; flagged in the output.
import math
f, B, D_if, D_no = 12.0, 1.4, 7870.0, 7650.0
def eddy(d, rho, D): return math.pi**2 * f**2 * B**2 * d**2 / (6 * rho * D)
print("classical eddy loss at 12 Hz, 1.4 T (W/kg)")
for name, d, rho, D in (("IF 0.5 mm", .5e-3, 1.3e-7, D_if), ("IF 0.8 mm", .8e-3, 1.3e-7, D_if),
                        ("NOES 0.35 mm 3% Si", .35e-3, 4.0e-7, D_no), ("NOES 0.50 mm 3% Si", .5e-3, 4.0e-7, D_no),
                        ("NOES 0.65 mm 2% Si", .65e-3, 3.0e-7, D_no)):
    print("  %-22s %.3f" % (name, eddy(d, rho, D)))
# hysteresis: IF 0.40-0.60 (book); good NOES 0.30-0.50 (ESTIMATE: 35W250-50W470 class, scaled from 50 Hz data)
hy_if, hy_no = (0.40, 0.60), (0.30, 0.50)
e_if = (eddy(.5e-3, 1.3e-7, D_if), eddy(.8e-3, 1.3e-7, D_if))
e_no = (eddy(.5e-3, 4.0e-7, D_no), eddy(.65e-3, 3.0e-7, D_no))
t_if = (hy_if[0] + e_if[0], hy_if[1] + e_if[1]); t_no = (hy_no[0] + e_no[0], hy_no[1] + e_no[1])
print("total core loss W/kg: IF %.2f-%.2f   NOES %.2f-%.2f   (NOES/IF at midpoints %.2f)" % (*t_if, *t_no, sum(t_no) / sum(t_if)))
core_t = 105.0  # t of core steel at 50 MVA, 12 Hz (Part II: 105 t vs 28 t GOES)
mid_if, mid_no = sum(t_if) / 2, sum(t_no) / 2
nl_goes, nl_if = 25.0, 78.0
nl_no = nl_if * mid_no / mid_if
print("no-load loss, 50 MVA: GOES %.0f kW, IF %.0f kW (%.1fx), NOES about %.0f kW (%.1fx; range %.0f-%.0f kW)" %
      (nl_goes, nl_if, nl_if / nl_goes, nl_no, nl_no / nl_goes, core_t * t_no[0], core_t * t_no[1]))
ll_if, ll_goes = 310.0, 180.0
tot = lambda nl, ll: nl + ll
P = 50000.0
for n, nl, ll in (("GOES 60 Hz", nl_goes, ll_goes), ("IF 12 Hz", nl_if, ll_if), ("NOES 12 Hz", nl_no, ll_if)):
    print("  %-11s full-load loss %.0f kW  efficiency %.2f %%" % (n, tot(nl, ll), 100 * P / (P + tot(nl, ll))))
saved_kw = nl_if - nl_no
print("NOES saves %.0f kW no-load = %.0f MWh/yr; at $50-120/MWh: $%.0f-%.0fk/yr, 30 yr undiscounted $%.2f-%.2fM" %
      (saved_kw, saved_kw * 8.76, saved_kw * 8.76 * .05, saved_kw * 8.76 * .12, saved_kw * 8.76 * .05 * 30 / 1e3, saved_kw * 8.76 * .12 * 30 / 1e3))
print("steel price difference on %.0f t: NOES $1,400-2,200/t minus IF $800-1,050/t = $%.0fk-$%.0fk" % (core_t, core_t * (1400 - 1050) / 1e3, core_t * (2200 - 800) / 1e3))
print("metal needed: core mass scales ~ (1/B)^0.75 at fixed f (the book's own 1.7->1.4 T factor 1.157 = 1.214^0.75):")
for b in (1.4, 1.5, 1.6):
    print("   %.1f T: mass x%.3f of the 1.4 T core (%.0f t); hysteresis x%.2f" % (b, (1.4 / b) ** .75, core_t * (1.4 / b) ** .75, (b / 1.4) ** 2))
