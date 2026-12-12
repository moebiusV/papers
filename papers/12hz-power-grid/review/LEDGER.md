# Decisions ledger: the 12 Hz book review

Every ruling the author makes, in his words, dated, with its status.  Any entry can be revised
(add a line under it; never delete one) and every rule has exceptions; an exception is noted on
the rule it bends.  Status: active / revised / exception noted.

## Decisions from the question form, 2026-12-11 (answers in answers-2026-12-11.json)

D1  active  Chapter order: book order, Foreword first.
D2  active  Part IV is NOT split into three Parts: "a part may have sections, so split it into
            three sections within the part."  No renumbering of Parts.
D3  active  Part V's Munich / Barcelona / LibreOffice material is not cut.  Examine the
            repetitions; keep only the mentions that matter; the option to keep just those is his.
            See R1.
D4  active  Part VI advocacy passages are offered as chunks, one by one.
D5  active  "40x faster": if it can be justified, keep it; if not, drop it.  Look for a better
            example; examine why Metcalf was fixed so fast and compare other places that are not
            so fortunate or prepared.  (Research task: see T1.)
D6  active  Metcalf / Moore County stay as the opening example, with what happened corrected,
            and a mention of what COULD have happened if things had been slightly different.
D7  active  Spelling: Canadian (defence, metre, litre, aluminum, neighbour, colour).
D8  active  Sources: a numbered bibliography, the source named in the text as [n].
D9  active  Standing-rules ledger: yes, as long as previous decisions are always easy to see and
            revise.  "There are always exceptions to a rule."  (This file.)
D10 active  FIGURES.md and a form before Part I: yes; "you will be the one to calculate and
            determine them as best you can."
D11 active  Who starts a chapter: both; I propose everywhere, he marks extra as he reads.
D12 active  The principles from his differences are kept GLOBALLY ("just as the voice for viking
            poets should be global"): in the global CLAUDE.md, with his confirmation of each.
            (Also: move the viking-poets house voice there.)
D13 active  The winless branch is pushed to origin when the tests are green.
D14 active  Question-form keys follow the editor's modal rules, and more: see MODES.md (FORM).
D15 active  The shipped model review moves to the new keys; one review.  Cancel is :review cancel.
D16 active  The bar names the mode: NORMAL INSERT VISUAL ANNOTATE FORM REVIEW.
D17 active  He wants to see the unified manpage/spec before the keys are built.
D18 active  The modes are to be consistent and easy for an experienced vi user; differ only in
            the ways that are least astonishing.

## Standing rules

R1  Repetition must pull its weight.  Cut a repeat unless it is needed for pedagogical or
    rhetorical reasons; offer each cut as a chunk so he can keep the mentions that matter.
R2  Named examples and anecdotes stay (Carignan memo header, Kabira / Ericsson, Metcalf).
R3  Front and back matter in the house voice; the middle Parts stay in specification voice.
R4  I determine the canonical figures and show the working.

## Research tasks (kept, with sources, under review/research/)

T1  Metcalf (April 2013): the actual restoration, what was done in the days after, and why it
    was fast; compare Moore County (December 2022) and other incidents where a lost transformer
    took long, and what made the difference (spares, preparation, mutual-aid pools).

## Foreword review, 2026-12-12 (review/00-foreword.proposals.json, decisions in its .state.json; committed 65c0661)

All seven changes accepted (nine edits).  His differences and the rulings he stated:
D19 active  "A trap in our own design" is out: do not talk the design down.  Say what is accurate (the fifth malfunction
            is not happening today) and present the fix as the point.  (Change 4; house voice, takes the win.)
D20 active  Give the reasons, all of them.  He added to "why 12 / 12.5 Hz rather than 16.7 Hz": the exact 5:1 and 4:1
            ratios, eddy loss lower again than at 16.7 Hz, and the cheaper steel it enables.  (Change 5.)
D21 active  A ratio must say what it is measured from.  "Sixteen to twenty-five times" now reads "sixteen times from
            50 Hz and twenty-five times from 60 Hz"; the 1.8 / 1.9 times against 16.7 Hz is stated beside it.  (Change 5.)
D22 active  Metcalf and Moore County replaced with what happened (see research/T1-...md).  "About four weeks" still
            rests on one secondary source: find a primary one.  The "hot afternoon" illustration was accepted.

Candidate principles for Step C (not yet his rules; evidence: D19 to D21):
P?  Never describe the book's own design as a weakness in the front matter; state the finding and the fix.
P?  Every ratio or percentage names its base; every comparison names what it is compared with.
P?  When he states a reason, the sentence carries the whole reason, not only the part I chose.

Tooling note: a proposal that holds several edits needs `review reply N --edit K`; the inline diff
(red deletions, green insertions, Myers' algorithm) is in winmore from 2026-12-12.

## Figures form, 2026-12-12 (answers: review/figures-answers-2026-12-12.json; working: review/figures/)

D23 active  Recovery claim: drop the multiple ("40x") everywhere; state 1-14 days and the two real incidents (Metcalf, Moore County).
D24 active  Lead time: "6-18 months everywhere", BUT his comment rules: "each figure is circumstantial; make the figures accurate,
            and state under what circumstances."  Parts I and II cite 2.5-4 years for a new large unit, so each figure must carry
            the circumstance it holds in (new large unit ordered from scratch; replacement of a destroyed unit; ...); to settle with him
            chapter by chapter, with sources.
D25 active  Mass: 3.5-4.0 (Part II) chosen; comment: "show the calculations, use the accurate number for the context and make
            sure the context is at hand."  Note 3.5-4.0 matches the CORE STEEL mass (105 t / 28 t = 3.75 in the Part IV table); the
            active part is 3.3 to 3.9 and the installed unit about 3.2: each is stated with its context and its working.
D26 active  Cost: leave as is, but "figure out the true figure and use it in both places, or if the figures differ, give enough
            context to justify it."  The 5-10 % and 8-12 % are both the ester fluid's share of the new unit (computed 6-17 %,
            centre about 10 %); the unit itself is 2.4 times a GOES unit.  Both with their context.
D27 active  The no-load loss is said in Parts I and II: matches per kilogram; the unit has about three times the no-load loss.
D28 active  Core loss: keep the sheet at 0.5-0.8 mm and recompute (lower bound falls); "make the numbers fit the calculations and
            specifications."  Recomputed: 0.51 W/kg (0.5 mm) to 0.89 W/kg (0.8 mm), by thickness in FIGURES.md.
D29 active  Efficiency: "figure out the accurate value and use it": per size, from the table (99.23 % at 50 MVA, 99.35 % at 100 MVA),
            not a class range of 99-99.5 %; where a class range stays, it is cited to the table.
D30 active  All five arithmetic corrections applied: stability 1,592 and 6,631 MW and ratio 4-5; Ferranti 0.93 % (1.0 % at 12.5 Hz);
            16-25 times; compound cost $550-$2,150 and $28-$108 per household (for 10-50 kW); say once 474 V AC peak, 472.4 V DC bus.
D31 active  Compound: 10-30 buildings, 10-100 kW; Part II's cost re-worked for 100 kW (my extrapolation at the book's own $ per kW,
            shown in FIGURES.md, flagged as an estimate).
D32 active  Installer training 2-4 weeks, winders 3-6 months, everywhere.
D33 active  GOES mills: "about a dozen" everywhere now; research a counted list (task T2).
D34 active  Metcalf research (T1) is done before Part I's review.

Standing rule from this form (his words, all four comments):
R5  Every figure states its circumstances and carries its calculation; the same quantity may take different values in different
    contexts, and the context must be at hand in the sentence.  There is no single number to pick where the contexts differ.

D35 active  (2026-12-12, Part I review) The 6-month end of "6-18 months" is dropped: his words, "if sources only go 12-18 months,
            go with that. if we calculated 6 months somehow, show that work."  No calculation exists (Part IV states 6-18 months four
            times with none; none in compute.py).  Use 12-18 months for producing a new 330-750 kV unit (Ukrainian government via
            DIIS, 2026) and 36 months or more for an order placed today (DOE 2024), each with its circumstance.  Revises D24; every
            later Part's "6-18 months" gets the same correction when reached.

R6 standing (2026-12-12, Part I, his words: "honest account and plainly are also slop"): the words and phrases "stated plainly",
    "plainly", "honest accounting", "honest account", "realistic accounting" are slop wherever they appear: cut them or say the thing
    itself.  Grep every Part for them (and "frankly", "candidly", "to be clear") and offer each as a `tone` chunk.

D36 active  (2026-12-12, Part II change 1, his words: "as long as the cost analysis is accurate, we aren't hiding it.")  The book carries a
            lifecycle cost comparison of the 12 Hz unit against a GOES unit, accurate and in plain view: first cost (about 2.4 times,
            $3.0-5.2 M against $1.2-2.2 M at 50 MVA), extra losses (388 kW against 205 kW full load; 99.23 % against 99.59 %; about
            0.75-1.0 GWh a year; $1.1-3.7 M over 30 years undiscounted on my assumed 50-70 % loading and $50-120/MWh, to be replaced by
            sourced assumptions), set against availability (2.5-4 years in the queue against months).  "About three times the no-load
            loss" is the midpoint of a range of about 2 to 4 (0.51-0.89 W/kg).  Placed in Part III's efficiency chain with a pointer in
            Part I.  Details tbd: the loading profile and energy price to use.

R7 standing (2026-12-12, Part II change 11, his words: "if isn't replacing a36; a36 is only to be mentioned once or twice as being dismissed due
    to magnetic aging, if it is mentioned in the book at all.")  IF steel is not presented as a replacement for A36.  A36 appears once or
    twice in the whole book, only as dismissed because it ages magnetically, or not at all.  Every other A36 mention, the section
    headed "Why Raw Structural A36 Plate Fails", and the A36 aging-cost figure ($500K-$1M+) are offered as `cut` chunks in their Parts.
    Scope settled (his words, 2026-12-12: "anywhere in the book, a36 is not the topic"): R7 holds across the whole book, not only this paragraph.
    Of the 14 mentions (Part I 1, II 4, III 1, IV 2, VI 6) at most two stay, each only as the steel dismissed for magnetic aging; the rest are cut chunks.

STATE at pause (2026-12-12 night)
  Done and committed: Foreword (7/7), Part I (10/10), Part II (39/39).  Part II follow-up (review/02-white-paper.followup.json, 2 changes:
  the lifetime-cost table with NOES and no A36, and the A36 section reworded) is open in a winmore window, undecided.
  To do next: (1) the two Part II follow-up changes; (2) Part I follow-up: take out "in the same pit" (hydro generator; unsupported) and
  change "about three times the no-load loss" to the 2-4 range with a pointer to the lifetime cost (D36); (3) Part III onward in book order,
  with the A36 cuts (R7), the slop words (R6), the lifetime-cost and efficiency chain (D36), and the Part II/III distribution lead-time
  conflict ("12-18+ month queue" against "weeks to months"); (4) T2 mill count, T3 NOES (notes done, no counted mill list), T4 grid-cost
  model (corridor first; denominator source still missing); (5) bibliography pass with [n] markers; (6) Step C principles.

D37 active  (2026-12-12, his words: "we don't need all tables in the book, but the calculations should be in the appendix so people can see our
            work, and we should use the script to generate any desired comparisons.")  Appendix B, "Calculations: Showing the Work", is
            GENERATED by calc/model.py (python3 -I calc/model.py --appendix; make calc) and holds the worked calculations (core loss,
            one 50 MVA unit over 30 years, conductor metal and voltage, transmission limits), not every table; any comparison he asks for is
            produced by the script (first: the 30-year total of GOES at 60 Hz, NOES at 60 Hz, NOES at 12 Hz and IF steel at 12 Hz).
            Details tbd: which further tables, and the NOES-at-60-Hz inputs, still ASSUMPTION.

D38 active  (2026-12-12, his words: "i want total system figures not just a single 50 MVA transformer; and do it for typical transformer sizes"; "i want whole
            system pricing, based on typical systems, let's say, america, germany, zambia, hong kong, japan"; "we want tco here": "factor in cost of
            inventory on hand to replace broken part, maintenance costs")  Appendix B prices whole systems (not single units) as TCO: purchase + losses +
            maintenance + spares inventory, over 30 and 60 years, for the five systems.  Done so far: the transformer fleet per 1,000 MW by size
            (section 7), the corridor with series compensation and HVDC (8, 8b), HVDC converter losses.  Details tbd: the five systems' peak loads, corridors
            and prices; maintenance and spares inputs (sourced); HVDC reliability (his recollection that HVDC "broke down too often to be feasible in
            Africa" was NOT found in the book or in the chronicle search; to be sourced or dropped).
