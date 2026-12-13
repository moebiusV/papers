#!/usr/bin/env python3
"""The 12 Hz book's calculation model: every figure the book states that is calculated, in one place.

Run:  python3 -I calc/model.py        (writes calc/results.md and calc/results.csv; standard library only)

Every input carries its source: "book" (a figure the chapters state), "calc" (derived here), "ASSUMPTION" (mine, needs a source) or a
named outside source.  Change an input here and every table follows; the book's figures are checked against these tables.
"""
import csv, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
IN = {}   # name -> (value, unit, source)
def inp(name, value, unit, source): IN[name] = (value, unit, source); return value

# ---- inputs ------------------------------------------------------------------------------------------------------------------
rho_IF   = inp("resistivity, IF sheet", 1.3e-7, "ohm m", "book (Part IV)")
rho_NOES3 = inp("resistivity, NOES 3 % Si", 4.72e-7, "ohm m", "Wikipedia, Electrical steel")
rho_NOES2 = inp("resistivity, NOES 2 % Si", 3.0e-7, "ohm m", "ASSUMPTION")
D_IF     = inp("density, IF sheet", 7870.0, "kg/m3", "calc (iron)")
D_NOES   = inp("density, NOES 3 % Si", 7650.0, "kg/m3", "Wikipedia, Electrical steel")
B_op     = inp("operating flux, 12 Hz", 1.4, "T", "book")
hyst_IF  = inp("hysteresis loss, IF at 12 Hz 1.4 T", (0.40, 0.60), "W/kg", "book (Part IV)")
# NOES loss is DERIVED from a mill datasheet, not assumed: SIJ Acroni M270-35A, 0.35 mm, core loss at 50 Hz and 1.5 T: typical 2.64 W/kg
# (guaranteed max 2.70), 1.08 W/kg at 1.0 T.  The datasheet gives no split into hysteresis and eddy loss, so the split is calculated:
# classical eddy loss (formula in Appendix B) for resistivity 3.2e-7 to 4.72e-7 ohm m, times an excess-loss factor of 1.0 to 2.0 (a typical
# range for 0.35 mm sheet); the rest is hysteresis.  Hysteresis goes as f and about B squared; eddy and excess loss as f squared.
n_P50, n_d = inp("core loss, M270-35A 50 Hz 1.5 T (typical)", 2.64, "W/kg", "SIJ Acroni datasheet M270-35A (sources/sij-acroni-m270-35a-datasheet.pdf)"), inp("thickness, M270-35A", 0.35e-3, "m", "SIJ Acroni datasheet")
n_rho = inp("resistivity range, NOES 2-3 % Si", (3.2e-7, 4.72e-7), "ohm m", "Wikipedia (3 % Si); 2 % Si lower bound is an estimate")
n_ex  = inp("excess-loss factor on eddy loss", (1.0, 2.0), "x", "ASSUMPTION (range; the result is checked against it below)")
def _split():
    out = []
    for rho in n_rho:
        for ex in n_ex:
            e50 = math.pi ** 2 * 50.0 ** 2 * 1.5 ** 2 * n_d ** 2 / (6 * rho * 7650.0) * ex   # eddy + excess at 50 Hz, 1.5 T
            out.append(n_P50 - e50)                                                          # hysteresis at 50 Hz, 1.5 T
    return min(out), max(out)
H50 = _split()
hyst_NO = (H50[0] * (12.0 / 50.0) * (B_op / 1.5) ** 2, H50[1] * (12.0 / 50.0) * (B_op / 1.5) ** 2)
inp("hysteresis loss, NOES at 12 Hz 1.4 T", hyst_NO, "W/kg", "calc from the datasheet value above")
noes60_B = inp("operating flux, NOES at 60 Hz", 1.5, "T", "choice (the datasheet's reference flux)")
noes60_wkg = (n_P50 * 1.2 ** 2 - 0.2 * H50[1] * 1.0, n_P50 * 1.2 ** 2 - 0.2 * H50[0] * 1.0)   # P60 = 1.2 H + 1.44 (P - H) = 1.44 P - 0.24 H
noes60_wkg = (n_P50 * 1.44 - 0.24 * H50[1], n_P50 * 1.44 - 0.24 * H50[0])
inp("core loss, NOES 60 Hz 1.5 T", noes60_wkg, "W/kg", "calc from the datasheet value above")
goes_wkg = inp("core loss, 0.27 mm GOES 50/60 Hz 1.7 T", 0.85, "W/kg", "book (Part IV table)")
core_t   = inp("core steel mass, 50 MVA 12 Hz unit", 105.0, "t", "book (Part II)")
core_t_g = inp("core steel mass, 50 MVA GOES unit", 28.0, "t", "book (Part II)")
ll_goes, ll_if = inp("full-load loss, GOES 50 MVA", 180.0, "kW", "book (Part IV table)"), inp("full-load loss, 12 Hz 50 MVA", 310.0, "kW", "book (Part IV table)")
price_goes = inp("price, GOES 50 MVA", (1.2, 2.2), "$ million", "book (Part IV table)")
price_if   = inp("price, 12 Hz IF 50 MVA", (3.0, 5.2), "$ million", "book (Part IV table)")
steel_if   = inp("price, IF sheet", (800.0, 1050.0), "$/t", "book (Part II)")
steel_noes = inp("price, NOES", (1400.0, 2200.0), "$/t", "book (Part II)")
steel_goes = inp("price, GOES", (3000.0, 6000.0), "$/t", "book (Part II)")
cu_price = inp("price, copper", (8.0, 10.0), "$/kg", "book (Part II)")
al_price = inp("price, aluminum", (2.5, 3.5), "$/kg", "book (Part II)")
rho_cu, rho_al = inp("resistivity, copper", 1.72e-8, "ohm m", "calc (annealed Cu 20 C)"), inp("resistivity, aluminum", 2.82e-8, "ohm m", "calc (Al 20 C)")
d_cu, d_al = inp("density, copper", 8960.0, "kg/m3", "calc"), inp("density, aluminum", 2700.0, "kg/m3", "calc")
loadings = inp("average loading", (0.5, 0.7), "fraction", "50 %: the point at which DOE tests liquid-immersed units (10 CFR 431.193; DOE final rule 2024); 70 %: upper case, within the 65-80 % that NEMA and Schneider report for heavily loaded units (DOE rule). NO source yet for the loading of 50 MVA substation units: ASSUMPTION")
eprice   = inp("energy price", (40.0, 85.0), "$/MWh", "40: EIA wholesale average 2025, demand-weighted over 11 hubs (STEO Jan 2025; hubs range 30-55; composite was 80 in 2022); 85: EIA US industrial retail average 2025, 8.51 c/kWh (Electric Power Monthly Table 5.3). Sources in review/research/sources")
years    = inp("evaluation period", 30, "years", "book")
periods  = inp("evaluation periods compared", (30, 60), "years", "the author: 30 and 60 years (DOE gives a mean transformer life of 32 years and a maximum of 60; the book cites 114 years for a ".replace(" for a ","")+"Hadfield-era unit); undiscounted")
feeder_P, feeder_L, feeder_f = inp("feeder power", 100e3, "W", "ASSUMPTION"), inp("feeder length", 500.0, "m", "ASSUMPTION"), inp("feeder loss fraction", 0.03, "fraction", "ASSUMPTION")
line_V, line_L = inp("line voltage", 500e3, "V", "book (Part II)"), inp("line length", 500.0, "km", "book (Part II)")
line_Lh = inp("line inductance", 1.0e-3, "H/km", "book (Part II)")

rows = []   # (section, case, quantity, value, unit)
def put(sec, case, q, v, unit=""): rows.append((sec, case, q, v, unit))
def rng(a, b, fmt="%.2f"): return (fmt + "-" + fmt) % (a, b)

# ---- 1. core loss per kilogram -----------------------------------------------------------------------------------------------
f = 12.0
def eddy(d, rho, D, f=f): return math.pi ** 2 * f ** 2 * B_op ** 2 * d ** 2 / (6 * rho * D)
core = {}
for name, d, rho, D, h in (("IF 0.5 mm", .5e-3, rho_IF, D_IF, hyst_IF), ("IF 0.8 mm", .8e-3, rho_IF, D_IF, hyst_IF),
                           ("NOES 0.35 mm (3% Si)", .35e-3, rho_NOES3, D_NOES, hyst_NO), ("NOES 0.50 mm (3% Si)", .5e-3, rho_NOES3, D_NOES, hyst_NO),
                           ("NOES 0.65 mm (2% Si)", .65e-3, rho_NOES2, D_NOES, hyst_NO)):
    e = eddy(d, rho, D); lo, hi = h[0] + e, h[1] + e
    core[name] = (lo, hi)
    put("1 core loss at 12 Hz, 1.4 T", name, "eddy (classical)", round(e, 3), "W/kg")
    put("1 core loss at 12 Hz, 1.4 T", name, "total", rng(lo, hi), "W/kg")
put("1 core loss at 12 Hz, 1.4 T", "GOES 0.27 mm 50/60 Hz 1.7 T", "total", goes_wkg, "W/kg")
for fr, base in ((12.5, 50), (12, 60)):
    put("1 core loss at 12 Hz, 1.4 T", "eddy ratio", "%g Hz against %g Hz" % (base, fr), round((base / fr) ** 2, 1), "times lower")
put("1 core loss at 12 Hz, 1.4 T", "eddy ratio", "16.7 Hz against 12.5 / 12 Hz", "%.2f / %.2f" % ((16.7 / 12.5) ** 2, (16.7 / 12) ** 2), "times lower")

# ---- 2. one 50 MVA unit: no-load loss, efficiency, lifetime cost -------------------------------------------------------------
mid = lambda t: sum(t) / 2
units = {   # name: (core t, W/kg mid, load kW, price range $M)
    "GOES 60 Hz":  (core_t_g, goes_wkg, ll_goes, price_goes),
    "IF 12 Hz":    (core_t, mid(core["IF 0.5 mm"]) * .5 + mid(core["IF 0.8 mm"]) * .5, ll_if, price_if),
    "NOES 12 Hz":  (core_t, (mid(core["NOES 0.50 mm (3% Si)"]) + mid(core["NOES 0.65 mm (2% Si)"])) / 2, ll_if,
                    (price_if[0] + core_t * (steel_noes[0] - steel_if[1]) / 1e6, price_if[1] + core_t * (steel_noes[1] - steel_if[0]) / 1e6)),
}
n60_t = core_t_g * (1.7 / noes60_B) ** 0.75
units["NOES 60 Hz"] = (n60_t, sum(noes60_wkg) / 2, ll_goes,
    (price_goes[0] - core_t_g * steel_goes[1] / 1e6 + n60_t * steel_noes[0] / 1e6, price_goes[1] - core_t_g * steel_goes[0] / 1e6 + n60_t * steel_noes[1] / 1e6))
# 16.7 Hz (the Bahnstrom frequency), IF steel at 1.4 T: the same unit built for 16.7 Hz instead of 12 Hz.
# Core mass goes as (1/(f B))^0.75 (this exponent reproduces the book's 3.5-4.0 times for 60 Hz GOES at 1.7 T to 12 Hz IF at 1.4 T: (5 x 1.7/1.4)^0.75 = 3.9);
# core loss per kg: hysteresis as f, eddy as f squared; load loss and price are INTERPOLATED in log f between the 60 Hz GOES unit and the 12 Hz IF unit (ASSUMPTION).
f16 = inp("frequency, Bahnstrom", 16.7, "Hz", "book (Part II)")
mexp = inp("core mass exponent", 0.75, "none", "calc: reproduces the book's 3.5-4.0 times at 12 Hz")
t16 = core_t * (12.0 / f16) ** mexp
w16 = sum((mid(hyst_IF) * (f16 / 12.0) + eddy(d_, rho_IF, D_IF, f16)) * .5 for d_ in (.5e-3, .8e-3))
frac16 = math.log(60.0 / f16) / math.log(60.0 / 12.0)
ll16 = ll_goes + (ll_if - ll_goes) * frac16
pr16 = tuple(price_goes[i] + (price_if[i] - price_goes[i]) * frac16 for i in (0, 1))
units["IF 16.7 Hz"] = (t16, w16, ll16, pr16)
# the book's own no-load figures (78 kW, 25 kW) are used for GOES and IF so that the tables agree with Part IV; NOES is scaled from IF
nl = {"GOES 60 Hz": 25.0, "IF 12 Hz": 78.0}
nl["NOES 12 Hz"] = nl["IF 12 Hz"] * units["NOES 12 Hz"][1] / units["IF 12 Hz"][1]
nl["NOES 60 Hz"] = n60_t * sum(noes60_wkg) / 2
nl["IF 16.7 Hz"] = nl["IF 12 Hz"] * (t16 * w16) / (core_t * units["IF 12 Hz"][1])
put("2 one 50 MVA unit", "no-load loss", "GOES (book)", nl["GOES 60 Hz"], "kW")
for n in units:
    t, w, ll, pr = units[n]
    P = 50000.0
    put("2 one 50 MVA unit", n, "no-load loss", round(nl[n]), "kW")
    put("2 one 50 MVA unit", n, "no-load loss against GOES", round(nl[n] / nl["GOES 60 Hz"], 2), "times")
    put("2 one 50 MVA unit", n, "full-load loss", round(nl[n] + ll), "kW")
    put("2 one 50 MVA unit", n, "efficiency at rated load", "%.2f" % (100 * P / (P + nl[n] + ll)), "%")
    put("2 one 50 MVA unit", n, "purchase price", rng(*pr, fmt="%.2f"), "$ million")
for years in periods:
  for price in eprice:
    for load in loadings:
        for n, (t, w, ll, pr) in units.items():
            e = (nl[n] + ll * load ** 2) * 8.76 * price * years / 1e6
            put("2 one 50 MVA unit", "%s, $%g/MWh, %d%% loading" % (n, price, load * 100), "cost of losses over %d years" % years, round(e, 2), "$ million")
            put("2 one 50 MVA unit", "%s, $%g/MWh, %d%% loading" % (n, price, load * 100), "lifetime cost over %d years (price range + losses)" % years, rng(pr[0] + e, pr[1] + e, "%.1f"), "$ million")

# 30-year total (price at the middle of its range + cost of losses) of each option, and its difference from the GOES unit at 60 Hz
cmp_rows = []
for years in periods:
  for price in eprice:
    for load in loadings:
        tot = {n: sum(pr) / 2 + (nl[n] + ll * load ** 2) * 8.76 * price * years / 1e6 for n, (t_, w_, ll, pr) in units.items()}
        for n in units:
            put("2b total over %d years against GOES at 60 Hz" % years, "$%g/MWh, %d%% loading: %s" % (price, load * 100, n), "total, and difference from GOES 60 Hz", "%.2f (%+.2f)" % (tot[n], tot[n] - tot["GOES 60 Hz"]), "$ million")
            cmp_rows.append((years, price, load, n, tot[n], tot[n] - tot["GOES 60 Hz"]))
years = periods[0]
# ---- 3. conductor: copper against aluminum -------------------------------------------------------------------------------------
m_ratio = (rho_al / rho_cu) * (d_al / d_cu)
put("3 windings and feeders", "aluminum for the same resistance", "area ratio", round(rho_al / rho_cu, 2), "times copper")
put("3 windings and feeders", "aluminum for the same resistance", "mass ratio", round(m_ratio, 2), "times copper")
put("3 windings and feeders", "aluminum for the same resistance", "metal cost ratio", rng(m_ratio * al_price[0] / cu_price[1], m_ratio * al_price[1] / cu_price[0]), "times copper")
put("3 windings and feeders", "aluminum for the same resistance", "metal cost saved", "%.0f-%.0f" % (100 * (1 - m_ratio * al_price[1] / cu_price[0]), 100 * (1 - m_ratio * al_price[0] / cu_price[1])), "%  (Part II says about 50-60 %: CHECK)")
mass = lambda n, V, L, P, fr, pf, rho, d: n * rho * d * L * L * P / (fr * V * V * pf * pf)
for case, n, V, pf in (("400 V three-phase", 3, 400.0, .95), ("575 V three-phase", 3, 575.0, .95), ("240 V split-phase", 2, 240.0, 1.0), ("120 V single-phase", 2, 120.0, 1.0)):
    for metal, rho, d, pr in (("copper", rho_cu, d_cu, cu_price), ("aluminum", rho_al, d_al, al_price)):
        m = mass(n, V, feeder_L, feeder_P, feeder_f, pf, rho, d)
        put("3 windings and feeders", "feeder %g kW, %g m, %g %% loss: %s" % (feeder_P / 1e3, feeder_L, feeder_f * 100, case), "%s mass / metal cost" % metal,
            "%.0f kg / $%.0f-%.0f" % (m, m * pr[0], m * pr[1]), "")
put("3 windings and feeders", "500 kVA unit", "copper winding metal", "%.0f-%.0f" % (650 * cu_price[0], 800 * cu_price[1]), "$ (650-800 kg, book)")
put("3 windings and feeders", "500 kVA unit", "same winding in aluminum", "%.0f-%.0f" % (650 * m_ratio * al_price[0], 800 * m_ratio * al_price[1]), "$")

# ---- 4. transmission ---------------------------------------------------------------------------------------------------------
for fr in (50.0, 12.5, 60.0, 12.0, 16.7):
    X = 2 * math.pi * fr * line_Lh * line_L
    P = (line_V ** 2 / X) / 1e6
    put("4 transmission, 500 km 500 kV", "%g Hz" % fr, "stability limit", round(P), "MW")
# Ferranti rise scales as f squared, anchored on the book's 16.1 % at 50 Hz
for fr in (50.0, 12.5, 60.0, 12.0, 16.7):
    put("4 transmission, 500 km 500 kV", "%g Hz" % fr, "Ferranti rise", round(16.1 * (fr / 50.0) ** 2, 2), "% (16.1 % at 50 Hz, book)")
for fr in (50.0, 12.5, 60.0, 12.0, 16.7):
    put("4 transmission, 500 km 500 kV", "%g Hz" % fr, "cable critical length", round(83.0 * 50.0 / fr), "km (83 km at 50 Hz, book)")

# ---- 5. compound 12-pulse bus (book's itemised cost) --------------------------------------------------------------------------
sec2, diodes, fuse = (300, 1500), (100, 250), (150, 400)
put("5 compound bus", "10-50 kW", "cost", "%d-%d" % (sec2[0] + diodes[0] + fuse[0], sec2[1] + diodes[1] + fuse[1]), "$ (book items)")
put("5 compound bus", "10-50 kW, 20 homes", "per household", "%.0f-%.0f" % ((sec2[0] + diodes[0] + fuse[0]) / 20, (sec2[1] + diodes[1] + fuse[1]) / 20), "$")
put("5 compound bus", "100 kW (extrapolated, ESTIMATE)", "cost", "%d" % (30 * 100 + 5 * 100 + 8 * 100), "$ ($30/kW + $5/kW + $8/kW)")

# ---- 6. North America, 20 homes: four 25 kVA pole transformers against one 100 kVA 12 Hz compound transformer ---------------------
# Retail prices of one unit, from the same seller, voltages only "close enough" (review/research/T5, sources/): they fix the price of
# one 100 kVA 60 Hz unit against four 25 kVA units.  The 12 Hz price is that of the 60 Hz unit times the 50 MVA price ratio of section 2.
P25  = inp("price, 25 kVA pole unit, retail", (7832.0, 14032.0), "$", "Beaver Electrical (Hitachi, 7200/14400 to 120/240 V; CAD?), Larson Electronics (14400/24940Y); T5")
P100 = inp("price, 100 kVA pole unit, retail", (13172.0, 27707.0), "$", "same two sellers, same date; T5")
nl25  = inp("no-load loss, 25 kVA pole unit", 100.0, "W", "Larson datasheet, typical (not guaranteed)")
nl100 = inp("no-load loss, 100 kVA pole unit, 60 Hz", 273.0, "W", "Larson datasheet, typical (not guaranteed)")
n_pole = inp("pole units replaced by one compound unit", 4, "units", "book (one per five homes, twenty homes)")
price_ratio = (sum(units["IF 12 Hz"][3]) / sum(units["GOES 60 Hz"][3]))            # 12 Hz price over 60 Hz price, section 2 (2.4)
nl_ratio = nl["IF 12 Hz"] / nl["GOES 60 Hz"]                                        # 12 Hz no-load over 60 Hz no-load, section 2 (3.1)
four25 = tuple(n_pole * x for x in P25)
comp12 = tuple(P100[i] * price_ratio + (550.0, 2150.0)[i] for i in (0, 1))   # rectifier $550-2,150 (book, section 5)
put("6 pole units", "four 25 kVA, 60 Hz", "price, retail", rng(four25[0], four25[1], "%.0f"), "$")
put("6 pole units", "one 100 kVA, 60 Hz", "price, retail, and share of four", "%s (%.0f%%-%.0f%%)" % (rng(P100[0], P100[1], "%.0f"), 100 * P100[0] / four25[0], 100 * P100[1] / four25[1]), "$")
put("6 pole units", "one 100 kVA, 12 Hz compound", "price with rectifier", rng(comp12[0], comp12[1], "%.0f"), "$ (60 Hz price x %.2f + rectifier)" % price_ratio)
put("6 pole units", "compound against four pole units", "difference, same seller", "%+.0f%% to %+.0f%%" % (100 * (comp12[0] / four25[0] - 1), 100 * (comp12[1] / four25[1] - 1)), "")
nl_four = n_pole * nl25; nl_comp = nl100 * nl_ratio
put("6 pole units", "no-load loss", "four pole units; compound at 12 Hz", "%.0f W; %.0f W" % (nl_four, nl_comp), "(12 Hz x %.2f)" % nl_ratio)
put("6 pole units", "extra no-load loss over %d years" % years, "cost at the two energy prices", "%.0f-%.0f" % ((nl_comp - nl_four) * 8.76 / 1000 * eprice[0] * years, (nl_comp - nl_four) * 8.76 / 1000 * eprice[1] * years), "$")

# ---- 7. a whole system: every transformer needed per 1,000 MW of peak load, by typical size -----------------------------------------
# Unit prices and losses at each size come from two sourced points on one power law: the 100 kVA retail unit (section 6) and the 50 MVA unit (section 2).
# The 25 kVA retail unit is then a CHECK, not an input.  Each 12 Hz option is the GOES unit times its section 2 factors for price, no-load loss and load loss.
peak_MW = inp("system peak load (reference system)", 1000.0, "MW", "choice: results scale linearly")
pf_sys  = inp("power factor at the transformers", 0.95, "none", "ASSUMPTION")
SIZES = (("500 MVA", 500e3, "transmission autotransformer"), ("50 MVA", 50e3, "substation"), ("500 kVA", 500.0, "distribution, pad-mount"),
         ("100 kVA", 100.0, "distribution, pole"), ("25 kVA", 25.0, "distribution, pole"))
tier_share = inp("share of the peak served through each size (500 MVA, 50 MVA, 500 kVA, 100 kVA, 25 kVA)", (1.0, 1.0, 0.5, 0.3, 0.2), "fraction",
                 "ASSUMPTION: every MW crosses a transmission and a substation transformer; the distribution tier is split among three sizes. No source yet")
# every MW passes through ONE unit of each of the first two sizes and one distribution unit: (1.0, 1.0) then 0.5 + 0.3 + 0.2 = 1.0
pr_100k = sum(P100) / 2; pr_50M = sum(units["GOES 60 Hz"][3]) / 2 * 1e6
a_pr = math.log(pr_50M / pr_100k) / math.log(50e3 / 100.0)
nl_50M = nl["GOES 60 Hz"] * 1000.0; b_nl = math.log(nl_50M / nl100) / math.log(50e3 / 100.0)
ll_50M = units["GOES 60 Hz"][2] * 1000.0; ll_100k = 1105.0; c_ll = math.log(ll_50M / ll_100k) / math.log(50e3 / 100.0)
inp("full-load loss, 100 kVA pole unit, 60 Hz", ll_100k, "W", "Larson datasheet, typical (not guaranteed)")
def goes_unit(kva): return (pr_100k * (kva / 100.0) ** a_pr, nl100 * (kva / 100.0) ** b_nl / 1000.0, ll_100k * (kva / 100.0) ** c_ll / 1000.0)   # $, kW, kW
put("7 system", "power laws through the two sourced points", "price, no-load, full-load loss exponents", "%.2f, %.2f, %.2f" % (a_pr, b_nl, c_ll), "")
u25 = goes_unit(25.0)
put("7 system", "check: 25 kVA from the power law", "price, no-load W, full-load W (retail unit: $%.0f-%.0f, 100 W, 294 W)" % P25, "%.0f, %.0f, %.0f" % (u25[0], u25[1] * 1000, u25[2] * 1000), "")
opt_f = {n: (sum(units[n][3]) / sum(units["GOES 60 Hz"][3]), nl[n] / nl["GOES 60 Hz"], units[n][2] / units["GOES 60 Hz"][2]) for n in units}
small_pf = inp("price of a 12 Hz distribution unit (500 kVA and smaller) against 60 Hz, scenario B", 1.4, "times", "book Part I: 500 kVA at 12 Hz $18,000-28,000 against imported $12,000-22,000, midpoints 23,000 / 17,000 = 1.35, rounded 1.4 (the author, 2026-12-12)")
def pfs(n, kva, scen):
    """price factor of option n at size kva; scenario B uses small_pf for distribution units, scaled for the other 12 Hz options"""
    pf = opt_f[n][0]
    if scen == "B" and kva <= 500.0 and pf > 1.0 and n in ("IF 12 Hz", "NOES 12 Hz", "IF 16.7 Hz"):
        return 1.0 + (pf - 1.0) * (small_pf - 1.0) / (opt_f["IF 12 Hz"][0] - 1.0)
    return pf
sys_rows = []; sys_tot = {}; cnt_of = {}; sys_totB = {}
for L in loadings:
    cnt = {}
    for (nm, kva, what), sh in zip(SIZES, tier_share):
        cnt[nm] = peak_MW * 1000.0 * sh / (pf_sys * L) / kva      # units of that size
    for nm, kva, what in SIZES:
        cnt_of[(L, nm)] = cnt[nm]
        g = goes_unit(kva)
        put("7 system", "peak %g MW, %d%% loading: %s (%s)" % (peak_MW, L * 100, nm, what), "units, GOES 60 Hz unit price, no-load kW", "%.0f, $%.0f, %.2f" % (cnt[nm], g[0], g[1]), "")
    for n in units:
        pf_, nf_, lf_ = opt_f[n]
        purchase = sum(cnt[nm] * goes_unit(kva)[0] * pf_ for nm, kva, what in SIZES) / 1e6
        nlk = sum(cnt[nm] * goes_unit(kva)[1] * nf_ for nm, kva, what in SIZES)
        llk = sum(cnt[nm] * goes_unit(kva)[2] * lf_ for nm, kva, what in SIZES)
        sys_tot[(L, n)] = (purchase, nlk, llk)
        sys_totB[(L, n)] = (sum(cnt[nm] * goes_unit(kva)[0] * pfs(n, kva, "B") for nm, kva, what in SIZES) / 1e6, nlk, llk)
        put("7 system", "peak %g MW, %d%% loading: %s" % (peak_MW, L * 100, n), "purchase $ million; no-load kW; load loss kW at full load", "%.0f; %.0f; %.0f" % (purchase, nlk, llk), "")
        for yrs in periods:
            for price in eprice:
                tot = purchase + (nlk + llk * L ** 2) * 8.76 * price * yrs / 1e6
                sys_rows.append((L, yrs, price, n, purchase, tot))
for L in loadings:
    for yrs in periods:
        for price in eprice:
            base = [r for r in sys_rows if r[0] == L and r[1] == yrs and r[2] == price and r[3] == "GOES 60 Hz"][0][5]
            for n in units:
                r = [r for r in sys_rows if r[0] == L and r[1] == yrs and r[2] == price and r[3] == n][0]
                put("7b system total over %d years" % yrs, "peak %g MW, $%g/MWh, %d%% loading: %s" % (peak_MW, price, L * 100, n), "total, and difference from GOES 60 Hz", "%.0f (%+.0f)" % (r[5], r[5] - base), "$ million")

# ---- 8. a transmission corridor: circuits, reactors and terminal transformers by frequency ------------------------------------------
# Line and equipment prices are MISO's Transmission Cost Estimation Guide for MTEP24 (saved in review/research/sources): exploratory 500 kV single-circuit line
# $4.1-5.1 million per mile (incl. 30 % contingency and 7.5 % AFUDC), shunt reactor at 500 kV $24,806/MVAr, 500/345 kV transformer $9,336/MVA installed.
# Everything else is calculated: line capacitance from L and the speed of light (L C = 1/c^2), the open-end voltage rise 1/cos(beta l) - 1, the reactor size that
# holds it to the limit below, and the number of circuits from the angle limit.  Frequency changes none of the line's metal, only these numbers.
c_light = inp("speed of light (wave speed on an overhead line)", 299792458.0, "m/s", "physics")
cor_P   = inp("corridor transfer", 2000.0, "MW", "choice (the corridor of the book's Part II)")
cor_len = inp("corridor lengths", (500.0, 1000.0, 2000.0), "km", "choice")
ang_lim = inp("angle limit across the line", 30.0, "degrees", "ASSUMPTION (a common planning limit; no source yet)")
th_lim  = inp("thermal limit of one 500 kV circuit", 1732.0, "MW", "ASSUMPTION (3,000 A; no source yet)")
rise_lim = inp("open-end voltage rise allowed without reactors", 0.05, "fraction", "ASSUMPTION")
line_mi_cost = inp("500 kV single-circuit line", (4.1e6, 5.1e6), "$/mile", "MISO Table 4.1-1, incl. 30 % contingency and 7.5 % AFUDC")
reactor_cost = inp("shunt reactor, 500 kV", 24806.0, "$/MVAr", "MISO Table 2.3-8")
xfmr_500_cost = inp("transformer 500/345 kV, installed", 9336.0, "$/MVA", "MISO Table 2.3-7 (used only as a cross-check of section 7)")
N1 = inp("circuits kept in reserve (N-1)", 1, "circuits", "choice: the corridor still delivers its power with one circuit out")
km_mi = 1.609344
def cor(fr, L):
    X = 2 * math.pi * fr * line_Lh * L                       # ohm, whole line
    p_stab = line_V ** 2 / X / 1e6 * math.sin(math.radians(ang_lim))   # MW per circuit at the angle limit
    per = min(p_stab, th_lim)
    n = math.ceil(cor_P / per) + N1
    beta_l = 2 * math.pi * fr * L * 1000.0 / c_light
    rise = 1 / math.cos(beta_l) - 1 if beta_l < math.pi / 2 else float("inf")
    kcomp = max(0.0, 1 - (math.acos(1 / (1 + rise_lim)) / beta_l) ** 2) if beta_l > math.acos(1 / (1 + rise_lim)) else 0.0
    C = 1 / (line_Lh * c_light ** 2 / 1000.0 ** 2 * 1e0) if False else 1.0 / ((line_Lh / 1000.0) * c_light ** 2)    # F per metre
    Q = 2 * math.pi * fr * C * line_V ** 2 * L * 1000.0 / 1e6     # MVAr of charging per circuit
    return per, n, rise, kcomp, Q
cor_rows = {}
for L in cor_len:
    for fr in (50.0, 60.0, 12.5, 12.0, 16.7):
        per, n, rise, kc, Q = cor(fr, L)
        react = n * kc * Q * reactor_cost / 1e6                                        # $ million
        lines = tuple(n * L / km_mi * x / 1e6 for x in line_mi_cost)                   # $ million
        cor_rows[(L, fr)] = (per, n, rise, kc, Q, react, lines)
        put("8 corridor %g MW, %g km" % (cor_P, L), "%g Hz" % fr, "MW per circuit; circuits; open-end rise; reactor share; charging MVAr per circuit",
            "%.0f; %d; %s; %.0f%%; %.0f" % (per, n, ("%.0f%%" % (100 * rise)) if rise != float("inf") else "unstable", 100 * kc, Q), "")
        put("8 corridor %g MW, %g km" % (cor_P, L), "%g Hz" % fr, "line + reactors ($ million)", "%.0f-%.0f" % (lines[0] + react, lines[1] + react), "$ million")
    for fr in (12.5, 12.0, 16.7):
        base = 50.0 if fr != 12.0 else 60.0
        a, b = cor_rows[(L, fr)], cor_rows[(L, base)]
        put("8 corridor %g MW, %g km" % (cor_P, L), "%g Hz against %g Hz" % (fr, base), "line + reactors saved ($ million)", "%.0f-%.0f" % (b[6][0] + b[5] - a[6][0] - a[5], b[6][1] + b[5] - a[6][1] - a[5]), "$ million")
# terminal transformers of the corridor: both ends, 500 MVA units at the section 7 loading; 12 Hz extra purchase from the section 7 price factor
for L_ in loadings:
    nunits = 2 * math.ceil(cor_P * 1000.0 / (pf_sys * L_) / 500e3)
    g500 = goes_unit(500e3)[0]
    for n_ in ("IF 12 Hz", "IF 16.7 Hz"):
        put("8 corridor terminal transformers", "%d%% loading, %s" % (L_ * 100, n_), "units; extra purchase over GOES 60 Hz ($ million); MISO 500/345 kV cross-check for the GOES set ($ million)",
            "%d; %.0f; %.0f" % (nunits, nunits * g500 * (opt_f[n_][0] - 1) / 1e6, nunits * 500.0 * xfmr_500_cost / 1e6), "")

# ---- 8b. the corridor again, with series compensation of the AC line and with HVDC as the alternative ----------------------------------
# Series capacitor: Black & Veatch for WECC (2014 dollars) $10,350/MVAr at 500 kV, escalated to MISO's 2024 prices by the ratio of the two sources' shunt-reactor prices
# ($24,806 / $20,700), the one item both list.  HVDC: MISO, +-500 kV bipole 2,000 MW, line $2.5-3.5 million per mile, line-commutated converter $479 million per end.
sc_bv  = inp("series capacitor, 500 kV (2014 dollars)", 10350.0, "$/MVAr", "Black & Veatch, Capital Costs for Transmission and Substations (WECC, 2014), Table 3-4")
rx_bv  = inp("shunt reactor, 500 kV (2014 dollars)", 20700.0, "$/MVAr", "same table")
sc_now = inp("series capacitor, escalated to MISO 2024 prices", sc_bv * reactor_cost / rx_bv, "$/MVAr", "calc: B&V price x (MISO reactor / B&V reactor)")
ks_max = inp("largest series compensation of a line", 0.5, "fraction of line reactance", "ASSUMPTION (50-70 % is common on long 500 kV lines; no source yet)")
hvdc_line = inp("HVDC +-500 kV bipole line", (2.5e6, 3.5e6), "$/mile", "MISO Table 4.1-4, range over states, incl. 30 % contingency and 7.5 % AFUDC")
hvdc_conv = inp("HVDC +-500 kV converter station, LCC, one end, 2,000 MW", 479e6, "$", "MISO Table 4.2-3")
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
    q_sc = per ** 2 * ks * X / (line_V ** 2) if ks else 0.0                    # MVAr of series capacitor per circuit at its rating: P^2 Xc / V^2
    q_sc = (per * 1e6) ** 2 * ks * X / line_V ** 2 / 1e6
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
            cands.append((sum(cost) / 2, cost, n, per, kc, q_sc, ks, eq))
        bst = min(cands)
        best[(L, fr)] = bst
        put("8b corridor %g MW, %g km" % (cor_P, L), "%g Hz AC, best series compensation" % fr, "compensation; circuits; MW per circuit; series capacitor MVAr per circuit; cost",
            "%.0f%%; %d; %.0f; %.0f; %.0f-%.0f" % (100 * bst[6], bst[2], bst[3], bst[5], bst[1][0], bst[1][1]), "$ million")
    hv1 = tuple((L / km_mi * x + 2 * hvdc_conv) / 1e6 for x in hvdc_line)
    hv2 = tuple((2 * L / km_mi * x + 4 * hvdc_conv) / 1e6 for x in hvdc_line)
    best[(L, "HVDC1")] = hv1; best[(L, "HVDC2")] = hv2
    put("8b corridor %g MW, %g km" % (cor_P, L), "HVDC +-500 kV bipole", "one bipole; two bipoles (full N-1)", "%.0f-%.0f; %.0f-%.0f" % (hv1[0], hv1[1], hv2[0], hv2[1]), "$ million")

# HVDC converter losses: converter station loss is 0.5-1 % of the rated power of the station (UKZN thesis, "Power losses in HVDC converter stations", review of the literature;
# saved in review/research/sources).  Two stations per link, one link for one bipole.  The AC line's own losses and the HVDC line's are not compared here (not sourced).
hvdc_loss = inp("HVDC converter station loss", (0.005, 0.010), "fraction of rated power, per station", "UKZN thesis on HVDC converter losses (literature review, 0.5-1 %)")
hvdc_tco = {}
for yrs in periods:
    for price in eprice:
        for Lq in loadings:
            e = tuple(2 * hvdc_loss[i] * cor_P * Lq * 8.76 * price * yrs / 1000.0 for i in (0, 1))      # $ million (MW x h x $/MWh / 1e6)
            e = tuple(2 * hvdc_loss[i] * cor_P * Lq * 8760.0 * price * yrs / 1e6 for i in (0, 1))
            hvdc_tco[(yrs, price, Lq)] = e
            put("8b converter losses, one bipole", "over %d years, $%g/MWh, %d%% loading" % (yrs, price, Lq * 100), "cost of converter losses (two stations)", "%.0f-%.0f" % e, "$ million")

# ---- TCO in two versions: (1) purchase + losses, every input sourced;  (2) version 1 + maintenance + spares inventory, whose inputs are ASSUMPTIONS ----------
om_rate = inp("maintenance, per year", (0.005, 0.015), "fraction of purchase price", "ASSUMPTION (no source yet); midpoint used")
sp_hv60 = inp("spares held, 60 Hz transformers of 50 MVA and above", 0.05, "fraction of purchase price", "ASSUMPTION (the DOE report gives US spares as 116 % of the units at critical substations, not as a fleet share)")
sp_hv12 = inp("spares held, 12 Hz and 16.7 Hz transformers of 50 MVA and above", 1.0 / 3.0, "fraction of purchase price", "book, Part IV: three single-phase tanks plus one spare (3+1)")
sp_small = inp("spares held, distribution transformers", 0.02, "fraction of purchase price", "ASSUMPTION")
sp_eq = inp("spares held, converters, reactors and capacitors", 0.05, "fraction of equipment price", "ASSUMPTION")
om = sum(om_rate) / 2
def fleet_extra(L_, n_, yrs, scen="A"):
    """maintenance over yrs years plus the spares inventory, $ million, for the 1,000 MW fleet at loading L_, option n_"""
    m = 0.0; s = 0.0
    for nm, kva, what in SIZES:
        cost = cnt_of[(L_, nm)] * goes_unit(kva)[0] * pfs(n_, kva, scen) / 1e6
        m += om * cost * yrs
        big = kva >= 50e3
        s += cost * ((sp_hv60 if n_ in ("GOES 60 Hz", "NOES 60 Hz") else sp_hv12) if big else sp_small)
    return m, s
put("TCO", "inputs", "maintenance per year; spares: 60 Hz big, 12 Hz big (3+1), distribution; equipment", "%.1f%%; %.0f%%; %.0f%%; %.0f%%; %.0f%%" % (100 * om, 100 * sp_hv60, 100 * sp_hv12, 100 * sp_small, 100 * sp_eq), "")

# ---- 9. five whole systems: fleet + corridors + dense areas + ties + customer edge, as total cost of ownership --------------------------------
# Each system's inputs carry how they were got: SOURCED (a saved document), or INFERRED with the inference written out ("from memory" = from the assistant's
# recollection, to be replaced by a source).  Every figure below is a difference: the system rebuilt for 12 / 12.5 Hz minus the same system at its present frequency.
def best_ac(fr, Lkm):
    c = []
    for i in range(0, 11):
        ks = ks_max * i / 10.0
        cost, n, per, kc, q_sc, eq = cor2(fr, Lkm, ks)
        c.append((sum(cost) / 2, eq))
    return min(c)                                                       # (mid cost $ million, equipment $ million) per 2,000 MW
def corridor_pair(Lkm, MW, price, Lq, yrs):
    """12 Hz minus present frequency, v1 and v2, $ million, for MW of transfer over Lkm.  Both grids may use HVDC; the cheaper of AC and HVDC (two bipoles) is taken."""
    k = MW / cor_P
    out = []
    for v2 in (False, True):
        def tot(fr):
            ac, eq = best_ac(fr, Lkm)
            ac_t = ac + (om * ac * yrs + sp_eq * eq if v2 else 0.0)
            hv = (2 * Lkm / km_mi * sum(hvdc_line) / 2 + 4 * hvdc_conv) / 1e6
            hl = 2 * 2 * hvdc_loss[0] * 0 + sum(2 * hvdc_loss[i] * cor_P * Lq * 8760.0 * price * yrs / 1e6 for i in (0, 1)) / 2 * 2   # two bipoles: both losing, mid
            hv_t = hv + hl + (om * hv * yrs + sp_eq * 4 * hvdc_conv / 1e6 if v2 else 0.0)
            return min(ac_t, hv_t), ac_t, hv_t
        base = tot(50.0)[0] * k; new = tot(12.5)[0] * k
        out.append((new - base, tot(50.0)[1] * k, tot(12.5)[1] * k))
    return out
dense_vault_ft3 = inp("volume of a vault for one 500 kVA 60 Hz transformer", 100.0, "ft3", "INFERRED: DOE Table IV.28 starts at 200 ft3; a 500 kVA unit is about half that (from memory)")
vault_200 = inp("vault installation cost at 200 ft3 (2022 dollars)", 94321.0, "$", "DOE final rule 2024, Table IV.28")
vault_500 = inp("vault installation cost at 500 ft3 (2022 dollars)", 268964.0, "$", "DOE final rule 2024, Table IV.28")
vault_exp = inp("vault cost exponent on volume", math.log(vault_500 / vault_200) / math.log(2.5), "none", "calc from the two DOE points: ln(268,964/94,321) / ln(500/200)")
vol_ratio = inp("volume of a 12 Hz transformer against 60 Hz, same rating", sum((3.3, 3.9)) / 2, "times", "book Part I: core and copper 3.3 to 3.9 times as heavy; volume taken as proportional to mass (INFERRED)")
vault_share = inp("share of dense-area 500 kVA units that sit in vaults", 0.25, "fraction", "INFERRED: network vaults are the cores of the largest cities; a quarter of dense-area pad units is a guess to be replaced")
rect_hh = inp("rectifier share per household (compound 12-pulse bus)", (27.0, 108.0), "$", "book Part I ($28-$108 per household), as computed")
inv_hh = inp("inverter sub-panel per household for legacy 50/60 Hz appliances", (300.0, 600.0), "$", "INFERRED from memory: a 2-3 kW pure-sine inverter and panel at retail; no source yet")
edge_mults = inp("passive-only edge: replacement cost as a multiple of the sub-panel it replaces", (0.0, 0.5, 1.0, 2.0, 4.0), "times", "0 = appliances replaced in the ordinary course of turnover with no price premium (the book's own transition assumption, and the cost of the present grid, which has no sub-panel); the replacement cost is not sourced; the retail premium of DC or inverter appliances (review/research/sources: DC fridges CAD 1,499-2,699 at 12/24 V; inverter microwaves USD 280-469 against a standard USD 149) points to about 3-4 times the sub-panel (INFERRED: microwave premium about 200 + refrigerator premium about 1,000 + one more appliance, over a sub-panel of 450 = 3.3)")
edge_main_mult = inp("main case: replacement cost of legacy appliances as a multiple of the sub-panel", 0.0, "times", "the author, 2026-12-12: turnover with no premium is the main case; the present 60 Hz grid has no sub-panel and no edge cost, and the book treats the sub-panel as a transition tool; the sub-panel and the other designs are variants")
cad_usd = inp("Canadian dollar in US dollars", 0.72, "USD per CAD", "INFERRED from memory")
mg_alt = inp("3 kW single-phase brushless alternator, 230 V 50 Hz, retail", 1212.0 * cad_usd, "$", "Amazon.ca listing CAD 1,212 (review/research/sources/amazonca-3kw-alternator), converted at the rate above; a 3 kW alternator guide quotes EUR 35 to EUR 3,060 across marketplaces (not used)")
mg_motor = inp("3 kW 220 V permanent-magnet DC motor, 3,000 rpm", (600.0, 1200.0), "$", "INFERRED from memory of retail prices; no price was found (the Parvalux page carries none and its PM3 motor is smaller)")
mg_extra = inp("base, coupling, starter and guard as a share of the two machines", 0.2, "fraction", "INFERRED")
mg_eff = inp("motor-generator set efficiency, DC in to AC out", 0.65, "fraction", "INFERRED: a 3 kW brushed DC motor about 80 % and a small alternator about 80-85 %, product about 65 %")
mg_kwh = inp("energy a household passes through the set", 600.0, "kWh a year", "INFERRED: a microwave, a refrigerator-sized load part of the year and tools; no survey")
mg_brush = inp("brush and bearing service", (50.0, 5.0), "$ every years", "INFERRED: brushes of a 3 kW DC motor last about 3,000-5,000 hours")
mg_share = inp("households that need a set (the rest use passive-only appliances at 1 times the sub-panel)", (1.0, 0.25), "fraction", "INFERRED: every household as the model charged the sub-panel; a quarter, the share of households with a legacy appliance that cannot be replaced at turnover (the same quarter as the legacy share of load)")
mg_cap = (sum(mg_motor) / 2 + mg_alt) * (1 + mg_extra)
tie_per_MW = inp("rotary frequency converter at a tie, per MW (midpoint)", (0.05 + 0.5) / 2, "$ million per MW", "book Part III: $50,000-$500,000+ per MW-class tie, midpoint; the book makes its ties rotary (Appendix A, The Bus-Tie Rotary Converter); until 2026-12-12 the model wrongly priced them as HVDC back-to-back stations ($0.24 million per MW, MISO)")
rot_loss = inp("rotary tie loss", 0.03, "fraction of the power passed", "INFERRED: a synchronous motor and a generator, each about 98.5 % efficient at large sizes (from memory), 1 - 0.985^2 = 3 %")
SYSTEMS = (
 ("America", 759180.0, 60, 12.0, (40.0, 85.0), 136e6, 0.82, ((1361.0, 3100.0), (800.0, 37950.0)), 22800.0,
  "peak: SOURCED EIA 2025 record; price: SOURCED EIA 2025 wholesale and industrial; households: INFERRED 340 million people / 2.5 per household (from memory); urban 0.82: INFERRED (UN, from memory); "
  "corridors: PDCI 1,361 km 3,100 MW SOURCED, plus INFERRED 5 % of the peak (37,950 MW) moved over about 800 km in 345-765 kV paths; ties: INFERRED 3 % of the peak with Canada and Mexico"),
 ("Germany", 75600.0, 50, 12.5, (86.0, 170.0), 41e6, 0.78, ((700.0, 4000.0), (500.0, 4000.0)), 26000.0,
  "peak: SOURCED (netzprobe from SMARD 2025 maximum); price: INFERRED from memory (EUR 80/MWh 2025 wholesale and EUR 0.16/kWh industrial at 1.08 USD/EUR); households: INFERRED 83 million / 2.0; urban: INFERRED; "
  "corridors: SuedLink 700 km 4,000 MW SOURCED, plus INFERRED two more north-south links of 2,000 MW at about 500 km; ties: INFERRED about 26 GW of cross-border capacity (from memory)"),
 ("Zambia", 2204.0, 50, 12.5, (25.0, 40.0), 2.0e6, 0.46, ((400.0, 1000.0),), 1000.0,
  "peak: SOURCED ZESCO 2025; price: INFERRED hydro-based cost, ERB tariff of roughly ZMW 0.7-0.9/kWh at about 25 ZMW per USD (from memory) -> $28-36/MWh, rounded to 25 and 40; households: INFERRED connected customers about 2 million (half of about 4 million households); urban: INFERRED UN; "
  "corridor: INFERRED Kariba (16.5 S) to the Copperbelt (13.0 S) = 3.5 degrees x 111 km = about 390 km, 1,000 MW (Kariba North Bank is about 1,080 MW); ties: INFERRED SAPP exchanges about 45 % of the peak"),
 ("Hong Kong", 8000.0, 50, 12.5, (120.0, 180.0), 2.7e6, 1.0, (), 2000.0,
  "peak: INFERRED 7.5 million people x 5.5 MWh = 41 TWh a year, mean 4.7 GW, peak 1.7 x mean (Japan's ratio; Germany's is 1.43) = 8.0 GW; price: INFERRED average tariff about HK$1.4/kWh at 7.8 = $180/MWh, fuel-and-generation share two thirds = $120; "
  "households: INFERRED 7.5 million / 2.8; no corridor (all paths under 50 km); ties: INFERRED the Daya Bay import, about 2,000 MW"),
 ("Japan", 159160.0, 60, 12.0, (85.0, 160.0), 56e6, 0.92, (), 0.0,
  "peak: SOURCED OCCTO FY2025 forecast; price: INFERRED JEPX about 12.5 yen/kWh and industrial about 24 yen/kWh at 150 yen per USD (from memory); households: INFERRED 124 million / 2.2; urban: INFERRED; "
  "no corridor above 500 km found (the 50/60 Hz halves are joined by back-to-back converters, which stay in both cases); ties: none (isolated grid, SOURCED Wikipedia)"),
)
sys_out = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    inp("%s: peak load, households, urban share, ties" % name, (peak, hh, urban, ties), "MW, count, fraction, MW", how)
    for yrs in periods:
        for (price, Lq, tag) in ((pr_lo, loadings[0], "low"), (pr_hi, loadings[1], "high")):
            sc = peak / 1000.0
            tcos = lambda n: sys_tot[(Lq, n)][0] + (sys_tot[(Lq, n)][1] + sys_tot[(Lq, n)][2] * Lq ** 2) * 8.76 * price * yrs / 1e6
            fl1 = sc * (tcos("IF 12 Hz") - tcos("GOES 60 Hz"))
            m12, s12 = fleet_extra(Lq, "IF 12 Hz", yrs); m60, s60 = fleet_extra(Lq, "GOES 60 Hz", yrs)
            fl2 = fl1 + sc * ((m12 + s12) - (m60 + s60))
            cor1 = cor2_ = 0.0; corv = [0.0, 0.0]
            for (Lkm, MW) in cors:
                a, b = corridor_pair(Lkm, MW, price, Lq, yrs)
                corv[0] += a[0]; corv[1] += b[0]
            # dense areas: extra vault cost of the bigger 12 Hz units, 500 kVA tier only
            n500 = cnt_of[(Lq, "500 kVA")] * sc
            vault60 = vault_200 * (dense_vault_ft3 / 200.0) ** vault_exp / 1e6                 # $ million per unit
            dense = n500 * urban * vault_share * vault60 * (vol_ratio ** vault_exp - 1.0)
            # ties: one converter station per MW of tie, its losses, and (v2) maintenance and spares
            tie_cap = ties * tie_per_MW
            tie_loss = rot_loss * ties * Lq * 8760.0 * price * yrs / 1e6
            tie1 = tie_cap + tie_loss
            tie2 = tie1 + om * tie_cap * yrs + sp_eq * tie_cap
            edge = hh * (sum(rect_hh) / 2 + edge_main_mult * sum(inv_hh) / 2) / 1e6
            edge2 = edge + om * edge * 0.0                                # customer-side maintenance: not estimated (no source, no basis); stated, not guessed
            tcosB = lambda n: sys_totB[(Lq, n)][0] + (sys_totB[(Lq, n)][1] + sys_totB[(Lq, n)][2] * Lq ** 2) * 8.76 * price * yrs / 1e6
            fl1B = sc * (tcosB("IF 12 Hz") - tcosB("GOES 60 Hz"))
            m12B, s12B = fleet_extra(Lq, "IF 12 Hz", yrs, "B")
            fl2B = fl1B + sc * ((m12B + s12B) - (m60 + s60))
            rest1 = corv[0] + dense + tie1 + edge; rest2 = corv[1] + dense * (1 + om * yrs) + tie2 + edge2
            v1B, v2B = fl1B + rest1, fl2B + rest2
            v1 = fl1 + corv[0] + dense + tie1 + edge
            v2 = fl2 + corv[1] + dense * (1 + om * yrs) + tie2 + edge2
            sys_out[(name, yrs, tag)] = dict(fleet=(fl1, fl2), corr=tuple(corv), dense=dense, ties=(tie1, tie2), edge=edge, total=(v1, v2), totalB=(v1B, v2B), fleetB=(fl1B, fl2B), price=price, load=Lq)
            put("9 system %s" % name, "%d years, $%g/MWh, %d%% loading" % (yrs, price, Lq * 100), "12 Hz minus present: fleet; corridors; dense areas; ties; customer edge; TOTAL v1; TOTAL v2 ($ million)",
                "%.0f; %.0f; %.0f; %.0f; %.0f; %.0f; %.0f" % (fl1, corv[0], dense, tie1, edge, v1, v2), "")

# ---- 10. resilience: a supply-chain breakdown or war, silicon first to go and last to come back; and the transformer wait ----------------------------------------
# An EVENT cuts imports and silicon (power electronics and relays) for D years; silicon returns one year after the imports (R).  Costs are the energy not served times a
# value of lost load.  Every input is INFERRED (the how is written in its source field); the event probability is NOT assumed: the result is the annual probability at
# which the 12 Hz system's saving in an event pays for its extra cost (break-even), and the expected saving at 1, 3 and 5 % a year.
D_events = inp("event durations compared", (3.0, 5.0), "years", "INFERRED: 3 = a supply-chain breakdown, 5 = a long war or blockade")
si_factor = inp("silicon replacement wait against the transformer wait of the same tier", 2.0, "times", "INFERRED, the author 2026-12-12: when silicon capacity goes offline or is embargoed, the waits for silicon are even longer than for transformers; 2 taken")
R_si = inp("silicon returns after imports", 1.0 * si_factor, "years", "INFERRED: the author's premise that silicon circuits are the first to go and the last to come back; transformers return one year after imports, silicon si_factor times as long (was 1.0 year until 2026-12-12)")
fail = inp("transformer failure rate, fleet average", 0.01, "per year", "INFERRED from memory: utility surveys give about 0.5-2 % a year; 1 % taken")
fail_mult = inp("failure rate multiplier, Zambia", 3.0, "times", "INFERRED: lightning, overloads and poor maintenance (the book's Uganda case); no source")
outage_share = inp("share of a failed unit's load that goes dark (transmission, substation, distribution)", (0.2, 0.4, 1.0), "fraction", "INFERRED: N-1 planning covers most failures at high voltage, none at distribution")
wait_base = inp("replacement wait, imported (500 MVA, 50 MVA, distribution)", (36.0, 24.0, 3.0), "months", "500 MVA: SOURCED DOE 2024 (36 months or more); 50 MVA: SOURCED DIIS 12-18 months production + INFERRED 6-8 months procurement; distribution: INFERRED from the book's 'weeks to months'")
wait_loc = inp("replacement wait, built locally at 12 Hz (500 MVA, 50 MVA, distribution)", (12.0, 7.5, 0.5), "months", "book: workshop in 6-9 months (50 MVA, midpoint); distribution days to weeks; 500 MVA as 3+1 single-phase modules, INFERRED 12 months")
spares_cov = inp("fleet share held as spares, imported grid", 0.03, "fraction of units", "INFERRED: consistent with the 2-5 % spares of the TCO")
hv_reroute = inp("share of an HVDC corridor's flow lost when its converters fail", 0.5, "fraction", "INFERRED: half can be rerouted over the AC network")
tie_dep = inp("share of tie capacity that is imports the system depends on", 0.5, "fraction", "INFERRED")
legacy = inp("share of the peak served through customer inverter sub-panels at 12 Hz", 0.0875, "fraction", "INFERRED: households 35 % of load x one quarter legacy 50/60 Hz appliances")
RES = {  # name: (GDP $ billion, consumption TWh, how)
 "America": (29000.0, 4200.0, "GDP INFERRED from memory ($29 trillion); consumption INFERRED from memory (4,200 TWh)"),
 "Germany": (4700.0, 465.8, "GDP INFERRED from memory ($4.7 trillion); consumption SOURCED (netzprobe, SMARD 2025)"),
 "Zambia":  (28.0, 14.36, "GDP INFERRED from memory ($28 billion); generation SOURCED (ERB 2025, 14,360 GWh)"),
 "Hong Kong": (400.0, 41.0, "GDP INFERRED from memory ($400 billion); consumption INFERRED (7.5 million x 5.5 MWh)"),
 "Japan":   (4200.0, 805.9, "GDP INFERRED from memory ($4.2 trillion); consumption SOURCED (Wikipedia, 2024)"),
}
voll_k = inp("value of lost load as a multiple of GDP per kWh", 1.0, "times", "INFERRED: an outage of the whole economy loses about GDP per kWh; partial outages lose less per kWh, deep ones more")
SIZEMAP = {"500 MVA": 0, "50 MVA": 1, "500 kVA": 2, "100 kVA": 2, "25 kVA": 2}
def tier_unserved(sysname, mult, D, local, Lq, loc_sp=None):
    """average fraction of the load unserved over D years from failed transformers, summed over the three tiers"""
    tot = 0.0
    for tier in (0, 1, 2):
        N = sum(cnt_of[(Lq, nm)] for nm in SIZEMAP if SIZEMAP[nm] == tier)
        lam = fail * mult
        if local:
            f = max(0.0, lam * wait_loc[tier] / 12.0 - (spares_cov if loc_sp is None else loc_sp))
        else:
            steps = 200; f = 0.0
            for i in range(steps):
                tt = (i + 0.5) * D / steps
                f += max(0.0, lam * tt - spares_cov) / steps
        tot += outage_share[tier] * min(1.0, f)
    return min(1.0, tot)
lam_si = inp("failure rate of silicon equipment (converters, relays, inverters)", 0.07, "per year", "INFERRED: a 15-year life; the author's premise: silicon is first to go (nothing new arrives) and last to come back")
si_mult = inp("silicon failure multiplier, Zambia", 2.0, "times", "INFERRED: heat, dust and lightning (the book's Uganda case: 5-10 years there against 15-20 under climate control)")
si_spares = inp("silicon equipment held as spares", 0.10, "fraction of units", "INFERRED: redundant valve levels and a stock of modules")
SCEN = (("silicon embargo (chips only)", True, True), ("steel and transformer embargo", False, False), ("blockade (everything)", False, True))
def f_silicon(D, mult, R=None):
    """average fraction of silicon equipment failed over D + R years from the start of the embargo, with spares"""
    T = D + (R_si if R is None else R); steps = 200; f = 0.0
    for i in range(steps):
        tt = (i + 0.5) * T / steps
        f += min(1.0, max(0.0, lam_si * mult * tt - si_spares)) / steps
    return f
res_out = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    gdp, twh, hw = RES[name]
    voll = gdp * 1e9 / (twh * 1e9) * voll_k
    mean_MW = twh * 1e6 / 8760.0
    mult = fail_mult if name == "Zambia" else 1.0
    smult = si_mult if name == "Zambia" else 1.0
    hv_share = sum(MW for (Lkm, MW) in cors) / peak
    tie_share = ties / peak
    for (sc_name, trf_ok, si_cut) in SCEN:
        for D in D_events:
            Lq = loadings[0]
            fb = 0.0 if trf_ok else tier_unserved(name, mult, D, False, Lq)
            f12 = 0.0 if trf_ok else tier_unserved(name, mult, D, True, Lq)
            fsi = f_silicon(D, smult) if si_cut else 0.0
            e_base = mean_MW * 8760.0 * (fb * D + hv_share * hv_reroute * fsi * (D + R_si))
            e_12sp = mean_MW * 8760.0 * (f12 * D + legacy * fsi * (D + R_si))     # the first design: inverter sub-panel in every home
            e_12 = mean_MW * 8760.0 * (f12 * D)                                  # main: turnover, no silicon at the edge
            benefit_sp = (e_base - e_12sp) * 1000.0 * voll / 1e6
            benefit = (e_base - e_12) * 1000.0 * voll / 1e6
            benefit_n = benefit
            res_out[(name, sc_name, D)] = dict(voll=voll, fb=fb, f12=f12, fsi=fsi, e_base=e_base, e_12=e_12, benefit=benefit, benefit_n=benefit_n, benefit_sp=benefit_sp)
            put("10 resilience %s" % name, "%s, %g years" % (sc_name, D), "VOLL $/kWh; transformer unserved fraction, imported / local; silicon failed fraction; energy not served GWh, present / 12 Hz; saving of the 12 Hz system, $ million per event",
                "%.1f; %.3f / %.3f; %.2f; %.0f / %.0f; %.0f" % (voll, fb, f12, fsi, e_base / 1000.0, e_12 / 1000.0, benefit), "")
# ---- the transformer wait in Zambia, in an ordinary year (no event): failed units wait for a replacement ------------------------------------------------------
zw = {}
gdp, twh, hw = RES["Zambia"]; voll_z = gdp / twh * voll_k; mean_z = twh * 1e6 / 8760.0
Lq = loadings[0]
for mode, waits, spc in (("imported, no spares", wait_base, 0.0), ("imported, with %.0f %% spares" % (100 * spares_cov), wait_base, spares_cov), ("built locally at 12 Hz, %.0f %% spares" % (100 * spares_cov), wait_loc, spares_cov)):
    cost = 0.0
    for tier in (0, 1, 2):
        lam = fail * fail_mult
        f = max(0.0, lam * waits[tier] / 12.0 - spc)                        # fraction of the tier waiting at any time, beyond the spares
        cost += outage_share[tier] * f                                      # fraction of the load dark, on average
    gwh = cost * mean_z * 8760.0 / 1000.0                                  # GWh not served a year
    zw[mode] = (cost, gwh, gwh * 1e6 * voll_z / 1e6)                       # fraction, GWh, $ million a year
    put("10 Zambia transformer wait", mode, "load dark on average; energy not served GWh a year; cost $ million a year at VOLL %.1f $/kWh" % voll_z, "%.4f; %.0f; %.0f" % zw[mode], "")

# the same ordinary-year wait for every system (failure rate 1 %, Zambia 3 %; the waits are the same for all: DOE 2024 and DIIS lead times are not country-specific)
zall = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    gdp_, twh_, hw_ = RES[name]; voll_ = gdp_ / twh_ * voll_k; mean_ = twh_ * 1e6 / 8760.0
    mult_ = fail_mult if name == "Zambia" else 1.0
    row = []
    for mode, waits, spc in (("imported, no spares", wait_base, 0.0), ("imported, 3 % spares", wait_base, spares_cov), ("built locally at 12 Hz, %.0f %% spares" % (100 * spares_cov), wait_loc, spares_cov)):
        c = 0.0
        for tier in (0, 1, 2):
            c += outage_share[tier] * max(0.0, fail * mult_ * waits[tier] / 12.0 - spc)
        row.append((c, c * mean_ * 8760.0 / 1000.0, c * mean_ * 8760.0 / 1000.0 * 1e6 * voll_ / 1e6))
    zall[name] = row
    put("10 transformer wait, ordinary year", name, "$ million a year: imported no spares; imported with spares; built locally at 12 Hz; saving of 12 Hz over imported with spares", "%.0f; %.0f; %.0f; %.0f" % (row[0][2], row[1][2], row[2][2], row[1][2] - row[2][2]), "")

# sensitivity of Zambia's chips-only result to its tie capacity and to the share of the ties that is imports it depends on (both INFERRED)
zs = {}
_n, _peak = "Zambia", 2204.0
gdp_, twh_, hw_ = RES[_n]; voll_ = gdp_ / twh_ * voll_k; mean_ = twh_ * 1e6 / 8760.0
hv_z = 1000.0 / _peak
for D in D_events:
    fsi_ = f_silicon(D, si_mult)
    for tie_MW in (500.0, 1000.0, 1500.0):
        for dep in (0.25, 0.5, 0.75):
            e_b = mean_ * 8760.0 * hv_z * hv_reroute * fsi_ * (D + R_si)
            e_t = mean_ * 8760.0 * (tie_MW / _peak * dep) * fsi_ * (D + R_si)
            e_l = mean_ * 8760.0 * legacy * fsi_ * (D + R_si)
            zs[(D, tie_MW, dep)] = ((e_b - e_t) * 1000.0 * voll_ / 1e6, (e_b - e_t - e_l) * 1000.0 * voll_ / 1e6)
            put("10 Zambia tie sensitivity", "%g years, ties %g MW, dependence %g" % (D, tie_MW, dep), "chips-only saving of 12 Hz, $ million per event: without the inverter sub-panel; with it", "%.0f; %.0f" % zs[(D, tie_MW, dep)], "")

# the variant that was tested and set aside: ties built as silicon (HVDC back-to-back) converters instead of the book's rotary sets; computed for every system so the register shows it
vt = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    gdp_, twh_, hw_ = RES[name]; voll_ = gdp_ / twh_ * voll_k; mean_ = twh_ * 1e6 / 8760.0
    smult_ = si_mult if name == "Zambia" else 1.0
    hv_ = sum(MW for (Lkm, MW) in cors) / peak
    out = []
    for D in D_events:
        fsi_ = f_silicon(D, smult_)
        e_b = mean_ * 8760.0 * hv_ * hv_reroute * fsi_ * (D + R_si)
        e_l = mean_ * 8760.0 * legacy * fsi_ * (D + R_si)
        e_t = mean_ * 8760.0 * (ties / peak * tie_dep) * fsi_ * (D + R_si)
        out.append(((e_b - e_l - e_t) * 1000.0 * voll_ / 1e6, (e_b - e_t) * 1000.0 * voll_ / 1e6))
    cap_si = ties * hvdc_conv / 2000.0 / 1e6
    cap_rot = ties * tie_per_MW
    vt[name] = (out, cap_si - cap_rot)
    put("10 variant: ties as silicon converters", name, "chips-only saving of 12 Hz, 5 years, with / without the sub-panel ($ million); tie capital against rotary ($ million)", "%.0f / %.0f; %+.0f" % (out[1][0], out[1][1], cap_si - cap_rot), "")

# the ordinary-year wait for silicon: HVDC converter parts in the present grid (two stations per bipole), inverter modules at the 12 Hz edge (the ties are rotary)
hv_fail = inp("failure rate of an HVDC converter station needing imported parts", 0.01, "per station-year", "INFERRED: about one such failure in a hundred station-years; the CIGRE reliability survey was not obtained")
inv_wait = inp("replacement wait, customer inverter module, imported", si_factor * wait_base[2], "months", "INFERRED: si_factor times the distribution transformer wait")
hv_wait = inp("replacement wait, HVDC converter valves and controls, imported", si_factor * wait_base[0], "months", "INFERRED: si_factor times the 500 MVA transformer wait")
sw = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    gdp_, twh_, hw_ = RES[name]; voll_ = gdp_ / twh_ * voll_k; mean_ = twh_ * 1e6 / 8760.0
    hv_ = sum(MW for (Lkm, MW) in cors) / peak
    dark_p = hv_ * hv_reroute * 2 * hv_fail * hv_wait / 12.0
    dark_12 = legacy * lam_si * (si_mult if name == "Zambia" else 1.0) * inv_wait / 12.0
    cost_p = dark_p * mean_ * 8760.0 * 1000.0 * voll_ / 1e6; cost_12 = dark_12 * mean_ * 8760.0 * 1000.0 * voll_ / 1e6
    sw[name] = (dark_p, dark_12, cost_p, cost_12)
    put("10 silicon wait, ordinary year", name, "load dark on average, present grid HVDC / 12 Hz inverters; cost $ million a year, present / 12 Hz", "%.4f / %.4f; %.0f / %.0f" % (dark_p, dark_12, cost_p, cost_12), "")
# the earlier model returned silicon after one year; shown against the main two years
rl = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    gdp_, twh_, hw_ = RES[name]; voll_ = gdp_ / twh_ * voll_k; mean_ = twh_ * 1e6 / 8760.0
    hv_ = sum(MW for (Lkm, MW) in cors) / peak; sm_ = si_mult if name == "Zambia" else 1.0
    r_ = []
    for R in (1.0, R_si):
        D = 5.0; fs = f_silicon(D, sm_, R)
        r_.append(mean_ * 8760.0 * (hv_ * hv_reroute - legacy) * fs * (D + R) * 1000.0 * voll_ / 1e6)
    rl[name] = r_
    put("10 variant: silicon return lag", name, "chips-only saving of 12 Hz, 5 years, silicon back after 1 year / %g years ($ million)" % R_si, "%.0f / %.0f" % tuple(r_), "")

# ---- steel embargoes: grain-oriented (GOES) against non-oriented (NOES); GOES is the easier one to embargo (the author, 2026-12-12) -----------------------------------------
cut_G = inp("share of a grain-oriented steel supply an embargo can cut", 0.8, "fraction", "INFERRED: the book counts about a dozen GOES mills in the world; a coalition of the mill countries controls most of it and a country without a mill has no other source; 0.8 taken")
cut_N = inp("share of a non-oriented steel supply an embargo can cut", 0.3, "fraction", "INFERRED: NOES is made in most industrial countries (motor and automotive steel) by many more mills and other grades can stand in within months; 0.3 taken; no mill count sourced")
se = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    gdp_, twh_, hw_ = RES[name]; voll_ = gdp_ / twh_ * voll_k; mean_ = twh_ * 1e6 / 8760.0
    mult_ = fail_mult if name == "Zambia" else 1.0
    Lq = loadings[0]; sc = peak / 1000.0; price = pr_lo
    tc = lambda n: sys_tot[(Lq, n)][0] + (sys_tot[(Lq, n)][1] + sys_tot[(Lq, n)][2] * Lq ** 2) * 8.76 * price * 30 / 1e6
    x_if = sys_out[(name, 30, "low")]["total"][0]; x_if_noes = sc * (tc("IF 12 Hz") - tc("NOES 12 Hz"))
    row = []
    for D in D_events:
        fb = tier_unserved(name, mult_, D, False, Lq); f12 = tier_unserved(name, mult_, D, True, Lq)
        e_goes = mean_ * 8760.0 * (fb * cut_G * D - f12 * D)                       # present grid loses its GOES-supplied replacements; the IF 12 Hz grid builds locally
        e_noes = mean_ * 8760.0 * (fb * cut_N * D - f12 * D)                       # a NOES 12 Hz grid loses its imported NOES; the IF 12 Hz grid does not
        b_g = e_goes * 1000.0 * voll_ / 1e6; b_n = e_noes * 1000.0 * voll_ / 1e6
        row.append((D, b_g, b_n))
        put("10 steel embargo %s" % name, "%g years" % D, "GOES embargo: saving of IF 12 Hz over the present grid; NOES embargo: saving of IF 12 Hz over NOES 12 Hz ($ million per event)", "%.0f; %.0f" % (b_g, b_n), "")
    se[name] = (x_if, x_if_noes, row)

# the first model gave the locally built 12 Hz grid no spares while the imported grid had 3 %; shown against the equal treatment now used
ls = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    gdp_, twh_, hw_ = RES[name]; voll_ = gdp_ / twh_ * voll_k; mean_ = twh_ * 1e6 / 8760.0
    mult_ = fail_mult if name == "Zambia" else 1.0; Lq = loadings[0]; D = 5.0
    fb = tier_unserved(name, mult_, D, False, Lq)
    r_ = [mean_ * 8760.0 * (fb - tier_unserved(name, mult_, D, True, Lq, sp)) * D * 1000.0 * voll_ / 1e6 for sp in (0.0, spares_cov)]
    ls[name] = r_
    put("10 variant: spares of the local-build grid", name, "steel and transformer embargo, 5 years, saving of 12 Hz ($ million): local grid with no spares / with %g %% spares" % (100 * spares_cov), "%.0f / %.0f" % tuple(r_), "")

# ---- 12. transport and installation of the large units (the author's question, 2026-12-12) -------------------------------------------------------------------------
tr500 = inp("transport and logistics, 500 MVA unit, share of the unit price", (0.03, 0.20), "fraction", "DOE, Large Power Transformer Resilience (2024), road transport section: logistics and transportation make up 3-20 percent of the total cost of a large power transformer (review/research/sources/doe-large-power-transformer-resilience-2024-07.pdf.txt)")
tr50 = inp("transport and logistics, 50 MVA unit, share of the unit price", (0.03, 0.10), "fraction", "INFERRED: the lower half of the DOE range, since a 50 MVA unit is smaller and easier to move than the 100 MVA and larger units the DOE means")
w_ratio = inp("weight of a 12 Hz unit over its 60 Hz equivalent", (3.4 + 4.5) / 2, "times", "book Part IV: 3.4 to 4.5 times, midpoint")
rate_r = inp("freight cost per tonne of the 12 Hz modules against the heavy-haul rate of a one-piece 60 Hz unit", (0.25, 0.4, 1.0), "times", "INFERRED: ordinary flatbeds without permits, escorts and special rail cars; 1.0 means no saving per tonne; no source found")
asm_share = inp("extra site assembly of the 12 Hz modules (cores stacked, oil filled, dried out), share of the 12 Hz unit price", 0.02, "fraction", "INFERRED: the book (Part IV) has field-stacked cores and a portable clean tent where a 60-80 t tank cannot be moved; 60 Hz units are installed in both cases at the same cost and are not counted")
tr_out = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    sc = peak / 1000.0; Lq = loadings[0]
    for k, sh in (("low", 0), ("high", 1)):
        base = 0.0; new = {}
        for r_ in rate_r: new[r_] = 0.0
        asm = 0.0
        for nm, kva, what in SIZES:
            if nm == "500 MVA": s_ = tr500[sh]
            elif nm == "50 MVA": s_ = tr50[sh]
            else: continue
            gp = cnt_of[(Lq, nm)] * goes_unit(kva)[0] / 1e6
            base += gp * s_
            for r_ in rate_r: new[r_] += gp * s_ * w_ratio * r_
            asm += gp * pfs("IF 12 Hz", kva, "A") * asm_share
        for r_ in rate_r:
            tr_out[(name, k, r_)] = sc * (new[r_] + asm - base)
        put("12 transport", name + ", " + k, "freight 60 Hz; 12 Hz at rates %s; site assembly ($ million, whole system)" % "/".join("%g" % x for x in rate_r), "%.0f; %s; %.0f" % (sc * base, "/".join("%.0f" % (sc * new[r_]) for r_ in rate_r), sc * asm), "")

# ---- 13. 12 Hz AC straight to the house, no compound rectifier and no DC bus (the author's question, 2026-12-12) ----------------------------------------------------
nontol = inp("share of a household's appliances that cannot run on 12 Hz AC and must be replaced by 12 Hz designs", (0.0, 0.15, 0.40), "fraction", "0 = households make their own 12 Hz adjustments and adaptations at no cost to the system (the author, 2026-12-12), as the main case already assumes for the DC bus; the others: book Part V: about 15 % of installed end-use devices need replacement or a drive when 60-80 % of the load is frequency-tolerant; 40-60 % tolerant in older housing gives 40 % at the other end")
set_cost = inp("cost of replacing a household's non-tolerant appliances, as a whole set", 3.3 * sum(inv_hh) / 2, "$", "T7: the DC-appliance premium came to about 3.3 times the sub-panel; a 12 Hz-designed appliance has no mass market, so no better figure is available (INFERRED)")
dir_out = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    for k, s_ in enumerate(nontol):
        dlt = hh * (-sum(rect_hh) / 2 + s_ * set_cost) / 1e6                          # against the main case (rectifier per home, turnover with no premium)
        dir_out[(name, k)] = dlt
        put("13 direct AC", name + ", share %g" % s_, "extra cost against the main case ($ million)", "%.0f" % dlt, "")

# ---- 14. parity: what would have to be true for the 12 Hz fleet to cost no more than the 60 Hz fleet (the author, 2026-12-12) ---------------------------------------------
al12_price = inp("12 Hz 500 kVA with aluminum windings against imported 50/60 Hz, price", (12.0 + 18.0) / 2 / ((12.0 + 22.0) / 2), "times", "book Part I: 12 Hz aluminum $12,000-18,000 against imported $12,000-22,000, midpoints 15 / 17")
al12_loss = inp("load loss of an aluminum winding against copper at the same cross-section", 2.65 / 1.68, "times", "calc: resistivity of aluminum 2.65e-8 over copper 1.68e-8 ohm-metre; same mass would be 2.0, same cross-section 1.58")
par = {}
for Lq in loadings:
    for (price, tagp) in ((40.0, "low"), (85.0, "high")):
        for yrs in periods:
            tiers = {}
            for nm, kva, what in SIZES:
                g = goes_unit(kva); n_ = cnt_of[(Lq, nm)]
                pf_, nf_, lf_ = opt_f["IF 12 Hz"]
                dP = n_ * g[0] * (pf_ - 1.0) / 1e6
                dN = n_ * g[1] * (nf_ - 1.0) * 8.76 * price * yrs / 1e6
                dL = n_ * g[2] * (lf_ - 1.0) * Lq ** 2 * 8.76 * price * yrs / 1e6
                P60 = n_ * g[0] / 1e6
                tiers[nm] = (dP, dN, dL, P60)
            par[(Lq, tagp, yrs)] = tiers
            tot = [sum(v[i] for v in tiers.values()) for i in range(4)]
            dLoss = tot[1] + tot[2]
            p_star = 1.0 - dLoss / tot[3]                                    # price factor of the whole fleet at which the totals are equal, losses as they are
            put("14 parity", "%d%% loading, $%g/MWh, %d years" % (Lq * 100, price, yrs), "extra purchase; extra no-load; extra load loss ($ million per 1,000 MW); price factor at parity, losses as modelled", "%.0f; %.0f; %.0f; %.2f" % (tot[0], tot[1], tot[2], p_star), "")
# scenario C: aluminum windings at distribution tiers against copper at 60 Hz, price factor al12_price, load loss x al12_loss, no-load as the IF unit
parC = {}
for Lq in loadings:
    for (price, tagp) in ((40.0, "low"), (85.0, "high")):
        yrs = 30; ex = 0.0
        for nm, kva, what in SIZES:
            g = goes_unit(kva); n_ = cnt_of[(Lq, nm)]; pf_, nf_, lf_ = opt_f["IF 12 Hz"]
            if kva <= 500.0: pf2, lf2 = al12_price, lf_ * al12_loss
            else: pf2, lf2 = pf_, lf_
            ex += n_ * g[0] * (pf2 - 1.0) / 1e6 + n_ * g[1] * (nf_ - 1.0) * 8.76 * price * yrs / 1e6 + n_ * g[2] * (lf2 - 1.0) * Lq ** 2 * 8.76 * price * yrs / 1e6
        parC[(Lq, tagp)] = ex
        put("14 parity", "scenario C, aluminum at distribution, %d%% loading, $%g/MWh" % (Lq * 100, price), "extra cost of the 1,000 MW fleet over 30 years against copper 60 Hz, $ million", "%.0f" % ex, "")

# ---- 15. the proposed all-DC system (Part III): solid-state transformers at every stage, as a second whole-system comparison against the present 60 Hz grid ----------------
sst_dist = inp("solid-state transformer, distribution sizes, price per kVA", (50000.0 / 500.0, 150000.0 / 500.0), "$/kVA", "book Part III: a 500 kVA SST costs $50,000-$150,000, not including enclosure, cooling or commissioning")
sst_bulk = inp("DC converter at 50 MVA and 500 MVA stages, price per kVA", hvdc_conv / 2000.0 / 1000.0, "$/kVA", "INFERRED: the MISO HVDC converter station price per kW ($479 million / 2,000 MW = $240) taken for a DC-DC stage of that size; no SST price at these ratings found")
sst_extra = inp("enclosure, cooling and commissioning on top of the SST price", 0.30, "fraction", "INFERRED: the book excludes these from its price and says the converter cannot sit outdoors; 30 % taken")
sst_eff = inp("SST efficiency per stage (generation to transmission, transmission to distribution, distribution to consumer)", (0.965, 0.965, 0.955), "fraction", "book Part III efficiency table: 96-97 %, 96-97 %, 95-96 %, midpoints")
sst_life = inp("SST field life", 15.0, "years", "book Part III: 10-20 years under best conditions, shorter in harsh environments; midpoint")
trf_life = inp("transformer life, 60 Hz GOES and 12 Hz IF steel alike", 32.0, "years", "DOE 2024: mean life 32 years; the book claims aging immunity for IF steel, not credited here so the comparison is like for like")
om_dc = inp("maintenance of SST and converter stations, per year", 0.03, "fraction of purchase price", "INFERRED: fans every 3-7 years, capacitors every 5-15 years, modules $500-$5,000 (book Part III); 3 % taken against 1 % for a transformer")
sp_dc = inp("spares held, SST and converters", 0.10, "fraction of purchase price", "INFERRED: modules are the failing part and are not locally made")
dcs = {}
def nrep(yrs, life): return int((yrs - 1e-9) // life)
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    sc = peak / 1000.0
    for yrs in periods:
        for (price, Lq, tag) in ((pr_lo, loadings[0], "low"), (pr_hi, loadings[1], "high")):
            # purchase: SST fleet, replaced every sst_life; the transformer fleets replaced every trf_life
            sst_cost = 0.0
            for nm, kva, what in SIZES:
                pk = (sum(sst_bulk) / 2 if isinstance(sst_bulk, tuple) else sst_bulk) if kva >= 50e3 else sum(sst_dist) / 2
                sst_cost += cnt_of[(Lq, nm)] * kva * pk / 1e6
            sst_cost *= (1 + sst_extra)
            buy_dc = sst_cost * (1 + nrep(yrs, sst_life)) * sc
            goes = sys_tot[(Lq, "GOES 60 Hz")][0] * (1 + nrep(yrs, trf_life)) * sc
            # losses: SST stages as a share of throughput (peak, the same convention as the transformer losses), three stages
            thr = peak * 1000.0                                                         # kW through each stage
            loss_dc = thr * ((1 - sst_eff[0]) + (1 - sst_eff[1]) + (1 - sst_eff[2])) * 8.76 * price * yrs / 1e6
            nl_kw = sys_tot[(Lq, "GOES 60 Hz")][1] * sc; ll_kw = sys_tot[(Lq, "GOES 60 Hz")][2] * sc
            loss_60 = (nl_kw + ll_kw * Lq ** 2) * 8.76 * price * yrs / 1e6
            tie_dc = ties * hvdc_conv / 2000.0 / 1e6 + sum(hvdc_loss) / 2 * ties * Lq * 8760.0 * price * yrs / 1e6
            v1_dc = (buy_dc - goes) + (loss_dc - loss_60) + tie_dc
            om_part = om_dc * sst_cost * sc * yrs - om * sys_tot[(Lq, "GOES 60 Hz")][0] * sc * yrs
            sp_part = sp_dc * sst_cost * sc - (sp_hv60 * sys_tot[(Lq, "GOES 60 Hz")][0] * sc)
            v2_dc = v1_dc + om_part + sp_part
            o = sys_out[(name, yrs, tag)]
            dcs[(name, yrs, tag)] = (o["total"][0], o["total"][1], v1_dc, v2_dc)
            put("15 all-DC system %s" % name, "%d years, $%g/MWh, %d%% loading" % (yrs, price, Lq * 100), "12 Hz against present 60 Hz, v1 / v2; all-DC against present, v1 / v2 ($ million)", "%.0f / %.0f; %.0f / %.0f" % dcs[(name, yrs, tag)], "")

# ---- 16. bottom-up price of the 50 MVA unit: what the materials explain of the book's 2.41 times (the author, 2026-12-12) ------------------------------------------------
cu_steel = inp("copper mass over core steel mass, 50 MVA 60 Hz unit", 0.45, "times", "INFERRED from memory: a power transformer's winding copper is about 0.3-0.6 of its core steel mass; 0.45 taken")
cu_scale = inp("copper mass of the 12 Hz unit against the 60 Hz unit", core_t / core_t_g, "times", "calc: scaled with the core mass, as the book does (core and copper both 3.3-3.9 times heavier, Part II): 105 t / 28 t")
tank_t = inp("tank, oil and structure mass, 50 MVA 60 Hz unit", 22.0, "t", "INFERRED: the unit's installed mass of about 60-70 t less core and copper")
tank_price = inp("tank steel, ester oil and insulation, average price", (1.5, 3.0), "$/kg", "INFERRED: tank steel about $1/kg, natural ester about $5/kg at $4-6 per litre (book Part III), about a third of the mass is oil")
tank_scale = inp("tank, oil and structure mass of the 12 Hz unit against the 60 Hz unit", (core_t / core_t_g) ** 0.75, "times", "INFERRED: volume grows with the active part to the 3/4 power")
s_fix = inp("labour, test, bushings, cooling and margin (the rest of the price) of the 12 Hz unit against the 60 Hz unit", (1.0, 1.5, 2.0), "times", "INFERRED: from none (rating-based) to twice")
def bu(pr_goes, st_g, st_if, cu, tk):
    """bottom-up 50 MVA prices in $ million: (GOES unit materials, 12 Hz unit materials, the rest of the GOES price)"""
    m60 = core_t_g * st_g / 1e6 + core_t_g * cu_steel * cu / 1e3 + tank_t * tk / 1e3
    m12 = core_t * st_if / 1e6 + core_t_g * cu_steel * cu_scale * cu / 1e3 + tank_t * tank_scale * tk / 1e3
    return m60, m12, pr_goes - m60
bu_out = {}
for k, i in (("low", 0), ("high", 1)):
    m60, m12, rest = bu(price_goes[i], steel_goes[i], steel_if[i], cu_price[i], tank_price[i])
    bu_out[k] = (m60, m12, rest)
    for s_ in s_fix:
        pf_ = (m12 + rest * s_) / price_goes[i]
        bu_out[(k, s_)] = pf_
        put("16 bottom-up 50 MVA unit", "%s end, rest of price x%g" % (k, s_), "GOES materials; 12 Hz materials; rest ($ million); price factor 12 Hz over 60 Hz", "%.2f; %.2f; %.2f; %.2f" % (m60, m12, rest, pf_), "")
    bu_out[(k, "needed")] = (price_if[i] - m12) / rest
    put("16 bottom-up 50 MVA unit", "%s end" % k, "rest-of-price factor needed to reproduce the book's 12 Hz price", "%.2f" % bu_out[(k, "needed")], "")
# scenario D: the whole fleet with the bottom-up price factor at every size (INFERRED: the 50 MVA factor applied to all sizes)
parD = {}
for Lq in loadings:
    for (price, tagp) in ((40.0, "low"), (85.0, "high")):
        for s_ in s_fix:
            pf_ = 0.5 * (bu_out[("low", s_)] + bu_out[("high", s_)]); ex = 0.0
            for nm, kva, what in SIZES:
                g = goes_unit(kva); n_ = cnt_of[(Lq, nm)]; _, nf_, lf_ = opt_f["IF 12 Hz"]
                ex += n_ * g[0] * (pf_ - 1.0) / 1e6 + n_ * g[1] * (nf_ - 1.0) * 8.76 * price * 30 / 1e6 + n_ * g[2] * (lf_ - 1.0) * Lq ** 2 * 8.76 * price * 30 / 1e6
            parD[(Lq, tagp, s_)] = (pf_, ex)
            put("16 scenario D", "%d%% loading, $%g/MWh, rest x%g" % (Lq * 100, price, s_), "price factor; extra cost of the 1,000 MW fleet over 30 years ($ million)", "%.2f; %.0f" % parD[(Lq, tagp, s_)], "")

# ---- 17. the core-steel trade-off: a lower flux density buys a lower no-load loss with more IF steel, copper and tank (the author, 2026-12-12) ----------------------------------
B0 = inp("flux density of the 12 Hz IF unit as priced", 1.4, "T", "book Part IV")
B_list = inp("flux densities tried", (0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4), "T", "choice; the model's own scaling holds for the range tried, saturation is at 1.8-2.0 T")
b_loss = inp("core loss per kg against flux density", 2.0, "exponent", "INFERRED: the Steinmetz exponent for loss per kg at constant frequency is 1.6-2.0; 2.0 taken (hysteresis and eddy loss both go as B squared at fixed frequency)")
b_ll = inp("load loss against copper mass", -1.0, "exponent", "INFERRED: more winding copper at a fixed rating lowers the winding resistance in proportion; no source")
trade = {}
for sx in s_fix:
    for Bv in B_list:
        x = Bv / B0
        cm = x ** -mexp                                                          # core and copper mass against the priced unit
        tm = cm ** 0.75                                                          # tank, oil and structure
        res_ = []
        for k, i in (("low", 0), ("high", 1)):
            m60, m12, rest = bu_out[k]
            core_c = core_t * cm * steel_if[i] / 1e6
            cop = core_t_g * cu_steel * cu_scale * cm * cu_price[i] / 1e3
            tk = tank_t * tank_scale * tm * tank_price[i] / 1e3
            res_.append((core_c + cop + tk + rest * sx) / price_goes[i])
        pf = sum(res_) / 2
        nf = (nl["IF 12 Hz"] / nl["GOES 60 Hz"]) * x ** b_loss * cm
        lf = (ll_if / ll_goes) * cm ** b_ll
        trade[(sx, Bv)] = (pf, nf, lf)
        put("17 flux density", "rest x%g, B %.1f T" % (sx, Bv), "price factor; no-load factor; load-loss factor (12 Hz over 60 Hz, 50 MVA)", "%.2f; %.2f; %.2f" % (pf, nf, lf), "")
def fleet_extra_B(pf_, nf_, lf_, Lq, price, yrs=30):
    ex = 0.0
    for nm, kva, what in SIZES:
        g = goes_unit(kva); n_ = cnt_of[(Lq, nm)]
        ex += n_ * g[0] * (pf_ - 1.0) / 1e6 + n_ * g[1] * (nf_ - 1.0) * 8.76 * price * yrs / 1e6 + n_ * g[2] * (lf_ - 1.0) * Lq ** 2 * 8.76 * price * yrs / 1e6
    return ex
trade_fleet = {}
for sx in s_fix:
    for (Lq, price) in ((loadings[0], 40.0), (loadings[1], 85.0)):
        row = {Bv: fleet_extra_B(*trade[(sx, Bv)], Lq, price) for Bv in B_list}
        bestB = min(row, key=row.get)
        trade_fleet[(sx, Lq, price)] = (row, bestB)
        put("17 flux density", "rest x%g, %d%% loading, $%g/MWh" % (sx, Lq * 100, price), "best B (T); extra cost of the 1,000 MW fleet over 30 years at the best B and at 1.4 T ($ million)", "%.1f; %.0f; %.0f" % (bestB, row[bestB], row[B0]), "")

# ---- 18. the combined case: lower flux density + aluminum windings at distribution + non-material part of the price brought down (the author, 2026-12-12) -----------------------
cu_mid = sum(cu_price) / 2; al_mid = sum(al_price) / 2
al_ratio = inp("cost of an aluminum winding of the same resistance, against copper", m_ratio * al_mid / cu_mid, "times", "calc: aluminum needs %.2f of the copper mass for the same resistance (section 3) at its price per kilogram; the winding is larger in volume (not priced)" % m_ratio)
cu_share60 = inp("copper share of the 60 Hz unit's price", cu_steel * core_t_g * cu_mid / 1e3 / (sum(price_goes) / 2), "fraction", "calc: copper mass (0.45 of the core steel, 28 t) at the middle copper price over the middle 50 MVA price; applied at distribution sizes too (INFERRED)")
comb = {}
for sx in s_fix:
    for Bv in (B0, 1.0, 0.8):
        x = Bv / B0; cm = x ** -mexp
        pf, nf, lf = trade[(sx, Bv)]
        cu12 = cu_share60 * cu_scale * cm                                           # copper share of the 60 Hz price that the 12 Hz unit carries
        pf_d = pf - cu12 * (1.0 - al_ratio)                                       # aluminum windings at distribution sizes
        for (Lq, price) in ((loadings[0], 40.0), (loadings[1], 85.0)):
            ex_cu = ex_al = 0.0
            for nm, kva, what in SIZES:
                g = goes_unit(kva); n_ = cnt_of[(Lq, nm)]
                pfx = pf_d if kva <= 500.0 else pf
                p60 = 1.0 - cu_share60 * (1.0 - al_ratio) if kva <= 500.0 else 1.0     # a 60 Hz distribution unit with aluminum too
                loss_ = n_ * g[1] * (nf - 1.0) * 8.76 * price * 30 / 1e6 + n_ * g[2] * (lf - 1.0) * Lq ** 2 * 8.76 * price * 30 / 1e6
                ex_cu += n_ * g[0] * (pfx - 1.0) / 1e6 + loss_
                ex_al += n_ * g[0] * (pfx - p60) / 1e6 + loss_
            comb[(sx, Bv, Lq, price)] = (ex_cu, ex_al)
            put("18 combined case", "rest x%g, B %.1f T, %d%% loading, $%g/MWh" % (sx, Bv, Lq * 100, price), "extra cost of the 1,000 MW fleet over 30 years: aluminum 12 Hz against copper 60 Hz; against aluminum 60 Hz ($ million)", "%.0f; %.0f" % (ex_cu, ex_al), "")

# ---- 19. the 12 Hz solar and battery inverter (the author, 2026-12-12) ------------------------------------------------------------------------------------------------------------
si_cad = inp("5 kW hybrid solar inverter, retail", 3000.0, "CAD", "SOURCED: Sol-Ark 5K hybrid inverter, CAD 3,000 against a list of CAD 3,999 (cdnsolar.ca, read 2026-12-12)")
mppt_cad = inp("solar charge controller (DC to DC, MPPT 150/60)", 585.0, "CAD", "SOURCED: Victron SmartSolar MPPT 150/60, about CAD 585 (Amazon.ca, read 2026-12-12); a unit for a 380 V bus would cost more, so 1.0 to 2.0 times is tried")
si_kw = inp("size of a household solar system", 6.0, "kW", "INFERRED: typical residential systems are 5-8 kW")
installs = inp("households with solar, by system", {"America": 6.0e6, "Germany": 4.8e6, "Japan": 3.0e6, "Hong Kong": 1.0e4, "Zambia": 1.0e4}, "households", "America SOURCED (SEIA, '6 Million Solar Installations'); Germany SOURCED (Destatis, 4.8 million PV systems at the end of 2025, includes some non-household); Japan, Hong Kong and Zambia INFERRED, no count found")
cap_share = inp("DC-link capacitor share of an inverter's price", 0.15, "fraction", "INFERRED: the single-phase ripple energy is P over 2 pi f, so a 12 Hz inverter needs 5 times the capacitance; capacitors about 15 percent of the price of a household inverter")
mag_share = inp("filter inductor and magnetics share of an inverter's price", 0.10, "fraction", "INFERRED: output filter inductance scales as 1 over frequency, 5 times larger; about 10 percent of the price")
pf12 = (1.0, 1 + cap_share * 4.0, 1 + (cap_share + mag_share) * 4.0)
inp("price of a 12 Hz output inverter against a 60 Hz one (low, middle, high)", pf12, "times", "INFERRED: low no premium; middle capacitance only (1 + 4 x capacitor share); high capacitance and magnetics (1 + 4 x both shares)")
share_per_cpd = inp("homes behind one compound rectifier bus", 20, "homes", "book Part II")
coinc = inp("coincident solar export of a bus's homes", 0.5, "fraction", "INFERRED")
inv_kw_usd = si_cad * cad_usd / 5.0
mppt_usd = mppt_cad * cad_usd
sol = {}
for (name, *_r) in SYSTEMS:
    n_ = installs[name]
    base = n_ * si_kw * inv_kw_usd / 1e6
    row = {"base": base}
    for i_, pf_ in enumerate(pf12):
        row[("direct", i_)] = base * (pf_ - 1.0)
    for i_, m_ in enumerate((1.0, 2.0)):
        saved = n_ * (si_kw * inv_kw_usd - m_ * mppt_usd) / 1e6
        bus = n_ / share_per_cpd * si_kw * share_per_cpd * coinc * inv_kw_usd * pf12[1] / 1e6
        row[("dcbus", i_)] = bus - saved
    sol[name] = row
    put("19 solar inverter %s" % name, "installed base", "60 Hz inverters, $ million (the same units are needed at 12 Hz)", "%.0f" % base, "")
    put("19 solar inverter %s" % name, "direct 12 Hz AC edge", "extra cost of the 12 Hz output ($ million) at the low, middle, high premium", "; ".join("%.0f" % row[("direct", i_)] for i_ in range(3)), "")
    put("19 solar inverter %s" % name, "380 V DC bus", "extra cost against 60 Hz inverters ($ million; negative saves), controller 1.0 and 2.0 times the sourced one", "; ".join("%.0f" % row[("dcbus", i_)] for i_ in range(2)), "")

# ---- 20. parity with everything counted: resilience, transport and the generous design together (the author, 2026-12-12) ------------------------------------------------------
def fleet_gen(Lq, price):
    """the generous fleet: bottom-up price with the non-material part equal to 60 Hz's, 0.8 T, aluminum windings at distribution; per 1,000 MW over 30 years, against copper 60 Hz"""
    sx, Bv = s_fix[0], 0.8
    x = Bv / B0; cm = x ** -mexp; pf, nf, lf = trade[(sx, Bv)]
    cu12 = cu_share60 * cu_scale * cm; pf_d = pf - cu12 * (1.0 - al_ratio); ex = 0.0
    for nm, kva, what in SIZES:
        g = goes_unit(kva); n_ = cnt_of[(Lq, nm)]; pfx = pf_d if kva <= 500.0 else pf
        ex += n_ * g[0] * (pfx - 1.0) / 1e6 + n_ * g[1] * (nf - 1.0) * 8.76 * price * 30 / 1e6 + n_ * g[2] * (lf - 1.0) * Lq ** 2 * 8.76 * price * 30 / 1e6
    return ex
allin = {}
for (name, peak, f_old, f_new, (pr_lo, pr_hi), hh, urban, cors, ties, how) in SYSTEMS:
    sc = peak / 1000.0; so = sys_out[(name, 30, "low")]
    fl = fleet_gen(loadings[0], pr_lo) * sc
    trn = min(tr_out[(name, "low", r_)] for r_ in rate_r)
    oth = so["total"][0] - so["fleet"][0] - so["edge"]                            # corridors, dense areas, ties as modelled
    gross = fl + trn + oth
    wait30 = 30.0 * (zall[name][1][2] - zall[name][2][2])                       # ordinary-year transformer wait, imported with spares against built locally, a certain saving
    ev_g = se[name][2][1][1]; ev_b = res_out[(name, "blockade (everything)", 5.0)]["benefit_n"]; ev_c = res_out[(name, "silicon embargo (chips only)", 5.0)]["benefit_n"]
    net = gross - wait30
    be = lambda b: ("%.1f %%" % (100 * net / (30 * b))) if net > 0 and b > 0 else ("none needed" if net <= 0 else "never")
    allin[name] = (fl, trn, oth, gross, wait30, net, ev_c, ev_g, ev_b, be(ev_c), be(ev_g), be(ev_b))
    put("20 parity, everything counted", name, "generous fleet; transport at the lowest rate; corridors, dense areas and ties; gross extra; ordinary-year wait saving over 30 years; net ($ million)", "%.0f; %.0f; %.0f; %.0f; %.0f; %.0f" % allin[name][:6], "")
    put("20 parity, everything counted", name, "break-even yearly probability of a 5-year event: chips only; GOES embargo; blockade", "%s; %s; %s" % allin[name][9:], "")

# ---- 21. data centers: rapid expansion of the grid, the value of the transformer wait avoided (the author, 2026-12-12) ------------------------------------------------------------------
dc_gw = inp("new data-center load to connect, America", (4.0, 8.0, 12.0), "GW a year", "INFERRED from memory of the LBNL 2024 report: data centers 176 TWh in 2023 and 325-580 TWh by 2028, which is 17-46 GW more average load in five years, so 3-9 GW a year on average, more at peak; 4, 8 and 12 taken. Not re-read; to be sourced")
dc_val = inp("value of one megawatt of data-center capacity energized a year earlier", (1.0, 2.0, 5.0), "$ million per MW-year", "INFERRED: wholesale colocation about $120-180 per kW-month, which is $1.4-2.2 million per MW-year; AI compute is worth several times that; 1, 2 and 5 taken. No source read")
dc_tier = inp("transformers a data-center connection waits for", "50 MVA substation; 500 MVA transmission", "tiers", "a campus of 50-300 MW takes a substation transformer of 50 MVA class; the larger ones need 500 MVA units as well (INFERRED)")
dc_avoid = ((wait_base[1] - wait_loc[1]) / 12.0, (wait_base[0] - wait_loc[0]) / 12.0)   # years of wait avoided at each tier
def tier_extra(Lq, price, generous):
    """extra cost of the two high-voltage tiers per 1,000 MW over 30 years ($ million)"""
    ex = 0.0
    sx, Bv = s_fix[0], 0.8
    if generous:
        x = Bv / B0; cm = x ** -mexp; pf, nf, lf = trade[(sx, Bv)]
    for nm, kva, what in SIZES:
        if kva < 50e3: continue
        if generous:
            g = goes_unit(kva); n_ = cnt_of[(Lq, nm)]
            ex += n_ * g[0] * (pf - 1.0) / 1e6 + n_ * g[1] * (nf - 1.0) * 8.76 * price * 30 / 1e6 + n_ * g[2] * (lf - 1.0) * Lq ** 2 * 8.76 * price * 30 / 1e6
        else:
            v_ = par[(Lq, "low" if price == 40.0 else "high", 30)][nm]; ex += v_[0] + v_[1] + v_[2]
    return ex
dcx = {}
for gen_ in (False, True):
    for ti, tname in enumerate(("50 MVA", "500 MVA")):
        ex_gw = tier_extra(loadings[0], 40.0, gen_)
        for v_ in dc_val:
            for g_ in dc_gw:
                ben = g_ * 1000.0 * dc_avoid[ti] * v_                             # $ million for one year's additions
                cost = ex_gw * g_
                dcx[(gen_, ti, v_, g_)] = (cost, ben)
        put("21 data centers", "%s tier, %s prices" % (tname, "generous" if gen_ else "book"), "avoided wait (years); extra cost of the high-voltage tiers per GW ($ million)", "%.2f; %.1f" % (dc_avoid[ti], ex_gw), "")

dc_capex = inp("capital cost of a data center, all in, per MW of IT load", (8.0, 10.0, 12.0), "$ million per MW", "INFERRED from memory: industry builds quoted at $8-12 million per MW (shell, power, cooling), about $10 billion a gigawatt, before the computing equipment; no source read")
def tier60(Lq, price):
    """cost of the 60 Hz transformers at the two high-voltage tiers per 1,000 MW over 30 years ($ million): purchase, no-load loss, load loss"""
    pu = nl = ll = 0.0
    for nm, kva, what in SIZES:
        if kva < 50e3: continue
        g = goes_unit(kva); n_ = cnt_of[(Lq, nm)]
        pu += n_ * g[0] / 1e6; nl += n_ * g[1] * 8.76 * price * 30 / 1e6; ll += n_ * g[2] * Lq ** 2 * 8.76 * price * 30 / 1e6
    return pu, nl, ll
t60 = tier60(loadings[0], 40.0); t60s = sum(t60)
put("21 data centers", "60 Hz transformers, the two high-voltage tiers, per GW", "purchase; no-load loss; load loss over 30 years; total ($ million)", "%.0f; %.0f; %.0f; %.0f" % (t60 + (t60s,)), "")

# ---- 11. wargame: attacks on a 2,000 MW corridor, HVDC against 12.5 Hz AC; the aim is to note where 12 Hz wins, not to solve the attacks -------------------------------
wg_L = inp("wargame corridor length", 1000.0, "km", "the model's middle corridor (section 8)")
wg_pole = inp("share of an HVDC bipole's flow lost when one pole or one converter transformer is hit", 0.5, "fraction", "INFERRED: a bipole runs on one pole at half power (monopole return); no source")
wg_trf_lead = inp("replacement time, HVDC converter transformer or valve hall, imported", (18.0, 36.0), "months", "INFERRED from the 24-48 month queue for large power transformers (DOE 2024) and the custom design of converter transformers; valves add silicon; no direct source")
wg_tower = inp("replacement time, one AC tower or one span", (0.25, 1.0), "months", "INFERRED: a lattice tower is steel angle and bolts; utility emergency restoration towers are used in days (from memory); no source")
wg_half = inp("delivery below which the corridor counts as cut", 0.5, "fraction of 2,000 MW", "INFERRED")
wg_si_lead = si_factor * wait_base[0]
b12 = best[(wg_L, 12.5)]; n12, per12 = b12[2], b12[3]
hits_ac = n12 - math.ceil(wg_half * cor_P / per12) + 1
put("11 wargame", "12.5 Hz AC corridor, %g km" % wg_L, "circuits; MW per circuit; one circuit hit loses (share of the corridor); circuit hits to drop below half", "%d; %.0f; %.0f %%; %d" % (n12, per12, 100 * per12 / cor_P, hits_ac), "")
put("11 wargame", "HVDC bipole", "converter-station hits to cut it; pole hits to cut it; one hit loses", "1; 2; %.0f %% (pole) or 100 %% (station)" % (100 * wg_pole), "")
put("11 wargame", "restoration", "HVDC converter transformer (months); AC tower or span (months); converter valves and controls, silicon (months)", "%.0f-%.0f; %.2f-%.1f; %.0f" % (wg_trf_lead + wg_tower + (wg_si_lead,)), "")

# ---- the appendix of the book (worked calculations, generated) ------------------------------------------------------------------
def appendix():
    L = []
    L += ["# {{c:id02040}} — Calculations: Showing the Work", "",
          "## {{s:id02041}} — How to Read This Appendix", "",
          "Every calculated figure in this volume comes from one script, `calc/model.py`, which keeps each input with its source and regenerates these pages. An input marked ASSUMPTION is ours and awaits a source; the others come from the chapters or from a named outside source. Change an input and every result follows.", ""]
    L += ["## {{s:id02042}} — Core Loss per Kilogram", "",
          "Total core loss is the hysteresis loss plus the classical eddy-current loss, *P*_e = π²*f*²*B*²*d*² / (6ρ*D*), with frequency *f*, peak flux *B*, sheet thickness *d*, resistivity ρ and density *D*. At 12 Hz and 1.4 T:", "",
          "| Sheet | Eddy loss (W/kg) | Hysteresis (W/kg) | Total (W/kg) |", "|:---|:---|:---|:---|"]
    for name, (lo, hi) in core.items():
        h = hyst_IF if name.startswith("IF") else hyst_NO
        e = lo - h[0]
        L.append("| %s | %.3f | %.2f-%.2f | %.2f-%.2f |" % (name, e, h[0], h[1], lo, hi))
    L += ["", "The 0.27 mm grain-oriented sheet of a 60 Hz unit loses %.2f W/kg at 1.7 T (Part IV). Against it the eddy term falls with the square of the frequency: %.0f times from 50 Hz to 12.5 Hz and %.0f times from 60 Hz to 12 Hz." % (goes_wkg, (50/12.5)**2, (60/12)**2), ""]
    L += ["## {{s:id02043}} — One 50 MVA Unit over Thirty Years", "",
          "No-load loss is core mass times loss per kilogram (the book's Part IV table gives 25 kW for the GOES unit and 78 kW for the IF-sheet unit; the other two are scaled from them by loss per kilogram and core mass). Full-load loss adds %d kW (GOES) or %d kW (12 Hz) of winding loss. Losses over %d years use the energy prices and loadings below; the winding loss goes as the square of the loading." % (ll_goes, ll_if, years), "",
          "| Unit | No-load (kW) | Full-load (kW) | Efficiency | Price ($ million) |", "|:---|:---|:---|:---|:---|"]
    for n, (t_, w_, ll, pr) in units.items():
        L.append("| %s | %.0f | %.0f | %.2f %% | %.2f-%.2f |" % (n, nl[n], nl[n] + ll, 100 * 50000.0 / (50000.0 + nl[n] + ll), pr[0], pr[1]))
    for yrs in periods:
        L += ["", "Total cost over %d years (price at the middle of its range, plus the cost of the losses, undiscounted), and its difference from the GOES unit at 60 Hz, in $ million:" % yrs, "",
              "| Energy price, loading | " + " | ".join(units) + " |", "|:---|" + ":---|" * len(units)]
        for price in eprice:
            for load in loadings:
                cells = ["%.1f (%+.1f)" % (tot_, d_) for (y_, p_, l_, n_, tot_, d_) in cmp_rows if y_ == yrs and p_ == price and l_ == load]
                L.append("| $%g/MWh, %d%% | " % (price, load * 100) + " | ".join(cells) + " |")
    L += [""]
    L += ["## {{s:id02044}} — Conductor: Copper, Aluminum and Voltage", "",
          "For a given power *P* carried a length *l* at a loss fraction *f*, the conductor mass is *M* = *n*ρ*D**l*²*P* / (*f**V*²cos²φ), with *n* conductors, so it falls as the square of the voltage. Aluminum for the same resistance has %.2f times the area and %.2f times the mass of copper, and %.2f to %.2f times its metal cost. A feeder of %g kW over %g m at %g %% loss needs:" % (rho_al/rho_cu, m_ratio, m_ratio*al_price[0]/cu_price[1], m_ratio*al_price[1]/cu_price[0], feeder_P/1e3, feeder_L, feeder_f*100), "",
          "| Supply | Copper | Aluminum |", "|:---|:---|:---|"]
    for case, n, V, pf in (("400 V three-phase", 3, 400.0, .95), ("575 V three-phase", 3, 575.0, .95), ("240 V split-phase", 2, 240.0, 1.0)):
        mc = mass(n, V, feeder_L, feeder_P, feeder_f, pf, rho_cu, d_cu); ma = mass(n, V, feeder_L, feeder_P, feeder_f, pf, rho_al, d_al)
        L.append("| %s | %.0f kg, $%.0f-%.0f | %.0f kg, $%.0f-%.0f |" % (case, mc, mc*cu_price[0], mc*cu_price[1], ma, ma*al_price[0], ma*al_price[1]))
    L += [""]
    L += ["## {{s:id02045}} — Transmission Limits", "",
          "The steady-state stability limit of a line is *P* = *V*² / *X*, with reactance *X* = 2π*fLl*; the Ferranti rise at the open end goes as *f*² (anchored on 16.1 %% at 50 Hz for the line below); the critical length of a cable goes as 1/*f* (anchored on 83 km at 50 Hz). For a %g km, %g kV line with %g mH/km:" % (line_L, line_V/1e3, line_Lh*1e3), "",
          "| Frequency | Stability limit (MW) | Ferranti rise | Cable critical length |", "|:---|:---|:---|:---|"]
    for fr in (50.0, 12.5, 60.0, 12.0, 16.7):
        L.append("| %g Hz | %.0f | %.2f %% | %.0f km |" % (fr, (line_V ** 2 / (2 * math.pi * fr * line_Lh * line_L)) / 1e6, 16.1 * (fr / 50.0) ** 2, 83.0 * 50.0 / fr))
    L += [""]
    L += ["## {{s:id02046}} — Pole Transformers against the Compound Transformer", "",
          "For twenty North American homes the 60 Hz design uses four 25 kVA pole transformers and the 12 Hz design one 100 kVA compound transformer with a rectifier. Retail prices of one unit, from the same seller, give the price of one 100 kVA unit against four 25 kVA units; the 12 Hz unit is priced at the 60 Hz unit times the 50 MVA price ratio of %.2f, plus the rectifier." % price_ratio, "",
          "| Item | Value |", "|:---|:---|"]
    for sec, case, q, v, u in rows:
        if sec.startswith("6"): L.append("| %s: %s | %s %s |" % (case, q, v, u))
    L += [""]
    L += ["## {{s:id02047}} — A Whole System: Every Transformer per 1,000 MW of Peak Load", "",
          "A system is the sum of its transformers, so this section counts them. For %g MW of peak load every megawatt crosses one transmission transformer (500 MVA), one substation transformer (50 MVA) and one distribution transformer (500 kVA, 100 kVA or 25 kVA, split by the shares in the inputs). The number of units of a size is the peak load through that size, divided by the power factor and the loading, divided by the size. The price, no-load loss and load loss of a 60 Hz GOES unit of each size lie on a power law through two sourced points (a 100 kVA retail unit and the 50 MVA unit of the first section); each 12 Hz option multiplies them by its factors from the first section. Totals are $ million, undiscounted, with the difference from the 60 Hz GOES system in brackets." % peak_MW, ""]
    for Lq in loadings:
        L += ["Loading %d %%:" % (Lq * 100), "", "| Size | Units | GOES 60 Hz unit price ($) | no-load per unit (kW) |", "|:---|:---|:---|:---|"]
        for sec, case, q, v, u in rows:
            if sec == "7 system" and case.startswith("peak %g MW, %d%% loading:" % (peak_MW, Lq * 100)) and "(" in case and q.startswith("units"):
                L.append("| %s | %s |" % (case.split(": ", 1)[1], " | ".join(x.strip() for x in v.split(",")[:3]).replace("$", "$")))
        L += [""]
    for yrs in periods:
        L += ["System total over %d years, $ million:" % yrs, "", "| Energy price, loading | " + " | ".join(units) + " |", "|:---|" + ":---|" * len(units)]
        for price in eprice:
            for Lq in loadings:
                base = [r for r in sys_rows if r[0] == Lq and r[1] == yrs and r[2] == price and r[3] == "GOES 60 Hz"][0][5]
                cells = ["%.0f (%+.0f)" % (r[5], r[5] - base) for n in units for r in sys_rows if r[0] == Lq and r[1] == yrs and r[2] == price and r[3] == n]
                L.append("| $%g/MWh, %d%% | " % (price, Lq * 100) + " | ".join(cells) + " |")
        L += [""]
    L += ["The same system with maintenance and a spares inventory added (their inputs are assumptions, marked in the inputs). Maintenance is %.1f %% of the purchase price a year; spares are held as a share of the purchase price (60 Hz units of 50 MVA and above %.0f %%, 12 Hz and 16.7 Hz units of 50 MVA and above %.0f %%, the three single-phase tanks plus one spare of the book, distribution units %.0f %%). Totals in $ million, undiscounted, difference from the 60 Hz GOES system in brackets:" % (100 * om, 100 * sp_hv60, 100 * sp_hv12, 100 * sp_small), ""]
    for yrs in periods:
        L += ["System total with maintenance and spares over %d years:" % yrs, "", "| Energy price, loading | " + " | ".join(units) + " |", "|:---|" + ":---|" * len(units)]
        for price in eprice:
            for Lq in loadings:
                vals = {}
                for n in units:
                    r = [r for r in sys_rows if r[0] == Lq and r[1] == yrs and r[2] == price and r[3] == n][0]
                    m, s = fleet_extra(Lq, n, yrs)
                    vals[n] = r[5] + m + s
                base = vals["GOES 60 Hz"]
                L.append("| $%g/MWh, %d%% | " % (price, Lq * 100) + " | ".join("%.0f (%+.0f)" % (vals[n], vals[n] - base) for n in units) + " |")
        L += [""]
    L += ["## {{s:id02048}} — A Transmission Corridor: Circuits, Reactors and Terminal Transformers", "",
          "A %g MW corridor, with one circuit in reserve, is built for each frequency. The number of circuits is the transfer divided by the power one circuit carries, the smaller of the thermal limit and the stability limit at the angle limit (*V*² / *X*, sin of the angle, with *X* = 2π*fLl*). The open-end voltage rise is 1/cos(*βl*) − 1 with *β* = 2π*f*/*c*, and shunt reactors are sized to hold it to the limit in the inputs. Line and reactor prices are MISO's. The first number is the cost of the lines and reactors in $ million, the second the saving against the line at the grid's present frequency (50 Hz for 12.5 and 16.7 Hz, 60 Hz for 12 Hz)." % cor_P, "",
          "| Length | Frequency | MW per circuit | Circuits | Reactor share of charging | Lines and reactors ($ million) | Saving ($ million) |", "|:---|:---|:---|:---|:---|:---|:---|"]
    for Lc in cor_len:
        for fr in (50.0, 60.0, 12.5, 12.0, 16.7):
            per, n, rise, kc, Q, react, lines = cor_rows[(Lc, fr)]
            sv = ""
            if fr in (12.5, 12.0, 16.7):
                b = cor_rows[(Lc, 50.0 if fr != 12.0 else 60.0)]
                sv = "%.0f-%.0f" % (b[6][0] + b[5] - lines[0] - react, b[6][1] + b[5] - lines[1] - react)
            L.append("| %g km | %g Hz | %.0f | %d | %.0f %% | %.0f-%.0f | %s |" % (Lc, fr, per, n, 100 * kc, lines[0] + react, lines[1] + react, sv))
    L += [""]
    L += ["## {{s:id02049}} — The Corridor with Series Compensation and with HVDC", "",
          "The AC line of each frequency is built with the series compensation that makes it cheapest, up to the largest the inputs allow. The series capacitor is sized to carry the circuit's rating: *P*² *X*c / *V*². HVDC is a ±500 kV bipole of %g MW, with a line-commutated converter at each end, from MISO's prices; it is the same at any frequency, and is shown with one bipole and with two (full N-1). All costs are lines, reactors, capacitors and converters in $ million." % cor_P, "",
          "| Length | AC at | Compensation | Circuits | MW per circuit | AC cost | HVDC, one bipole | HVDC, two bipoles |", "|:---|:---|:---|:---|:---|:---|:---|:---|"]
    for Lc in cor_len:
        h1, h2 = best[(Lc, "HVDC1")], best[(Lc, "HVDC2")]
        for fr in (50.0, 60.0, 12.5, 12.0, 16.7):
            b = best[(Lc, fr)]
            L.append("| %g km | %g Hz | %.0f %% | %d | %.0f | %.0f-%.0f | %.0f-%.0f | %.0f-%.0f |" % (Lc, fr, 100 * b[6], b[2], b[3], b[1][0], b[1][1], h1[0], h1[1], h2[0], h2[1]))
    L += [""]
    L += ["The corridor as a total cost of ownership, in two versions: version 1 is capital cost plus the cost of HVDC converter losses (every input sourced); version 2 adds maintenance (%.1f %% of capital cost a year) and spares (%.0f %% of the price of converters, reactors and capacitors), whose inputs are assumptions. Mid-range of the cost ranges, $ million; energy price and loading are the two extremes of the inputs. AC line losses are not included on either side." % (100 * om, 100 * sp_eq), "",
          "| Length | Years | Energy price, loading | AC 50 Hz, v1 | AC 12.5 Hz, v1 | HVDC one bipole, v1 | AC 50 Hz, v2 | AC 12.5 Hz, v2 | HVDC one bipole, v2 |", "|:---|:---|:---|:---|:---|:---|:---|:---|:---|"]
    for Lc in cor_len:
        for yrs in periods:
            for price, Lq in ((eprice[0], loadings[0]), (eprice[1], loadings[1])):
                a50, a12, hv = best[(Lc, 50.0)], best[(Lc, 12.5)], best[(Lc, "HVDC1")]
                hl = sum(hvdc_tco[(yrs, price, Lq)]) / 2
                v1 = (sum(a50[1]) / 2, sum(a12[1]) / 2, sum(hv) / 2 + hl)
                conv = 2 * hvdc_conv / 1e6
                v2 = (v1[0] + om * sum(a50[1]) / 2 * yrs + sp_eq * a50[7], v1[1] + om * sum(a12[1]) / 2 * yrs + sp_eq * a12[7], v1[2] + om * sum(hv) / 2 * yrs + sp_eq * conv)
                L.append("| %g km | %d | $%g/MWh, %d%% | %.0f | %.0f | %.0f | %.0f | %.0f | %.0f |" % ((Lc, yrs, price, Lq * 100) + v1 + v2))
    L += [""]
    L += ["The converter losses of the HVDC link are a running cost the capital figures leave out: 0.5 to 1 % of the rated power at each of the two stations. Cost of the losses of one bipole, $ million:", "",
          "| Years | Energy price, loading | Converter losses |", "|:---|:---|:---|"]
    for (yrs, price, Lq), e in sorted(hvdc_tco.items()):
        L.append("| %d | $%g/MWh, %d%% | %.0f-%.0f |" % (yrs, price, Lq * 100, e[0], e[1]))
    L += [""]
    L += ["## {{s:id02050}} — Five Whole Systems", "",
          "Each system is rebuilt for 12 or 12.5 Hz and compared with itself at its present frequency. The figure for each cost block is the difference, in $ million, over the period shown, undiscounted: positive means the 12 Hz system costs more. The blocks are the transformer fleet (section 7 scaled to the peak load), the long corridors (each built as the cheaper of AC and HVDC, section 8b; the corridor cost scales linearly with the power carried), the extra vault cost of the bigger transformers in dense areas (DOE vault costs), the converters at ties with neighbouring grids, and the customer edge (rectifier and inverter sub-panel per household). Version 1 has sourced inputs only in the cost of losses; version 2 adds maintenance and spares. How each input was obtained, sourced or inferred, is recorded in the inputs list of the generated results.", "",
          "| System | Years | Case | Fleet | Corridors | Dense areas | Ties | Customer edge | Total v1 | Total v2 |", "|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        for yrs in periods:
            for tag in ("low", "high"):
                o = sys_out[(name, yrs, tag)]
                L.append("| %s | %d | $%g/MWh, %d%% | %.0f | %.0f | %.0f | %.0f | %.0f | %.0f | %.0f |" % (name, yrs, o["price"], o["load"] * 100, o["fleet"][0], o["corr"][0], o["dense"], o["ties"][0], o["edge"], o["total"][0], o["total"][1]))
    L += [""]
    L += ["Scenario B: the same systems with a 12 Hz distribution unit (500 kVA and smaller) priced at %.1f times its 60 Hz unit, the ratio the book's own 500 kVA figures give (the other sizes keep the 50 MVA ratio; losses unchanged). Differences in $ million; fleet and totals:" % small_pf, "",
          "| System | Years | Case | Fleet, A | Fleet, B | Total v1, B | Total v2, B |", "|:---|:---|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        for yrs in periods:
            for tag in ("low", "high"):
                o = sys_out[(name, yrs, tag)]
                L.append("| %s | %d | $%g/MWh, %d%% | %.0f | %.0f | %.0f | %.0f |" % (name, yrs, o["price"], o["load"] * 100, o["fleet"][0], o["fleetB"][0], o["totalB"][0], o["totalB"][1]))
    L += [""]
    L += ["The customer edge in the whole-system totals. The main case is turnover with no premium (0 times): legacy appliances are replaced in the ordinary course by ones that run on 380 V DC, at no extra price, and the present grid pays nothing at its edge either. The other rows charge a premium for the replacement, equal to %s times the sub-panel the first design used (midpoint $%.0f; the premium is not sourced, so the multiples show how much it matters); 1 time is the cost of the inverter sub-panel. The 12 Hz edge has no silicon in any of these, so the embargo tables do not change between them. Differences from the present-frequency system, $ million:" % (", ".join("%g" % m_ for m_ in edge_mults), sum(inv_hh) / 2), "",
          "| System | Years | Case | Replacement | Total v1, A | Total v2, A | Total v1, B | Total v2, B |", "|:---|:---|:---|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        hh_ = [s_[5] for s_ in SYSTEMS if s_[0] == name][0]
        for yrs in periods:
            for tag in ("low", "high"):
                o = sys_out[(name, yrs, tag)]
                for mult in edge_mults:
                    d_ = hh_ * (mult - edge_main_mult) * sum(inv_hh) / 2 / 1e6
                    L.append("| %s | %d | $%g/MWh, %d%% | %gx | %.0f | %.0f | %.0f | %.0f |" % (name, yrs, o["price"], o["load"] * 100, mult, o["total"][0] + d_, o["total"][1] + d_, o["totalB"][0] + d_, o["totalB"][1] + d_))
    L += [""]
    L += ["", "The silicon-free alternative for the legacy appliances: a DC motor-generator set per household, a 3 kW permanent-magnet DC motor on the 380 V bus (through a series resistor and starter) driving a single-phase alternator. Capital $%.0f (alternator $%.0f sourced at retail, motor inferred, plus %g %% for base and starter) against the $%.0f sub-panel; it passes %g kWh a year at %g %% efficiency, so each household pays the energy lost, and brushes cost $%g every %g years. It has no silicon, so there is no exposure in an embargo. Difference from the present-frequency system, $ million, total v1 (capital and energy lost) and v2 (with brush service), scenario A; the share column is the households that need one:" % (mg_cap, mg_alt, 100 * mg_extra, sum(inv_hh) / 2, mg_kwh, 100 * mg_eff, mg_brush[0], mg_brush[1]), "",
          "| System | Years | Case | Share | Total v1, A | Total v2, A |", "|:---|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        hh_ = [s_[5] for s_ in SYSTEMS if s_[0] == name][0]
        for yrs in periods:
            for tag in ("low", "high"):
                o = sys_out[(name, yrs, tag)]
                for sh_ in mg_share:
                    loss_ = mg_kwh * (1 / mg_eff - 1) * o["price"] / 1000.0 * yrs
                    brush_ = mg_brush[0] * yrs / mg_brush[1]
                    d1 = sh_ * hh_ * (mg_cap + loss_ - edge_main_mult * sum(inv_hh) / 2) / 1e6
                    d2 = d1 + sh_ * hh_ * brush_ / 1e6
                    L.append("| %s | %d | $%g/MWh, %d%% | %g | %.0f | %.0f |" % (name, yrs, o["price"], o["load"] * 100, sh_, o["total"][0] + d1, o["total"][1] + d2))
    L += [""]
    L += ["", "The embargo table for each edge design. The present 60 Hz grid has no sub-panel and no edge cost, because nothing changes at its customers. The 12 Hz design changes the supply, so its legacy appliances need a provision, a transition cost that turnover reduces to nothing over time (design 0, no premium) and that new-build areas do not pay at all. Each design is shown with its extra cost over the present grid (total v1, scenario A, 30 years, low case, $ million), the saving of 12 Hz in a 5-year embargo, and the yearly probability of an event at which that saving repays the extra cost:", "",
          "| System | Edge design | Extra cost | Chips only, saving | break-even | Blockade, saving | break-even |", "|:---|:---|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        hh_ = [s_[5] for s_ in SYSTEMS if s_[0] == name][0]; o = sys_out[(name, 30, "low")]
        rc, rb = res_out[(name, "silicon embargo (chips only)", 5.0)], res_out[(name, "blockade (everything)", 5.0)]
        designs = [("inverter sub-panel in every home (the first design)", hh_ * (1.0 - edge_main_mult) * sum(inv_hh) / 2 / 1e6, rc["benefit_sp"], rb["benefit_sp"])]
        for m_ in edge_mults:
            designs.append(("passive-only, %gx the sub-panel%s" % (m_, ", turnover with no premium" if m_ == 0 else ""), hh_ * (m_ - edge_main_mult) * sum(inv_hh) / 2 / 1e6, rc["benefit"], rb["benefit"]))
        for sh_ in mg_share:
            loss_ = mg_kwh * (1 / mg_eff - 1) * o["price"] / 1000.0 * 30
            designs.append(("DC motor-generator set, %d %% of households" % round(100 * sh_), sh_ * hh_ * (mg_cap + loss_ - edge_main_mult * sum(inv_hh) / 2) / 1e6, rc["benefit"], rb["benefit"]))
        for (lab, dlt, bc, bb) in designs:
            ex = o["total"][0] + dlt
            f_ = lambda b: ("%.1f %%" % (100 * ex / (30 * b))) if b > 0 and ex > 0 else ("never" if ex > 0 else "no extra cost")
            L.append("| %s | %s | %.0f | %.0f | %s | %.0f | %s |" % (name, lab, ex, bc, f_(bc), bb, f_(bb)))
    L += [""]
    L += ["", "Transport and installation of the large units. The totals above price what a transformer costs to buy and to run; they do not carry the cost of moving it to its site. The DOE puts logistics and transport at 3 to 20 percent of the price of a large power transformer, and a one-piece unit needs heavy haulers, route studies, permits and often special rail cars. The 12 Hz units weigh %.2f times as much, so shipped at the same rate per tonne they cost %.2f times as much to move; the book's modular design ships ordinary flatbed loads, which should cost less per tonne, by an amount that is not sourced, so three rates are shown (%s of the heavy-haul rate per tonne). Site assembly of the modules is added at %g %% of the 12 Hz price. The 500 MVA and 50 MVA tiers are the only ones counted; distribution units go by ordinary truck in both grids. Extra cost of the 12 Hz system over the present one from this item alone, $ million, low and high DOE share, added to the totals above:" % (w_ratio, w_ratio, ", ".join("%g" % x for x in rate_r), 100 * asm_share), "",
          "| System | DOE share | " + " | ".join("12 Hz freight at %g of heavy-haul rate" % x for x in rate_r) + " |", "|:---|:---|" + ":---|" * len(rate_r)]
    for (name, *_r) in SYSTEMS:
        for k in ("low", "high"):
            L.append("| %s | %s | %s |" % (name, k, " | ".join("%.0f" % tr_out[(name, k, x)] for x in rate_r)))
    L += [""]
    L += ["", "12 Hz AC straight to the house, with no compound rectifier and no DC bus. The rectifier ($%.0f a home) goes, and so does the DC bus that lets solar and batteries connect without inverters (not priced). What comes in its place is a cost the DC bus avoided: appliances that cannot run on 12 Hz (motors, switching supplies without enough hold-up capacitance, lighting that flickers, small linear transformers) have no mass-market 12 Hz version, so the replacement carries a premium, and a share of a household's appliances needs it at a set cost of $%.0f (the book's own 15 %% to 40 %% of Part V). If households make their own 12 Hz adjustments and adaptations at no cost to the system (0 %%, the author's assumption, the same one the DC bus makes at turnover), the saving is the rectifier alone; the cost moves to the households and is not counted as a system cost. Extra cost over the main case, total v1, $ million, scenario A, any period (a one-off cost; negative is a saving):" % (sum(rect_hh) / 2, set_cost), "",
          "| System | " + " | ".join("%g %% of appliances replaced" % (100 * x) for x in nontol) + " |", "|:---|" + ":---|" * len(nontol)]
    for (name, *_r) in SYSTEMS:
        L.append("| %s | %s |" % (name, " | ".join("%.0f" % dir_out[(name, k_)] for k_ in range(len(nontol)))))
    L += [""]
    L += ["## {{s:id02054}} — What Would Parity Take?", "",
          "The question: is there a setting of the model at which the 12 Hz transformer fleet costs no more than the 60 Hz fleet, before any value is put on resilience or access. Per 1,000 MW of peak, 30 and 60 years, IF 12 Hz against grain-oriented 60 Hz, scenario A, in $ million: the extra purchase price, the extra no-load loss, and the extra load loss, and the price factor the whole fleet would need (held with its losses as modelled) to equal the 60 Hz fleet. A factor below 1 means that even a free-of-charge premium is not enough: the 12 Hz unit would have to be cheaper than the 60 Hz one to repay its extra losses.", "",
          "| Loading | Price | Years | Extra purchase | Extra no-load loss | Extra load loss | Price factor needed (now %.2f) |" % opt_f["IF 12 Hz"][0], "|:---|:---|:---|:---|:---|:---|:---|"]
    for Lq in loadings:
        for (price, tagp) in ((40.0, "low"), (85.0, "high")):
            for yrs in periods:
                tt = par[(Lq, tagp, yrs)]; tot = [sum(v[i] for v in tt.values()) for i in range(4)]
                L.append("| %d %% | $%g/MWh | %d | %.0f | %.0f | %.0f | %.2f |" % (Lq * 100, price, yrs, tot[0], tot[1], tot[2], 1.0 - (tot[1] + tot[2]) / tot[3]))
    L += ["", "Where the extra cost sits, by size of unit (50 %% loading, $40/MWh, 30 years, per 1,000 MW, $ million): purchase / no-load loss / load loss.", "",
          "| Unit | Purchase | No-load loss | Load loss |", "|:---|:---|:---|:---|"]
    tt = par[(loadings[0], "low", 30)]
    for nm, kva, what in SIZES:
        L.append("| %s | %.0f | %.0f | %.0f |" % (nm, tt[nm][0], tt[nm][1], tt[nm][2]))
    L += ["", "One setting that does move it: aluminum windings at distribution (the book prices a 12 Hz 500 kVA with aluminum at %.2f of the imported unit, and aluminum's resistivity makes the load loss %.2f times higher). Extra cost of the whole 1,000 MW fleet over 30 years, $ million, scenario C (aluminum 12 Hz at 500 kVA and smaller, against copper 60 Hz):" % (al12_price, al12_loss), "",
          "| Loading | Price | Scenario A | Scenario C |", "|:---|:---|:---|:---|"]
    for Lq in loadings:
        for (price, tagp) in ((40.0, "low"), (85.0, "high")):
            tA = par[(Lq, tagp, 30)]; a_ = sum(v[0] + v[1] + v[2] for v in tA.values())
            L.append("| %d %% | $%g/MWh | %.0f | %.0f |" % (Lq * 100, price, a_, parC[(Lq, tagp)]))
    L += [""]
    L += ["## {{s:id02055}} — Two Apples-to-Apples Comparisons", "",
          "The 12 Hz design is compared with two other systems, separately. First, with the present 60 Hz grid: both deliver electricity to the same customers, and each row counts the same blocks in both (transformer fleet, long corridors, ties, dense-area vaults, customer edge), with the present grid paying nothing at its edge or ties because nothing there changes for it. Second, with the proposed all-DC grid of Part III, which replaces every transformer with a solid-state transformer or converter (price per kVA from the book's 500 kVA figure and the MISO converter, efficiency per stage from the book's table, life 10 to 20 years, ties as silicon converters, no rectifier because DC arrives, customer edge the same turnover as the main case, corridors the same cheapest-of-AC-or-HVDC as the present grid). To keep the like-for-like, the transformers of the present and 12 Hz grids are replaced at the DOE's mean life of %g years, so a 60-year period carries one replacement of each; the book's claim of aging immunity for IF steel is not credited. Extra cost over the present 60 Hz system, $ million, version 1 / version 2, scenario A:" % trf_life, "",
          "| System | Years | Case | 12 Hz v1 | 12 Hz v2 | All-DC v1 | All-DC v2 | All-DC minus 12 Hz, v1 |", "|:---|:---|:---|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        for yrs in periods:
            for tag in ("low", "high"):
                a1, a2, d1_, d2_ = dcs[(name, yrs, tag)]; o = sys_out[(name, yrs, tag)]
                L.append("| %s | %d | $%g/MWh, %d%% | %.0f | %.0f | %.0f | %.0f | %.0f |" % (name, yrs, o["price"], o["load"] * 100, a1, a2, d1_, d2_, d1_ - a1))
    L += [""]
    L += ["## {{s:id02056}} — A Bottom-Up Price", "",
          "The book prices a 12 Hz 50 MVA unit at 2.41 times the 60 Hz unit. A bottom-up price shows how much of that the materials explain. The 60 Hz unit has %g t of grain-oriented core steel ($%g to $%g a tonne, the book's) and the 12 Hz unit %g t of IF steel ($%g to $%g a tonne): the two cores cost about the same, because the 12 Hz steel is almost four times the mass at about a fifth of the price. The windings and the tank do not net out: the copper mass grows with the core (%.2f times) and the tank, oil and structure with the 3/4 power of it (%.2f times). The rest of the price (labour, test, bushings, cooling, margin) is taken from the 60 Hz unit's price after its materials are subtracted, and scaled by a factor for the 12 Hz unit." % (core_t_g, steel_goes[0], steel_goes[1], core_t, steel_if[0], steel_if[1], cu_scale, tank_scale), "",
          "| End of range | GOES materials ($ million) | 12 Hz materials | Rest of the GOES price | Rest-of-price factor needed to match the book's price | " + " | ".join("12 Hz over 60 Hz at rest x%g" % x for x in s_fix) + " |", "|:---|:---|:---|:---|:---|" + ":---|" * len(s_fix)]
    for k in ("low", "high"):
        m60_, m12_, rest_ = bu_out[k]
        L.append("| %s | %.2f | %.2f | %.2f | %.2f | %s |" % (k, m60_, m12_, rest_, bu_out[(k, "needed")], " | ".join("%.2f" % bu_out[(k, s_)] for s_ in s_fix)))
    L += ["", "Read against the book's 2.41 times: the materials alone raise the price by a smaller factor, so most of the book's premium is the part of the price that is not materials (first-article design, low volume, labour and margin), which may fall with volume or be set by the market rather than by physics. Scenario D applies the bottom-up factor at every size of unit, with the losses as modelled. Extra cost of the whole 1,000 MW fleet over 30 years, $ million:", "",
          "| Loading | Price | Scenario A (2.41 times) | " + " | ".join("D, rest x%g (price factor)" % x for x in s_fix) + " |", "|:---|:---|:---|" + ":---|" * len(s_fix)]
    for Lq in loadings:
        for (price, tagp) in ((40.0, "low"), (85.0, "high")):
            tA = par[(Lq, tagp, 30)]; a_ = sum(v[0] + v[1] + v[2] for v in tA.values())
            L.append("| %d %% | $%g/MWh | %.0f | %s |" % (Lq * 100, price, a_, " | ".join("%.0f (%.2f)" % (parD[(Lq, tagp, s_)][1], parD[(Lq, tagp, s_)][0]) for s_ in s_fix)))
    L += [""]
    L += ["## {{s:id02057}} — The Core-Steel Trade-Off", "",
          "A lower flux density in the core costs more steel, copper and tank and buys a lower no-load loss, since loss per kilogram goes as the flux density squared while the core mass rises only as its inverse to the 3/4 power. Starting from the bottom-up price of the 50 MVA unit (the non-material part of its price scaled by %s), the table gives the fleet's extra cost over the 60 Hz fleet for each flux density, per 1,000 MW over 30 years in $ million, at 50 %% loading and $40/MWh and at 70 %% loading and $85/MWh. The price factor and the loss factors at each flux density are in the results. The 12 Hz unit as priced runs at %g T." % (", ".join("%g" % x for x in s_fix), B0), "",
          "| Rest x | Case | " + " | ".join("%.1f T" % b for b in B_list) + " | Best |", "|:---|:---|" + ":---|" * len(B_list) + ":---|"]
    for sx in s_fix:
        for (Lq, price) in ((loadings[0], 40.0), (loadings[1], 85.0)):
            row, bestB = trade_fleet[(sx, Lq, price)]
            L.append("| %g | %d %%, $%g | %s | %.1f T: %.0f |" % (sx, Lq * 100, price, " | ".join("%.0f" % row[b] for b in B_list), bestB, row[bestB]))
    L += ["", "Price factor, no-load factor and load-loss factor of the 50 MVA unit at each flux density (rest x%g):" % s_fix[0], "",
          "| B | Price factor | No-load factor | Load-loss factor |", "|:---|:---|:---|:---|"]
    for b in B_list:
        a_ = trade[(s_fix[0], b)]
        L.append("| %.1f T | %.2f | %.2f | %.2f |" % (b, a_[0], a_[1], a_[2]))
    L += [""]
    L += ["## {{s:id02058}} — The Combined Case", "",
          "Three levers together: a lower flux density (1.0 T and 0.8 T against the book's %g T), aluminum windings at the distribution sizes (the same resistance as copper at %.2f of the cost; the winding is larger and its volume is not priced), and the non-material part of the price brought down to %s times the 60 Hz unit's. The fleet's extra cost over 1,000 MW and 30 years, $ million, against a copper 60 Hz fleet (the comparison the book makes) and against a 60 Hz fleet that also uses aluminum windings at distribution (the like-for-like comparison). A figure at or below zero is parity or better:" % (B0, al_ratio, ", ".join("%g" % x for x in s_fix)), "",
          "| Rest x | B | 50%, $40: against copper | against aluminum | 70%, $85: against copper | against aluminum |", "|:---|:---|:---|:---|:---|:---|"]
    for sx in s_fix:
        for Bv in (B0, 1.0, 0.8):
            a_ = comb[(sx, Bv, loadings[0], 40.0)]; b_ = comb[(sx, Bv, loadings[1], 85.0)]
            L.append("| %g | %.1f T | %.0f | %.0f | %.0f | %.0f |" % (sx, Bv, a_[0], a_[1], b_[0], b_[1]))
    L += [""]
    def base60(Lq, price): g = sys_tot[(Lq, "GOES 60 Hz")]; return g[0] + (g[1] + g[2] * Lq ** 2) * 8.76 * price * 30 / 1e6
    L += ["## {{s:id02059}} — Parity Results in One Table", "",
          "Every route to cost parity tried in this appendix, as the extra cost of the 12 Hz transformer fleet over the 60 Hz fleet, per 1,000 MW over 30 years, in $ million (zero is parity; the fleet only, with no resilience value, edge, tie or transport cost). Two cases of loading and energy price: 50 %% and $40/MWh, and 70 %% and $85/MWh. The percentage column divides by the cost of the 60 Hz fleet itself over the same 30 years (purchase plus losses), which is $%.0f million in the first case and $%.0f million in the second." % (base60(loadings[0], 40.0), base60(loadings[1], 85.0)), "",
          "| Route | Section | 50 %, $40 | % of 60 Hz fleet | 70 %, $85 | % of 60 Hz fleet | Basis |", "|:---|:---|:---|:---|:---|:---|:---|"]
    b1, b2 = base60(loadings[0], 40.0), base60(loadings[1], 85.0)
    def A_(Lq, tg): return sum(v[0] + v[1] + v[2] for v in par[(Lq, tg, 30)].values())
    n0 = len(L)
    c1, c2 = (loadings[0], "low"), (loadings[1], "high")
    L.append("| The book's prices (12 Hz unit 2.41 times) | 14 | %.0f | %.0f | sourced |" % (A_(*c1), A_(*c2)))
    L.append("| Aluminum windings at distribution (12 Hz aluminum against 60 Hz copper) | 14 | %.0f | %.0f | scenario C; aluminum price sourced, copper share inferred |" % (parC[c1], parC[c2]))
    L.append("| Bottom-up price, non-material part x%g | 16 | %.0f | %.0f | inferred shares |" % (s_fix[0], parD[(loadings[0], "low", s_fix[0])][1], parD[(loadings[1], "high", s_fix[0])][1]))
    L.append("| Bottom-up price, non-material part x%g | 16 | %.0f | %.0f | inferred shares |" % (s_fix[-1], parD[(loadings[0], "low", s_fix[-1])][1], parD[(loadings[1], "high", s_fix[-1])][1]))
    L.append("| Bottom-up price x%g and flux density 1.0 T | 17 | %.0f | %.0f | inferred loss law |" % (s_fix[0], trade_fleet[(s_fix[0], loadings[0], 40.0)][0][1.0], trade_fleet[(s_fix[0], loadings[1], 85.0)][0][1.0]))
    L.append("| Bottom-up price x%g and flux density 0.8 T | 17 | %.0f | %.0f | inferred loss law |" % (s_fix[0], trade_fleet[(s_fix[0], loadings[0], 40.0)][0][0.8], trade_fleet[(s_fix[0], loadings[1], 85.0)][0][0.8]))
    L.append("| Bottom-up price x%g and the lowest flux density tried (%.1f T) | 17 | %.0f | %.0f | inferred loss law; far outside the book's design |" % (s_fix[0], B_list[0], trade_fleet[(s_fix[0], loadings[0], 40.0)][0][B_list[0]], trade_fleet[(s_fix[0], loadings[1], 85.0)][0][B_list[0]]))
    L.append("| Combined: x%g, 1.0 T, aluminum at distribution (against copper 60 Hz) | 18 | %.0f | %.0f | all three levers |" % (s_fix[0], comb[(s_fix[0], 1.0, loadings[0], 40.0)][0], comb[(s_fix[0], 1.0, loadings[1], 85.0)][0]))
    L.append("| Combined: x%g, 0.8 T, aluminum at distribution (against copper 60 Hz) | 18 | %.0f | %.0f | all three levers |" % (s_fix[0], comb[(s_fix[0], 0.8, loadings[0], 40.0)][0], comb[(s_fix[0], 0.8, loadings[1], 85.0)][0]))
    L.append("| Combined: x%g, 0.8 T, aluminum at distribution (against aluminum 60 Hz) | 18 | %.0f | %.0f | like for like |" % (s_fix[0], comb[(s_fix[0], 0.8, loadings[0], 40.0)][1], comb[(s_fix[0], 0.8, loadings[1], 85.0)][1]))
    L.append("| Combined: x%g, 0.8 T, aluminum at distribution (against copper 60 Hz) | 18 | %.0f | %.0f | the non-material part at the upper value |" % (s_fix[-1], comb[(s_fix[-1], 0.8, loadings[0], 40.0)][0], comb[(s_fix[-1], 0.8, loadings[1], 85.0)][0]))
    for i_ in range(n0, len(L)):
        c_ = L[i_].split(" | ")
        L[i_] = " | ".join(c_[:3] + ["%.0f%%" % (100 * float(c_[2]) / b1), c_[3], "%.0f%%" % (100 * float(c_[3]) / b2)] + c_[4:])
    L += ["", "No row reaches zero. The transformer fleet alone does not reach parity in any case tried; what remains is paid back, where it is paid back, by the resilience, embargo and lead-time results of this appendix, not by the fleet's own cost.", ""]
    L += ["## {{s:id02060}} — The 12 Hz Solar and Battery Inverter", "",
          "A household solar or battery system needs an inverter to put power on the grid, at 60 Hz now and at 12 Hz in a 12 Hz grid. A retail 5 kW hybrid inverter costs CAD %g (about $%.0f a kilowatt); a 6 kW system is %.0f dollars of inverter. At 12 Hz the single-phase ripple energy is five times larger, so the capacitors and filter inductors are five times larger and the price rises; no 12 Hz product exists, so the premium is inferred: none, %.2f times (capacitors only) or %.2f times (capacitors and magnetics). Two edge designs: a direct 12 Hz AC edge, where each house keeps an inverter that now outputs 12 Hz, and the 380 V DC bus, where the panels feed the bus through an MPPT controller costing %.0f dollars (a bus unit might cost twice that) and one shared 12 Hz inverter per %d homes exports the surplus (%.0f percent coincident). Extra cost over 60 Hz inverters, $ million:" % (si_cad, inv_kw_usd, si_kw * inv_kw_usd, pf12[1], pf12[2], mppt_usd, share_per_cpd, coinc * 100), "",
          "| System | Households with solar | 60 Hz inverters in place | Direct 12 Hz AC: none / capacitors / and magnetics | 380 V DC bus: controller 1x / 2x |", "|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        r_ = sol[name]
        L.append("| %s | %.0f | %.0f | %s | %s |" % (name, installs[name], r_["base"], " / ".join("%.0f" % r_[("direct", i_)] for i_ in range(3)), " / ".join("%.0f" % r_[("dcbus", i_)] for i_ in range(2))))
    L += ["", "Against the extra cost of the whole system (America %.0f, Germany %.0f, Japan %.0f $ million, 30 years, low case, section 9) the direct edge's 12 Hz output premium is %.1f, %.1f and %.1f percent at its middle value. The 380 V DC bus is roughly neutral: the charge controller costs a fifth of an inverter, but the shared exporting 12 Hz inverter costs about as much as the household inverters it replaces, so the result is a small saving or a small cost depending on the controller's price." % (sys_out[("America", 30, "low")]["total"][0], sys_out[("Germany", 30, "low")]["total"][0], sys_out[("Japan", 30, "low")]["total"][0], 100 * sol["America"][("direct", 1)] / sys_out[("America", 30, "low")]["total"][0], 100 * sol["Germany"][("direct", 1)] / sys_out[("Germany", 30, "low")]["total"][0], 100 * sol["Japan"][("direct", 1)] / sys_out[("Japan", 30, "low")]["total"][0]), ""]
    L += ["## {{s:id02061}} — Parity With Everything Counted", "",
          "The generous case, with every reasonable assumption taken in the 12 Hz grid's favour: the fleet as in the combined case (the non-material part of the price equal to 60 Hz's, a flux density of 0.8 T, aluminum windings at distribution, against a copper 60 Hz fleet); transport and installation at the lowest rate tried (the modules on ordinary flatbeds at a quarter of the heavy-haul rate) and the lowest DOE share; the customer edge as direct 12 Hz AC with households adapting at their own cost (no rectifier and no DC bus, the 0 %% case of section 13; this is the one assumption that removes a cost the 380 V DC bus design carries); corridors, dense-area vaults and ties as modelled; each system's lower energy price and 50 %% loading; 30 years. Against that cost, the benefits: the ordinary-year transformer wait that the 12 Hz grid avoids by building locally (a certain saving, in every year), and, for the chance of a five-year event, the saving per event of a chips-only embargo, a GOES embargo and a blockade. The last three columns give the yearly probability of such an event at which the 12 Hz grid breaks even ($ million):", "",
          "| System | Fleet | Transport | Corridors, vaults, ties | Gross extra | Wait saved over 30 years | Net extra | Saving per event: chips / GOES / blockade | Break-even yearly probability: chips / GOES / blockade |", "|:---|:---|:---|:---|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        a_ = allin[name]
        L.append("| %s | %.0f | %.0f | %.0f | %.0f | %.0f | %.0f | %.0f / %.0f / %.0f | %s / %s / %s |" % ((name,) + a_[:9] + a_[9:]))
    L += ["", "A net extra at or below zero means the 12 Hz grid costs no more than the present one even with no event at all. Everywhere else the table says how likely a five-year event must be for the 12 Hz grid to pay for itself; the book's case is that a blockade or a steel embargo is more likely than that over thirty years.", ""]
    L += ["## {{s:id02062}} — Data Centers and Rapid Expansion", "",
          "Where a grid must grow quickly, as American data-center demand is making it, the transformer wait is a cost of its own: every megawatt waiting for a transformer is a megawatt of data center not yet earning. The wait for the two high-voltage tiers a campus connects through is %.2f years shorter at 50 MVA (%g months imported against %g months built locally at 12 Hz) and %.2f years shorter at 500 MVA (%g against %g months). The extra cost of the 12 Hz transformers at those two tiers is $%.0f million per gigawatt over 30 years at the book's prices and $%.0f million per gigawatt in the generous case. The value of a megawatt energized a year earlier is inferred ($%s million per megawatt-year: colocation rents at the low end, compute at the high end), and so is the growth of the load (%s GW a year, from memory of the 2024 national laboratory report; neither is sourced yet). Value of the avoided wait per gigawatt connected, $ million, against the extra cost per gigawatt:" % (dc_avoid[0], wait_base[1], wait_loc[1], dc_avoid[1], wait_base[0], wait_loc[0], tier_extra(loadings[0], 40.0, False), tier_extra(loadings[0], 40.0, True), "/".join("%g" % x for x in dc_val), "/".join("%g" % x for x in dc_gw)), "",
          "| Tier waited for | Avoided wait (years) | Value per MW-year ($ million) | Value of the wait avoided, per GW | Extra cost per GW, book prices | Extra cost per GW, generous | Value over generous cost | Break-even value per MW-year, book / generous ($ million) |", "|:---|:---|:---|:---|:---|:---|:---|:---|"]
    for ti, tname in enumerate(("50 MVA", "500 MVA")):
        for v_ in dc_val:
            cb, bb = dcx[(False, ti, v_, 4.0)]; cg, _x = dcx[(True, ti, v_, 4.0)]
            L.append("| %s | %.2f | %g | %.0f | %.0f | %.0f | %.0f times | %.2f / %.2f |" % (tname, dc_avoid[ti], v_, bb / 4.0, cb / 4.0, cg / 4.0, bb / cg, cb / 4.0 / (1000.0 * dc_avoid[ti]), cg / 4.0 / (1000.0 * dc_avoid[ti])))
    L += ["", "At %g GW a year the value of the avoided wait in a year's additions is $%.0f to $%.0f million at the middle value of a megawatt-year, against an extra cost of $%.0f to $%.0f million. Three limits: the benefit exists only for load that connects through 12 Hz substations (a data center on a 12 Hz grid needs its own conversion; its 380 V DC power architecture is the natural match, but no source has been read for that), the generation and the lines must also be ready or the transformer is not the bottleneck, and the book's wait for the local workshop (6 to 9 months) is the book's claim, not a delivery record." % (dc_gw[1], dcx[(True, 0, 2.0, 8.0)][1], dcx[(True, 1, 2.0, 8.0)][1], dcx[(True, 0, 2.0, 8.0)][0], dcx[(False, 0, 2.0, 8.0)][0]), ""]
    ex_b, ex_g = tier_extra(loadings[0], 40.0, False), tier_extra(loadings[0], 40.0, True)
    L += ["The same premium measured two ways that fit a data center. First against the cost of the 60 Hz transformers it replaces at those two tiers (per gigawatt, 30 years, 50 %% loading, $40/MWh: purchase $%.0f million, no-load loss $%.0f million, load loss $%.0f million, total $%.0f million). Second against the cost of the data center itself, at $%s million per megawatt of IT load (inferred), which is $%s billion a gigawatt before the computing equipment:" % (t60[0], t60[1], t60[2], t60s, "/".join("%g" % x for x in dc_capex), "/".join("%g" % x for x in dc_capex)), "",
          "| Premium | Extra cost per GW ($ million) | Share of the 60 Hz transformers at these tiers | Share of the data center, at $%s million per MW |" % "/".join("%g" % x for x in dc_capex), "|:---|:---|:---|:---|"]
    for lab, ex_ in (("Book prices", ex_b), ("Generous case", ex_g)):
        L.append("| %s | %.0f | %.0f %% | %s |" % (lab, ex_, 100 * ex_ / t60s, " / ".join("%.1f %%" % (100 * ex_ / (1000.0 * c_)) for c_ in dc_capex)))
    L += ["", "On the transformers the premium is %.0f to %.0f %% of their cost, but of the data center it serves it is %.1f to %.1f %% at book prices and %.1f to %.1f %% in the generous case, and the connection arrives %.1f to %.1f years earlier." % (100 * ex_g / t60s, 100 * ex_b / t60s, 100 * ex_b / (1000.0 * dc_capex[-1]), 100 * ex_b / (1000.0 * dc_capex[0]), 100 * ex_g / (1000.0 * dc_capex[-1]), 100 * ex_g / (1000.0 * dc_capex[0]), dc_avoid[0], dc_avoid[1]), ""]
    L += ["## {{s:id02051}} — Resilience and the Transformer Wait", "",
          "Two costs the totals leave out. First, the wait for a replacement transformer: in an ordinary year a failed unit leaves its customers dark until it is replaced. The fraction of the load dark on average is the failure rate times the wait, times the share of a failed unit's load that goes dark at its tier. Second, a supply-chain breakdown or war that cuts imports for D years and silicon for D plus one: the present-frequency grid lets failed transformers accumulate and loses its HVDC corridors, while the 12 Hz grid rebuilds transformers locally and has no silicon in its backbone, its ties (rotary) or, in the main case, its customers' appliances (turnover). Energy not served is valued at the gross domestic product per kilowatt-hour consumed. Every input here is inferred and its working is in the inputs list; the probability of an event is not assumed, the break-even probability is computed instead.", "",
          "Zambia in an ordinary year, with a failure rate of %.0f %% (three times the fleet average):" % (100 * fail * fail_mult), "",
          "| Replacement | Load dark on average | Energy not served (GWh a year) | Cost ($ million a year) | 30 years ($ million) |", "|:---|:---|:---|:---|:---|"]
    for mode, (fr_, gw_, c_) in zw.items():
        L.append("| %s | %.2f %% | %.0f | %.0f | %.0f |" % (mode, 100 * fr_, gw_, c_, c_ * 30))
    L += ["", "The same wait for all five systems (failure rate 1 %, Zambia 3 %; the waits are the book's and the DOE's, the same everywhere, which flatters countries with a home transformer industry; the value of lost load is each country's GDP per kWh). Cost in $ million a year, and the saving of 12 Hz, built locally, over imported units with spares, over 30 years against the extra cost of the 12 Hz system (total v1, scenario A and B, low case):", "",
          "| System | Imported, no spares | Imported, 3 % spares | Built locally at 12 Hz | Saving over 30 years | Extra cost v1, A and B, 30 years | Repays? |", "|:---|:---|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        r = zall[name]; so = sys_out[(name, 30, "low")]; sv = (r[1][2] - r[2][2]) * 30
        L.append("| %s | %.0f | %.0f | %.0f | %.0f | %.0f and %.0f | %s |" % (name, r[0][2], r[1][2], r[2][2], sv, so["total"][0], so["totalB"][0], "yes" if sv > so["total"][0] else ("with B" if sv > so["totalB"][0] else "no")))
    L += ["", "Read the table with care: at a 1 % failure rate, 3 % spares cover every wait of up to three years, so a system that holds them has no wait, and the cost of the wait is then the cost of the spares (already in total v2). The saving column compares 12 Hz units with no spares against imported units with spares, so a negative figure means only that the spares buy the wait off more cheaply than the 12 Hz system's extra cost does; it does not count the spares' purchase price. Zambia's 3 % failure rate is the case spares cannot cover."]
    L += ["", "The customer edge against embargo. The main case is turnover with no premium; the 12 Hz grid has no silicon at the edge beyond passive diode bridges and no exposure in an embargo. A premium for the replacement, as a multiple of the inverter sub-panel ($%.0f midpoint) the first design used, is not sourced and is shown from none to four times. The first column is the extra cost of the 12 Hz system, total v1, scenario A, low case, 30 years, adjusted; the break-even is the yearly probability of a 5-year event at which the saving repays it." % (sum(inv_hh) / 2), "",
          "| System | Replacement cost against the sub-panel | Extra cost v1 ($ million) | Break-even, chips only | Break-even, blockade |", "|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        so = sys_out[(name, 30, "low")]; hh_ = [s_[5] for s_ in SYSTEMS if s_[0] == name][0]
        for mult in edge_mults:
            adj = so["total"][0] + hh_ * (mult - edge_main_mult) * sum(inv_hh) / 2 / 1e6
            bc, bb = res_out[(name, "silicon embargo (chips only)", 5.0)]["benefit_n"], res_out[(name, "blockade (everything)", 5.0)]["benefit_n"]
            f_ = lambda b: ("%.1f %%" % (100 * adj / (30 * b))) if b > 0 else "never"
            L.append("| %s | %gx | %.0f | %s | %s |" % (name, mult, adj, f_(bc), f_(bb)))
    L += ["", "Zambia's chips-only result if its ties had been built as silicon converters instead of the book's rotary sets, against the capacity of the ties and the share of them that is imports it depends on (this table is kept to show how much the design choice is worth). Saving of the 12 Hz system per event in $ million, without / with the inverter sub-panel; positive favours 12 Hz. The corridor stays at 1,000 MW.", "",
          "| Ties (MW) | Dependence | 3 years | 5 years |", "|:---|:---|:---|:---|"]
    for tie_MW in (500.0, 1000.0, 1500.0):
        for dep in (0.25, 0.5, 0.75):
            a_, b_ = zs[(3.0, tie_MW, dep)], zs[(5.0, tie_MW, dep)]
            L.append("| %g | %g | %.0f / %.0f | %.0f / %.0f |" % (tie_MW, dep, a_[0], a_[1], b_[0], b_[1]))
    L += ["", "The wait for silicon in an ordinary year, where capacity is short and waits for silicon run %g times the waits for transformers (the author's premise: chips and valves take longer to come back than steel). Present grid: its HVDC corridors lose half their flow while a converter station waits %g months for parts, two stations a bipole, failure rate %g a year. 12 Hz grid: the customer inverter modules, %g months; the ties are rotary and the backbone has no silicon. Cost in $ million a year:" % (si_factor, hv_wait, hv_fail, inv_wait), "",
          "| System | Load dark, present (HVDC) | Load dark, 12 Hz with the sub-panel (main case: none) | Cost, present | Cost, 12 Hz with the sub-panel |", "|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        a_ = sw[name]
        L.append("| %s | %.2f %% | %.2f %% | %.0f | %.0f |" % (name, 100 * a_[0], 100 * a_[1], a_[2], a_[3]))
    L += ["", "Silicon back after one year (the first model) against %g years (main), saving of 12 Hz in a 5-year chips-only embargo with the inverter sub-panel, $ million:" % R_si, "",
          "| System | 1 year | %g years |" % R_si, "|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        L.append("| %s | %.0f | %.0f |" % (name, rl[name][0], rl[name][1]))
    L += ["", "Steel embargoes. Grain-oriented steel (GOES) is the easier one to embargo: about a dozen mills in the world make it, and a country without one has no other source. Non-oriented steel (NOES) is made in most industrial countries and other grades can stand in. The model lets an embargo cut %g %% of a GOES supply and %g %% of a NOES supply (both inferred). A GOES embargo hits the present grid, whose transformers are grain-oriented; the 12 Hz grid built of IF sheet is not touched, since IF steel is ordinary automotive sheet. A NOES embargo does not touch the present grid, and is priced against the 12 Hz grid built of NOES instead of IF steel, the variant of section 2; its cost is the extra capital of IF over NOES. Saving per event in $ million, and the yearly probability at which one event repays the extra cost over 30 years (total v1, low case):" % (100 * cut_G, 100 * cut_N), "",
          "| System | Embargo | Saving, 3 years | Saving, 5 years | Extra cost over 30 years | Break-even a year, 3 / 5 years |", "|:---|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        x_if, x_in, row = se[name]
        for (lab, idx, xc) in (("GOES embargo (against the present grid)", 1, x_if), ("NOES embargo (IF 12 Hz against NOES 12 Hz)", 2, x_in)):
            b3, b5 = row[0][idx], row[1][idx]
            f_ = lambda b: ("%.1f %%" % (100 * xc / (30 * b))) if b > 0 and xc > 0 else ("never" if xc > 0 else "already cheaper")
            L.append("| %s | %s | %.0f | %.0f | %.0f | %s / %s |" % (name, lab, b3, b5, xc, f_(b3), f_(b5)))
    L += ["", "The first model gave the locally built 12 Hz grid no spares while the imported grid held %g %%, which is unequal (total v2 prices spares for both). Saving of 12 Hz in a 5-year steel and transformer embargo, with no spares at the 12 Hz grid (first model) and with equal spares (main), $ million:" % (100 * spares_cov), "",
          "| System | No spares at 12 Hz | Equal spares |", "|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        L.append("| %s | %.0f | %.0f |" % (name, ls[name][0], ls[name][1]))
    L += ["", "Supply chains break in several ways, so three embargoes are priced: chips only (the way the United States cut GPUs to China), steel and transformers only, and a blockade of everything. Silicon fails at the rate in the inputs, with spares, from the first day, so equipment dies slowly and is not replaced. In the present grid the silicon that matters is its HVDC corridors; in the 12 Hz grid there is none in the main case, because the ties are rotary converters and the customer edge is turnover with no inverter; the first design, an inverter sub-panel in every home, is shown as a variant; relays and controls are in both and cancel. The saving of the 12 Hz system per event is the energy not served in the present system minus that in the 12 Hz system, at the value of lost load; the break-even probability is the extra cost over 30 years (total v1, scenarios A and B, low case) divided by 30 times the saving, a year; a negative saving never repays.", "",
          "| System | Embargo | Value of lost load ($/kWh) | Saving per event, 3 years ($ million) | 5 years | Break-even probability a year, A, 3 / 5 years | B, 3 / 5 years |", "|:---|:---|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        so = sys_out[(name, 30, "low")]
        for (sc_name, _a, _b) in SCEN:
            o3, o5 = res_out[(name, sc_name, 3.0)], res_out[(name, sc_name, 5.0)]
            def be(x, o): return ("%.1f %%" % (100 * x / (30 * o["benefit"]))) if o["benefit"] > 0 else "never"
            L.append("| %s | %s | %.1f | %.0f | %.0f | %s / %s | %s / %s |" % (name, sc_name, o3["voll"], o3["benefit"], o5["benefit"], be(so["total"][0], o3), be(so["total"][0], o5), be(so["totalB"][0], o3), be(so["totalB"][0], o5)))
    L += ["", "The same embargoes with the first design, an inverter sub-panel in every home (silicon exposure at the edge), instead of turnover. Saving per event, $ million:", "",
          "| System | Embargo | 3 years | 5 years | Break-even a year, A, 5 years |", "|:---|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        so = sys_out[(name, 30, "low")]
        for (sc_name, _a, _b) in SCEN:
            o3, o5 = res_out[(name, sc_name, 3.0)], res_out[(name, sc_name, 5.0)]
            be5 = ("%.1f %%" % (100 * so["total"][0] / (30 * o5["benefit_sp"]))) if o5["benefit_sp"] > 0 else "never"
            L.append("| %s | %s | %.0f | %.0f | %s |" % (name, sc_name, o3["benefit_sp"], o5["benefit_sp"], be5))
    L += [""]
    L += ["## {{s:id02052}} — Wargaming the HVDC Corridor", "",
          "The attacks on the book's transformers are already worked out (Part IV). The same exercise on a long HVDC link is not meant to solve its weaknesses; it notes where the 12 Hz alternative is better placed and where it is not. Corridor: 2,000 MW over %g km, the model's middle case. HVDC is one +-500 kV bipole; the 12.5 Hz AC alternative is the cheapest compensated design of section 8b (%d circuits of about %.0f MW, one a spare)." % (wg_L, n12, per12), "",
          "Counted from the model: one AC circuit is %.0f %% of the corridor's rating, but the spare circuit takes up the loss of any one, so a single hit loses no delivery; it takes %d circuit hits to bring delivery below half. One hit on an HVDC station loses the whole bipole, or %.0f %% if only one pole is hit; two pole hits or one station hit cut it. Restoration, inferred inputs: a converter transformer or valve hall, %.0f to %.0f months from abroad; an AC tower or span, %.2f to %.1f month; the silicon in the converter (valves and controls) %.0f months, %g times the transformer wait of its tier." % (100 * per12 / cor_P, hits_ac, 100 * wg_pole, wg_trf_lead[0], wg_trf_lead[1], wg_tower[0], wg_tower[1], wg_si_lead, si_factor), "",
          "| Attack | Against the HVDC link | Against the 12.5 Hz AC corridor | Who is better placed |", "|:---|:---|:---|:---|",
          "| Rifle or bomb at a converter station | One site carries all 2,000 MW; hit the valve hall or a converter transformer and the flow is gone for the replacement time above | The end substations carry everything, as the converter stations do, but they hold several standard transformers that the book already hardens and rebuilds locally, so no one hit takes the flow | 12 Hz |",
          "| Rifle at a tower or conductor | Few, tall structures; repair is quick but each tower carries both poles | Many towers, one circuit each; any one loss is covered by the spare | 12 Hz for continuity, HVDC for fewer structures to guard |",
          "| Drone or sniper at the transformers (Metcalf) | The converter transformers are special-order, one per pole | Standard units, a rebuilt unit in months from local steel (book Part IV) | 12 Hz |",
          "| Embargo of chips (GPU style) | Valves, controls and spares are silicon; a converter that fails is not replaced; the link decays as parts die | No silicon in the transformation path; relays and meters are silicon in both and cancel | 12 Hz |",
          "| Cyberattack on firmware or the control system | Converter controls are software at both ends and have been the subject of published attacks (inferred; no source yet) | The line and transformers have no firmware; the protection relays do, as in any grid | 12 Hz on the path, equal on the relays |",
          "| Electromagnetic pulse or severe geomagnetic storm | Solid-state valves and control electronics are the exposed parts | Quasi-DC currents saturate transformer cores in both; a 12 Hz core is no better protected, but it has no electronics to lose | Not settled; inferred, no source yet |",
          "| Loss of a spare-parts supplier | A handful of vendors build converters; the link waits on them | Standard transformer and line parts; a dozen mills for the steel | 12 Hz |",
          "| Quick rerouting after a hit | Power is controlled in milliseconds, and a bipole survives on one pole | AC flows follow the network and may overload the remaining circuits | HVDC |",
          "| Number of structures to guard per MW | One line of two conductors | About %d lines of three conductors | HVDC |" % n12, "",
          "In balance: HVDC is better at steering power and at a smaller footprint, and costs less in capital (section 8b). The 12 Hz corridor is better where the attacker's aim is the longest outage: it has no single target that carries the whole flow, and what it needs to rebuild is steel, copper and bolts that can be had at home, where a converter needs silicon and a foreign factory. How the corridor ranks in an attack depends on which of these the attacker picks, and the 12 Hz corridor's advantage grows with the share of the attack that goes after silicon and imports."]
    L += [""]
    L += ["## {{s:id02053}} — Every Variant Tested", "",
          "Each row is a setting of the model that was run. The main case is the one the tables above lead with; the others are shown beside it so no result stands on a single choice, and a variant that was set aside is kept here with the reason. Where a variant is a table above it is named by its section.", "",
          "| Dimension | Settings run | Main case | Why the others were run | Where shown |", "|:---|:---|:---|:---|:---|",
          ]
    VARIANTS = (
     ("Transformer price of a 12 Hz unit", "%g times at every size (A); %g times for 500 kVA and smaller, %g above (B)" % (round(price_ratio, 2), small_pf, round(price_ratio, 2)), "A, with B beside it", "the book's own 500 kVA figures imply about 1.4", "7", "5 whole systems, scenario B"),
     ("Evaluation period", ", ".join("%d years" % y for y in periods), "both", "the author's request", "2", "every table"),
     ("Loading and energy price", " and ".join("%d %%" % round(100 * x) for x in loadings) + " loading, each with its own price", "both ends", "sources give ranges, not a point", "2", "every table"),
     ("Cost basis", "version 1 (sourced only); version 2 (maintenance %.3g-%.3g %% a year, spares %.3g %%, %.3g %%, %.3g %%, %.3g %% of price)" % (100 * om_rate[0], 100 * om_rate[1], 100 * sp_hv60, 100 * sp_hv12, 100 * sp_small, 100 * sp_eq), "both", "the inferred part is shown separately", "7", "whole system; corridor; five systems"),
     ("Core steel and unit", ", ".join(units.keys()), "IF 12 Hz", "cost and loss of each alternative", "2", "one 50 MVA unit"),
     ("Corridor length", ", ".join("%g km" % x for x in cor_len), "all", "cost depends strongly on length", "8", "corridor"),
     ("Corridor design", "AC at 50, 60, 12, 12.5, 16.7 Hz without and with series compensation up to %g %%; HVDC one bipole; HVDC two bipoles" % (100 * ks_max), "the cheapest of each", "the choice depends on length", "8b", "corridor, with compensation and HVDC"),
     ("HVDC converter loss", " and ".join("%g %%" % (100 * x) for x in hvdc_loss) + " per station", "both", "the literature gives a range", "8b", "converter-loss table"),
     ("Ties with neighbouring grids", "rotary converters at $%g million per MW with %g %% loss (main); silicon back-to-back converters at the MISO price (tested first, set aside)" % (tie_per_MW, 100 * rot_loss), "rotary", "the book's design is rotary; the first model wrongly priced silicon", "10", "set-aside table below; Zambia table"),
     ("Silicon at the customer edge", "turnover with no premium (main, the author 2026-12-12); inverter sub-panel for legacy appliances (%g %% of load, the first design); passive-only edge with the replacement cost at %s times the sub-panel; a silicon-free DC motor-generator set per household (all households, or a quarter)" % (100 * legacy, ", ".join("%g" % m_ for m_ in edge_mults)), "main", "the chips-only result turns on it", "10", "resilience tables; passive-only edge and DC motor-generator set in the whole-system totals"),
     ("Silicon waits", "silicon returns after imports in 1 year (first model) and %g years (main); replacement waits %g times the transformer wait of the tier" % (R_si, si_factor), "%g years" % R_si, "the author: silicon waits are longer than transformer waits", "10", "silicon wait tables"),
     ("Silicon failure and spares", "life %g years (Zambia %g), %g %% spares; events of %s years" % (round(1 / lam_si), round(1 / (lam_si * si_mult), 1), 100 * si_spares, " and ".join("%g" % d for d in D_events)), "as stated", "inferred; the break-even probability is shown instead of a guessed probability of an event", "10", "resilience tables"),
     ("Embargo type", "; ".join(s[0] for s in SCEN) + "; GOES embargo (cuts %g %% of the supply); NOES embargo (cuts %g %%)" % (100 * cut_G, 100 * cut_N), "all three", "supply chains break in several ways", "10", "resilience tables"),
     ("Transformer failure and spares", "%g %% a year (Zambia %g %%); no spares, %g %% spares, built locally at 12 Hz with no spares (first model) and with equal spares (main)" % (100 * fail, 100 * fail * fail_mult, 100 * spares_cov), "all three", "shows when spares cover the wait", "10", "transformer wait"),
     ("Zambia's ties", "500, 1,000 and 1,500 MW; dependence 0.25, 0.5 and 0.75 (if built as silicon)", "table", "the capacity is not sourced", "10", "Zambia table"),
     ("Transport and installation", "DOE share of price %g-%g %% (500 MVA), %g-%g %% (50 MVA); 12 Hz freight at %s of the heavy-haul rate per tonne; site assembly %g %%" % (100 * tr500[0], 100 * tr500[1], 100 * tr50[0], 100 * tr50[1], ", ".join("%g" % x for x in rate_r), 100 * asm_share), "none (not in the main totals)", "the author asked whether moving and installing the units was counted; it was not", "12", "transport table"),
     ("Customer edge: 12 Hz AC to the house", "no rectifier, no DC bus; %s %% of appliances replaced at a premium" % ", ".join("%g" % (100 * x) for x in nontol), "none (variant)", "the author asked how the cost changes", "13", "direct AC table"),
     ("Parity", "extra purchase, no-load and load loss by unit size; the price factor at which the totals are equal; aluminum windings at distribution (scenario C)", "all", "the author asked whether any setting reaches cost parity", "14", "What Would Parity Take?"),
     ("Two apples-to-apples comparisons", "12 Hz against present 60 Hz; the proposed all-DC grid (SSTs at every stage) against present 60 Hz; the two compared", "both shown", "the author: 12 Hz against the present system, then separately against the proposed DC system", "15", "Two Apples-to-Apples Comparisons"),
     ("Bottom-up price", "materials of the 50 MVA unit (steel, copper, tank and oil) with the rest of the price scaled by %s times; scenario D applies the result at every size" % ", ".join("%g" % x for x in s_fix), "none (the book's 2.41 times stays main)", "the author asked for a bottom-up price to look for parity", "16", "A Bottom-Up Price"),
     ("Flux density of the 12 Hz core", "%s T; non-material part of the price x%s" % (", ".join("%g" % b for b in B_list), ", ".join("%g" % x for x in s_fix)), "1.4 T (the book)", "the author asked for the core-steel trade-off", "17", "The Core-Steel Trade-Off"),
     ("Combined case", "flux density 1.4, 1.0 and 0.8 T; aluminum windings at distribution (against copper and against aluminum 60 Hz); non-material part x%s" % ", ".join("%g" % x for x in s_fix), "none (variant)", "the author asked for the three levers together", "18", "The Combined Case"),
     ("Parity summary", "every parity route of sections 14, 16, 17 and 18 in one table", "none (a summary)", "the author asked for all parity results in one table", "14, 16-18", "Parity Results in One Table"),
     ("Solar and battery inverter", "12 Hz output premium none / capacitors / capacitors and magnetics; direct AC edge and 380 V DC bus", "none (variant)", "the author asked for the 12 Hz solar inverter to be priced", "19", "The 12 Hz Solar and Battery Inverter"),
     ("Parity, everything counted", "generous fleet (x1, 0.8 T, aluminum), transport at the lowest rate, ordinary-year wait saved, three five-year events", "none (summary)", "the author: with the resilience and transport stories in hand, parity with every reasonable assumption in our favour", "20", "Parity With Everything Counted"),
     ("Data centers", "new load %s GW a year; value of an earlier megawatt %s $ million per MW-year; the 50 MVA and 500 MVA tiers" % ("/".join("%g" % x for x in dc_gw), "/".join("%g" % x for x in dc_val)), "none (variant)", "the author asked about rapid expansion for data centers", "21", "Data Centers and Rapid Expansion"),
     ("HVDC wargame", "%g km corridor; %d AC circuits; attacks listed in the table" % (wg_L, n12), "one case", "the author: note where 12 Hz wins", "11", "wargame"),
    )
    for v in VARIANTS: L.append("| %s | %s | %s | %s | %s |" % (v[0], v[1], v[2], v[3], v[5]))
    covered = set(v[4] for v in VARIANTS) | set(["1", "2b", "3", "4", "5", "6", "7b", "9", "TCO"])
    run = sorted(set(r_[0].split()[0] for r_ in rows))
    missing = [s_ for s_ in run if s_ not in covered]
    L += ["", "Sections of the model with no row above: %s." % (", ".join(missing) if missing else "none (every section that produced results has a row, or is a single case of its own)"), "",
          "All cases run, by section, read from the results the script produced (%d rows):" % len(rows), "", "| Section | Cases |", "|:---|:---|"]
    seen = {}
    for r_ in rows: seen.setdefault(r_[0], [])
    for r_ in rows:
        if r_[1] not in seen[r_[0]]: seen[r_[0]].append(r_[1])
    for s_ in seen: L.append("| %s | %d cases: %s |" % (s_, len(seen[s_]), "; ".join(seen[s_][:12]) + (" ..." if len(seen[s_]) > 12 else "")))
    L += [""]
    L += [          "The set-aside variant, ties as silicon converters. Saving of the 12 Hz system in a 5-year chips-only embargo, with and without the inverter sub-panel, and the capital that the silicon ties would cost against the rotary ones ($ million; negative capital means the silicon ties were cheaper):", "",
          "| System | With sub-panel | Without sub-panel | Capital of silicon ties minus rotary |", "|:---|:---|:---|:---|"]
    for (name, *_r) in SYSTEMS:
        o_, dc_ = vt[name]
        L.append("| %s | %.0f | %.0f | %+.0f |" % (name, o_[1][0], o_[1][1], dc_))
    L += [""]
    with open(os.path.join(HERE, "..", "chapters", "08b-appendix-b-calculations.md.tmp"), "w") as fh: fh.write("\n".join(L) + "\n")
    os.replace(os.path.join(HERE, "..", "chapters", "08b-appendix-b-calculations.md.tmp"), os.path.join(HERE, "..", "chapters", "08b-appendix-b-calculations.md"))
if "--appendix" in sys.argv: appendix(); print("wrote chapters/08b-appendix-b-calculations.md")

# ---- output ------------------------------------------------------------------------------------------------------------------
with open(os.path.join(HERE, "results.csv.tmp"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["section", "case", "quantity", "value", "unit"]); w.writerows(rows)
os.replace(os.path.join(HERE, "results.csv.tmp"), os.path.join(HERE, "results.csv"))
out = ["# Calculation tables", "", "Generated by calc/model.py; do not edit.  Inputs first, results below.", "", "## Inputs", "", "| Input | Value | Unit | Source |", "|:---|:---|:---|:---|"]
fmt = lambda v: "-".join("%.3g" % x for x in v) if isinstance(v, tuple) else str(v)
for k, (v, u, s) in IN.items(): out.append("| %s | %s | %s | %s |" % (k, fmt(v), u, s))
sec = None
for s, c, q, v, u in rows:
    if s != sec:
        out += ["", "## " + s, "", "| Case | Quantity | Value | Unit |", "|:---|:---|:---|:---|"]; sec = s
    out.append("| %s | %s | %s | %s |" % (c, q, v, u))
with open(os.path.join(HERE, "results.md.tmp"), "w") as fh: fh.write("\n".join(out) + "\n")
os.replace(os.path.join(HERE, "results.md.tmp"), os.path.join(HERE, "results.md"))
print("%d result rows, %d inputs -> calc/results.md, calc/results.csv" % (len(rows), len(IN)))
