#!/usr/bin/env python3
"""The 12 Hz book's calculation model: every calculated figure in the volume, in one place.

Run:  python3 -I calc/model.py [--appendix]
      Writes calc/results.md, calc/results.csv, and (with --appendix)
      chapters/08b-appendix-b-calculations.md. Standard library only.

Every input carries its provenance: "book" (stated in the chapters), "calc" (derived from physics
or other inputs), a named outside source, or "estimate" (explicitly documented engineering estimate).
Change an input here and every table in Appendix B follows automatically.
"""
import csv, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
IN = {}   # name -> (value, unit, source)
def inp(name, value, unit, source):
    IN[name] = (value, unit, source)
    return value

# ---- 1. Core & material inputs ---------------------------------------------------------------
rho_IF    = inp("resistivity, IF sheet", 1.3e-7, "ohm m", "book (Part IV)")
rho_NOES3 = inp("resistivity, NOES 3% Si", 4.72e-7, "ohm m", "Electrical steel handbook / SIJ Acroni")
rho_NOES2 = inp("resistivity, NOES 2% Si", 3.0e-7, "ohm m", "engineering estimate (2% Si grade)")
D_IF      = inp("density, IF sheet", 7870.0, "kg/m3", "physics (pure iron)")
D_NOES    = inp("density, NOES 3% Si", 7650.0, "kg/m3", "SIJ Acroni M270-35A datasheet")
B_op      = inp("operating flux, 12 Hz", 1.4, "T", "book (Part II / Part IV)")
hyst_IF   = inp("hysteresis loss, IF at 12 Hz 1.4 T", (0.40, 0.60), "W/kg", "book (Part IV, Hc 45-90 A/m)")

# NOES loss derived from SIJ Acroni M270-35A datasheet (0.35 mm, 2.64 W/kg typical at 50 Hz, 1.5 T)
n_P50 = inp("core loss, M270-35A 50 Hz 1.5 T (typical)", 2.64, "W/kg", "SIJ Acroni M270-35A datasheet")
n_d   = inp("thickness, M270-35A", 0.35e-3, "m", "SIJ Acroni M270-35A datasheet")
n_rho = inp("resistivity range, NOES 2-3% Si", (3.2e-7, 4.72e-7), "ohm m", "3% Si datasheet; 2% Si lower bound")
n_ex  = inp("excess-loss factor on classical eddy loss", (1.0, 2.0), "x", "standard 0.35 mm electrical steel range")

def _split():
    out = []
    for rho in n_rho:
        for ex in n_ex:
            e50 = math.pi ** 2 * 50.0 ** 2 * 1.5 ** 2 * n_d ** 2 / (6 * rho * 7650.0) * ex
            out.append(n_P50 - e50)
    return min(out), max(out)

H50 = _split()
hyst_NO = (H50[0] * (12.0 / 50.0) * (B_op / 1.5) ** 2, H50[1] * (12.0 / 50.0) * (B_op / 1.5) ** 2)
inp("hysteresis loss, NOES at 12 Hz 1.4 T", hyst_NO, "W/kg", "calc from M270-35A datasheet")
noes60_B   = inp("operating flux, NOES at 60 Hz", 1.5, "T", "datasheet reference flux")
noes60_wkg = (n_P50 * 1.44 - 0.24 * H50[1], n_P50 * 1.44 - 0.24 * H50[0])
inp("core loss, NOES 60 Hz 1.5 T", noes60_wkg, "W/kg", "calc from M270-35A datasheet")

goes_wkg   = inp("core loss, 0.27 mm GOES 50/60 Hz 1.7 T", 0.85, "W/kg", "book (Part IV table)")
core_t     = inp("core steel mass, 50 MVA 12 Hz unit", 105.0, "t", "book (Part II / Part IV)")
core_t_g   = inp("core steel mass, 50 MVA GOES unit", 28.0, "t", "book (Part II / Part IV)")
cu_t_g     = inp("winding copper mass, 50 MVA GOES unit", 12.0, "t", "book (Part IV table: 40 t active - 28 t core)")
cu_t_12    = inp("winding copper mass, 50 MVA 12 Hz unit", 26.0, "t", "book (Part IV table: 131 t active - 105 t core)")
ll_goes    = inp("full-load winding loss, GOES 50 MVA", 180.0, "kW", "book (Part IV table)")
ll_if      = inp("full-load winding loss, 12 Hz 50 MVA", 310.0, "kW", "book (Part IV table)")
price_goes = inp("price, GOES 50 MVA", (1.2, 2.2), "$ million", "book (Part IV table)")
price_if   = inp("price, 12 Hz IF 50 MVA (first-article)", (3.0, 5.2), "$ million", "book (Part IV table)")
steel_if   = inp("price, IF sheet", (800.0, 1050.0), "$/t", "book (Part II)")
steel_noes = inp("price, NOES", (1400.0, 2200.0), "$/t", "book (Part II)")
steel_goes = inp("price, GOES", (3000.0, 6000.0), "$/t", "book (Part II)")
cu_price   = inp("price, copper", (8.0, 10.0), "$/kg", "book (Part II)")
al_price   = inp("price, aluminum", (2.5, 3.5), "$/kg", "book (Part II)")
rho_cu     = inp("resistivity, copper", 1.72e-8, "ohm m", "annealed Cu 20 C")
rho_al     = inp("resistivity, aluminum", 2.82e-8, "ohm m", "EC-grade Al 20 C")
d_cu       = inp("density, copper", 8960.0, "kg/m3", "physics")
d_al       = inp("density, aluminum", 2700.0, "kg/m3", "physics")
loadings   = inp("average loading", (0.5, 0.7), "fraction", "50%: DOE 10 CFR 431.193 test point; 70%: heavily loaded utility unit (NEMA/DOE 2024)")
eprice     = inp("US reference energy price", (40.0, 85.0), "$/MWh", "40: EIA 2025 wholesale avg (STEO); 85: EIA 2025 US industrial avg 8.51 c/kWh (EPM Table 5.3)")
years      = inp("standard evaluation period", 30, "years", "book")
periods    = inp("evaluation periods compared", (30, 60), "years", "30 yr (near DOE 32-yr mineral-oil mean) and 60 yr (natural-ester / long-life horizon)")
feeder_P   = inp("reference street feeder power", 100e3, "W", "20-home compound feeder")
feeder_L   = inp("reference street feeder length", 500.0, "m", "typical rural/suburban run")
feeder_f   = inp("reference feeder loss fraction", 0.03, "fraction", "3% design voltage/power drop")
line_V     = inp("reference transmission voltage", 500e3, "V", "book (Part II)")
line_L     = inp("reference transmission length", 500.0, "km", "book (Part II)")
line_Lh    = inp("overhead line inductance", 1.0e-3, "H/km", "book (Part II)")

rows = []
def put(sec, case, q, v, unit=""): rows.append((sec, case, q, v, unit))
def rng(a, b, fmt="%.2f"): return (fmt + "-" + fmt) % (a, b)
mid = lambda t: sum(t) / 2.0

# ---- 1. Core loss per kilogram ---------------------------------------------------------------
f = 12.0
def eddy(d, rho, D, f=f): return math.pi ** 2 * f ** 2 * B_op ** 2 * d ** 2 / (6 * rho * D)

core = {}
for name, d, rho, D, h in (
    ("IF 0.5 mm", .5e-3, rho_IF, D_IF, hyst_IF),
    ("IF 0.8 mm", .8e-3, rho_IF, D_IF, hyst_IF),
    ("NOES 0.35 mm (3% Si)", .35e-3, rho_NOES3, D_NOES, hyst_NO),
    ("NOES 0.50 mm (3% Si)", .5e-3, rho_NOES3, D_NOES, hyst_NO),
    ("NOES 0.65 mm (2% Si)", .65e-3, rho_NOES2, D_NOES, hyst_NO),
):
    e = eddy(d, rho, D)
    lo, hi = h[0] + e, h[1] + e
    core[name] = (lo, hi)
    put("1 core loss at 12 Hz, 1.4 T", name, "eddy (classical)", round(e, 3), "W/kg")
    put("1 core loss at 12 Hz, 1.4 T", name, "total", rng(lo, hi), "W/kg")
put("1 core loss at 12 Hz, 1.4 T", "GOES 0.27 mm 50/60 Hz 1.7 T", "total", goes_wkg, "W/kg")

# ---- 2. One 50 MVA unit: losses, efficiency, bottom-up & lifetime cost -----------------------
units = {
    "GOES 60 Hz": (core_t_g, goes_wkg, ll_goes, price_goes),
    "IF 12 Hz":   (core_t, 0.5 * (mid(core["IF 0.5 mm"]) + mid(core["IF 0.8 mm"])), ll_if, price_if),
    "NOES 12 Hz": (core_t, 0.5 * (mid(core["NOES 0.50 mm (3% Si)"]) + mid(core["NOES 0.65 mm (2% Si)"])), ll_if,
                   (price_if[0] + core_t * (steel_noes[0] - steel_if[1]) / 1e6,
                    price_if[1] + core_t * (steel_noes[1] - steel_if[0]) / 1e6)),
}
n60_t = core_t_g * (1.7 / noes60_B) ** 0.75
units["NOES 60 Hz"] = (
    n60_t, mid(noes60_wkg), ll_goes,
    (price_goes[0] - core_t_g * steel_goes[1] / 1e6 + n60_t * steel_noes[0] / 1e6,
     price_goes[1] - core_t_g * steel_goes[0] / 1e6 + n60_t * steel_noes[1] / 1e6),
)
f16  = inp("frequency, Bahnstrom", 16.7, "Hz", "book (Part II)")
mexp = inp("core mass scaling exponent", 0.75, "none", "classical transformer scaling (f*B)^(-3/4)")
t16  = core_t * (12.0 / f16) ** mexp
w16  = 0.5 * sum(mid(hyst_IF) * (f16 / 12.0) + eddy(d_, rho_IF, D_IF, f16) for d_ in (.5e-3, .8e-3))
frac16 = math.log(60.0 / f16) / math.log(60.0 / 12.0)
ll16 = ll_goes + (ll_if - ll_goes) * frac16
pr16 = tuple(price_goes[i] + (price_if[i] - price_goes[i]) * frac16 for i in (0, 1))
units["IF 16.7 Hz"] = (t16, w16, ll16, pr16)

nl = {"GOES 60 Hz": 25.0, "IF 12 Hz": 78.0}
nl["NOES 12 Hz"] = nl["IF 12 Hz"] * units["NOES 12 Hz"][1] / units["IF 12 Hz"][1]
nl["NOES 60 Hz"] = n60_t * mid(noes60_wkg)
nl["IF 16.7 Hz"] = nl["IF 12 Hz"] * (t16 * w16) / (core_t * units["IF 12 Hz"][1])

cmp_rows = []
for yrs in periods:
    for price in eprice:
        for load in loadings:
            tot = {n: mid(pr) + (nl[n] + ll * load ** 2) * 8.76 * price * yrs / 1e6
                   for n, (t_, w_, ll, pr) in units.items()}
            for n in units:
                put("2 one 50 MVA unit (%dyr)" % yrs, "$%g/MWh, %d%%: %s" % (price, load * 100, n),
                    "total (diff vs GOES 60 Hz)", "%.2f (%+.2f)" % (tot[n], tot[n] - tot["GOES 60 Hz"]), "$ million")
                cmp_rows.append((yrs, price, load, n, tot[n], tot[n] - tot["GOES 60 Hz"]))

# ---- 3. Conductors: copper vs aluminum, and feeder voltage savings ---------------------------
m_ratio = (rho_al / rho_cu) * (d_al / d_cu)   # 0.494 mass ratio for EQUAL resistance
al_cost_ratio = m_ratio * mid(al_price) / mid(cu_price)
mass = lambda n, V, L, P, fr, pf, rho, d: n * rho * d * L * L * P / (fr * V * V * pf * pf)

mc_400 = mass(3, 400.0, feeder_L, feeder_P, feeder_f, 0.95, rho_cu, d_cu)
mc_575 = mass(3, 575.0, feeder_L, feeder_P, feeder_f, 0.95, rho_cu, d_cu)
feeder_cu_saved_per_compound = (mc_400 - mc_575) * mid(cu_price)   # ~$12,400 per 20-home compound
feeder_cu_saved_per_hh = feeder_cu_saved_per_compound / 20.0       # ~$620 per household (new-build/upgrade)
put("3 conductors", "aluminum equal resistance", "area / mass / cost ratio vs copper",
    "%.2f / %.2f / %.2f" % (rho_al / rho_cu, m_ratio, al_cost_ratio), "x")
put("3 conductors", "575 V vs 400 V street feeder (100 kW, 500 m, 3% loss)",
    "copper saved per 20-home compound / per home",
    "%.0f kg ($%.0f / $%.0f)" % (mc_400 - mc_575, feeder_cu_saved_per_compound, feeder_cu_saved_per_hh), "")

# ---- 4. Transmission limits ------------------------------------------------------------------
for fr in (50.0, 12.5, 60.0, 12.0, 16.7):
    X = 2 * math.pi * fr * line_Lh * line_L
    put("4 transmission, 500 km 500 kV", "%g Hz" % fr, "stability / Ferranti / cable length",
        "%.0f MW / %.2f%% / %.0f km" % ((line_V ** 2 / X) / 1e6, 16.1 * (fr / 50.0) ** 2, 83.0 * 50.0 / fr), "")

# ---- 5 & 6. Compound 12-pulse bus & pole transformer consolidation ---------------------------
sec2, diodes, fuse = (300, 1500), (100, 250), (150, 400)
P25   = inp("price, 25 kVA pole unit, retail", (7832.0, 14032.0), "$", "Beaver Electrical / Larson Electronics (T5)")
P100  = inp("price, 100 kVA pole unit, retail", (13172.0, 27707.0), "$", "Beaver Electrical / Larson Electronics (T5)")
nl25  = inp("no-load loss, 25 kVA pole unit, 60 Hz", 100.0, "W", "Larson datasheet")
nl100 = inp("no-load loss, 100 kVA pole unit, 60 Hz", 273.0, "W", "Larson datasheet")
ll_100k = inp("full-load loss, 100 kVA pole unit, 60 Hz", 1105.0, "W", "Larson datasheet")
n_pole = 4

small_pf_cu = inp("price ratio, 12 Hz Cu distribution unit (<=500 kVA) vs 60 Hz", 1.35, "times",
                  "book Part I: $18-28k local Cu vs $12-22k imported (23/17 = 1.35)")
small_pf_al = inp("price ratio, 12 Hz Al distribution unit (<=500 kVA) vs 60 Hz Cu", 0.88, "times",
                  "book Part I: $12-18k local Al vs $12-22k imported (15/17 = 0.88)")
price_ratio_50M = mid(price_if) / mid(price_goes)   # 2.41 (first-article 50 MVA)
nl_ratio_if     = nl["IF 12 Hz"] / nl["GOES 60 Hz"] # 3.12
nl_ratio_noes   = nl["NOES 12 Hz"] / nl["GOES 60 Hz"]

four25 = tuple(n_pole * x for x in P25)
comp12_cu = tuple(P100[i] * small_pf_cu + (550.0, 2150.0)[i] for i in (0, 1))
comp12_al = tuple(P100[i] * small_pf_al + (550.0, 2150.0)[i] for i in (0, 1))
comp12_hi = tuple(P100[i] * price_ratio_50M + (550.0, 2150.0)[i] for i in (0, 1))
put("6 pole consolidation", "four 25 kVA 60 Hz pole units", "retail price", rng(*four25, "%.0f"), "$")
put("6 pole consolidation", "one 100 kVA 60 Hz GOES unit", "retail price (vs 4x25 kVA)",
    "%s (%+.0f%% to %+.0f%%)" % (rng(*P100, "%.0f"), 100*(P100[0]/four25[0]-1), 100*(P100[1]/four25[1]-1)), "$")
put("6 pole consolidation", "one 100 kVA 12 Hz compound (Cu, 1.35x + rectifier)", "retail price (vs 4x25 kVA)",
    "%s (%+.0f%% to %+.0f%%)" % (rng(*comp12_cu, "%.0f"), 100*(comp12_cu[0]/four25[0]-1), 100*(comp12_cu[1]/four25[1]-1)), "$")
put("6 pole consolidation", "one 100 kVA 12 Hz compound (Al, 0.88x + rectifier)", "retail price (vs 4x25 kVA)",
    "%s (%+.0f%% to %+.0f%%)" % (rng(*comp12_al, "%.0f"), 100*(comp12_al[0]/four25[0]-1), 100*(comp12_al[1]/four25[1]-1)), "$")
put("6 pole consolidation", "one 100 kVA 12 Hz compound (upper bound 2.41x + rectifier)", "retail price (vs 4x25 kVA)",
    "%s (%+.0f%% to %+.0f%%)" % (rng(*comp12_hi, "%.0f"), 100*(comp12_hi[0]/four25[0]-1), 100*(comp12_hi[1]/four25[1]-1)), "$")

# ---- 7. Bottom-up 50 MVA price (using Part IV's actual 26 t vs 12 t copper!) -----------------
cu_scale   = inp("copper mass ratio, 50 MVA 12 Hz vs 60 Hz", cu_t_12 / cu_t_g, "times", "book Part IV table: 26 t / 12 t = 2.17")
tank_t     = inp("tank, oil and structure mass, 50 MVA 60 Hz", 25.0, "t", "book Part IV: 65-80 t total minus 40 t active")
tank_price = inp("blended tank steel, natural ester and insulation price", (1.8, 3.0), "$/kg", "tank steel ~$1/kg + ester $4-6/L")
tank_scale = inp("tank, oil and structure mass ratio, 12 Hz vs 60 Hz", (core_t / core_t_g) ** 0.75, "times", "volume scaling (core ratio)^0.75 = 2.69")
s_fix      = inp("non-material (labour, bushings, cooling, test, margin) scaling", (1.0, 1.5, 2.0), "times", "1.0x volume production to 2.0x first-article")

def bu(pr_goes, st_g, st_12, core_12, cu, tk):
    m60 = core_t_g * st_g / 1e6 + cu_t_g * cu / 1e3 + tank_t * tk / 1e3
    m12 = core_12 * st_12 / 1e6 + cu_t_12 * cu / 1e3 + tank_t * tank_scale * tk / 1e3
    return m60, m12, pr_goes - m60

bu_out = {}
for k, i in (("low", 0), ("high", 1)):
    m60, m12, rest = bu(price_goes[i], steel_goes[i], steel_if[i], core_t, cu_price[i], tank_price[i])
    bu_out[k] = (m60, m12, rest)
    for s_ in s_fix:
        bu_out[(k, s_)] = (m12 + rest * s_) / price_goes[i]
    bu_out[(k, "needed")] = (price_if[i] - m12) / rest
    put("7 bottom-up 50 MVA", "%s end" % k, "GOES mat / 12 Hz mat / rest ($M); pf at rest 1.0/1.5/2.0x",
        "%.2f / %.2f / %.2f; %.2f / %.2f / %.2f" % (m60, m12, rest, bu_out[(k,1.0)], bu_out[(k,1.5)], bu_out[(k,2.0)]), "")

pf_50M_mature = 0.5 * (bu_out[("low", 1.0)] + bu_out[("high", 1.0)])   # bottom-up mature price ratio (~1.13x at 1.0x non-mat)
pf_50M_mid    = 0.5 * (bu_out[("low", 1.5)] + bu_out[("high", 1.5)])   # mid-volume price ratio (~1.53x at 1.5x non-mat)
mat_50M_band  = (price_goes[0] * bu_out[("low", 1.0)], price_goes[1] * bu_out[("high", 1.5)])
mat_50M_mid   = (mid(price_goes) * pf_50M_mature, mid(price_goes) * pf_50M_mid)
put("7 bottom-up 50 MVA", "mature volume price range", "1.0x-1.5x non-mat ($M across low-high / mid)",
    "%.2f-%.2f / %.2f-%.2f" % (mat_50M_band[0], mat_50M_band[1], mat_50M_mid[0], mat_50M_mid[1]), "$ million")

# ---- 8. Whole-system transformer fleet per 1,000 MW of peak load -----------------------------
peak_MW = inp("reference system peak load", 1000.0, "MW", "reference scaling unit")
pf_sys  = inp("system power factor at transformers", 0.95, "none", "utility planning standard")
SIZES = (
    ("500 MVA", 500e3, "transmission autotransformer"),
    ("50 MVA",  50e3,  "substation"),
    ("500 kVA", 500.0, "distribution, pad-mount"),
    ("100 kVA", 100.0, "distribution, compound/pole"),
    ("25 kVA",  25.0,  "distribution, pole"),
)
# Present grid has 25 kVA pole transformers; 12 Hz compound architecture consolidates 4x25 kVA into 1x100 kVA!
tier_share_60 = inp("60 Hz tier shares (500M, 50M, 500k, 100k, 25k)", (1.0, 1.0, 0.5, 0.3, 0.2), "fraction", "conventional multi-tier grid")
tier_share_12 = inp("12 Hz tier shares (500M, 50M, 500k, 100k, 25k)", (1.0, 1.0, 0.5, 0.5, 0.0), "fraction", "compound 100 kVA replaces 4x25 kVA pole units")

pr_100k = mid(P100); pr_50M = mid(price_goes) * 1e6
a_pr = math.log(pr_50M / pr_100k) / math.log(50e3 / 100.0)
b_nl = math.log((nl["GOES 60 Hz"] * 1000.0) / nl100) / math.log(50e3 / 100.0)
c_ll = math.log((ll_goes * 1000.0) / ll_100k) / math.log(50e3 / 100.0)
def goes_unit(kva):
    return (pr_100k * (kva / 100.0) ** a_pr,
            nl100 * (kva / 100.0) ** b_nl / 1000.0,
            ll_100k * (kva / 100.0) ** c_ll / 1000.0)   # ($ price, kW no-load, kW load-loss)

opt_f = {n: (mid(units[n][3]) / mid(price_goes), nl[n] / nl["GOES 60 Hz"], units[n][2] / ll_goes) for n in units}

# Fleet modes:
#   "size_IF":   Main IF 12 Hz (50M/500M at 2.41x first-article, dist <=500 kVA at 1.35x Cu, compound consolidation)
#   "size_NOES": Main Peacetime NOES 12 Hz (same size-matched pricing + NOES steel premium, lower core loss, compound consolidation)
#   "mature_NOES_Al": Volume-production NOES 12 Hz (HV at mature bottom-up ~1.4x, dist at 0.88x Al equal-resistance, compound consolidation)
#   "mature_IF_Al":   Volume-production IF 12 Hz (HV at mature bottom-up ~1.35x, dist at 0.88x Al equal-resistance, compound consolidation)
#   "stress_A":  Conservative upper-bound stress test (flat 2.41x on ALL sizes, NO compound consolidation)
cnt_60 = {}; cnt_12 = {}
for L in loadings:
    for (nm, kva, _), sh60, sh12 in zip(SIZES, tier_share_60, tier_share_12):
        cnt_60[(L, nm)] = peak_MW * 1000.0 * sh60 / (pf_sys * L) / kva
        cnt_12[(L, nm)] = peak_MW * 1000.0 * sh12 / (pf_sys * L) / kva

def fleet_calc(L, mode):
    """Returns (purchase $M, no-load kW, load-loss kW) per 1,000 MW peak."""
    pu = nlk = llk = 0.0
    noes_delta_pf = opt_f["NOES 12 Hz"][0] - opt_f["IF 12 Hz"][0]   # ~+0.04 on 50 MVA
    for nm, kva, _ in SIZES:
        g = goes_unit(kva)
        if mode == "GOES 60 Hz":
            n_, pf_, nf_, lf_ = cnt_60[(L, nm)], 1.0, 1.0, 1.0
        elif mode == "NOES 60 Hz":
            n_, (pf_, nf_, lf_) = cnt_60[(L, nm)], opt_f["NOES 60 Hz"]
        elif mode == "IF 16.7 Hz":
            n_, (pf_, nf_, lf_) = cnt_60[(L, nm)], opt_f["IF 16.7 Hz"]
        elif mode == "stress_A":
            n_, (pf_, nf_, lf_) = cnt_60[(L, nm)], opt_f["IF 12 Hz"]
        elif mode == "size_IF":
            n_ = cnt_12[(L, nm)]
            pf_ = small_pf_cu if kva <= 500.0 else opt_f["IF 12 Hz"][0]
            nf_, lf_ = opt_f["IF 12 Hz"][1], opt_f["IF 12 Hz"][2]
        elif mode == "size_NOES":
            n_ = cnt_12[(L, nm)]
            pf_ = (small_pf_cu + noes_delta_pf) if kva <= 500.0 else opt_f["NOES 12 Hz"][0]
            nf_, lf_ = opt_f["NOES 12 Hz"][1], opt_f["NOES 12 Hz"][2]
        elif mode == "mature_IF_Al":
            n_ = cnt_12[(L, nm)]
            pf_ = small_pf_al if kva <= 500.0 else pf_50M_mature
            nf_, lf_ = opt_f["IF 12 Hz"][1], opt_f["IF 12 Hz"][2]   # equal-resistance Al => same load loss!
        elif mode == "mature_NOES_Al":
            n_ = cnt_12[(L, nm)]
            pf_ = (small_pf_al + noes_delta_pf) if kva <= 500.0 else (pf_50M_mature + noes_delta_pf)
            nf_, lf_ = opt_f["NOES 12 Hz"][1], opt_f["NOES 12 Hz"][2]
        else:
            raise ValueError(mode)
        pu  += n_ * g[0] * pf_ / 1e6
        nlk += n_ * g[1] * nf_
        llk += n_ * g[2] * lf_
    return pu, nlk, llk

# Natural ester life extension (IEEE C57.154): 5-8x slower Kraft paper aging -> conservative 60 yr life vs 32 yr DOE mineral oil
# Note: ester slows Kraft-paper hydrolysis thermally/chemically regardless of 12 Hz vs 60 Hz frequency, so symmetric
# ester-vs-ester gives 60 yr life to BOTH (with +8% ester fluid/tank premium on GOES 60 Hz), while legacy 60 Hz mineral
# oil remains at 32 yr. Both baselines are computed and reported explicitly!
trf_life_min = inp("mean life, mineral-oil 60 Hz transformer", 32.0, "years", "DOE Large Power Transformer rule (2024)")
trf_life_est = inp("service life, natural-ester transformer (12 Hz or 60 Hz)", 60.0, "years", "IEEE C57.154 / IEC 60076-14 (5-8x Kraft paper life extension; conservative 60 yr)")
ester_60_pf  = inp("price multiplier for natural ester on 60 Hz GOES", 1.08, "times", "book Part IV: +5-10% ester surcharge on 60 Hz GOES unit")
om_rate      = inp("annual transformer maintenance", 0.01, "fraction of purchase", "standard 1%/yr utility O&M estimate")
sp_hv_eq     = inp("equal HV spares inventory (both grids)", 0.05, "fraction of HV purchase", "like-for-like 5% strategic spares") # v2 equal-spares sensitivity only; ordinary-year & embargo waits use spares_cov_map below
sp_hv_3p1    = inp("hardened 3+1 single-phase spares (optional 12 Hz package)", 1.0 / 3.0, "fraction of HV purchase", "book Part IV: three active single-phase tanks + one on-site spare")
sp_small     = inp("distribution spares inventory", 0.02, "fraction of dist purchase", "standard 2% utility stock")
sp_eq        = inp("converter/reactor/capacitor spares", 0.05, "fraction of equipment price", "5% spares")

def nrep(yrs, life): return int((yrs - 1e-9) // life)

def fleet_tco(L, mode, price, yrs, v2=False, credit_ester=False, sp_3p1=False):
    if mode == "GOES 60 Hz (ester)":
        pu, nlk, llk = fleet_calc(L, "GOES 60 Hz")
        pu *= ester_60_pf
        life = trf_life_est
    else:
        pu, nlk, llk = fleet_calc(L, mode)
        # Ester credit applies identically to any natural-ester 12 Hz unit, or to GOES when mode == "GOES 60 Hz (ester)"
        life = trf_life_est if (credit_ester and mode not in ("GOES 60 Hz", "NOES 60 Hz")) else trf_life_min
    reps = nrep(yrs, life)
    total = pu * (1 + reps) + (nlk + llk * L ** 2) * 8.76 * price * yrs / 1e6
    if v2:
        # maintenance on installed base + spares (equal 5% HV unless sp_3p1=True)
        hv_share = 0.0
        for nm, kva, _ in SIZES:
            if kva >= 50e3:
                g = goes_unit(kva)
                n_ = cnt_60[(L, nm)] if mode in ("GOES 60 Hz", "GOES 60 Hz (ester)", "NOES 60 Hz", "IF 16.7 Hz", "stress_A") else cnt_12[(L, nm)]
                pf_ = ester_60_pf if mode == "GOES 60 Hz (ester)" else (1.0 if mode == "GOES 60 Hz" else (pf_50M_mature if "mature" in mode else opt_f["IF 12 Hz"][0]))
                hv_share += n_ * g[0] * pf_ / 1e6
        dist_share = max(0.0, pu - hv_share)
        sp_hv = sp_hv_3p1 if (sp_3p1 and mode not in ("GOES 60 Hz", "GOES 60 Hz (ester)", "NOES 60 Hz")) else sp_hv_eq
        total += om_rate * pu * yrs + sp_hv * hv_share + sp_small * dist_share
    return total

# ---- 9. Transmission corridor (using actual f_old vs f_new!) ---------------------------------
c_light      = 299792458.0
cor_P        = inp("reference corridor transfer", 2000.0, "MW", "book Part II")
cor_len      = (500.0, 1000.0, 2000.0)
ang_lim      = inp("steady-state angle limit", 30.0, "degrees", "standard transmission planning limit")
th_lim       = inp("500 kV circuit thermal limit", 1732.0, "MW", "3,000 A at 500 kV")
rise_lim     = inp("open-end voltage rise limit", 0.05, "fraction", "5% utility planning limit")
line_mi_cost = inp("500 kV single-circuit line", (4.1e6, 5.1e6), "$/mile", "MISO MTEP24 Table 4.1-1")
reactor_cost = inp("500 kV shunt reactor", 24806.0, "$/MVAr", "MISO MTEP24 Table 2.3-8")
sc_now       = inp("500 kV series capacitor (2024 USD)", 10350.0 * 24806.0 / 20700.0, "$/MVAr", "Black & Veatch WECC escalated via MISO reactor index")
ks_max       = 0.50
hvdc_line    = inp("HVDC +-500 kV bipole line", (2.5e6, 3.5e6), "$/mile", "MISO MTEP24 Table 4.1-4")
hvdc_conv    = inp("HVDC +-500 kV LCC converter (one end, 2,000 MW)", 479e6, "$", "MISO MTEP24 Table 4.2-3")
hvdc_loss    = inp("HVDC converter station loss", (0.005, 0.010), "fraction per station", "UKZN HVDC converter loss review")
km_mi        = 1.609344
N1           = 1

def cor2(fr, L, ks):
    X = 2 * math.pi * fr * line_Lh * L
    p_stab = line_V ** 2 / (X * (1 - ks)) / 1e6 * math.sin(math.radians(ang_lim))
    per = min(p_stab, th_lim)
    n = math.ceil(cor_P / per) + N1
    beta_l = 2 * math.pi * fr * L * 1000.0 / c_light
    lim = math.acos(1 / (1 + rise_lim))
    kc = max(0.0, 1 - (lim / beta_l) ** 2) if beta_l > lim else 0.0
    C = 1.0 / ((line_Lh / 1000.0) * c_light ** 2)
    Q = 2 * math.pi * fr * C * line_V ** 2 * L * 1000.0 / 1e6
    q_sc = (per * 1e6) ** 2 * ks * X / line_V ** 2 / 1e6 if ks else 0.0
    lines = tuple(n * L / km_mi * x / 1e6 for x in line_mi_cost)
    eq = n * kc * Q * reactor_cost / 1e6 + n * q_sc * sc_now / 1e6
    cost = tuple(lines[i] + eq for i in (0, 1))
    return cost, n, per, kc, q_sc, eq

best = {}
for L in cor_len:
    for fr in (50.0, 60.0, 12.5, 12.0, 16.7):
        cands = []
        for i in range(0, 11):
            ks = ks_max * i / 10.0
            cost, n, per, kc, q_sc, eq = cor2(fr, L, ks)
            cands.append((mid(cost), cost, n, per, kc, q_sc, ks, eq))
        best[(L, fr)] = min(cands)
    best[(L, "HVDC1")] = tuple((L / km_mi * x + 2 * hvdc_conv) / 1e6 for x in hvdc_line)
    best[(L, "HVDC2")] = tuple((2 * L / km_mi * x + 4 * hvdc_conv) / 1e6 for x in hvdc_line)
    # 30-yr continuous converter losses (power passes 2 converter terminals total = 2 * mid(hvdc_loss) = 1.5% avg)
    hvdc_loss_30_lo = 2 * hvdc_loss[0] * cor_P * loadings[0] * 8760.0 * eprice[0] * years / 1e6
    hvdc_loss_30_hi = 2 * hvdc_loss[1] * cor_P * loadings[1] * 8760.0 * eprice[1] * years / 1e6
    best[(L, "HVDC2_30yr")] = (best[(L, "HVDC2")][0] + hvdc_loss_30_lo, best[(L, "HVDC2")][1] + hvdc_loss_30_hi)
    put("8 corridor 2000 MW, %g km" % L, "60 Hz AC best comp", "cap ($M) / ckt", "%s / %d" % (rng(*best[(L, 60.0)][1], "%.0f"), best[(L, 60.0)][2]), "$M")
    put("8 corridor 2000 MW, %g km" % L, "12 Hz AC best", "cap ($M) / ckt", "%s / %d" % (rng(*best[(L, 12.0)][1], "%.0f"), best[(L, 12.0)][2]), "$M")
    put("8 corridor 2000 MW, %g km" % L, "HVDC 2 bipoles (N-1)", "cap / cap+30yr loss ($M)",
        "%s / %s" % (rng(*best[(L, "HVDC2")], "%.0f"), rng(*best[(L, "HVDC2_30yr")], "%.0f")), "$M")

def best_ac(fr, Lkm):
    c = []
    for i in range(0, 11):
        ks = ks_max * i / 10.0
        cost, n, per, kc, q_sc, eq = cor2(fr, Lkm, ks)
        c.append((mid(cost), eq))
    return min(c)

def corridor_pair(Lkm, MW, price, Lq, yrs, f_old, f_new):
    """12/12.5 Hz minus present frequency (f_old), v1 and v2, $M, for MW over Lkm."""
    k = MW / cor_P
    out = []
    for v2 in (False, True):
        def tot(fr):
            ac, eq = best_ac(fr, Lkm)
            ac_t = ac + (om_rate * ac * yrs + sp_eq * eq if v2 else 0.0)
            hv = (2 * Lkm / km_mi * mid(hvdc_line) + 4 * hvdc_conv) / 1e6
            hl = 2 * mid(hvdc_loss) * cor_P * Lq * 8760.0 * price * yrs / 1e6 * 2
            hv_t = hv + hl + (om_rate * hv * yrs + sp_eq * 4 * hvdc_conv / 1e6 if v2 else 0.0)
            return min(ac_t, hv_t)
        out.append((tot(f_new) - tot(f_old)) * k)
    return out

# ---- 10. Five whole systems (SOURCED peaks & prices, realistic vaults & ties!) ---------------
dense_vault_ft3 = inp("60 Hz 500 kVA vault volume", 100.0, "ft3", "scaled from DOE Table IV.28 (200 ft3 floor)")
vault_200 = inp("vault cost at 200 ft3 (2022 USD)", 94321.0, "$", "DOE 2024 Table IV.28")
vault_500 = inp("vault cost at 500 ft3 (2022 USD)", 268964.0, "$", "DOE 2024 Table IV.28")
vault_exp = math.log(vault_500 / vault_200) / math.log(2.5)
# External tank/vault volume scales as mass^(3/4) ~ 2.6x (not 3.6x metal mass), and concrete vaults carry 0% O&M
vol_ratio   = inp("external tank/vault volume ratio, 12 Hz vs 60 Hz", 3.6 ** 0.75, "times", "tank envelope scales as active mass^(3/4) = 2.61")
vault_share = inp("share of urban 500 kVA units in underground vaults", 0.15, "fraction", "central business district network vaults")
rect_hh     = inp("compound 12-pulse rectifier per household", (28.0, 108.0), "$", "book Part I/II (20-home compound)")
inv_hh      = inp("optional legacy inverter sub-panel per household", (300.0, 600.0), "$", "transition-only variant; 0 in main turnover case")
tie_per_MW  = inp("rotary frequency converter at grid tie", 0.275, "$ million/MW", "book Part III/Appendix A ($50k-$500k/MW midpoint)")
rot_loss    = inp("rotary tie round-trip loss", 0.03, "fraction of energy transferred", "two synchronous machines at ~98.5% each")
tie_util    = inp("average cross-border tie utilization", 0.25, "fraction of nameplate", "typical interconnector average net transfer factor")

SYSTEMS = (
    ("America",   759180.0, 60.0, 12.0, (40.0,  85.0), 136e6, 0.82, ((1361.0, 3100.0), (800.0, 37950.0)), 22800.0,
     "peak: EIA 2025 record; prices: EIA 2025 wholesale/industrial; corridor: PDCI 1,361 km + 5% long-haul"),
    ("Germany",    75600.0, 50.0, 12.5, (96.0, 185.0),  41e6, 0.78, ((700.0, 4000.0), (500.0, 4000.0)),   26000.0,
     "peak: SMARD 2025 max; prices: SMARD 2025 day-ahead EUR 89.32 & industrial EUR 170 at 1.08 USD/EUR; corridor: SuedLink"),
    ("Zambia",      2204.0, 50.0, 12.5, (25.0,  40.0),   2.0e6, 0.46, ((400.0, 1000.0),),                   1000.0,
     "peak: ZESCO 2025; generation: ERB 2025 (14,360 GWh); corridor: Kariba-Copperbelt ~400 km"),
    ("Hong Kong",   9645.0, 50.0, 12.5, (120.0, 180.0),  2.7e6, 1.00, (),                                   2000.0,
     "peak: CLP 7,455 MW + HK Electric 2,190 MW (2025 Annual Reports); Daya Bay import ~2,000 MW"),
    ("Japan",     159160.0, 60.0, 12.0, (85.0, 140.0),  56e6, 0.92, (),                                      0.0,
     "peak: OCCTO FY2025; prices: JEPX 2024-25 avg JPY 12.5 & industrial JPY 21 at 150 JPY/USD; island grid"),
)

sys_out = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    inp("system %s" % name, (peak, hh, urban, ties), "MW, hh, urban, ties MW", how)
    sc = peak / 1000.0
    for yrs in periods:
        for (price, Lq, tag) in ((pr_lo, loadings[0], "low"), (pr_hi, loadings[1], "high")):
            # Compute fleet deltas vs GOES 60 Hz mineral-oil AND symmetric GOES 60 Hz (ester) at 60 yr
            fl = {}
            c1_60 = fleet_tco(Lq, "GOES 60 Hz", price, yrs, v2=False, credit_ester=False)
            c2_60 = fleet_tco(Lq, "GOES 60 Hz", price, yrs, v2=True,  credit_ester=False)
            c1_60e = fleet_tco(Lq, "GOES 60 Hz (ester)", price, yrs, v2=False, credit_ester=True)
            c2_60e = fleet_tco(Lq, "GOES 60 Hz (ester)", price, yrs, v2=True,  credit_ester=True)
            for m in ("size_IF", "size_NOES", "mature_NOES_Al", "mature_IF_Al", "stress_A"):
                c1_12 = fleet_tco(Lq, m, price, yrs, v2=False, credit_ester=False)
                c2_12 = fleet_tco(Lq, m, price, yrs, v2=True,  credit_ester=False)
                c1_12e = fleet_tco(Lq, m, price, yrs, v2=False, credit_ester=True)
                # (vs GOES min same life, vs GOES min same life v2, vs GOES min 32yr with 12Hz ester, vs GOES 60Hz ester symmetric)
                fl[m] = (sc * (c1_12 - c1_60), sc * (c2_12 - c2_60), sc * (c1_12e - c1_60), sc * (c1_12e - c1_60e))
            corv = [0.0, 0.0]
            for (Lkm, MW) in cors:
                a, b = corridor_pair(Lkm, MW, price, Lq, yrs, f_old, f_new)
                corv[0] += a; corv[1] += b
            # Dense urban vaults (external volume ratio 2.61, 0% maintenance on concrete)
            n500 = cnt_12[(Lq, "500 kVA")] * sc
            vault60 = vault_200 * (dense_vault_ft3 / 200.0) ** vault_exp / 1e6
            dense = n500 * urban * vault_share * vault60 * (vol_ratio ** vault_exp - 1.0)
            # Rotary ties (realistic 25% average interconnector utilization)
            tie_cap = ties * tie_per_MW
            tie_loss = rot_loss * ties * tie_util * 8760.0 * price * yrs / 1e6
            tie1 = tie_cap + tie_loss
            tie2 = tie1 + om_rate * tie_cap * yrs + sp_eq * tie_cap
            # Customer edge (compound rectifier only; turnover with 0 premium)
            edge = hh * mid(rect_hh) / 1e6
            # New-build / upgraded feeder copper offset (shown separately, not subtracted from retrofit baseline)
            cu_offset = hh * feeder_cu_saved_per_hh / 1e6
            base_other1 = corv[0] + dense + tie1 + edge
            base_other2 = corv[1] + dense + tie2 + edge
            sys_out[(name, yrs, tag)] = dict(
                price=price, load=Lq, fl=fl, corr=tuple(corv), dense=dense,
                ties=(tie1, tie2), edge=edge, cu_offset=cu_offset,
                tot_if=(fl["size_IF"][0] + base_other1, fl["size_IF"][1] + base_other2, fl["size_IF"][2] + base_other1, fl["size_IF"][3] + base_other1),
                tot_noes=(fl["size_NOES"][0] + base_other1, fl["size_NOES"][1] + base_other2, fl["size_NOES"][2] + base_other1, fl["size_NOES"][3] + base_other1),
                tot_mat_noes=(fl["mature_NOES_Al"][0] + base_other1, fl["mature_NOES_Al"][1] + base_other2, fl["mature_NOES_Al"][2] + base_other1, fl["mature_NOES_Al"][3] + base_other1),
                tot_mat_if=(fl["mature_IF_Al"][0] + base_other1, fl["mature_IF_Al"][1] + base_other2, fl["mature_IF_Al"][2] + base_other1, fl["mature_IF_Al"][3] + base_other1),
                tot_stress=(fl["stress_A"][0] + base_other1, fl["stress_A"][1] + base_other2),
            )
            put("9 five systems", "%s %dyr %s" % (name, yrs, tag),
                "IF / NOES / Mature NOES+Al / vs Min-Oil Ester60 / Symm Ester60 ($M)",
                "%.0f / %.0f / %.0f / %.0f / %.0f" % (
                    sys_out[(name, yrs, tag)]["tot_if"][0],
                    sys_out[(name, yrs, tag)]["tot_noes"][0],
                    sys_out[(name, yrs, tag)]["tot_mat_noes"][0],
                    sys_out[(name, yrs, tag)]["tot_mat_noes"][2],
                    sys_out[(name, yrs, tag)]["tot_mat_noes"][3],
                ), "$ million")

# ---- 11. All-DC (SST) system comparison ------------------------------------------------------
sst_dist  = inp("SST distribution price", (100.0, 300.0), "$/kVA", "book Part III: $50k-$150k per 500 kVA")
sst_bulk  = hvdc_conv / 2000.0 / 1000.0
sst_extra = 0.30
sst_eff   = (0.965, 0.965, 0.955)
sst_life  = 15.0
om_dc     = 0.03
sp_dc     = 0.10

dcs = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    sc = peak / 1000.0
    for yrs in periods:
        for (price, Lq, tag) in ((pr_lo, loadings[0], "low"), (pr_hi, loadings[1], "high")):
            sst_cost = sum(cnt_60[(Lq, nm)] * kva * (sst_bulk if kva >= 50e3 else mid(sst_dist)) / 1e6
                           for nm, kva, _ in SIZES) * (1 + sst_extra)
            buy_dc = sst_cost * (1 + nrep(yrs, sst_life)) * sc
            pu60, nl60, ll60 = fleet_calc(Lq, "GOES 60 Hz")
            buy_60 = pu60 * (1 + nrep(yrs, trf_life_min)) * sc
            loss_dc = (peak * 1000.0) * sum(1 - e for e in sst_eff) * 8.76 * price * yrs / 1e6
            loss_60 = (nl60 + ll60 * Lq ** 2) * sc * 8.76 * price * yrs / 1e6
            tie_dc  = ties * hvdc_conv / 2000.0 / 1e6 + mid(hvdc_loss) * ties * tie_util * 8760.0 * price * yrs / 1e6
            v1_dc = (buy_dc - buy_60) + (loss_dc - loss_60) + tie_dc
            v2_dc = v1_dc + (om_dc * sst_cost * yrs - om_rate * pu60 * yrs) * sc + (sp_dc * sst_cost - sp_hv_eq * pu60) * sc
            o = sys_out[(name, yrs, tag)]
            dcs[(name, yrs, tag)] = (o["tot_noes"][2], o["tot_if"][2], o["tot_mat_noes"][2], o["tot_mat_noes"][3], v1_dc, v2_dc)
            put("11 all-dc comparison (%dyr, %s)" % (yrs, tag), name,
                "12 Hz Peacetime NOES / Mature vs Min-Oil / All-DC ($M)",
                "%.0f / %.0f / %.0f" % (o["tot_noes"][2], o["tot_mat_noes"][2], v1_dc), "$ million")

# ---- 12. Resilience, transformer wait, and embargo break-even --------------------------------
D_events     = (3.0, 5.0)
si_factor    = 2.0
R_si         = 2.0
fail         = 0.01
fail_mult    = 3.0
outage_share = (0.2, 0.4, 1.0)
wait_base    = (36.0, 24.0, 3.0)   # months: DOE 36m 500 MVA, DIIS+proc 24m 50 MVA, 3m dist
wait_loc     = (12.0, 7.5, 0.5)    # months: local workshop 12 Hz
spares_cov     = 0.03
spares_cov_map = {"America": 0.03, "Germany": 0.03, "Zambia": 0.0, "Hong Kong": 0.03, "Japan": 0.03}
inp("held transformer spares coverage", "3% (Zambia 0%)", "fraction of fleet",
    "ZESCO holds 0% spares; 3% strategic stock assumed for US, Germany, Hong Kong, Japan")
hv_reroute     = 0.5
lam_si         = 0.07
si_mult        = 2.0
si_spares      = 0.10
si_spares_map  = {"America": 0.10, "Germany": 0.10, "Zambia": 0.0, "Hong Kong": 0.10, "Japan": 0.10}
inp("held HVDC/inverter silicon spares", "10% (Zambia 0%)", "fraction of valve stock",
    "Zambia holds 0% silicon spares; 10% module stock assumed elsewhere")
cut_G        = 0.80
cut_N        = 0.30

RES = {
    "America":   (29000.0, 4200.0, "US BEA 2024-25 GDP ~$29T; EIA ~4,200 TWh"),
    "Germany":   ( 4700.0,  465.8, "GDP ~$4.7T; SMARD 2025 465.8 TWh"),
    "Zambia":    (   28.0,   14.36, "GDP ~$28B; ERB 2025 14,360 GWh"),
    "Hong Kong": (  407.0,   46.5, "GDP ~$407B; EMSD 2025 ~46.5 TWh"),
    "Japan":     ( 4200.0,  805.9, "GDP ~$4.2T; OCCTO/METI 805.9 TWh"),
}

def tier_unserved(mult, D, local, sp=spares_cov):
    tot = 0.0
    for tier in (0, 1, 2):
        lam = fail * mult
        if local:
            f_ = max(0.0, lam * wait_loc[tier] / 12.0 - sp)
        else:
            steps = 200; f_ = 0.0
            for i in range(steps):
                tt = (i + 0.5) * D / steps
                f_ += max(0.0, lam * tt - sp) / steps
        tot += outage_share[tier] * min(1.0, f_)
    return min(1.0, tot)

def f_silicon(D, mult, si_sp=si_spares, R=R_si):
    T = D + R; steps = 200; f_ = 0.0
    for i in range(steps):
        tt = (i + 0.5) * T / steps
        f_ += min(1.0, max(0.0, lam_si * mult * tt - si_sp)) / steps
    return f_

SCEN = (
    ("Silicon embargo (chips only)", True, True),
    ("Steel & transformer embargo",  False, False),
    ("Full blockade (all imports)",  False, True),
)

res_out = {}; zall = {}; se = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    gdp, twh, _ = RES[name]
    voll = gdp / twh    # $/kWh
    mean_MW = twh * 1e6 / 8760.0
    mult = fail_mult if name == "Zambia" else 1.0
    smult = si_mult if name == "Zambia" else 1.0
    hv_share = sum(MW for (Lkm, MW) in cors) / peak
    sp_c = spares_cov_map[name]
    si_sp_c = si_spares_map[name]
    # Ordinary-year wait
    row = []
    for waits, spc in ((wait_base, 0.0), (wait_base, sp_c), (wait_loc, sp_c)):
        c = sum(outage_share[t] * max(0.0, fail * mult * waits[t] / 12.0 - spc) for t in (0, 1, 2))
        gwh = c * mean_MW * 8760.0 / 1000.0
        row.append((c, gwh, gwh * voll))
    zall[name] = row
    put("12 ordinary-year wait", name, "VOLL ($/kWh) / Imported held spares / Local 12Hz / 30yr saving",
        "%.2f / $%.0fM/yr / $%.0fM/yr / $%.0fM" % (voll, row[1][2], row[2][2], (row[1][2] - row[2][2]) * 30.0), "")
    for (sc_name, trf_ok, si_cut) in SCEN:
        for D in D_events:
            fb  = 0.0 if trf_ok else tier_unserved(mult, D, False, sp=sp_c)
            f12 = 0.0 if trf_ok else tier_unserved(mult, D, True, sp=sp_c)
            fsi = f_silicon(D, smult, si_sp=si_sp_c) if si_cut else 0.0
            e_base = mean_MW * 8760.0 * (fb * D + hv_share * hv_reroute * fsi * (D + R_si))
            e_12   = mean_MW * 8760.0 * (f12 * D)
            ben = (e_base - e_12) * 1000.0 * voll / 1e6
            res_out[(name, sc_name, D)] = dict(voll=voll, fb=fb, f12=f12, fsi=fsi, ben=ben)
            if D == 5.0:
                put("12 embargo 5-yr (%s)" % name, sc_name, "5-yr saving ($M)", "%.0f" % ben, "$ million")
    # GOES vs NOES steel embargo
    serow = []
    for D in D_events:
        fb = tier_unserved(mult, D, False, sp=sp_c); f12 = tier_unserved(mult, D, True, sp=sp_c)
        b_g = mean_MW * 8760.0 * (fb * cut_G * D - f12 * D) * 1000.0 * voll / 1e6
        b_n = mean_MW * 8760.0 * (fb * cut_N * D - f12 * D) * 1000.0 * voll / 1e6
        serow.append((D, b_g, b_n))
    se[name] = serow

# ---- 13. Data centers & rapid expansion (SOURCED: LBNL Dec 2024 & CBRE H2 2024/2025) ----------
dc_gw    = inp("new US data-center load growth", (4.0, 8.0, 12.0), "GW/yr peak",
               "DOE/LBNL Dec 2024 Report: 176 TWh (2023) to 325-580 TWh (2028) = 3.4-9.2 GW/yr avg, 4-12 GW/yr peak")
dc_val   = inp("value of 1 MW energized 1 yr earlier", (1.5, 2.3, 5.0), "$M/MW-yr",
               "CBRE North America Data Center Trends: $184-$196/kW-mo ($2.21-$2.35M/MW-yr, 1.4% vacancy); $5M AI compute")
dc_capex = inp("data-center shell/power/cooling CapEx", (8.0, 10.0, 12.0), "$M/MW", "industry build benchmarks before IT gear")
dc_avoid = ((wait_base[1] - wait_loc[1]) / 12.0, (wait_base[0] - wait_loc[0]) / 12.0)

def hv_tier_cost(Lq, price, mode, yrs=30):
    ex = 0.0
    noes_delta_pf = opt_f["NOES 12 Hz"][0] - opt_f["IF 12 Hz"][0]
    for nm, kva, _ in SIZES:
        if kva < 50e3: continue
        g = goes_unit(kva); n_ = cnt_12[(Lq, nm)]
        if mode == "GOES 60 Hz":
            pf_, nf_, lf_ = 1.0, 1.0, 1.0
        elif mode == "size_IF":
            pf_, nf_, lf_ = opt_f["IF 12 Hz"]
        elif mode == "mature_NOES_Al":
            pf_, nf_, lf_ = pf_50M_mature + noes_delta_pf, opt_f["NOES 12 Hz"][1], opt_f["NOES 12 Hz"][2]
        else:
            raise ValueError(mode)
        ex += n_ * g[0] * pf_ / 1e6 + (n_ * g[1] * nf_ + n_ * g[2] * lf_ * Lq ** 2) * 8.76 * price * yrs / 1e6
    return ex

hv60   = hv_tier_cost(loadings[0], 40.0, "GOES 60 Hz")
hv_if  = hv_tier_cost(loadings[0], 40.0, "size_IF") - hv60
hv_mat = hv_tier_cost(loadings[0], 40.0, "mature_NOES_Al") - hv60
for ti, tname in enumerate(("50 MVA", "500 MVA")):
    for v_ in dc_val:
        val_gw = 1000.0 * dc_avoid[ti] * v_
        put("13 data centers", "%s ($%.1fM/MW-yr)" % (tname, v_), "avoided wait value/GW / ROI (IF / Mat)",
            "$%.0fM / %.0fx / %.0fx" % (val_gw, val_gw / hv_if, val_gw / hv_mat), "")

# Failure-rate x spares sensitivity per 1,000 MW (fraction unserved on imported vs local 12 Hz)
wait_sens = []
for f_yr in (0.01, 0.02, 0.03):
    for sp_cov in (0.0, 0.02, 0.03, 0.05):
        c_imp = sum(outage_share[t] * max(0.0, f_yr * wait_base[t] / 12.0 - sp_cov) for t in (0, 1, 2))
        c_loc = sum(outage_share[t] * max(0.0, f_yr * wait_loc[t] / 12.0 - sp_cov) for t in (0, 1, 2))
        wait_sens.append((f_yr, sp_cov, c_imp, c_loc))
        put("12 wait sensitivity", "%.0f%% fail, %.0f%% spares" % (100 * f_yr, 100 * sp_cov),
            "unserved load % (imported vs local 12 Hz)", "%.2f%% vs %.2f%%" % (100 * c_imp, 100 * c_loc), "")

# ---- 14. Wargame: 1,000 km 2,000 MW corridor (HVDC vs 12.5 Hz AC) ----------------------------
wg_L = 1000.0
b12 = best[(wg_L, 12.5)]; n12, per12 = b12[2], b12[3]
hits_ac = n12 - math.ceil(0.5 * cor_P / per12) + 1
wg_si_lead = si_factor * wait_base[0]

# ---- 15. Generate clean, publication-grade Appendix B (sequential IDs, 6x9 tables!) ----------
# ---- 12b. Design savings the whole-system totals carry ---------------------------------------
indoor_share = inp("share of urban 500 kVA units indoors that would need a fire vault with mineral oil", 0.10, "fraction",
    "INFERRED: two thirds of the 15% underground-vault share; no installed-base figure found")
fire_vault   = inp("fire vault and suppression avoided per indoor unit", 125000.0, "$", "book Part IV $50k-200k; middle")
ins_rate     = inp("transformer property insurance premium", 0.003, "fraction of purchase/yr", "INFERRED; no base premium sourced")
ins_cut      = inp("premium reduction, class K fluid", 0.20, "fraction of premium", "book Part IV 10-30%; middle")
oil_L_kVA    = inp("insulating fluid per kVA of installed transformer", 0.4, "L/kVA", "INFERRED from typical nameplate oil volumes")
oil_disposal = inp("mineral oil disposal cost avoided", 1.25, "$/L", "book Part IV $0.50-2/L; middle")
spill_rate   = inp("spills per unit per year", 0.001, "1/yr", "INFERRED; no fleet spill statistic sourced")
spill_hv     = inp("spill response saved, substation and transmission units", 17000.0, "$/spill", "INFERRED from book Part IV: tens of thousands vs low thousands")
spill_dist   = inp("spill response saved, distribution units (500 kVA and below)", 2000.0, "$/spill", "INFERRED: a few hundred litres against tens of thousands")
theft_min    = inp("distribution units drained per year, mineral oil, high-theft region", 0.035, "1/yr", "book Part IV 2-5% of fluid volume a year; middle")
theft_est    = inp("distribution units drained per year, ester, high-theft region", 0.01, "1/yr", "INFERRED: no resale market today, one may develop (book Part IV)")
theft_in     = "Zambia"   # book Part IV: sub-Saharan Africa; INFERRED not material in the other four
hh_kwh       = {"America": 10791.0, "Germany": 3000.0, "Zambia": 1500.0, "Hong Kong": 4500.0, "Japan": 4200.0}
inp("household electricity use", "US 10791; DE 3000; ZM 1500; HK 4500; JP 4200", "kWh/yr", "US: EIA 2022; others INFERRED")
dc_share     = inp("share of household use in appliances that can take 380 V DC", 0.60, "fraction", "INFERRED: lighting, electronics, inverter appliances")
front_loss   = inp("per-appliance AC-DC front-end loss avoided", 0.08, "fraction", "INFERRED typical, light load included; book Part III 5-15%")
rect_loss    = inp("compound 12-pulse rectifier loss", 0.015, "fraction", "INFERRED: passive diode rectifier")
appl_life    = inp("appliance turnover period", 15.0, "years", "INFERRED; savings ramp in as appliances are replaced")
design_sav = {}
for (name, peak, *_r) in SYSTEMS:
    sc = peak / 1000.0
    urban = _r[4]
    for yrs, tag, Lq in [(y, g, L_) for y in periods for g, L_ in (("low", loadings[0]), ("high", loadings[1]))]:
        o = sys_out[(name, yrs, tag)]
        sv_kva = sum(cnt_12[(Lq, nm)] * k for nm, k, _ in SIZES) * sc
        items = (
            ("Feeder copper", o["cu_offset"] if yrs == 60 else 0.0),
            ("Fire vaults", cnt_12[(Lq, "500 kVA")] * sc * urban * indoor_share * fire_vault / 1e6),
            ("DC at home", _r[3] * hh_kwh[name] * dc_share * (front_loss - rect_loss) / 1000.0 * o["price"] * yrs * (1.0 - appl_life / (2.0 * yrs)) / 1e6),
            ("Oil theft", (((theft_min * wait_base[2] - theft_est * wait_loc[2]) / 12.0 * RES[name][0] * 1000.0
                            + (theft_min - theft_est) * sc * sum(cnt_12[(Lq, nm)] * goes_unit(k)[0] * small_pf_al for nm, k, _ in SIZES if k < 50e3) / 1e6) * yrs)
                          if name == theft_in else 0.0),
            ("Insurance", ins_rate * ins_cut * fleet_calc(Lq, "mature_NOES_Al")[0] * sc * yrs),
            ("Oil disposal", oil_disposal * oil_L_kVA * sv_kva / 1e6 if yrs == 60 else 0.0),
            ("Spills", spill_rate * yrs * sc * sum(cnt_12[(Lq, nm)] * (spill_hv if k >= 50e3 else spill_dist) for nm, k, _ in SIZES) / 1e6),
            ("Shorter waits", (zall[name][1][2] - zall[name][2][2]) * yrs),
        )
        sv_total = sum(v for _, v in items)
        design_sav[(name, yrs, tag)] = (items, sv_total, o["tot_mat_noes"][2] - sv_total)
        put("12b design savings", "%s %dyr %s" % (name, yrs, tag), " / ".join(k for k, _ in items) + " / all-in net ($M)",
            " / ".join("%.0f" % v for _, v in items) + " / %.0f" % design_sav[(name, yrs, tag)][2], "$ million")

# The two alternatives, each credited with every design saving it would also have, so net is compared with net.
alt_dc_has    = ("Feeder copper", "DC at home", "Fire vaults", "Oil disposal", "Spills", "Oil theft")  # no oil, DC at the home
alt_ester_has = ("Fire vaults", "Insurance", "Oil disposal", "Spills", "Oil theft")                     # ester on 60 Hz GOES
dc_net, ester_net = {}, {}
for key, (items, _tot, _net) in design_sav.items():
    name, yrs, tag = key
    dc_net[key] = dcs[key][4] - sum(v for k, v in items if k in alt_dc_has)
    o = sys_out[key]
    ester_net[key] = o["tot_mat_noes"][2] - o["tot_mat_noes"][3] - sum(v for k, v in items if k in alt_ester_has)
    put("12c alternatives net of savings", "%s %dyr %s" % key, "proposal / all-DC / 60 Hz with ester only ($M against today's grid)",
        "%.0f / %.0f / %.0f" % (design_sav[key][2], dc_net[key], ester_net[key]), "$ million")

# ---- 12d. Events, counted as expected values (annual chance times cost) ------------------------
fire_rate    = inp("catastrophic mineral-oil fires, large units", 0.0015, "1/unit/yr", "CIGRE A2.37 as cited by Cargill: 1-2 per 400 units per two years (0.125-0.25%); middle, rounded down")
fire_cut     = inp("share of those fires ester prevents", 0.90, "fraction", "educated estimate from fire point 360 C vs 165 C")
fire_collat  = inp("fire loss beyond the burnt unit", 1.0, "x unit price", "educated estimate: adjacent plant, cleanup, outage")
sab_rate     = inp("large transformers lost to sabotage, US", 2.0, "1/yr", "educated estimate; other systems scaled by peak load")
sab_cost     = inp("cost per sabotage loss on today's grid", 55.0, "$M", "educated estimate: unit plus about 100 MW unserved for three days")
sab_cut      = inp("share of that cost the proposal avoids", 0.80, "fraction", "1-14 day in-place repair against months (book Part IV)")
block_p      = inp("chance per year of a five-year import blockade", 0.01, "1/yr", "educated estimate: about once a century")
dc_years     = inp("years the data-center build-out lasts", 10.0, "years", "educated estimate; LBNL forecasts to 2028")
dc_bound     = inp("share of new data-center load held up by transformers", 0.50, "fraction", "educated estimate")
dc_wait_cut  = inp("years of waiting avoided", 1.5, "years", "from 24 vs 7.5 and 36 vs 12 month queues")

event_sav, net_all, dc_all, ester_all = {}, {}, {}, {}
for (name, peak, *_r) in SYSTEMS:
    sc = peak / 1000.0
    for yrs in periods:
        for tag, Lq in (("low", loadings[0]), ("high", loadings[1])):
            key = (name, yrs, tag)
            fire = fire_rate * fire_cut * (1.0 + fire_collat) * sc * yrs * sum(cnt_60[(Lq, nm)] * goes_unit(k)[0] for nm, k, _ in SIZES if k >= 50e3) / 1e6
            sab = sab_rate * peak / SYSTEMS[0][1] * sab_cost * sab_cut * yrs
            block = block_p * yrs * res_out[(name, "Full blockade (all imports)", 5.0)]["ben"]
            dcv = dc_gw[1] * 1000.0 * dc_val[1] * dc_wait_cut * dc_bound * dc_years if name == "America" else 0.0
            items = (("Fire damage", fire), ("Sabotage", sab), ("Blockade", block), ("Data centers", dcv))
            event_sav[key] = items
            net_all[key] = design_sav[key][2] - fire - sab - block - dcv
            dc_all[key] = dc_net[key] - fire
            ester_all[key] = ester_net[key] - fire - 0.5 * sab
            put("12d events", "%s %dyr %s" % key, "fire / sabotage / blockade / data centers / net: proposal, all-DC, ester only ($M)",
                "%.0f / %.0f / %.0f / %.0f / %.0f / %.0f / %.0f" % (fire, sab, block, dcv, net_all[key], dc_all[key], ester_all[key]), "$ million")

def appendix():
    f0 = lambda x: f"{x:,.0f}"
    fs = lambda x: f"{x:+,.0f}"
    L = []
    L += [
        "# {{c:id02040}} — Calculations: Showing the Work", "",
        "## {{s:id02041}} — How to Read This Appendix", "",
        "Every calculated figure in this volume is generated by a single auditable script (`calc/model.py`) so that changing any physical or market input updates every table consistently. All costs are undiscounted 2025–2026 US dollars. Where two steels are compared on a 12 / 12.5 Hz grid, **NOES 12 Hz** represents peacetime production using widely traded non-oriented motor steel (made across dozens of countries, eliminating the ~12-mill GOES chokepoint), while **IF 12 Hz** represents domestic-surge or crisis production using commodity automotive Interstitial-Free sheet (`DC06` / `A1008 EDDS`). Both run on the exact same grid frequency and switchgear.", "",
    ]

    # B.2 Core loss
    L += [
        "## {{s:id02042}} — Core Loss per Kilogram", "",
        "Total core loss combines hysteresis loss with classical eddy-current loss, *P*_e = π²*f*²*B*²*d*² / (6ρ*D*), where *f* is frequency, *B* is peak flux density, *d* is sheet thickness, ρ is electrical resistivity, and *D* is density. Stepping from 50 Hz to 12.5 Hz cuts eddy loss by 16×; stepping from 60 Hz to 12 Hz cuts it by 25× (and by 1.8×–1.9× relative to 16.7 Hz Bahnstrom). At 12 Hz and 1.4 T:", "",
        "| Sheet Grade | Eddy (W/kg) | Hysteresis (W/kg) | Total (W/kg) |",
        "|:---|:---|:---|:---|",
    ]
    for name, (lo, hi) in core.items():
        h = hyst_IF if name.startswith("IF") else hyst_NO
        e = lo - h[0]
        L.append("| %s | %.3f | %.2f–%.2f | %.2f–%.2f |" % (name, e, h[0], h[1], lo, hi))
    L += ["", "For comparison, 0.27 mm grain-oriented steel (GOES) at 50/60 Hz and 1.7 T loses %.2f W/kg. At 12 Hz, ordinary motor-grade NOES (0.35–0.50 mm, 3%% Si) drops to %.2f–%.2f W/kg, well below 60 Hz GOES per kilogram, while commodity IF sheet (0.5–0.8 mm) lands at %.2f–%.2f W/kg." % (
        goes_wkg, core["NOES 0.35 mm (3% Si)"][0], core["NOES 0.50 mm (3% Si)"][1],
        core["IF 0.5 mm"][0], core["IF 0.8 mm"][1]), ""]

    # B.3 One 50 MVA unit
    L += [
        "## {{s:id02043}} — One 50 MVA Unit: First-Article, Bottom-Up, and 30-Year Cost", "",
        "A 12 Hz transformer trades extra iron and copper for freedom from specialty GOES mills. Using the Part IV design table (28 t core and 12 t copper for 60 Hz GOES; 105 t core and 26 t copper for 12 Hz IF/NOES):", "",
        "| 50 MVA Unit | No-Load | Full-Load | Eff. | First-Article Price |",
        "|:---|:---|:---|:---|:---|",
    ]
    for n in ("GOES 60 Hz", "NOES 12 Hz", "IF 12 Hz", "IF 16.7 Hz", "NOES 60 Hz"):
        t_, w_, ll, pr = units[n]
        L.append("| %s | %.0f kW | %.0f kW | %.2f%% | $%.2f–$%.2f M |" % (
            n, nl[n], nl[n] + ll, 100 * 50000.0 / (50000.0 + nl[n] + ll), pr[0], pr[1]))

    L += [
        "", "A bottom-up material breakdown explains why the first-article 50 MVA price ($3.0–$5.2 M vs. $1.2–$2.2 M, ratio 2.41×) overstates mature volume pricing. Core steel cost roughly cancels out (105 t of IF steel at $800–$1,050/t costs $84k–$110k, matching 28 t of GOES at $3,000–$6,000/t = $84k–$168k), copper rises by 2.17× (26 t vs. 12 t), and tank/ester mass scales as 2.69×. Across 1.0×–1.5× non-material scaling, bottom-up 50 MVA 12 Hz pricing spans **$%.2f–$%.2f M** across the GOES base range (midpoint **$%.2f–$%.2f M**):" % (mat_50M_band[0], mat_50M_band[1], mat_50M_mid[0], mat_50M_mid[1]), "",
        "| Cost Range | GOES Materials | 12 Hz Materials | Mature Price Ratio (1.0× non-mat.) | Mid-Volume (1.5× non-mat.) |",
        "|:---|:---|:---|:---|:---|",
    ]
    for k in ("low", "high"):
        m60_, m12_, _ = bu_out[k]
        L.append("| %s end | $%.2f M | $%.2f M | %.2f× | %.2f× |" % (k.capitalize(), m60_, m12_, bu_out[(k, 1.0)], bu_out[(k, 1.5)]))

    L += ["", "Over 30 years at EIA 2025 US wholesale ($40/MWh) to industrial ($85/MWh) electricity prices and 50%–70% loading (undiscounted total cost in $M, difference from 60 Hz GOES in brackets):", "",
          "| Price & Loading | GOES 60 Hz | NOES 12 Hz | IF 12 Hz | IF 16.7 Hz |",
          "|:---|:---|:---|:---|:---|"]
    for price in eprice:
        for load in loadings:
            vals = {n_: (tot_, d_) for (y_, p_, l_, n_, tot_, d_) in cmp_rows if y_ == 30 and p_ == price and l_ == load}
            L.append("| $%g/MWh, %d%% | %.1f | %.1f (%+.1f) | %.1f (%+.1f) | %.1f (%+.1f) |" % (
                price, load * 100, vals["GOES 60 Hz"][0],
                vals["NOES 12 Hz"][0], vals["NOES 12 Hz"][1],
                vals["IF 12 Hz"][0], vals["IF 12 Hz"][1],
                vals["IF 16.7 Hz"][0], vals["IF 16.7 Hz"][1]))
    L += [""]

    # B.4 Conductors
    L += [
        "## {{s:id02044}} — Conductor: Copper, Aluminum, and Feeder Voltage", "",
        "For power *P* carried over distance *l* at loss fraction *f*, conductor mass scales inversely with voltage squared: *M* = *n*ρ*Dl*²*P* / (*fV*²cos²φ). For **equal electrical resistance** (and therefore equal load loss), aluminum requires %.2f× the cross-sectional area of copper, weighs %.2f× as much, and costs only %.0f%%–%.0f%% as much in metal. Stepping a 100 kW, 500 m street feeder (3%% loss) from 400 V three-phase to 575 V three-phase cuts copper mass by %s kg, saving **$%s per 20-home compound ($%s per household)** in conductor metal alone:" % (
            rho_al / rho_cu, m_ratio,
            100 * m_ratio * al_price[0] / cu_price[1], 100 * m_ratio * al_price[1] / cu_price[0],
            f0(mc_400 - mc_575), f0(feeder_cu_saved_per_compound), f0(feeder_cu_saved_per_hh)), "",
        "| Supply | Copper Mass & Cost | Aluminum (Equal Loss) |",
        "|:---|:---|:---|",
    ]
    for case, n, V, pf in (("400 V 3-phase", 3, 400.0, 0.95), ("575 V 3-phase", 3, 575.0, 0.95), ("240 V split-phase", 2, 240.0, 1.0)):
        mc = mass(n, V, feeder_L, feeder_P, feeder_f, pf, rho_cu, d_cu)
        ma = mass(n, V, feeder_L, feeder_P, feeder_f, pf, rho_al, d_al)
        L.append("| %s | %s kg ($%s–$%s) | %s kg ($%s–$%s) |" % (
            case, f0(mc), f0(mc * cu_price[0]), f0(mc * cu_price[1]), f0(ma), f0(ma * al_price[0]), f0(ma * al_price[1])))
    L += [""]

    # B.5 Transmission Limits
    L += [
        "## {{s:id02045}} — Transmission Limits", "",
        "Line reactance *X* = 2π*fLl* falls linearly with frequency, raising the steady-state stability limit *P* = *V*²/*X* by 4× (50→12.5 Hz) to 5× (60→12 Hz). Open-end Ferranti voltage rise falls as *f*² (from 16.10%% at 50 Hz to 1.01%% at 12.5 Hz, and from 23.18%% at 60 Hz to 0.93%% at 12 Hz), and underground/submarine cable critical length increases inversely with *f* (from 83 km at 50 Hz to **332 km** at 12.5 Hz, and from 69 km at 60 Hz to **346 km** at 12 Hz). For a 500 km, 500 kV circuit (*L* = 1.0 mH/km):", "",
        "| Frequency | Stability Limit | Ferranti Rise | Cable Critical Length |",
        "|:---|:---|:---|:---|",
    ]
    for fr in (50.0, 12.5, 60.0, 12.0, 16.7):
        L.append("| %g Hz | %s MW | %.2f%% | %.0f km |" % (
            fr, f0((line_V ** 2 / (2 * math.pi * fr * line_Lh * line_L)) / 1e6),
            16.1 * (fr / 50.0) ** 2, 83.0 * 50.0 / fr))
    L += [""]

    # B.6 Pole consolidation
    L += [
        "## {{s:id02046}} — Pole Transformers vs. the 12 Hz Compound Transformer", "",
        "For twenty North American homes, conventional 60 Hz distribution uses four 25 kVA pole transformers ($%s–$%s total retail across two North American suppliers). The 12 Hz compound architecture consolidates those four pole units into **one 100 kVA compound transformer plus a passive 12-pulse rectifier ($550–$2,150)**. Note two boundaries: consolidating 4×25 kVA into one 100 kVA unit also reduces hardware cost at 60 Hz (one 100 kVA 60 Hz GOES unit is cheaper upfront than the 12 Hz Cu unit), though US 240 V split-phase secondaries normally limit single-transformer service runs unless stepped up to 575 V; and the 1.35× (Cu) / 0.88× (Al) distribution multiples are anchored to Part I's local-workshop estimates against the 2.41× 50 MVA first-article upper bound:" % (f0(four25[0]), f0(four25[1])), "",
        "| Configuration (20 Homes) | Retail Purchase Price | Difference vs. 4×25 kVA |",
        "|:---|:---|:---|",
        "| Four 25 kVA 60 Hz pole units | $%s–$%s | Baseline |" % (f0(four25[0]), f0(four25[1])),
        "| One 100 kVA 60 Hz GOES unit (consolidated 60 Hz) | $%s–$%s | %+.0f%% to %+.0f%% |" % (
            f0(P100[0]), f0(P100[1]), 100*(P100[0]/four25[0]-1), 100*(P100[1]/four25[1]-1)),
        "| One 100 kVA 12 Hz compound (Cu, 1.35× + rectifier) | $%s–$%s | %+.0f%% to %+.0f%% |" % (
            f0(comp12_cu[0]), f0(comp12_cu[1]), 100*(comp12_cu[0]/four25[0]-1), 100*(comp12_cu[1]/four25[1]-1)),
        "| One 100 kVA 12 Hz compound (Al, 0.88× + rectifier) | $%s–$%s | %+.0f%% to %+.0f%% |" % (
            f0(comp12_al[0]), f0(comp12_al[1]), 100*(comp12_al[0]/four25[0]-1), 100*(comp12_al[1]/four25[1]-1)),
        "| Upper-bound stress test (2.41× + rectifier) | $%s–$%s | %+.0f%% to %+.0f%% |" % (
            f0(comp12_hi[0]), f0(comp12_hi[1]), 100*(comp12_hi[0]/four25[0]-1), 100*(comp12_hi[1]/four25[1]-1)),
        "",
    ]

    # B.7 Whole system fleet per 1,000 MW
    L += [
        "## {{s:id02047}} — Transformer Fleet per 1,000 MW of Peak Load", "",
        "Every megawatt of peak load crosses one transmission unit (500 MVA), one substation unit (50 MVA), and one distribution unit (split 50%% 500 kVA, 30%% 100 kVA, 20%% 25 kVA on 60 Hz; consolidated to 50%% 500 kVA and 50%% 100 kVA compound on 12 Hz). Unit prices and losses follow power laws anchored to the sourced 100 kVA retail unit and 50 MVA unit (exponents: price %.2f, no-load %.2f, load loss %.2f). Because IEEE C57.154 natural-ester paper-life extension (60 yr vs. DOE's 32-yr mineral-oil mean) is thermal/chemical rather than frequency-dependent, natural ester extends life on **both** 60 Hz and 12 Hz transformers (at a +8%% ester premium on GOES). The proposal includes ester, so the 60-year tables compare it with mineral-oil GOES as installed today, and show ester-filled 60 Hz GOES alongside for reference ($M per 1,000 MW):" % (a_pr, b_nl, c_ll), "",
        "- **IF 12 Hz (size-matched):** 50–500 MVA at first-article 2.41×, distribution ≤500 kVA at 1.35× Cu, compound consolidation.",
        "- **NOES 12 Hz (peacetime):** Same size-matched pricing using motor-grade NOES steel (~35%% lower no-load loss than IF).",
        "- **Mature NOES + Al:** Bottom-up mature HV pricing (~%.2f×), equal-resistance aluminum distribution windings (0.88×), compound consolidation." % (pf_50M_mature + opt_f["NOES 12 Hz"][0] - opt_f["IF 12 Hz"][0]), "",
    ]
    for yrs, cred, label in ((30, False, "30-year fleet TCO (purchase + losses, $M per 1,000 MW)"),
                             (60, False, "60-year fleet TCO, equal 32-yr mineral-oil life (1 replacement each, $M per 1,000 MW)")):
        L += [label + ":", "",
              "| Case | GOES 60 Hz | IF 12 Hz | NOES 12 Hz | Mature NOES+Al |",
              "|:---|:---|:---|:---|:---|"]
        for price in eprice:
            for Lq in loadings:
                g = fleet_tco(Lq, "GOES 60 Hz", price, yrs, v2=False, credit_ester=False)
                v_if = fleet_tco(Lq, "size_IF", price, yrs, v2=False, credit_ester=cred)
                v_no = fleet_tco(Lq, "size_NOES", price, yrs, v2=False, credit_ester=cred)
                v_ma = fleet_tco(Lq, "mature_NOES_Al", price, yrs, v2=False, credit_ester=cred)
                L.append("| $%g/MWh, %d%% | %s | %s (%s) | %s (%s) | %s (%s) |" % (
                    price, Lq * 100, f0(g), f0(v_if), fs(v_if - g), f0(v_no), fs(v_no - g), f0(v_ma), fs(v_ma - g)))
        L += [""]

    L += ["60-year fleet TCO with natural ester (in brackets: difference from today's mineral-oil GOES Min., then from 60 Hz GOES if it also used ester, Est.; $M/GW):", "",
          "| Case | GOES Min. | GOES Est. | IF 12 Hz | NOES 12 Hz | Mat. NOES+Al |",
          "|:---|:---|:---|:---|:---|:---|"]
    for price in eprice:
        for Lq in loadings:
            gm = fleet_tco(Lq, "GOES 60 Hz", price, 60, v2=False, credit_ester=False)
            ge = fleet_tco(Lq, "GOES 60 Hz (ester)", price, 60, v2=False, credit_ester=True)
            v_if = fleet_tco(Lq, "size_IF", price, 60, v2=False, credit_ester=True)
            v_no = fleet_tco(Lq, "size_NOES", price, 60, v2=False, credit_ester=True)
            v_ma = fleet_tco(Lq, "mature_NOES_Al", price, 60, v2=False, credit_ester=True)
            L.append("| $%g/MWh, %d%% | %s | %s | %s (%s / %s) | %s (%s / %s) | %s (%s / %s) |" % (
                price, Lq * 100, f0(gm), f0(ge),
                f0(v_if), fs(v_if - gm), fs(v_if - ge),
                f0(v_no), fs(v_no - gm), fs(v_no - ge),
                f0(v_ma), fs(v_ma - gm), fs(v_ma - ge)))
    L += [""]

    # B.8 Transmission Corridor & HVDC
    L += [
        "## {{s:id02048}} — Transmission Corridors: AC Compensation vs. HVDC", "",
        "Using MISO MTEP24 capital costs ($4.1–$5.1 M/mi 500 kV AC, $24,806/MVAr shunt reactors, $2.5–$3.5 M/mi ±500 kV HVDC line, $479 M per 2,000 MW LCC converter station) and WECC-escalated series capacitors (up to 50%% compensation), a 2,000 MW N-1 corridor compares as follows ($M):", "",
        "| Length | 60 Hz AC (Best Comp.) | 12 Hz AC | HVDC 2 Bipoles (N-1 Cap.) | HVDC N-1 Cap. + 30-Yr Loss |",
        "|:---|:---|:---|:---|:---|",
    ]
    for Lc in cor_len:
        b60, b12_ = best[(Lc, 60.0)], best[(Lc, 12.0)]
        h2, h2t = best[(Lc, "HVDC2")], best[(Lc, "HVDC2_30yr")]
        L.append("| %s km | $%s–$%s M (%d ckt) | $%s–$%s M (%d ckt) | $%s–$%s M | $%s–$%s M |" % (
            f0(Lc), f0(b60[1][0]), f0(b60[1][1]), b60[2], f0(b12_[1][0]), f0(b12_[1][1]), b12_[2], f0(h2[0]), f0(h2[1]), f0(h2t[0]), f0(h2t[1])))
    b60_1k, b12_1k = best[(1000.0, 60.0)], best[(1000.0, 12.0)]
    sav1k_lo, sav1k_hi = b60_1k[1][0] - b12_1k[1][0], b60_1k[1][1] - b12_1k[1][1]
    b60_2k, b12_2k = best[(2000.0, 60.0)], best[(2000.0, 12.0)]
    sav2k_lo, sav2k_hi = b60_2k[1][0] - b12_2k[1][0], b60_2k[1][1] - b12_2k[1][1]
    L += [
        "",
        "Compared against 60 Hz AC, 12 Hz AC eliminates extra parallel circuits and cuts N-1 corridor capital by **$%s–$%s M** at 1,000 km and **$%s–$%s M** at 2,000 km. For pure point-to-point bulk transfer with no intermediate taps, commercial two-bipole N-1 LCC HVDC is cheaper on pure capital across 500–2,000 km even after adding 30-year converter losses ($%s–$%s M), because three 500 kV AC circuits carry more line steel and aluminum. That HVDC advantage disappears whenever intermediate substations are needed ($958 M per converter station pair), when foreign semiconductor valves or GOES converter transformers are embargoed, or in meshed networks where commodity HV DC breakers do not exist ({{s:id02050}})." % (
            f0(sav1k_lo), f0(sav1k_hi), f0(sav2k_lo), f0(sav2k_hi), f0(best[(500.0, "HVDC2_30yr")][0] - best[(500.0, "HVDC2")][0]), f0(best[(500.0, "HVDC2_30yr")][1] - best[(500.0, "HVDC2")][1])),
        "",
    ]

    # B.9 Five Whole Systems
    L += [
        "## {{s:id02049}} — Five Whole Systems: Total Cost of Ownership", "",
        "Each national or regional grid is priced end-to-end as the difference between rebuilding at 12 / 12.5 Hz and rebuilding at its present frequency (50 or 60 Hz, matched to each country). Components: transformer fleet, long corridors (cheaper of AC and N-1 HVDC), dense-area underground vaults (external volume ratio %.2f×, 0%% O&M on concrete), rotary frequency ties (25%% average utilization), and compound rectifiers at the customer edge (legacy appliances replaced at natural turnover, zero extra premium). Every figure is the whole proposal, natural ester included, against **today's grid as it stands** (GOES cores in mineral oil, 32-year transformer life). Over 30 years neither fleet is replaced; over 60 the mineral-oil fleet is bought a second time and the ester fleet is not ($M, low-price 50%% loading case; positive = the proposal costs more):" % vol_ratio, "",
        "| System | Yr | IF (Size) | NOES | Mat. NOES+Al | Feeder Cu* |",
        "|:---|:---|:---|:---|:---|:---|",
    ]
    for (name, *_r) in SYSTEMS:
        for yrs in periods:
            o = sys_out[(name, yrs, "low")]
            L.append("| %s | %d | %s | %s | %s | −%s |" % (
                name, yrs, fs(o["tot_if"][2]), fs(o["tot_noes"][2]), fs(o["tot_mat_noes"][2]), f0(o["cu_offset"])))
    am60_low = sys_out[("America", 60, "low")]
    am60_hi = sys_out[("America", 60, "high")]
    de60_hi = sys_out[("Germany", 60, "high")]
    zb60_hi = sys_out[("Zambia", 60, "high")]
    L += [
        "",
        "*Feeder Cu Offset shows the 575 V vs. 400 V street-feeder copper savings (~$620/home, {{s:id02044}}) applicable where feeders are built or renewed; it is not subtracted above, and enters the design savings below at 60 years.", "",
        "**Power-price sensitivity (60 years, mature NOES+Al, before the design savings below):** At $40/MWh wholesale and 50%% load the hardware/loss balance stands at %s M in America against today's grid. At industrial rates and 70%% loading, higher core-loss bills move America to **%s M**, Germany to **%s M** and Zambia to **%s M**." % (
            fs(sys_out[("America", 60, "low")]["tot_mat_noes"][2]), fs(am60_hi["tot_mat_noes"][2]),
            fs(de60_hi["tot_mat_noes"][2]), fs(zb60_hi["tot_mat_noes"][2])),
        "",
    ]

    L += [
        "**Design savings.** The totals above price the equipment and its losses. The design choices save money in further places, set out here against the mature NOES+Al build ($M over the period, low-price 50%% load case; a negative net means the whole proposal costs less than today's grid). Feeder copper assumes the conductors are renewed once in 60 years, and is left out at 30. Shorter waits come from {{s:id02051}}.", "",
        "| System, years | Feeder copper | DC at home | Fire vaults | Ins., spills, disp. | Theft, shorter waits | Net before | Net after |",
        "|:---|:---|:---|:---|:---|:---|:---|:---|",
    ]
    for (name, *_r) in SYSTEMS:
        for yrs in periods:
            items, sv_total, net = design_sav[(name, yrs, "low")]
            v = dict(items)
            L.append("| %s, %d | %s | %s | %s | %s | %s | %s | **%s** |" % (
                name, yrs, f0(v["Feeder copper"]), f0(v["DC at home"]), f0(v["Fire vaults"]), f0(v["Insurance"] + v["Spills"] + v["Oil disposal"]), f0(v["Shorter waits"] + v["Oil theft"]),
                fs(sys_out[(name, yrs, "low")]["tot_mat_noes"][2]), fs(net)))
    L += ["",
        "Assumptions: feeder copper is computed from conductor mass ({{s:id02044}}), waits from {{s:id02051}}, and American household use from EIA 2022; the remaining design entries are our educated estimates (10%% of urban 500 kVA units indoors at $125,000 fire-vault cost each; 60%% of home electricity in appliances able to take 380 V DC, replacing 8%% per-appliance rectifier losses with 1.5%% shared conversion phased over 15 years; 3.5%%/yr mineral-oil theft in Zambia vs. 1%%/yr with ester). Oil-containment works (required indoors and under U.S. 40 CFR 112 spill rules for vegetable oils), fire damage, sabotage, blockade, and data-center revenue are excluded from this table ({{s:id02051}}, {{s:id02052}}).", "",
    ]

    L += ["At industrial electricity rates and 70%% load ($85/MWh in America, $185/MWh in Germany, $40/MWh in Zambia), the 60-year net with design savings is **%s M** for America, **%s M** for Germany, and **%s M** for Zambia." % tuple(
        fs(design_sav[(n_, 60, "high")][2]) for n_ in ("America", "Germany", "Zambia")), "",
        "For reference, a 60 Hz grid that switched to ester without the rest of the architecture, credited with every saving it would have (transformer life, fire vaults, insurance, spills, disposal, theft, fire damage and half the sabotage benefit), would save America $%s billion over 60 years at 50%% loading ($%s billion at $85/MWh and 70%%), against $%s billion ($%s billion) for the complete 12 Hz proposal, and would still depend on GOES." % (
            f0(-ester_all[("America", 60, "low")] / 1000.0), f0(-ester_all[("America", 60, "high")] / 1000.0),
            f0(-net_all[("America", 60, "low")] / 1000.0), f0(-net_all[("America", 60, "high")] / 1000.0)), ""]

    L += [
        "**Events.** Four further benefits depend on something happening. Each is counted as an expected value, the chance of it in a year times what it costs when it does ($M, $40/MWh case). Chances are our educated estimates: mineral-oil fires in large units at 0.15%% a year, of which ester prevents 90%%; two large transformers lost to sabotage a year in the United States, scaled by peak load elsewhere; a five-year import blockade with a 1%% chance in any year; and, in America, ten years of data-center growth with half of it held up by the transformer queue.", "",
        "| System, years | Net after design savings | Fire damage | Sabotage | Blockade | Data centers | Net, all counted |",
        "|:---|:---|:---|:---|:---|:---|:---|",
    ]
    for (name, *_r) in SYSTEMS:
        for yrs in periods:
            key = (name, yrs, "low")
            v = dict(event_sav[key])
            L.append("| %s, %d | %s | %s | %s | %s | %s | **%s** |" % (
                name, yrs, fs(design_sav[key][2]), f0(v["Fire damage"]), f0(v["Sabotage"]), f0(v["Blockade"]), f0(v["Data centers"]), fs(net_all[key])))
    L += ["", "The blockade is the largest of the four, and the one that rests most on judgment: each 0.1%% of yearly chance is worth $%.0f billion to America over 30 years. Break-even chances are in {{s:id02051}}." % (
        event_sav[("America", 30, "low")][2][1] / 10.0 / 1000.0), ""]

    # B.10 All-DC comparison
    am30 = dc_all[("America", 30, "low")] - net_all[("America", 30, "low")]
    am60 = dc_all[("America", 60, "low")] - net_all[("America", 60, "low")]
    L += [
        "## {{s:id02050}} — Apples-to-Apples: 12 Hz AC vs. Proposed All-DC Grid", "",
        "**Commercial utility-scale high-voltage / high-amperage DC circuit breakers and 50–500 MVA DC-DC solid-state transformers (SSTs) do not exist as deployable utility hardware today** (outside bespoke showcase links such as Zhangbei), making an all-DC grid unbuildable on hardware alone. To compare economics without leaning on that roadblocker, this section prices it on an optimistic \"even if that hardware existed\" basis (every transformer stage an SST of 15-year field life and 95.5–96.5%% efficiency). Both grids are shown against today's, each with every saving it would have, events included: the all-DC grid is credited with DC at the home, feeder copper, fire vaults, and the absence of oil and oil fires (low-price 50%% loading, $M):", "",
        "| System | Years | 12 Hz Proposal, Net | All-DC Grid, Net | All-DC Costs More By |",
        "|:---|:---|:---|:---|:---|",
    ]
    for (name, *_r) in SYSTEMS:
        for yrs in periods:
            a_, b_ = net_all[(name, yrs, "low")], dc_all[(name, yrs, "low")]
            L.append("| %s | %d yr | %s | %s | %s |" % (name, yrs, fs(a_), fs(b_), f0(b_ - a_)))
    L += ["", "In every country and at both horizons the all-DC grid costs far more than the 12 Hz proposal: for America, **$%.1f trillion** more over 30 years and **$%.1f trillion** more over 60, driven by 15-year SST module replacement and continuous switching losses, while concentrating total supply-chain vulnerability in overseas cleanroom fabs." % (am30 / 1e6, am60 / 1e6), ""]

    # B.11 Resilience, Transformer Wait, and Embargo Break-Even
    L += [
        "## {{s:id02051}} — Resilience, Ordinary-Year Transformer Waits, and Embargoes", "",
        "Two real economic costs are omitted from peacetime TCO above: (1) **ordinary-year transformer waits**, where failed units leave load unserved during multi-year import queues (DOE 2024: 36+ months for 500 MVA; DIIS 2026: 12–18 months production + 6–8 months procurement for 50 MVA), and (2) **multi-year supply-chain shocks** (silicon embargoes, GOES embargoes, or general blockades). Energy not served is valued conservatively at national GDP per kWh consumed. Because 12 Hz uses rotary ties and passive compound rectifiers (with natural appliance turnover), it carries **zero silicon in the backbone or ties**.", "",
        "Ordinary-year transformer wait cost (baseline assumes 3%% annual failure rate in Zambia due to lightning/overloads and 1%% elsewhere; **Zambia holds 0%% transformer and 0%% silicon spares**, whereas the other four systems hold **3%% transformer spares and 10%% silicon spares** on both grids; $M/year and 30-year savings of local 12 Hz manufacture vs. imported with held spares):", "",
        "| System | VOLL ($/kWh) | Imported (No Spares) | Imported (Held Spares) | Local 12 Hz (Held Spares) | 30-Yr Wait Saving |",
        "|:---|:---|:---|:---|:---|:---|",
    ]
    for (name, *_r) in SYSTEMS:
        r = zall[name]; voll = RES[name][0] / RES[name][1]
        sv30 = (r[1][2] - r[2][2]) * 30.0
        disp = "Zambia (0% spares)" if name == "Zambia" else "%s (3%% spares)" % name
        L.append("| %s | $%.2f | $%s M/yr | $%s M/yr | $%s M/yr | $%s M |" % (
            disp, voll, f0(r[0][2]), f0(r[1][2]), f0(r[2][2]), f0(sv30)))

    L += [
        "",
        "For the four systems holding `3%%` spares, `1%%/yr × 36 months = 3.0%%` sits right at the zero-unserved threshold in ordinary years, whereas with `0%%` spares in Zambia even local manufacture still leaves **$%s M/yr** of unserved energy during its 0.5–12 month shop queue (cutting wait losses by 70%%, from **$%s M/yr**, and showing that 12 Hz speeds recovery without removing the need to stock strategic spares). Varying failure rate and spares coverage shows the underlying sensitivity across grids (share of average load unserved, Imported / Local 12 Hz):" % (
            f0(zall["Zambia"][2][2]), f0(zall["Zambia"][1][2])), "",
        "| Annual Failure | 0% Spares | 2% Spares | 3% Spares | 5% Spares |",
        "|:---|:---|:---|:---|:---|",
    ]
    for f_yr in (0.01, 0.02, 0.03):
        cells = []
        for sp_cov in (0.0, 0.02, 0.03, 0.05):
            ci, cl = next((c1, c2) for (fy, sp, c1, c2) in wait_sens if fy == f_yr and sp == sp_cov)
            cells.append("%.2f%% / %.2f%%" % (100 * ci, 100 * cl))
        L.append("| %.0f%%/yr | %s | %s | %s | %s |" % (100 * f_yr, cells[0], cells[1], cells[2], cells[3]))

    L += ["", "Five-year embargo or blockade savings per event ($M) and the **annual event probability** required for one event to repay the 30-year 12 Hz premium (comparing Peacetime NOES / Mature NOES+Al against present 50/60 Hz):", "",
          "| System | Embargo Scenario | 5-Yr Saving | Break-Even Prob./Yr (NOES / Mature) |",
          "|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        o = sys_out[(name, 30, "low")]
        c_no = o["tot_noes"][0]; c_ma = o["tot_mat_noes"][0]
        for sc_name, _, _ in SCEN:
            ben = res_out[(name, sc_name, 5.0)]["ben"]
            def pbe(cost):
                if cost <= 0: return "0% (already cheaper)"
                if ben <= 0: return "—"
                return "%.1f%%" % (100.0 * cost / (30.0 * ben))
            L.append("| %s | %s | $%s M | %s / %s |" % (name, sc_name, f0(ben), pbe(c_no), pbe(c_ma)))

    am60_min = design_sav[("America", 60, "low")][2]
    de60_min = design_sav[("Germany", 60, "low")][2]
    zb_wait30 = (zall["Zambia"][1][2] - zall["Zambia"][2][2]) * 30.0
    L += [
        "",
        "In Zambia (`0%%` spares), avoiding ordinary-year transformer waits saves **$%s M over 30 years** at the 3%%/yr baseline and remains strongly positive even at 1%%/yr (`1.65%% → 0.49%%`) or 2%%/yr (`3.30%% → 0.98%%`), paying back the entire 12 Hz premium **even with zero embargoes or wars**. In America and Germany, a single 5-year GOES embargo or blockade saves hundreds of billions to $1.78 trillion, reaching 30-year break-even at **0.2%%–0.8%%/yr** in the mature NOES+Al build. Over 60 years against today's grid, design savings included, at wholesale energy prices (`$40/MWh`, 50%% load), America stands at **%s M** (a **$%s M** saving; **%s M** at `$85/MWh`, 70%% load) and Germany at **%s M**." % (
            f0(zb_wait30), fs(am60_min), f0(abs(am60_min)), fs(design_sav[("America", 60, "high")][2]), fs(de60_min)),
        "",
    ]

    # B.12 Data Centers and Rapid Expansion
    L += [
        "## {{s:id02052}} — Data Centers and Rapid Grid Expansion", "",
        "Where load grows faster than the global GOES queue, the transformer wait becomes a direct revenue loss. The U.S. Department of Energy / Lawrence Berkeley National Laboratory *2024 United States Data Center Energy Usage Report* (December 2024) documents U.S. data-center electricity consumption rising from **176 TWh in 2023** (4.4%% of U.S. electricity) to **325–580 TWh by 2028** (6.7%%–12%%), an addition of 3.4–9.2 GW/year average load (4–12 GW/year peak). CBRE's *North America Data Center Trends* reports wholesale colocation pricing climbing to **$184.06/kW-month at 1.9%% vacancy (H2 2024) and $194.95–$196.25/kW-month at 1.4%% vacancy (H2 2025)**, equal to **$2.21–$2.35 million per MW-year**, while AI compute revenue is higher still.", "",
        "Building the 50 MVA and 500 MVA connection transformers locally at 12 Hz cuts the queue by **%.2f years** at 50 MVA (24 vs. 7.5 months) and **%.2f years** at 500 MVA (36 vs. 12 months). Against the 60 Hz HV transformers per gigawatt ($%.0f M over 30 years), the 12 Hz premium is **$%.0f M/GW** at first-article IF prices and **$%.0f M/GW** in the mature NOES build, just **%.1f%% to %.1f%%** of a $10 billion/GW data-center shell (before servers):" % (
            dc_avoid[0], dc_avoid[1], hv60, hv_if, hv_mat,
            100 * hv_mat / 10000.0, 100 * hv_if / 10000.0), "",
        "| Bottleneck Tier | Wait Saved | Value ($M/MW-yr) | Avoided-Wait Value / GW | Value / Cost (IF / Mature) |",
        "|:---|:---|:---|:---|:---|",
    ]
    for ti, tname in enumerate(("50 MVA", "500 MVA")):
        for v_ in dc_val:
            val_gw = 1000.0 * dc_avoid[ti] * v_
            L.append("| %s | %.2f yr | $%.1f M | $%s M | %.0f× / %.0f× |" % (
                tname, dc_avoid[ti], v_, f0(val_gw), val_gw / hv_if, val_gw / hv_mat))
    L += ["", "Even at conservative colocation rents ($1.5–$2.3 M/MW-yr), energizing a gigawatt campus 1.4–2.0 years earlier generates **$2.1–$4.6 billion/GW** against an incremental transformer cost of **$%.0f–$%.0f million/GW** (a **%.0f× to %.0f× return**), and native 380 V DC distribution aligns directly with modern data-center rack power architectures." % (
        hv_mat, hv_if, (1000.0 * dc_avoid[0] * dc_val[0]) / hv_if, (1000.0 * dc_avoid[1] * dc_val[1]) / hv_mat), ""]

    # B.13 Wargaming the Corridor
    L += [
        "## {{s:id02053}} — Wargaming the 1,000 km Corridor: HVDC vs. 12.5 Hz AC", "",
        "On a 2,000 MW, 1,000 km corridor, a two-bipole N-1 ±500 kV HVDC link is compared at equal reliability against the cheapest compensated N-1 12.5 Hz AC corridor (%d circuits of %s MW each, one spare). One AC circuit carries %.0f%% of rating, so a single circuit hit causes **zero load loss**; it takes **%d circuit hits** to cut delivery below half. An HVDC bipole outage likewise leaves the second bipole carrying half to full short-term overload, whereas hitting the shared converter yard or both valve halls knocks out 100%% of the corridor for 18–36+ months (or ~%.0f months under a silicon embargo)." % (
            n12, f0(per12), 100 * per12 / cor_P, hits_ac, wg_si_lead), "",
        "| Threat Vector | ±500 kV HVDC (2-Bipole N-1) | 12.5 Hz AC Corridor | Advantage |",
        "|:---|:---|:---|:---|",
        "| Rifle / drone / bomb at terminal | Four custom converter valve halls / GOES transformers; yard strike knocks out 50–100%% for 18–36+ mo | Hardened modular IF-steel transformers; locally rebuilt in days–weeks; no semiconductor valve hall | **12.5 Hz AC** |",
        "| Tower or span attack | Four independent poles across two bipole corridors (resists 1 bipole hit) | %d independent circuits (N-1 spare covers single hit; %d hits to halve flow) | Comparable (fewer HVDC lines) |" % (n12, hits_ac),
        "| Semiconductor / chip embargo | Converter valves & controls are imported silicon; link decays unreplaced | Zero silicon in transformation path; passive copper & iron | **12.5 Hz AC** |",
        "| Cyberattack on firmware | Software-controlled valve firing at both terminals | Passive line & transformers (protection relays equal on both) | **12.5 Hz AC** |",
        "| Fast power steering / footprint | Millisecond flow control; narrow right-of-way | Passive AC impedance sharing; wider corridor | **HVDC** |",
        "",
        "On pure point-to-point bulk capital where no intermediate taps are needed and foreign valves/GOES transformers remain obtainable, two-bipole HVDC is cheaper on line steel ($%s–$%s M vs. $%s–$%s M at 1,000 km; {{s:id02048}}) and uses a narrower right-of-way. Against physical terminal sabotage, intermediate regional service, war, or supply-chain interdiction, 12 / 12.5 Hz AC removes every concentrated semiconductor single point of failure and restores damaged equipment using domestic steel, copper, and trade skills." % (
            f0(best[(1000.0, "HVDC2")][0]), f0(best[(1000.0, "HVDC2")][1]), f0(best[(1000.0, 12.0)][1][0]), f0(best[(1000.0, 12.0)][1][1])), "",
    ]

    # Note: clean up any stray double-percent escapes before writing!
    text = "\n".join(L).replace("%%", "%") + "\n"
    out_p = os.path.join(HERE, "..", "chapters", "08b-appendix-b-calculations.md")
    with open(out_p + ".tmp", "w") as fh:
        fh.write(text)
    os.replace(out_p + ".tmp", out_p)

if "--appendix" in sys.argv:
    appendix()
    print("wrote chapters/08b-appendix-b-calculations.md")

# ---- Write calc/results.csv and calc/results.md ----------------------------------------------
with open(os.path.join(HERE, "results.csv.tmp"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["section", "case", "quantity", "value", "unit"])
    w.writerows(rows)
os.replace(os.path.join(HERE, "results.csv.tmp"), os.path.join(HERE, "results.csv"))

out = ["# Calculation Tables", "", "Generated by `calc/model.py`.", "", "## Inputs", "",
       "| Input | Value | Unit | Source |", "|:---|:---|:---|:---|"]
fmt = lambda v: "-".join("%.3g" % x for x in v) if isinstance(v, tuple) else str(v)
for k, (v, u, s) in IN.items():
    out.append("| %s | %s | %s | %s |" % (k, fmt(v), u, s))
sec = None
for s, c, q, v, u in rows:
    if s != sec:
        out += ["", "## " + s, "", "| Case | Quantity | Value | Unit |", "|:---|:---|:---|:---|"]
        sec = s
    out.append("| %s | %s | %s | %s |" % (c, q, v, u))
with open(os.path.join(HERE, "results.md.tmp"), "w") as fh:
    fh.write("\n".join(out) + "\n")
os.replace(os.path.join(HERE, "results.md.tmp"), os.path.join(HERE, "results.md"))
print("%d result rows, %d inputs -> calc/results.md, calc/results.csv" % (len(rows), len(IN)))
