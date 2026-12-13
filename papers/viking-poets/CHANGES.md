# 2026-12-13 — Licence in the front matter (rev 22)

The copyright page (PDF and HTML) no longer says "All rights reserved" and no longer cites the
Open Publication License (a first version of this change used it with Option B; Creative
Commons does the same split, since a licence binds those it is granted to and not the author).
It now carries CC BY-NC-ND 4.0 in brief: sharing unchanged, with credit, non-commercially;
commercial publication and any paper edition for sale reserved to the copyright holder.
The full legal code (about 2,600 words) is a new last appendix, "The Licence"
(`chapters/12_appendix_4_the_licence.md`, id00210), reflowed from creativecommons.org's
plain-text legal code, with its clause nesting (a., 1., a., i.) kept as indented, hanging-label
levels through `licitem` and `licpara` in `book.header.typ` and `book.html.typ`.

# 2026-12-13 — Nineteen megabytes (rev 21)

A sixth section in Appendix C, §C.6 "Nineteen megabytes," prompted by a post on X by bebu
(13 December 2026) about Curtis Siemens, "Fixed Memory, Long Context: Semantic Gravity Fields
for Unmodified Language Models," arXiv:2612.17084 (10 December 2026). The post, its replies
and the whole paper were read.

## Appendix C

- **§C.6 Nineteen megabytes.** A fixed 19 MB resident state at every length to 4M tokens: a
  field that merges and never evicts (the lossy compression of Chapter 2), an orbital memory of
  exact statements on disk with retired copies of updated facts (the scroll; Appendix B Layer 2),
  a surprisal gate on what is written (Appendix B, salience), and recall rebuilt in the context
  the statement was first read in (the key and the lock, §C.4). The error analysis, with the
  store delivering and the model fumbling, is set beside Chapter 6.
- Only the findings that match the book are used; the paper's other claims are not assessed. Note `[^sgf]` gives the citation, the post, and that the figures are the author's own.
- Five one-line extras from the same paper close §C.6 for volume 2 (the anchor, provenance on every record, the swept recalled pool, thinking on, forgetting by use).
- The opening says "six of our favorites"; the chapter-argument line, the sidecar tagline, the
  README line and the outline were updated to match.

# 2026-12-02 — The closed loop, measured (rev 20)

A fifth section in Appendix C, §C.5 "A closed loop with good morale," prompted by Valerio
Capraro's post on X (2 December 2026) about Kong, Lai, Piao and Evans, "Multi-large language
model systems exhibit robust semantic collapse," *Nature Machine Intelligence* (1 December
2026). The post and its replies, the paper's page on nature.com (abstract, figure titles,
extended-data captions, author, funding and code notes), the README of its code repository,
and the arXiv abstract of the "fault lines" paper Capraro's phrase comes from were read. The
body of the paper is behind the paywall, and the free reader link in the post would not
render in the browser, so every figure is from the abstract and captions, and the note says so.

## Appendix C

- **§C.5 A closed loop with good morale.** Three agents in a closed loop for up to 1,000 rounds:
  more words, less meaning, across model families, through thirteen interventions (the
  Simon, Pearl and Mayo personas among them). That is the "recursion with nothing outside it"
  of Chapter 7 and the "closed loop with good morale" of Chapter 6, measured. Two details
  favor the book's stack: removing the agents' retrieval memory made the meaning narrower
  (Chapter 2, Appendix B Layer 2), and human threads stayed more varied (Chapter 1, the
  dark room). Set beside §C.3: the anchored Cambridge loop climbed, the unanchored Chicago
  loop collapsed.
- The reply that the paper tested only "small models that are years behind the frontier" is
  answered in passing, in the body and in note `[^capraro]`: the 1,000-round runs include
  GPT-5.6 Terra and Claude Sonnet 5, which the paper calls frontier models.
- The opening says "five of our favorites"; the chapter-argument line, the sidecar tagline
  and the outline (`s:id00208`) name the new section.

## What was left out, and why

- **The rest of the paper's mechanism** (tail tokens thinning, attention heads, a drift in a
  shared semantic direction, Fig. 4): known only from a figure title, so not described.
- **Capraro's "Epistemia"**, the fault-lines paper's name for the condition: not needed for
  the win, and it belongs with Chapter 7 if it is used in volume 2.

## Build

`make build` with the buildabook of rev 19; the spine in `cover.typ` widens to 0.77 in (308 pages). `make readme` is not run: since the sidecars lost `Title:` it writes empty chapter titles, so the README keeps its text and only its dates and the Appendix C line are changed by hand.

---

# 2026-11-27 — The victory lap (rev 19)

A new Appendix C, "The Victory Lap: Predictions Confirmed," with four of our best calls, each a
section (§C.1 to §C.4) written in the house voice: remember when we said that, and now someone
else says nearly the same thing. It was prompted by "Plato's Key" (Hazy Research, Stanford,
25 November 2026) and the X thread announcing it. The post, its linked article and the
papers its first reply cites were read; the article is the source cited for its figures. The
thread's one visible reply is cited, with who wrote it. The full pass over every confirmation in
the history is left for volume 2.

## Appendix C

- **§C.1 Three people, one notebook.** Karpathy (2 April 2026), MemPalace (6 April) and
  OpenClaw (early 2026) arrive at the notebook layer of Chapter 2 and Appendix B.
- **§C.2 The room that was there all along.** The Anthropic global-workspace paper (6 July 2026):
  the workspace of Chapters 3 and 7, grown by the machine on its own.
- **§C.3 The critic is the ceiling.** The Red Queen Gödel Machine (Cambridge, July 2026): the
  Chapter 6 claim that verification, not generation, is the binding constraint, measured.
- **§C.4 The key and the lock.** "Plato's Key": the retrieval key of Chapter 5, with dark memories,
  the convergence of the Introduction, Mozeson's method, and Neuralese.

## Pointers from the chapters

One parenthetical sentence each in Chapter 2 (after the map-and-territory paragraph), Chapter 5 (after
"The melody is a retrieval key") and the Interlude on Beauty (after the Mozeson sentence), ending
"see Appendix C, §C.4."

## Mozeson

The Interlude's sentence that the Mozeson passage "is a claim about how the method fits the mind, and
not about where the method ends up," and the closing clause of note `[^cornell]` ("and does not
endorse his conclusions"), are removed. The author's decision of 2026-11-27: the correspondences are
real and Mozeson was onto something. This supersedes the cautious wording of revs 16 and 17.

## Jacket copy

A new last paragraph in the Primary blurb: "Since it was released almost a year ago, new research
papers have been confirming the insights and theories in this book. The Viking Poets knew."

## What was left out, and why

- **Other confirmations** (van der Giessen, Ataraxos, the 2026 grammar and prediction studies, Laya,
  GLM-5.4, Sawyer): listed in one line each at the end of Appendix C as a teaser, to be discussed in
  volume 2; they are already in their chapters.
- **No outside citation for "Neuralese is real, and it is Mozeson's technique again."** It is the
  author's own reading and observation, stated plainly in §C.4 with its examples (Scandza from
  *shakan* and *yatsa*, Berig from *gever*, Sakya and Ikṣvāku against Yitzchak), and the author is the
  source. The Bantu line is his statement and has no example yet.

## Build

buildabook 0~git20261127.7393f3e (static build, 256 MiB stack), installed into `$HOME/.local`; the
previous binary is kept beside it with the suffix `.old-2026-11-27`. The unchanged book rendered
byte for byte the same under both. `book.header.typ` and `book.html.typ` now pass `pgan` and `pageof`
to cmarker, which the section anchors need. The `Makefile` runs `buildabook typst` before
`buildabook pdf`, because the `pdf` stage only compiles what the last `typst` stage wrote. Run `make`.

---

# 2026-11-25 — The loop and the daydream (rev 18)

Three small additions prompted by Zhipu's GLM-5.4 post (23 November 2026) and the Hacker
News thread around it. The thread was read for its arguments and the post it links was read
in full; the post is the source cited, and the commenters are not cited. The new material
confirms what Chapters 3 and 7 already said and closes a gap in Chapter 3 and Appendix 2,
which both leaned on the model's "fixed internal depth."

## Chapter 3: the strip and the daydream

One paragraph after the flight-strip passage, with two footnotes.

- **The loop transformer.** A block of layers run more than once makes depth something
  builders can add. The depth that ran out is no longer a fixed constant. The vendor's own
  figure (chains of thought ten to fourteen per cent shorter in a controlled comparison at
  thirty billion parameters) is quoted with its limits.
- **The trade.** Reasoning moves from the page into the loop. A written step can be read by
  someone else, and a second pass through the same layers cannot. That is the strip traded
  for the daydream, in the chapter's own terms.
- **Daydreaming (the author's addition).** People made the same trade: working memory is
  bounded, and a mind with nothing to write on drifts into private iteration. A fixed bound
  keeps it short. Do models daydream? Once the loop is unbounded, yes. This is stated in the
  author's voice as a proposal, and both footnotes say the vendor and the paper do not make
  it. Killingsworth and Gilbert (*Science*, 2010) are cited only for the fact that
  mind-wandering is common and measurable.

## Appendix 2, Layer 3

A qualification to "the model's fixed internal depth" and a sharper design rule: extend the
depth if you like, but keep the intermediate state where the verification layer can read it.

## Chapter 7, Narcissus

The vendor's admission that its model "tends to get caught in overly long 'marathon thinking'
loops," set beside its claim that the same reflection improves accuracy, as a present-day
case of a loop with no outside reference. Those loops are on the page, so the failure
named is that nothing outside them says stop, which is the book's reading and not the
vendor's.

## What was left out, and why

- **The thread's commenters.** The 100,000-token "plan, verify, re-plan, re-verify" report,
  the reading of "generalized coding" as code used as long-term memory, and the monitoring
  concern attributed to a leak about another lab are anecdotes or one commenter's
  interpretation. They agree with the book, which is the reason to be careful with them.
- **A claim that marathon thinking is the unbounded daydream.** Those loops are visible
  tokens, not hidden-state iteration, and Chapter 7 says only that the failure is shared.
- **The editorial review's findings.** A full review of the book was run alongside this
  change and is being taken up separately. None of it is applied here.

## Build

Markdown only. Footnotes use named labels (`[^loop]`, `[^wander]`, `[^looped]`,
`[^marathon]`), so no existing footnote label or hand-written "note N" reference changes.
Run `make`.

---

# 2026-10-27 — The psychology follows the engineering (rev 17)

One paragraph and four footnotes added to the Interlude on Beauty, after the paragraph
that closes the grammar history, so that the engineering story (generation lost,
description won) now has its psychological counterpart: the claim about the mind inside
the generative program has taken damage in 2026, in specific places and by specific
amounts.

## Interlude: what the 2026 studies do and do not say

- **Cornell (Christiansen and Nielsen, *Nature Human Behaviour*, 21 January).** Linear
  chunks of word classes, many of them non-constituents, are primed like stored units.
  The text says the trees now have company, not that they are gone. The footnote quotes
  the authors' own hedges ("cannot capture *all*," "*might* even be possible") against the
  viral "Chomsky was wrong."
- **FAU and Heidelberg (Krauss, Schilling et al., *NeuroImage*).** Prediction is
  measurable, before and after word onset, in step with a language model's
  probabilities. The footnote carries Schilling's own limit: similar results do not
  automatically mean the same mechanism.
- **Zou, Poeppel and Ding (*Nature Neuroscience*).** Brain surprisal tracks an LLM's
  inside a phrase and weakens across a major boundary. This is the actual source of the
  "structural predictor" idea, and the paragraph credits it to a listener predicting
  within a structure.
- **Goldstein et al. (*Nature Communications*, 2025).** The model is not flat in the
  sense the popular contrast implies: its layers line up in time with cortical stages.
  Cited with the Google Research overview's own statement of what still differs.

## Mozeson

Mozeson is named once, as a classical linguist working with stored, reusable pieces, and
Edenics once, as that comparison method fitting how a brain stores and matches patterns.
This is a deliberate, limited step back from rev 16's "What was left out": it claims a fit
of method to mind and endorses no conclusions, and the footnote says so. The verdict on
Chomsky stays out for the reasons rev 16 gave.

## What was left out, and why

- **"The mental map of the whole conversation."** No source consulted shows it. It came
  from an AI-generated summary that merged several studies, and it is not in the text.
- **Social media and video posts as citations.** Followed for the misreadings they spread,
  not cited. The Hacker News thread was read for the arguments (hierarchical structure
  dependence against probabilistic processing, and the equivocation over the word
  "grammar") and is not cited.
- **Antonello (*eLife*, 2026)** on whether apparent prediction reflects the statistical
  structure of language: seen only as a snippet, so not used.

## Build

Markdown only. Run `make`.

---

# 2026-10-04 — Generation lost, description won (rev 16)

Material carried over from the HBNF history, which traces seventy years of formal
grammar and ends against Chomsky. The structural argument is taken up in three places;
the personal verdict on Chomsky and the vindication of Mozeson are not. Chomsky gets
full credit here, because the hierarchy is what makes the whole drift describable in
the first place, and a book that gives Keats his best case cannot do less for the man
who turned language into a formal object.

## Interlude: the second monument to the inverse problem

Two paragraphs after the Kolmogorov passage, which is where they belong, since that
passage already establishes the asymmetry and the fractal-compression history as its
first monument. **The grammar history is a larger one and took seventy years to
build.**

- **The generative program, credited properly.** Chomsky asked how a person produces
  sentences never spoken before and answered that a finite rule set generates the
  infinite legal ones. It turned language from a pile of examples into a formal
  object and gave computing the ladder every parser sits on, almost always the
  context-free rung. The first generation of engineering took him at his word and
  built generators.
- **Then the useful work drifted toward the inverse.** The notation that reached
  ordinary people came through the network standards rather than the compilers, since
  what a protocol author needed was a way to say exactly which bytes a header may
  contain so that two implementers could not silently disagree; it specifies a
  language, builds no automaton, and permits ambiguity. The notation that finally
  settled ambiguity for programming languages replaced alternation with ordered
  choice, and its founding paper called itself a recognition-based foundation in the
  title. **Generation lost. Description won.**
- **And it does not contradict Chapter 4.** This needed getting exactly right, because
  "structure is a generator" and "generation lost" look like a collision and are not
  one. A compact generator is the best thing a maker can have; the error is supposing
  the grammar's job is to run it forward. Nobody needs a machine for producing legal
  sentences, since the writer already has one. **What everybody needs, standing in
  front of a finished artifact somebody else made, is a way back to the rule it
  obeys**, and that is the direction with no general procedure.
- **Which lands on Snorri, and this is the part worth having.** The kenning system is
  a generator the listener must invert, which is exactly why Snorri counted how many
  substitutions an audience could be expected to unwind before the chain came apart.
  **He was measuring the practical depth of an inverse problem, in the thirteenth
  century, for an audience in a hall.** The standards author doing the same arithmetic
  about a mail header seven hundred years later is in the same trade, which is making
  the inverse tractable for somebody who was not present when the rule was chosen.

New note `[^grammar]`: Chomsky's *Syntactic Structures* (1957) and the 1956 hierarchy
paper, RFC 822 through RFC 5234 for the protocol notation, and Ford (2004) for ordered
choice, with the explicit statement that none of the drift refutes the generative
program.

## Chapter 6: the same ordering, from a field that owes the argument nothing

Two paragraphs after the synthesis about a rising standard over a fixed anchor, before
the limit that hands to Chapter 7. The Red Queen section already says the book's claim
is that generation is not the binding constraint and verification is; this is that
claim turning up independently in formal language theory.

**What makes it the same finding rather than a pleasing parallel is what a description
is for.** The protocol notation exists so that two implementers cannot silently
disagree about the bytes on the wire. That is not a modelling instrument but a checking
instrument, and the field reached for it at the moment its problem stopped being how to
impress compiler writers and became how to coordinate strangers who would never meet.
New note `[^descriptive]`, which points at the interlude for the sources and keeps only
the two points this chapter needs.

## Chapter 5: the round trip, which catches loss rather than damage

One paragraph after the semantic-checksum material and its SSD implication. **Internal
consistency catches damage. It does not catch loss.** To catch loss you need a round
trip: hand the artifact to whatever claims to have understood it and see whether it
hands the thing back unchanged. Ordinary parsing cannot, because it keeps what the
grammar was told to care about and discards the rest, so the comments go, and the exact
spelling of a literal goes, and the blank line that grouped three clauses goes, and
none of it is missed until somebody needs it back.

Tied to the controllers, who met the same failure from the other side: an automation
effort told after the fact that the paper strips had been carrying functions no
requirements document ever captured. **A format that survives the round trip has proved
that the parse took nothing the author put in, including the things the author never
thought to declare as important**, and for a store meant to hand what people wrote to a
reader who was not there, that is the acceptance test. No new note; the Mackay and
Hughes citations already stand at Chapter 3, note 2.

## Appendix 2: Layer 4 gets its acceptance test

Three sentences appended to the Layer 4 paragraph, which previously ended on the
retrieval-state cue. The layer had a mechanism and no test. It now has one, and the
test is a round trip rather than a consistency check.

## What was left out, and why

The HBNF history closes on Isaac Mozeson, whose *The Word* (1989) traces all languages
to a single source, and it reads the descriptive turn as a vindication of him against
Chomsky's dismissal. That reading is not carried into the book. The methodological
observation it rests on, that describers were doing the more useful work, survives
perfectly well on the formal-grammar evidence alone, which is what the new material
rests on. Edenics itself is rejected by historical linguistics, and a book that spends
Chapter 7 on the boundary between the prophet and the madman and on the hazard of
overfitting to dense symbols cannot import a rejected etymology as a vindicated one
without answering for it at length, which would be a different book. The personal
verdict on Chomsky goes with it for the same reason rev 13 gave Keats his best case.

## Build

Markdown plus four `.desc` files and `README.md`. No new documents, so `book.typ` and
the `Makefile` manifest are untouched. No PDF or DOCX; run `make`.

---

# 2026-10-04 — Theory of mind becomes a thread (rev 15)

Theory of mind was in the book once, in a single paragraph of Chapter 1, carrying no
weight and never returning. It is now a thread running through Chapters 1, 3, and 7,
with the Stratego result as the measured case and two myths doing structural work
rather than decoration. The trigger was the Ataraxos paper; the material had been
queued independently.

## Chapter 1: the shield, and three jobs for one faculty

Two paragraphs after the theory-of-mind passage.

- **You cannot look at another mind.** Perseus could not look at Medusa either, and
  what Athena gave him was not a better eye but an instrument: he watched her
  reflection in the polished bronze and struck while she slept, because he did not
  need to see her, he needed to know where she was. That is the permanent position of
  every mentalizing creature. The other mind is never available for inspection; what
  is available is a reflection assembled out of the set of a man's shoulders, the
  direction of his glance, the half second before he answers, and the model you have
  been keeping of him since you met.
- **The three jobs separated**, because the chapters ahead treat them in different
  places and the field treats them as different problems: what the other party is
  holding; what he is holding about you, which opens a regress; and the same
  instrument turned around, which is self-knowledge. The position taken is that these
  are one architecture seen from three angles and that a system built to do the first
  properly will turn out to hold most of the apparatus for the other two. **Marked in
  the text as a prediction and not a result.** Forward references to Chapter 3 for
  which rung carries the work and to Chapter 7 for the regress.

New note `[^gorgon]`: Apollodorus 2.4.2 and Ovid *Metamorphoses* 4.772–803, both of
which have Perseus watching the reflection to avoid a fatal direct look and killing
her with the adamantine sickle while she sleeps. **No ancient source has Medusa
killed or petrified by her own reflection**, so the note states the sources and the
sickle and leaves it there; the folk version is foreclosed by the last clause without
being named, since the reader of a first edition has no earlier reading to correct.

Note `[^tom]` extended. The Baron-Cohen deficit framing stays cited, since it is the
influential one, but it no longer stands unqualified: the work runs on two rungs, and
a difference in which rung is load-bearing is not an absence of the faculty. Someone
who reaches an accurate model of another person by running hypotheticals and checking
them has not failed to mentalize, he has done it on the expensive rung and paid for
it.

## Chapter 3: mentalizing on two rungs, and both halves installed on purpose

**The limiting case of the ladder's governing property is another mind.** The property
is that the cheaper the rung, the less able it is to detect its own inapplicability.
With another person the thing the cheap rung cannot represent is not an absent egg or
a lamp at a finite distance but an absent belief, and a belief leaves no mark on the
visual field. One paragraph inserted at that point, which also sets up the Beilock
material following it, since it closes on the fast rung's inability to report that it
is the wrong rung.

The two rungs distinguished properly: the fast version that winces when somebody else
touches the stove, excellent across its training distribution and blind at the edges,
which is why a confident misreading of a stranger feels from the inside exactly like a
correct reading of an old friend; and the slow version that builds the model offline,
in words, by hypothesis and check. **The second is not the first done better. It is a
different rung, with its own cost and its own failure mode.** New note
`[^mentalizing]` with Apperly and Butterfill (2009) for the two-systems literature and
Milton (2012) for the symmetry of the resulting misunderstandings.

Then the Ataraxos section, five paragraphs, placed immediately after the paragraph
about the model having grown both halves without anyone designing them, because the
contrast is the point: that paragraph says the improvisation lacks the controllers'
discipline, and this one is the disciplined version.

- **The setting.** Stratego, perfect recall and radically imperfect information, both
  armies face down, a piece identified only when made to fight, hidden arrangements
  past ten to the sixtieth. Beyond the methods that settled chess and beyond those
  that settled poker, and it had stayed beyond them.
- **The architecture is this chapter's two halves, named and kept separate.** A
  blueprint learned by self-play, which is *hexis* in the sense already developed,
  pruning the space before anything slower sees it; and a decision-time stage where a
  generative model spreads probability across the arrangements consistent with what
  the game has revealed, and the system looks ahead through them. The blueprint
  supplies the short list that scans. The planner does what deliberation does, which
  is to represent what is not there.
- **The number, and it leads.** One week on sixteen H100 GPUs for under eight
  thousand dollars: roughly a five-hundredth of DeepNash's compute, a thirtieth of the
  self-play games, a hundredth of the training examples, for strictly greater playing
  strength. **A game that had held out against the largest machines in the world went
  down to a rack a university lab can rent for the price of a used car.** The gain did
  not come from a bigger pattern matcher but from a smaller one with a page in front
  of it, and the ratio is what this book's central claim looks like once somebody
  prices it.
- **First caution, and it inverts the obvious reading.** The pure-pattern route had
  already been tried here. DeepNash was built to approach unexploitability by learning
  alone, deliberately without search, and that was the claim made for it; it reached
  strong-human level and stopped. So the lesson is not that hidden information suits
  pattern matching after all. Pattern matching was the right instrument for one job
  inside the problem, forming the prior over what cannot be seen, and the wrong one
  for acting on that prior. **Neither rung arrived alone.**
- **Second caution, and the paper narrows it.** An equilibrium strategy is built so
  as not to need the second order: play unexploitably and it stops mattering what the
  other side thinks of you, which settles the regress by buying it out rather than
  running it. But the same parts were turned on Hanabi and dou dizhu, and Hanabi is
  cooperative and almost nothing else, the whole game being what a partner will infer
  from a move not yet made. It has been the field's standard test for years for
  exactly the recursive capacity Stratego lets a player sidestep. **One architecture
  covering the adversarial, cooperative, and team cases is the first real evidence
  for the Chapter 1 position**, and it is called evidence rather than demonstration.
  Closes on the ladder: a blueprint cannot represent what it cannot see, any more than
  Tinbergen's goose can represent an egg that is no longer under her, and **the
  generative model is an organ built for nothing else.**

New note `[^ataraxos]`, verified against the paper rather than the coverage: Sokota,
Vinitsky, Hu, Fan, Kolter, and Farina, "Scalable Decision-Making for Games of
Imperfect Information," *Nature* 658 (2026): 55–59, 30 September 2026, with the
affiliations as the paper gives them, the eighty-five per cent effective win rate, the
163 million self-play games, the fifty billion training examples, the two GPU
allocations, and the three ratios against DeepNash. Perolat et al. (*Science*, 2022)
for DeepNash and its no-search claim, which is what makes it the right comparison.

## Chapter 7: recursion, the horizon, and Narcissus

Five paragraphs after the passage where the watching mind arrives in silicon.

- **Self-monitoring is the Chapter 1 organ with its sights reversed.** The self that
  post-training installs does not monitor by some new means invented for the purpose.
  A model that flags its own compliance with an argument it does not hold is doing to
  itself exactly what it does to a user, which is to infer a state from evidence
  rather than read it off directly. Which is why the two capacities arrive together in
  the base-model comparison and why they are so hard to separate in people.
- **And an instrument that can be pointed at its own output can be pointed at that
  output in turn**, which is recursion. The regress is unbounded in principle and
  sharply bounded in practice, with the working ceiling at two or three levels and the
  fall-off tracking the capacity of the workspace rather than any difficulty in the
  idea. The reason is the subject of the whole book: every level is a model, every
  model is lossy, and a model of a model is lossy twice.
- **The resolution loss is not a defect.** Detail falls off toward the horizon and the
  haze there is not a failure of the eye; the far hills are genuinely present and
  genuinely less resolved. **Full-precision recursion is prohibitively expensive and
  no working system of any kind has ever paid for it:** not the skald, whom Chapter 4
  shows Snorri counting substitutions for; not the negotiator; not the Chapter 3
  systems, which buy unexploitability by solving for a fixed point precisely so they
  never climb the ladder. The engineering question is never how to prevent the
  degradation but where to put the floor.
- **The interlude's corridor, read from the other side.** What makes two facing
  mirrors worth standing in is not that the regress is infinite, because it is dimming
  by a fixed factor at every bounce. It is that a very small apparatus throws off more
  depth than anyone can follow, and the dimming is the reason there is anything to look
  at.
- **The failure mode is unanchored recursion, not shallow recursion.** Narcissus is
  not mistaken about what he sees; he is mistaken about what it is evidence of, and he
  starves in front of a perfectly accurate reading of a surface that is only himself.
  Which is this chapter's own sensor with no reference sample, and Chapter 6's closed
  loop with good morale, and it is why every tradition put the anchor outside the
  loop. **The forty-year specification is not a waiting period for the sake of
  dignity; it is a requirement that the reflection be checked against something that
  was never in the mirror.**

New notes `[^recursion-depth]` (Stiller and Dunbar 2007, Dunbar 2000, with the stated
caveat that reported ceilings vary with method and that the argument needs only that
the ceiling is low and moves with memory rather than intelligence) and `[^narcissus]`
(Ovid *Metamorphoses* 3.339–510, with the note that Narcissus does not at first know
the face is his own, that the vanity reading is later and thinner than the text, and
that the loop-with-no-reference reading is this book's and not claimed as Ovid's).

## Footnote keys

All six new notes use descriptive keys rather than numbers: `gorgon`, `mentalizing`,
`ataraxos`, `recursion-depth`, `narcissus`. Chapter 1 already had `tom` and
`spirit-time`, so the convention existed. The reason to extend it is rev 8: that bug
was a numeric collision between two definitions sharing `[^34]`, and inserting numbered
notes into the middle of three chapters is exactly the situation that produced it.
Named keys cannot collide by accident, and definitions were placed in reference order
so the rendered numbering stays sequential.

## House style: four stray em-dashes, reported not fixed

Rev 14 recorded that the only em-dash remaining in the book was the one inside the
Keats quotation, and that the house-style check expects exactly that one. That is no
longer true, and it was already not true before this pass. The book now contains
twelve. Five are the `> — Author` epigraph attributions in Chapters 3, 4, 5, the
interlude, and the appendix, which are a separate convention and presumably fine. Two
sit inside quotations and are therefore correct on the rev 14 rule: the Keats, and a
dash inside the Nebuchadnezzar inscription in the appendix. **The remaining five are
genuine prose em-dashes, all of them in Chapter 3**, three in the connectome paragraph
in the body and two in note 13. They
are left alone here rather than swept into a content pass; `0005-house-style-em-dashes`
in the patch set fixes them separately so the decision stays a separate decision.
Nothing added in this revision contains an em-dash.

## Build

Markdown and three `.desc` files, plus `README.md`. No new documents, so `book.typ`
and the `Makefile` manifest are untouched. `README.md` was edited in place to match;
note that it is generated from the `.desc` taglines by `make readme` and had already
drifted from them before this pass, so a regeneration will produce a larger diff than
the hand edit. No PDF or DOCX; run `make`.

---

# 2026-08-17 — Keats in full, and the pattern of life (rev 14)

Note 22 had grown into an argument, which is a sign it belonged in the text.
Promoted, expanded into its own section, and given the verse it was arguing
against.

## The objection, in Keats's own words

A book that sets out to demolish an argument should let the reader see it. The
section now opens with the passage itself, *Lamia* part II, lines 229–238, set as
verse: the charms flying at the touch of cold philosophy, the awful rainbow
consigned to the dull catalogue of common things, the angel's wings clipped, the
rainbow unwoven as it had earlier made Lamia melt into a shade. Text verified
against Gutenberg, Wikisource, and the 1820 Taylor and Hessey printing before
setting.

Context restored from the old note into the text: the target is Newton's prism
specifically, and Keats had said so aloud three years earlier at the Immortal
Dinner in Haydon's studio, where he and Lamb agreed Newton had destroyed the
poetry of the rainbow and drank to confusion to mathematics. The charge is stated
at full strength, that explanation is corrosive rather than merely premature, and
conceded as not foolish.

**New `verse-quote` helper in `book.typ`.** Markdown collapses soft line breaks
inside a blockquote, so quoted poetry now goes through `<!--raw-typst
#verse-quote[...]-->` with a trailing backslash on each line, indented and set
11pt italic. Compile-tested against the actual passage before commit. The em-dash
in "gnomèd mine—" is the only em-dash remaining in the book and is correct, being
inside a quotation; the house-style check now expects exactly that one.

## Three stages, and the first one is not a deficit

Sharpened. The earlier draft implied stage one was mere itch. It is not:

> That sensation is not a deficit. It is a pleasure in its own right, and a
> strong one, which is a fact Keats's model has no room for and which any angler
> or detective or cryptographer will confirm.

Stage three restated: **the answer did not close the question, it opened a
country.**

## Feynman moved into the text

The flower reply now sits in the main argument rather than a note, with the
marker of where this book goes further: Feynman argues knowledge supplies further
beauty alongside the original response; the claim here is that the original
response was a reading of the generator all along, so Keats has not overstated a
risk, he has misidentified what the response was to. New note 23 for the BBC
*Horizon* interview and Jirayr Zorthian.

## New closing section: search, find, integrate

The three-stage shape generalized, because it is the shape of wanting anything.
A glance across a room and something there you cannot name, and the not-knowing
is the most acute pleasure many people ever feel; a pursuit every culture
lengthens deliberately, because everyone understands that shortening it wastes
the best part; a consummation that resolves; and then a marriage, a child, a
life, none of it visible from the doorway. **The consummation did not end the
pleasure. It opened onto a country that could not have been entered any other
way.**

Then the general form: the searching carries its own charge and a sense of
something missing, which is why Plato made *eros* a form of lack and philosophy a
species of it; the finding resolves; the integration opens more than the finding
closed. Every stage pleasurable, no stage terminal, and a creature built this way
keeps going, which is presumably why creatures are built this way. **A mind that
took pleasure only in answers would stop at the first one.**

And the philological clincher, which the language supplies without being asked:
*yada* covers knowing a fact, knowing a person, being skilled in a craft, and
also sexual union, and Genesis 4:1 runs straight from the one to the other
without a seam. New note 24 argues the euphemism reading has the direction
backwards, since Biblical Hebrew has blunter vocabulary available and does not
reach for it, and the same root gives the *da'at* Bezalel is filled with in
Exodus 31. Wisdom courted as a woman in Proverbs 4 and 8 alongside.

Closes on the diagnosis: Keats's model treats the mind as a vessel filled by
mystery and emptied by explanation, so every answer subtracts from a fixed stock
of wonder and the philosopher is necessarily a thief. It is not a vessel but a
cycle. **The rainbow is still in the sky. We know her woof and her texture, and
she is not in the dull catalogue of common things, because nothing that has been
understood ever becomes common; it becomes a door.**

## Dawkins

Demoted to a single bibliographic clause at the end of note 22, as the
book-length version of the same case. He was carrying no weight in the argument.

## Build

`book.typ` (verse-quote helper and scope wiring). No PDF or DOCX; run `make`.

---

# 2026-08-17 — Keats named and answered (rev 13)

## Retitled: "Interlude on Beauty: The Harmony of Voices"

The old title said what the interlude sounded like and not what it was about, so
a reader scanning the contents had no way to know the book contains a sustained
treatment of beauty. The compound title fixes that without losing anything: the
full form appears on the opening page and in the contents, while `md-short-title`
strips everything before the colon, so the running header remains "The Harmony of
Voices" exactly as before.

**File renamed** `chapters/04a_interlude_the_harmony_of_voices.md` →
`chapters/04a_interlude_on_beauty.md` (and the `.desc` alongside it), with
`book.typ`, the `Makefile` manifest, and `README.md` updated. Done with `git mv`,
so the rename is staged; anyone applying this as a plain tarball extract must
delete the two old files by hand, since extraction adds the new names without
removing the old ones and the build would then include the interlude twice.

## Keats, named and given his best case

The rebuttal was in the manuscript but the target was not. Keats appeared in a
subordinate clause and his argument was compressed to the point where it could not
lose. Now stated properly, and by its best advocate: *Lamia*, 1820, aimed
specifically at Newton and the prism, charging that cold philosophy clips an
angel's wings and unweaves the rainbow, that explanation is corrosive rather than
neutral toward beauty, and that analysis leaves behind a correct description of
something that has stopped being worth looking at. Explicitly conceded as not a
foolish worry, since anyone who has watched a good line taken apart in a seminar
has felt it happen.

## Three stages, not two

The substantive correction. The passage previously described a two-state
transition, itch then satisfaction, which concedes too much: it grants Keats that
resolution is a terminus and merely argues the terminus is pleasant. The actual
structure has three stages, and the Mandelbrot set separates them cleanly because
everyone who has met it has been through them in order.

1. **The shape alone.** A lopsided cardioid with a bud and some fuzz, and the
   distinct sense that something is going on in there, an order you can feel and
   cannot state. Nobody has ever recovered the iteration by staring at the
   picture; the inverse direction is closed.
2. **The reveal.** Someone tells you the rule, and there is a release. By Keats's
   account the business ends here, wonder discharged, the object reduced to an
   example of something.
3. **The vistas, which his account has no room for at all.** You start zooming,
   and the rule you now possess generates seahorses, spirals, filaments, and small
   distorted copies of the whole set at depths nobody has finished exploring, each
   a fresh order you can see and cannot yet state, each posing the inverse problem
   again one level down.

**So the resolution does not close the cycle; it re-enters it at higher
magnification.** Which is the consonance-and-dissonance movement from earlier in
the interlude, where the resolved chord is what makes the next departure possible,
and it is why the figure for all of this is a spiral rather than a circle.
Understanding is a return that arrives somewhere new. What Keats took for a
terminus is a turn.

## The poem is evidence against the poem

Added as the closing move, because it lets the argument be pressed rather than
merely asserted. Keats made his case *in verse*. He did not write a treatise
against analysis; he wrote couplets, with the stresses placed where they would do
the most work, and the thing has survived two centuries because it was well built.
The line about unweaving lands the way it does because of meter, and metaphor, and
a rhyme arriving from the direction you were not watching, which is to say it
lands by the machinery this interlude has spent its length taking apart. **If
explanation dissolved beauty, then explicating *Lamia* would have dissolved
*Lamia*, and two hundred years of explication have left it exactly where it was.**

Note 22 expanded: Keats's actual target in the *Opticks*, an explicit
acknowledgement that his own views were more complicated than the lines alone
suggest and that reading them as his settled philosophy of science does him some
violence, and the note that they are answered here in the capacity they have long
held detached from their context. Dawkins for the book-length version, Feynman's
flower reply paraphrased, and the marker of where this book goes further:
**Feynman argues knowledge supplies additional beauty alongside the original
response; the claim here is that the original response was a reading of the
generator all along, so Keats has not merely overstated a risk, he has
misidentified what the response was to.**

## Build

`book.typ`, `Makefile`, `README.md`, and the interlude's `.desc` all updated for
the rename. No PDF or DOCX; run `make` locally.

---

# 2026-08-17 — Unweaving the rainbow (rev 12)

The sentence about being handed the equation was already in the interlude, but in
a weaker form that dropped the clause carrying the argument. Restored, and then
made to earn its place.

## The clause that was missing

The manuscript read: "the pleasure changes character: it stops being the itch of
an unsolved inverse and becomes the much steadier satisfaction of watching a rule
you now possess throw off more consequence than you can follow." Correct as far
as it goes, but it never says the thing that matters, which is that the pleasure
changes **rather than ending**. Now:

> When someone hands you the equation, as with the Mandelbrot set, the problem is
> solved from outside, and being given the equation changes the character of the
> pleasure rather than ending it: from the itch of an unsolved inverse to watching
> a rule you now possess throw off more consequence than you can follow.

## And the objection it answers

That clause commits the interlude to a position on the oldest complaint against
this kind of analysis, so the passage now takes it head on, because it is the
strongest objection the interlude faces and leaving it unanswered would be
cowardice. Keats thought cold philosophy would unweave the rainbow and the charm
would fly once the thing was explained, and anyone who has watched a good line
taken apart in a seminar knows the fear is not baseless.

The account given here predicts the opposite and, on the evidence, gets it right:

- If the response were to **mystery as such**, explanation would be fatal, since
  you cannot be mystified by what you have just been told.
- If the response is to the **ratio between a short rule and its unrepeating
  consequence**, then learning the rule supplies the missing half of that ratio
  and the response should intensify.
- Which is what happens. Nobody who learns the iteration finds the Mandelbrot set
  less interesting; the people who find it most beautiful are the ones who can
  write it from memory, exactly as the people most moved by a fugue are the ones
  who can hear the subject coming back inverted. **Understanding does not consume
  the object, because the generator was never the thing being consumed. It is a
  rule, and a rule is not used up by being known.**

New note 22: Keats's *Lamia* and Newton's prism, Dawkins's *Unweaving the
Rainbow* for the book-length version, and Feynman's flower reply from the 1981 BBC
interview, paraphrased. The note also marks where this book's claim is stronger
and more specific than Feynman's: not merely that knowledge adds a further beauty
alongside the original response, but that the original response was a reading of
the generator all along, so knowing the generator completes what the perception
was already reaching for rather than sitting beside it as a separate pleasure.

## Build

Markdown only. `book.typ` unchanged since rev 11. No PDF or DOCX.

---

# 2026-08-17 — Real math, and the inverse problem (rev 11)

## Equations now typeset as mathematics

The root cause of the brace error was that cmarker treats `$...$` as ordinary
text unless a math callback is supplied, so the book had no math mode at all and
exponents were being written as literal `^2` or Unicode superscripts inside
Markdown that then had to survive two layers of string escaping on the way into
a `<!--raw-typst -->` block. The workaround of writing `^2` removed the error and
also removed the mathematics.

Fixed properly in `book.typ`:

- **New `render-math` callback** rendering `$...$` as native Typst math via
  `eval(body, mode: "math")`. No external package required, which matters because
  `packages.typst.org` is not always reachable from a build environment; mitex
  would have worked equally well and adds a dependency for nothing.
- **Passed into the top-level `render()`** and, critically, **into the nested
  `render()` inside `process-footnotes`**, since every equation in the book lives
  in a footnote. `render-math` is also added to the cmarker `scope` so the
  raw-typst footnote blocks can reach it.
- Verified before commit: `book.typ`'s real `render-math` and `process-footnotes`
  were extracted and compiled against a stub of cmarker's raw-typst and math
  handling, using the actual footnotes from the interlude. All five equations set
  correctly with true superscripts, subscripts, radicals, and Greek.

Equations converted:

| Was | Now |
|---|---|
| `*z* → *z*^2 + *c*` | `$z_(n+1) = z_n^2 + c$`, started at `$z_0 = 0$` |
| `*r* = *ae*^(*bθ*)` | `$r = a e^(b theta)$` |
| `M = O/C` | `$M = O slash C$` |
| `1/f`, `1/f²` | `$1 slash f$`, `$1 slash f^2$` |
| `1/√2`, `45 degrees` | `$1 slash sqrt(2)$`, `$45 degree$` |

Two conventions worth keeping. Use `slash` rather than `/` for an inline solidus,
since `/` builds a fraction in Typst math and a backslash-escaped `\/` risks
being consumed by the Markdown parser before the math callback ever sees it. And
note that enabling math means a bare `$` is now significant: the book currently
contains none, and a currency figure added later would need escaping.

## Interlude: forward is cheap, backward is uncomputable

New passage after the Alexander material, which is where it belongs since his
whole finding is that people register an order they cannot state.

- **The asymmetry.** Running a rule forward is cheap: four affine maps put the
  fern on screen in a second. Running the arrow backward, from finished behaviour
  to the rule behind it, is enormously harder and not merely as a practical
  matter. The general question has no general answer, since Kolmogorov complexity
  is uncomputable and no procedure takes an arbitrary structure and hands back its
  generator. The history of fractal compression is a monument to exactly this:
  decoding is trivial, and finding the transformations was so hard that Barnsley
  did it by hand, one image at a time, with Jacquin's achievement being about the
  inverse direction alone.
- **Which is what emergence is.** Behaviour whose generator is not recoverable by
  inspection: a great deal of visible order, obviously not accidental, produced by
  something you cannot read off the surface. Convergence is the tidiest case, and
  the Chapter 6 ratchet is what makes convergence possible at all, since a process
  free to slide backward never settles. The fixed point was present in no single
  application of the rule; it exists only in the limit, implied by the rule and
  never stated by it.
- **And it collapses two descriptions into one.** The aesthetic response is what
  it feels like to detect a compact generator you have not yet recovered. The
  order registers, so the thing does not read as noise; the generator does not, so
  you cannot say what you are responding to, **which is why Alexander had to call
  the property he spent a career measuring the quality without a name.** Not that
  the order is ineffable: you are being handed the output of an inverse problem
  and asked by your own perceptual system to solve it, and the reflex that engages
  is the one a riddle engages, and a dream engages, and that makes a person turn a
  good line over for a week. Being handed the equation, as with the Mandelbrot
  set, solves the problem from outside and changes the character of the pleasure:
  it stops being the itch of an unsolved inverse and becomes the steadier
  satisfaction of watching a rule you now possess throw off more consequence than
  you can follow.

New note 21 on the uncomputability result, the IFS inverse problem, and cellular
automata, with the explicit caveat that the aesthetic claim rests on the
perceptual observation alone and the formal result is included only to show the
difficulty is permanent rather than a gap in anyone's technique.

## Chapter 6: the ratchet converges

Extended the ratchet passage: beyond preventing backsliding, a ratchet is what
lets a process converge at all. A system free to move both ways wanders; a system
that can only tighten approaches a limit. What it converges on was written into no
single revision, which is the ordinary definition of an emergent result, and is
why a tradition's settled position after eight centuries of argument is not the
opinion of anyone who took part in the argument.

## Plates

Recorded as settled policy in `plates/README.md` (rev 10): every image that can be
algorithmically generated will be generated rather than sourced.

## Build

`book.typ` (math callback and wiring only; no typesetting or chapter-list change).
No PDF or DOCX; run `make` locally.

---

# 2026-08-17 — Spirals, the loyal opposition, and plate support (rev 10)

## Interlude: the spiral as the geometric statement of the argument

- **The circle that never closes.** A circle returns, which satisfies, and closes,
  which is fatal: having come back to its start it has nothing left to do. A line
  never closes, which keeps it open, and never returns, so there is nothing to
  recognize. The spiral resolves the two, coming back around and arriving
  somewhere it has not been. Recurrent without being repetitive, open without
  being unmoored, which is the entropy band drawn as a single curve. **The annual
  cycle of Chapter 2 is not a circle; if it were it would be the metronome and the
  practice would have died of boredom in a generation. It is a spiral, and the
  institution rests on the return not landing where it started.**
- **Why the fern is full of spirals.** The correction to Barnsley's fern now makes
  the point rather than qualifying it. A map that scales and rotates in the same
  transformation walks its output around a logarithmic spiral under iteration,
  which is why the fronds sweep rather than merely diminish and why the figure
  resolves into nested spiral families rather than a stack of shrinking copies.
  The fern is beautiful because it is full of spirals, and it is full of spirals
  because rotation and scaling were composed in one map: the same growth law as
  the shell, reached from the direction of an algorithm.
- **A usable test for the classic fractals.** Koch and Sierpiński are pure scaling
  on a fixed symmetric frame, and they are interesting rather than beautiful; one
  understands the trick and is finished. The Heighway dragon is built by an almost
  identical procedure but carries a 45-degree rotation, and it curls: spiral arms
  off the boundary, asymmetric, self-avoiding, impossible to take in at once, and
  noticeably closer to beautiful. The difference is not complexity, since the
  snowflake is no simpler to specify. It is rotation, and what rotation generates
  under iteration. New note 20 gives the dragon's construction and history and
  states the mechanism: an IFS whose maps rotate tends to produce spiral structure
  at every scale, and one built from pure scaling on a symmetric frame cannot.

## Chapter 6: the loyal opposition, and the anchor as ratchet

- **The clearest institutional case is not scholarly.** Nearly every political
  system has treated organized opposition as sedition, which follows naturally if
  the state and the current administration are taken to be one object. The British
  invention was to separate them and give the opposition an office: the phrase used
  in the Commons in 1826 half as a joke, a public salary for the Leader of the
  Opposition by 1937, a shadow cabinet mirroring each department, and money paid
  to opposition parties specifically so they can do the work properly. **The state
  pays people to attack its government, expects them to be good at it, and treats
  their getting better at it as a feature.**
- **The word carrying the weight is *loyal*.** It marks the anchor. The opposition
  may attack any policy, minister, or bill with as much force as it can muster
  precisely because it is not attacking the constitutional order those sit inside.
  Remove the word and the arrangement collapses into civil war; keep it and you
  have a system that acquires a harder critic every year without the thing being
  criticized ever coming up for grabs. A co-evolving evaluator with a ground-truth
  anchor, running continuously since before anyone had a word for either half.
  New note 20 on Hobhouse, the Ministers of the Crown Act 1937, and Short money,
  with the historical novelty flagged rather than assumed.
- **Ratchet, not floor.** Adopted as the better description of the anchor. A floor
  stops you falling; a ratchet permits motion one way and refuses it the other. A
  challenger evaluator is admitted only on evidence that it judges the anchored
  cases better, so the standard can tighten and cannot loosen, and no later drift
  quietly restores a laxer test than one already passed. The traditions built the
  same mechanism from different material: commentary may be added to a fixed text
  indefinitely and the text cannot be revised to accommodate the commentary, so
  interpretation ratchets forward while the thing interpreted stays put.

## Plate support in book.typ

Images are easy in Typst and the scaffolding is now in place. Two helpers added
above the chapter-include section, both compile-tested against a real image
before commit:

- `#plate(path)[title][caption]` breaks to the next recto, suppresses header,
  footer and folio, centres the image, sets the title in italic with an optional
  caption beneath.
- `#inline-plate(path, width)[caption]` sets a numbered figure in the text column.

New `plates/README.md` documents formats (SVG for line work, PNG for escape-time
renders), pixel targets at 300 dpi for the current 5.5 x 8.5 trim, usage, and a
list of the figures the interlude now calls for. It also records the one thing
worth getting right up front: **generate the fractals rather than sourcing them.**
A rendered Mandelbrot or fern is an original work with no rights attached, while
a found one almost always has an author and a licence, and plate sections are
where rights problems surface late and expensively.

## Build

`book.typ` touched (plate helpers only; no change to typesetting or the chapter
list). New `plates/README.md`. No PDF or DOCX; run `make` locally.

---

# 2026-08-17 — The Red Queen (rev 9)

Verified the repository state against GitHub before starting: the interlude, the
build wiring in `book.typ` and the `Makefile`, and all rev 1–8 material are
present and validate clean. Three source files had been edited upstream since
the last local copy (the "beauty as power" reframe in the introduction, the
Malakas and Maganda passage and note 19 in the interlude, and whitespace cleanup
in Chapter 4). Those edits are preserved; this pass was made on top of them.

## New in Chapter 6: the evaluator is the ceiling

A section added before the symbol-inversion arc, taking up Iacob et al., "The
Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators"
(arXiv:2606.26294, July 2026), out of Cambridge's Machine Learning Systems Lab
with NVIDIA, Flower Labs, MBZUAI, and Inria.

- **The finding.** Recursively self-improving agents stall, and not because they
  run out of modifications to try. They run out of *test*. Once the agent has
  learned everything the scoring signal can distinguish, further improvement is
  invisible to the loop and stops happening. The evaluation does not merely
  measure progress, it defines what counts as progress, so its resolution is a
  ceiling nothing inside the system can climb past.
- **The proposal.** Stop holding the test still. Let the evaluator improve
  alongside the agent so the standard hardens as the agent does. Reported gains:
  roughly 1.8× acceptance for co-evolved paper writers under a judge panel, about
  nine points of additional ground-truth accuracy for co-evolved graders. The
  authors' own caution that the work is preliminary and narrow is carried into
  the note rather than dropped.

Three readings, which is where the section earns its place:

1. **It makes the book's central claim measurable.** The claim has been that
   verification rather than generation is the binding constraint, that a system's
   ceiling is set by its critics. The Red Queen result supplies the mechanism:
   improvement halts precisely where the checker stops discriminating. Which is
   why every tradition here spent more institutional energy on critics than on
   performers. The skalds are remembered; it was the rival poets who knew the
   meter that made them accurate.
2. **The traditions were already running co-evolving evaluators**, and this is
   the part the field has not noticed. *Ilm al-rijal* grew steadily more
   discriminating across generations, with finer gradations of reliability and
   biographical apparatus a scholar two centuries earlier would have found
   impossibly exacting. The Masoretic apparatus accreted the same way. The
   standard of objection in the Talmudic academy rose as the objectors improved.
   In each case the check was an institution under competitive pressure to become
   harder to satisfy, which is the Red Queen mechanism run on people for a
   thousand years before anyone wrote it down as an algorithm.
3. **The anchor is the load-bearing part.** The Cambridge design does not let the
   evaluator float free: a challenger replaces the incumbent only by scoring
   better on trusted ground-truth examples. Remove that and co-evolution does not
   produce a rising standard, it produces two systems drifting together into a
   shared and increasingly confident delusion, which is exactly the tribal
   epistemology failure described a few pages earlier. **Mutual reinforcement
   with no external check is not a rising bar. It is a closed loop with good
   morale.**

Which yields the synthesis the book has been circling from both ends: the working
architecture needs a standard that rises *and* something underneath it that does
not move. The immutable text and the living interpretive tradition over it; the
fixed consonantal skeleton and the Masoretic machinery; the unchanging scroll of
Chapter 2 with the adversarial scholarship of Chapter 6 running on top. A fixed
text with no interpretive tradition is inert, and an interpretive tradition with
no fixed text is a rumour mill with citations.

Closes on the limit the traditions hit hardest and hands to the sections that
follow: co-evolution raises the bar but cannot tell you the bar points the right
way. A narrow ground-truth set produces a system that is highly disciplined and
confidently wrong, which is Chapter 7's overfitting, and which is why the chapter
then pushes past scholarly consensus toward the one referee co-evolution cannot
capture.

New notes 18 and 19: the paper with its full author list and the checkpoint
mechanism spelled out, plus the secondary open-model cost finding (roughly a
thirteenth of search-token cost) flagged as orthogonal but of practical interest;
and Van Valen's 1973 "A New Evolutionary Law" with Carroll's Red Queen, together
with Schmidhuber's Gödel machine and its proof requirement, noted as the direct
ancestor of the ground-truth anchor since both solve the same problem, namely how
a system may rewrite itself without being allowed to redefine success in its own
favour.

## Fixes

- **A contradiction in the interlude.** Note 7 still listed Barnsley's fern among
  strictly self-similar objects "where magnification returns exact copies," which
  the body text explicitly corrects a few pages earlier. The note now says the
  fern is closer to the Mandelbrot set than to the Koch snowflake, and points to
  the main-text correction.
- **Cross-reference added** in the interlude's taste-as-verified-loop paragraph:
  having placed the whole weight of the argument on the verifier, it now raises
  the question of what happens when the verifier stops improving, and points to
  Chapter 6.

## Build

Markdown and one `.desc` only. `book.typ` and `Makefile` unchanged since rev 7.
No PDF or DOCX; run `make` locally.

---

# 2026-08-16 — Snakes fascinate (rev 8)

A correction pass, plus a bug fix, plus the beauty theme planted where it
belongs.

## Hedge withdrawn: snakes fascinate their prey

Rev 6 wrote that the claim was "poorly supported and probably describes the
freeze response." That was miscalibrated. The hedge was aimed at the folk
*hypnosis* mechanism, but the claim actually at issue is attention capture, and
attention capture is precisely what the caudal-luring literature documents. The
passage now states it flat:

> Snakes fascinate their prey. This has been reported by everyone who has ever
> watched it happen, dismissed for the better part of a century as folklore on
> the grounds that an ordinary freeze response would look much the same from
> outside, and then confirmed from an unexpected direction by the people
> studying how snakes actually hunt. Both things are true and they were never in
> competition.

Two mechanisms operate; the older reports were describing one of them. Note 18
now says so directly, identifying what the dismissal did establish (prey freeze
generally) and what it was wrongly taken to establish (that snakes do not also
hold attention actively).

New material extending the passage:

- **The animal is built the same way.** Banding, diamonds, and chained ovals do
  something under motion they do not do at rest, breaking the outline and
  defeating the eye's attempt to track any single point, so the faster it moves
  the harder it is to say where any part of it is. Over a legless gait in which
  every segment differs from its neighbors while a wave runs backward and the
  animal runs forward, this is exactly the object the interlude has been
  describing: a short rule generating motion that is almost predictable and never
  quite, on a surface of scaled repeated figures regular enough to read and
  irregular enough to keep the eye working. **It is beautiful. Not a concession,
  not a figure of speech.** New note 17 on disruptive coloration and motion
  dazzle, noting that the literature is framed from the antipredator side because
  that is where the field experiments are, while the perceptual mechanism is not
  directional.
- **Genesis 3.** The oldest story about deception gives the part to a serpent,
  and the staging is exact: subtlest of the field, an argument very nearly true,
  and then three lures in a row when the woman looks at the tree, that it was
  good for food, a delight to the eyes, and desirable to make one wise. Appetite,
  beauty, and the promise of depth. The third is the one the book keeps circling,
  because a promise of hidden knowledge is what a densely encoded surface makes,
  and it is the one lure that cannot be checked from where the person stands.

## Bug: a footnote silently lost

Rev 6 appended the viper note as `[^34]` when `[^34]` was already the ethylene
glycol note from rev 5. Two definitions shared a number, and the validator used
in that pass compared *sets*, so it reported no missing or unused references and
the collision went unseen. When the beauty block was extracted into the
interlude, the harvest took the first match and the viper citation vanished,
leaving the spider-tailed viper sentence pointing at a footnote about antifreeze.
Restored as note 18. The validator now checks for duplicate definitions as well
as dangling and orphaned references, and was run across every chapter; no other
instance exists in the book.

## Singh and the Matsigenka, reframed

Note 11 previously presented the waist-to-hip material as "contested" and left
it there, which was unhelpful and did not name the parties. It now identifies
Devendra Singh (the 1993 waist-to-hip ratio finding) and the Matsigenka (a
horticulturalist people of the Peruvian Amazon, subject of the best-known
counter-report), and takes a position rather than hedging:

> That result is better read as a variation on the rule than a refutation of it:
> what moved under conditions of food scarcity was the preferred overall body
> mass, with the ratio continuing to discriminate once mass was held constant.

And the point that makes it fit the interlude's spine: human populations differ
considerably in where the body stores fat, so the same ratio is realized through
visibly different anatomy from one population to the next, and local standards
differ accordingly without the underlying proportion moving. **The invariant is
the ratio; the morphology is the variation.** A rule that survives being scaled,
sheared, and rotated is what the Mandelbrot material described.

## Same shape in music: which intervals are structural

Added to the harmony section as the parallel case. European organum built its
parallel motion on fourths and fifths; other traditions lean on one and hear the
other as the unstable one wanting resolution; *slendro* and *pelog* are not built
from these ratios at all and sound mistuned to an ear raised on a piano while
being exactly in tune to the ensemble. The principle holds and its settings are
local: every tradition organizes pitch around a few privileged relations and
generates tension by departing from them, and none agrees with its neighbours
about which. A rule that survives while its parameters bend.

## Beauty planted in the introduction

The full argument cannot go up front, since it depends on the compression
machinery of Chapters 2 and 4, but the thesis can, and it should, since a reader
who is not expecting it will read the beautiful forms as decoration. Three new
paragraphs before the one-sentence thesis: that beauty is what a nervous system
reports on meeting structure dense with relation, that the response is fast,
largely involuntary, shared with animals in its lower registers, and necessary
for any creature dealing with other living things, so a tradition moving
knowledge through people across centuries is obliged to work with that machinery
and the survivors are the ones that worked with it best. **The poetry is the
engineering.** Then the danger, stated immediately: the most reliable signal is
the most forged, the response fires just as hard for the forgery, and it fires
hardest when the least attention remains for checking. Forward-reference to the
interlude. Introduction tagline and README updated.

## Build

Markdown and `.desc` only this pass. `book.typ` and `Makefile` unchanged since
rev 7. No PDF or DOCX; run `make` locally.

---

# 2026-08-16 — The beauty material becomes an interlude (rev 7)

Chapter 4 had reached 13,449 words against 8,653 for the next longest chapter,
and this pass adds roughly 2,000 more on harmony, symmetry, and recursion. The
beauty argument has outgrown its host, so it has been lifted into a separate
document. Chapter 4 is now 8,758 words and the interlude 7,759, which puts both
in line with the rest of the book.

## Why an interlude rather than a chapter

The book's spine is seven layers and seven numbered chapters, and beauty is not
a layer of the stack. It is a property of the encoding layer and a vulnerability
that motivates the adversarial one, so numbering it would misrepresent the
architecture. Numbering it would also have been expensive: there are 118 in-text
cross-references to numbered chapters, and inserting a Chapter 5 would have
required renumbering 5, 6, and 7 throughout, with a real chance of silent error.
An unnumbered interlude between Chapter 4 and Chapter 5 preserves every existing
cross-reference untouched. The device is also apt, given that this pass adds
Hofstadter, whose book alternates chapters with interpolated dialogues.

New file `chapters/04a_interlude_the_harmony_of_voices.md`, added to `book.typ`
and to the `Makefile` manifest. Chapter 4 keeps the "beauty of the baud"
paragraph as the seed and now hands forward with a short bridge stating only the
conclusion the rest of that chapter needs: the surface of a real depth and the
surface of a counterfeit are the same surface. Carried notes renumbered 1–8;
Chapter 4's notes 1–26 are unchanged.

## New: harmony

- **The choir.** Twenty singers on one pitch do not produce one voice made
  louder. Each is a few cents off and drifting, each onset a few milliseconds
  out, each vibrato at its own rate, and the mismatches beat and keep the sound
  alive. Duplicate one recording twenty times with no offsets and the effect
  vanishes entirely: the auditory system fuses the copies and hears the original
  at higher level. Identical voices are one voice. Deviation makes the choir, and
  it has to be small, since singers a semitone apart are not a choir either.
- **Consonance and dissonance**, and the point that no composer writes only the
  first. Unrelieved consonance is a drone the ear abandons exactly as it abandons
  a metronome. The material is the traffic between the two.
- **Poetry as harmony across channels.** Semantics, syntax, meter, and phonetics
  are four voices. All four agreeing exactly gives doggerel, the verse equivalent
  of twenty identical recordings. Enjambment, metrical substitution, a caesura
  against the grammar: each a dissonance in one channel, prepared and resolved,
  and each simultaneously a check, since a listener who knows the form registers
  the deviation and its resolution and thereby confirms nothing was lost. **The
  harmony is the pleasure and the harmony is the error correction; one property
  described twice.**

## New: two tiers, instinct and training

Added because it would otherwise contradict Chapter 7. That chapter's claim that
taste is trained is correct about proofs and hulls, but much of this interlude
works on the wholly untrained: a choir moves a listener who cannot name an
interval, and faces, bodies in motion, trees, and water arrive already evaluated.
The instinctive tier is why a skald could take a hall; the trained tier is why
his rivals could hear the fault in his third stanza. Capture and check. Note 11
handles the contested empirical literature honestly, flagging that the infant
consonance results were challenged by Plantinga and Trehub (2014) and that
Singh's waist-to-hip finding was not replicated among the Matsigenka by Yu and
Shepard (1998), and resting the claim only on what survives.

## New: Hofstadter

Placed at the two-mirrors image. *Gödel, Escher, Bach* is organized around the
observation that a short rule allowed to refer to its own output produces
structures whose richness bears no relation to the rule's size, appearing in
Bach's canons, Escher's hands and galleries, and Gödel's construction; the
strange loop is the shape common to all three, and Hofstadter's claim that
isomorphism is the ground of meaning is this book's claim about metaphor. The
debt is acknowledged as substantial and mostly structural.

## New: recursion with something behind it, and Alexander

- **Barnsley's fern correction.** Rev 5 filed the fern as decorative. Wrong: its
  four transformations rotate and shear as well as shrink, so no two leaflets are
  congruent. The line is not between exact and inexact self-similarity but
  between a generator whose output rewards continued attention and one whose does
  not.
- **The logarithmic spiral.** Exactly self-similar and still beautiful, because
  the rule generating it is the rule obeyed by anything growing while keeping its
  shape. Bernoulli's *eadem mutata resurgo*, with the irony that the spiral on his
  tomb is Archimedean. Note 13 pushes back on the popular version: nautilus
  growth ratios are near 1.3 rather than φ, most golden-ratio sightings do not
  survive measurement, and Fibonacci phyllotaxis is the real exception with a
  demonstrated mechanical explanation (Douady and Couder 1992). The honest
  version is stronger, since a growth law is a better thing to have behind a
  curve than a number is. **Pure repetition with nothing behind it is wallpaper;
  pure repetition with a growth law behind it is a shell.**
- **Alexander.** The variation need not be perceptible as variation. Living
  structure contains many *local* symmetries, overlapping and at many scales,
  rather than one global one, and Alexander and Carey showed in 1968 that
  perceived coherence tracks a count of subsymmetries that observers cannot
  report. A layout that looks arbitrary can be dense with them, and an eye that
  could not name one still reports their presence as rightness. The quality
  without a name; roughness and alternating repetition among the fifteen
  properties, which is Alexander arriving at the variation point independently
  from the direction of bricks. His later metaphysical claims are explicitly not
  relied on.
- **Consequence the Mandelbrot alone does not give.** The generator need never be
  consciously apprehended. Learning the equation is the easy-to-narrate case;
  usually the perceptual system runs its own count and hands up a verdict with no
  derivation, which is why people cannot say why a thing is beautiful and are
  nonetheless not wrong that it is.

## New: the seducer

Placed immediately after the snake. Intermittent, unpredictable reinforcement
sustains behaviour far longer than reliable reinforcement (Ferster and Skinner
1957), which is the design principle of the slot machine and the mechanism named
in the clinical literature on coercive relationships. The seducer alternates
states rather than supplying the good one, because the near-miss recruits and the
resolution would release. Set against the earlier paragraph on wit, the
resemblance is uncomfortable and is meant to be: the gap between prediction and
arrival is what makes a line worth keeping and what makes a bad relationship hard
to leave, and the aesthetic argument does not get to keep the first without
owning the second.

## Build

`book.typ` and `Makefile` both touched, since a new document had to enter the
manifest. No PDF or DOCX regenerated; run `make` locally. README now lists 13
documents.

---

# 2026-08-16 — Variation, and the coils (rev 6)

Two additions to Chapter 4's Mandelbrot material, both correcting an emphasis
that rev 5 got backwards or left in a footnote where it did not belong.

## Variation is the thing, not a caveat

Rev 5 put quasi-self-similarity in note 33 as a technical hedge, with a passing
remark that the distortion "arguably" strengthened the argument. It does not
arguably strengthen it; it is the argument, and it now sits in the body.

If magnification simply returned the same picture, the object would be a
curiosity, the visual equivalent of a bar of music repeated without alteration,
and attention would leave it as fast as it leaves any other loop. What holds the
eye is that every small version of the whole arrives distorted: stretched
differently, wrapped around a different axis, trailing filaments the parent did
not have, joined to neighbors by bridges existing at that depth and no other.
Each descent recognizable, none a repetition. Self-similarity without sameness,
endless variation from a rule that never grew. The same property the chapter has
been describing at every scale it examined: the band lives there, and so does
the near-miss, the refrain returning in an altered context, and the annual
reading that is the same text and a different reading. **A generator producing
identical output is a loop; a generator producing variations is inexhaustible,
and inexhaustibility is what we respond to when we call something beautiful
rather than merely interesting.**

Note 33 rewritten accordingly, naming quasi-self-similarity properly and adding
the observation that the strictly self-similar objects (Koch snowflake,
Barnsley's fern) are the ones people find decorative, while the Mandelbrot set
is the one they find inexhaustible.

## The coils and the head

New passage after the sweet-poison paragraph, naming a second danger the poison
does not.

- A snake's motion locks the visual system on and will not release it. No legs,
  no visible purchase, every segment doing something slightly different from its
  neighbors, a wave travelling backward while the animal travels forward, so the
  eye keeps attempting a decomposition it cannot complete. Interesting in exactly
  the sense the section has developed: a short rule generating unrepeating
  variation. And while you are working on the coils you are not watching the
  head.
- The folklore that snakes fascinate prey into immobility is poorly supported and
  probably describes an ordinary freeze response; this is stated plainly rather
  than leaned on. The documented strategy is stronger anyway. Caudal luring is
  widespread, and the spider-tailed viper of the western Zagros, described only
  in 2006, works a bulb fringed with elongated scales along the ground in an
  imitation of a moving spider good enough that insectivorous birds come down to
  take it, with the strike following in under a second. The lure is an artifact
  whose entire function is to be interesting, evolved by an animal that has no
  concept of interest and did not need one, because the selection pressure did
  the reasoning.
- **The cost the chapter had been treating purely as a benefit.** Attention is
  finite and checking runs on it. A structure that captures attention draws on
  the same budget that would otherwise ask whether the thing is true, and the
  more completely it captures, the less remains. Not a defect in beautiful
  encodings but the mechanism by which they work, and the skalds relied on it
  exactly as the viper does. The uncomfortable consequence: a reader is least
  able to evaluate a line at the moment it lands best, and sophistication does
  not repair this, since sophistication also runs on attention. A subtle reader
  captured by a subtle line is in the same position as a plain reader captured by
  a plain one.
- **Therefore the defense cannot sit in the reader in the moment.** It has to sit
  where the capture does not reach: a second reader absent when the line landed,
  a return visit made cold and years later, an institution built so that someone
  is looking for the strike while everyone else watches the coils. This now
  motivates Chapter 6 structurally rather than by assertion, and explains why the
  traditions never left verification to the individual however trained.

New note 34: Bostanchi, Anderson, Kami & Papenfuss, *Proc. Cal. Acad. Sci.* 57
(2006), including the specimen misidentified in the Field Museum since 1968 and
the second animal found with a bird in its stomach; Fathinia et al.,
*Amphibia-Reptilia* 36 (2015), for the filmed luring behavior; Greene, *Snakes*,
on caudal luring generally; and the explicit note that the "charming" folklore
does not survive scrutiny and that the argument does not rest on it.

Chapter tagline and README updated.

## Build

Markdown and `.desc` only. `book.typ` unchanged since rev 3. No PDF or DOCX.

---

# 2026-08-16 — Beauty demoted (rev 5)

A correction pass. Rev 3 and rev 4 claimed or implied that beauty functions as a
diagnostic, and that verse is a maximally compressed encoding. Both overclaims
are withdrawn, and the material added to replace them turns out to be load-
bearing for the counterfeit-depth argument the chapter was already building
toward.

## Withdrawn: beauty as diagnostic

- The shipwright section previously ended "Beauty is what a maximally
  compressed, maximally error-corrected encoding looks like from the outside."
  Replaced. The response is not tracking minimal bits: a poem is not the
  shortest thing that could have been said, a hull is not the least wood that
  would have floated, and neither maker was after irreducible size. What both
  produced is an arrangement in which meaning is *layered* so that it survives
  handling and comes back out in a mind and a century that were not the maker's.
  Density is real and is part of the pleasure, but it is a consequence of the
  layering rather than its object. The tagline is retained; the claim under it
  is corrected, and a one-line warning now follows the paragraph.
- "The pleasure is reliable enough to steer by" cut. What survives is the
  narrower and defensible observation that a craftsman often sees something is
  wrong before he can say what.
- The rhyme-as-reason passage was framed as "a shadow" on the instrument. It is
  not a shadow. It is a demonstration that the instrument was never measuring
  what it appeared to measure, and the passage now says so.
- Note 26 rewritten so it no longer reads as support for the withdrawn claim.
  Graham's contention that design tracks real properties and Poincaré's
  aesthetic sieve are both claims about a *generative* faculty operating inside a
  discipline that checks its output; Poincaré is explicit that the sieve's
  verdicts must afterward be verified. The distinction between a search
  heuristic inside a verified loop and a verdict issued without one is now the
  hinge of the argument, restated in the main text: detach the faculty from the
  loop and it is not a diminished instrument, it is seduction with a good
  reputation.

## New: the Mandelbrot, and what beauty is actually a response to

Appended to the entropy-band section after the two-mirrors image.

- Shown unzoomed, the Mandelbrot set is a weird shape, a lopsided cardioid with
  a bud and some fuzz, and a person handed it cold calls it odd before anything
  else. Two facts change the experience: that it is generated by iterating one
  short expression, and that magnifying the boundary keeps producing new
  structure at every depth anyone has computed. Hold both and the shape becomes
  beautiful. It did not change; you now perceive it as the output of something.
- **Therefore the response is not to the artifact but to an inferred relation
  between the artifact and a generator behind it, and specifically to the ratio:
  very little rule, very much consequence.** Explains why apprehending the
  generator is a precondition rather than a bonus, why the response deepens with
  familiarity where prettiness does not, and why the same object can be inert to
  one person and staggering to another without either being wrong about the
  pixels.
- **And why it cannot be a test, since an inference can be wrong.** Nothing
  prevents an artifact carrying every surface mark of a deep generator and
  having none, or a maker producing those marks on purpose. The response fires
  either way, reading a surface for evidence of a depth it cannot inspect, which
  is the condition under which forgery is possible at all.
- **Sweet poisons.** Ethylene glycol's sweetness is why it kills children and
  dogs and why bittering agents are now mandated; the Romans reduced grape must
  in lead vessels and prized the syrup. The signal that recruits an animal is
  the signal worth counterfeiting, and the stronger the signal the greater the
  reward, which is the Batesian principle. Beauty is the strongest signal of
  this kind humans have and therefore the most treacherous, recruited daily into
  advertising and propaganda. What it is genuinely for is what the skalds used
  it for: seizing attention, holding it, fixing a thing in memory. A superb
  instrument and a worthless verdict.
- **The test is durability under return.** Not available at first glance, and
  could not be, since the surface of a real depth and the surface of a
  counterfeit are the same surface. An artifact with a generator behind it
  yields more on the tenth pass than the second, because returning is decoding
  at higher magnification and the structure keeps arriving because it was
  implied rather than stored; an artifact with nothing behind it is spent the
  first time through. This is the ordinary folk criterion for a good book, held
  by people who have never thought about compression, and it is a real
  measurement. Ties to the annual-cycle practice described in Ch. 2, noting that
  what participants report is not diminishing returns but the opposite, which is
  a datum about that text's construction whatever else one concludes.
- Closes by naming the result as inconvenient and honest: the discrimination is
  not made by beauty but by durability under return, a test in time that cannot
  be run in the moment by anyone however experienced, which is why the following
  section and in the end the whole book is about the return rather than the
  impression. Hands to the Tolkien passage.

## Also: repetition

The "below the band" discussion now distinguishes kinds of repetition, since
repetition is the raw material of every device in the chapter. Repetition
delivering something new on each return is the engine of the form (theme with
variations, refrain in altered context). Repetition delivering nothing new is
filed as noise and filtered, which is attention working correctly rather than
failing: a signal that has stopped carrying information has stopped being worth
processing. The wrong sort does not merely bore, it alienates, because the
listener correctly registers that nothing is being asked of him and therefore
nothing is being offered.

## Notes

New notes 33–34: the Mandelbrot set's definition and history (Brooks and
Matelski 1978, Mandelbrot at IBM from 1980, named by Douady and Hubbard), with
the technical honesty that the small copies under magnification are
quasi-self-similar rather than identical, and the observation that the
distortion strengthens rather than weakens the point; ethylene glycol and
denatonium, Roman *sapa* and lead acetate, with the historians' debate over
exposure flagged, and the Batesian mimicry principle named.

Chapter 4's tagline and the README entry updated to state the corrected claim.

## Build

Markdown and `.desc` only. `book.typ` unchanged since rev 3. No PDF or DOCX;
run `make` locally.

---

# 2026-08-16 — The entropy band (rev 4)

One new section in Chapter 4, placed immediately before the Tolkien "abyss of
time" passage, distinguishing the compression this book is describing from the
kind a computer performs. Additive; nothing pre-existing altered. Also adds a
cross-reference footnote tying the chapter's beauty-as-diagnostic claim to the
Paul Graham material already standing in Chapter 7, which was previously
unlinked.

## Why this compression is not gzip

- **Optimal compression tends toward noise.** If a compressed stream retained
  visible regularity, that regularity would be compressible and the encoder
  would not be finished. Consequences: unreadable without the decoder, and
  catastrophically fragile, since one flipped bit desynchronizes an adaptive
  coder for the remainder of the stream.
- **Separation is a luxury.** Computing splits the jobs, source coder then
  channel coder, on the strength of Shannon's separation theorem. But the
  theorem is asymptotic in block length and delay, and fails to be optimal at
  finite length under strict delay with no feedback. A poem is exactly that
  regime: one channel, one pass, a tired human decoder who will not get the
  message twice. So verse performs joint source-channel coding, worked out by
  people with no term for it. Metaphor compresses at the level of meaning while
  meter, rhyme, and alliteration add redundancy at the level of surface, on
  different layers of the same utterance, so they do not cancel. Ordinary
  compression buys density by spending structure; poetry buys density by
  spending *on* structure.
- **The target is a band, not a minimum.** Below it, the metronome: doggerel the
  ear stops registering. Above it, prose, then noise. Birkhoff's order-over-
  complexity ratio, Berlyne's inverted U, and Voss and Clarke's finding that
  music's fluctuations follow a 1/f spectrum sitting between white noise and
  Brownian drift. Orderly enough to seize attention, varied enough to hold it,
  and closer to a constant of the attentional system than to a matter of taste.
- **The band is a signature of human presence**, and a good one, because both
  failure modes are cheap to produce mechanically and the band is not.
  Perfect regularity is a loop; perfect randomness is a noise source; the band
  requires a maker with something to say who is simultaneously submitting to a
  constraint that fights him, and the residue of that fight shows up in the
  statistics. Connected to the burstiness heuristic behind machine-text
  detection, with the caveat stated plainly in text and note: the deployed
  detectors are unreliable, misfire on non-native writers, and should not be
  used to accuse anyone, while the statistical observation motivating them is
  sound and is what the skalds were exploiting from the other side.
- **Fluency arrives before cognition.** Processing fluency is mildly and
  intrinsically valenced, and the affect is misattributed to the object rather
  than to the processing, so meter and rhyme deliver a line already partly
  processed before deliberate attention engages. Judgment follows and usually
  ratifies.
- **The shadow, stated before the Taliesin passage rather than after.** If
  fluency reads as truth, anything raising fluency counterfeits truth, which has
  been shown about as cleanly as psychology shows anything: rhyming aphorisms
  are rated more accurate than semantically identical non-rhyming variants, and
  the effect vanishes when subjects are told to disregard poetic qualities. The
  property that makes verse an excellent carrier makes it an excellent forgery,
  and the reader has no local way to tell which he holds.
- **The near-miss is the specification.** Pleasure attaches to predictions
  nearly met. A rhyme seen coming is dead; one arriving from an unexpected word
  and landing exactly is wit, and the whole effect lives in the gap. The reader
  does the work of closing it and therefore keeps the line, which is the
  desirable-difficulties finding from Ch. 2 read from the aesthetic side.
  "So close yet so far" is not a description of failure but the design target.
- **Same shape as the interpretive traditions.** Pharaoh's dream shows cattle,
  almost transparent. Fully explicit utterances are received passively and
  forgotten; fully opaque ones are discarded; the almost-interpretable conscripts
  the hearer, and a hearer who worked for a meaning keeps it. Notes the security
  property for Ch. 6: an encoding requiring the decoder to supply outside context
  is decoded badly by a stranger lacking it.
- **Closes on the mirrors.** Two flat surfaces and a lamp, an apparatus carried
  under one arm, and a corridor running past where the eye can resolve. Nothing
  infinite installed; the depth is in the relation, regenerated at each
  reflection by a rule short enough to state in a sentence. The chapter's fractal
  encoding restated as something you can walk into, handing straight off to the
  Tolkien passage on radiated depth and its dangers.

## Notes

New notes 26–32. Note 26 is the cross-reference: Graham's "Taste for Makers" and
Poincaré's aesthetic sieve are already treated at length in Ch. 7 nn. 11–12, and
Ch. 4 now points there, with the observation that Graham's contention that good
design tracks real properties is what licenses treating beauty as a diagnostic
at all, since mere preference could not function that way. Then Cover & Thomas
on the separation theorem and its asymptotic conditions; Birkhoff, Berlyne, and
Voss & Clarke, with Birkhoff's specific formalization flagged as not having
survived scrutiny; DetectGPT with the OpenAI withdrawal and the Liang et al.
finding on bias against non-native writers; Reber, Schwarz & Winkielman on
fluency; McGlone & Tofighbakhsh on rhyme-as-reason, including that the effect
disappears under instruction to disregard poetics; and a note tying the
aesthetic response and the mnemonic advantage together as two readings of one
process.

## Build

Markdown and `.desc` only this pass. `book.typ` unchanged since rev 3. No PDF or
DOCX regenerated; run `make` locally.

---

# 2026-08-16 — Tagline promotion (rev 3)

"The beauty of the baud, the poetry of the process" promoted from a chapter
tagline to the book's tagline, and landed in the prose so the title page earns
it. `book.typ` touched for the first time in this series of passes.

## Book-level tagline

- `book.typ`: `book-tagline` is now the phrase, so it sets on the full title
  page beneath the rule. No other typesetting changed.
- `DESCRIPTION.md` and `README.md`: the phrase becomes the italic strapline; the
  previous line, "From ancient epic poems to modern AI: the technology of mind,"
  is retained directly beneath it as unitalicized descriptive copy, since it
  still does useful catalog work that the poetic line does not.
- `chapters/blurb_jacket_copy.md`: the phrase becomes **Tagline**, with the
  descriptive line kept as **Descriptive alternate** for jacket contexts that
  need to say what the book is about rather than what it sounds like.
- Chapter 4's own tagline stands down from carrying the phrase, to avoid it
  reading twice on the same page of the contents listing, and now names its
  content directly: fractal encoding, the shipwright, beauty as readout of the
  signalling rate, and the worked examples that carry the wisdom.

## Chapter 4 — the phrase earned in prose

New closing paragraph to the shipwright section, immediately before the
worked-examples material. Argues that the beauty of both crafts is not a bonus
collected after the engineering is done: a line is beautiful because every
constraint on it is doing work simultaneously, a hull is beautiful because the
sweep of the strakes is the fibre running the way the load runs, and in both
cases the aesthetic response is a reading of information density and of
structure that checks itself. Hence a craftsman often seeing that something is
wrong before he can say what. Beauty is what a maximally compressed, maximally
error-corrected encoding looks like from the outside, and the paragraph closes
on the tagline.

New note 25 acknowledges the source of the phrase: Loyd Blankenship's "The
Conscience of a Hacker," *Phrack* 1, no. 7 (1986), written as The Mentor, which
names the baud rate itself as the beauty of the world of the electron and the
switch. The note makes clear the borrowing is deliberate and that the claim is
literal rather than romantic: what is called beautiful in both texts is a
signalling rate, and the aesthetic response is the operator's felt readout of it.

Chapter-argument index line extended with "beauty as a readout of signalling
rate."

## Build

Markdown and `book.typ` only. No `viking-poets.pdf` or `viking-poets.docx`
regenerated; run `make` locally. `Makefile` and `build.sh` untouched.

---

# 2026-08-16 — Compression and worked-examples pass (rev 2)

Second pass over the 2026-08-16 additions. Two new movements: Chapter 2 now names
what the van der Giessen post gets within one step of and does not take, and
Chapter 4 gains a section on why rules alone do not transmit a practice. Still
additive: no pre-existing prose, argument, or footnote numbering was altered.
One paragraph added in the first pass (the shipwright section's closer) was
absorbed into the new Chapter 4 material rather than duplicated.

## Chapter 2 — the post stumbled into the thesis

Opening of the section now flags outright that the argument comes closer to this
book's thesis than its author appears to realize, and that the gap between what
it argues and what it nearly argues is the subject of the chapters after it.

New closing movement, "what the post nearly says," after the three
qualifications:

- The post treats the harness as an engineering convenience, a filesystem or
  search index that happens to hold what the model no longer knows. Right about
  where the knowledge has to live; blind to the fact that the documents were
  already built for exactly this.
- **The central claim, stated plainly for the first time in the book:** humans
  structured their own activity so that the activity could be transmitted to
  other humans and across time, and in doing so built, with no such intention,
  precisely the substrate a machine needs to be reliable. Rule paired with case,
  transmission chain attached to saying, canonical order making omission
  detectable, meter, proverb, colophon, checklist, apprenticeship sequence: none
  of it is packaging. Each is the compression, the error correction, or the
  addressing scheme, tuned over centuries against time multiplied by human
  fallibility.
- The consequence for current practice: a system consuming those structures
  inherits their error correction free; a system flattening them keeps the words
  and discards the machinery. Worked through on a page of Talmud, where
  fixed-window chunking severs the ruling from its demonstrating case, detaches
  both from the chain of transmission, and discards the layout distinguishing
  the voices, destroying the three features that made the page reliable for
  eight centuries. The document was the harness already.
- Frames the convergence as the book's strongest evidence: the post derived the
  architecture from the price of a training run, this book derived it from the
  price of a forgotten line, and two derivations sharing no premises agreeing is
  worth more than either alone.
- Closes by naming the untaken step, which is Chapter 4's: if facts belong
  outside the weights so they can be inspected and corrected, the same argument
  applies with full force to procedures, and the traditions had already worked
  out what an inspectable, self-checking procedure looks like on a memory
  substrate. They wrote it in verse.

New note 19 on chunking, acknowledging that structure-aware chunking is
well-known engineering practice while arguing the framing is backwards, since
the structure is the payload rather than an obstacle; cross-references n. 9
(Liu et al.) for the compounding attention failure.

## Chapter 4 — worked examples, and the name for what they carry

New section after "skalds and shipwrights," absorbing and extending the previous
pass's closing paragraph.

- **Rules underdetermine their application** (Wittgenstein PI §201). "Continue
  the series" does not contain the series; "alliterate on the stressed
  syllables" does not choose the kenning; "cut each strake to the one below it"
  does not say how much curve the garboard will take. The fix cannot be a
  further rule, since the further rule would need a third.
- **What fixes it is worked examples.** *Skáldskaparmál* is nominally a rule
  book and in bulk is overwhelmingly quotation, hundreds of stanzas preserved to
  show a rule meeting a real line. Mishnah states, Gemara works cases, and the
  tradition's own term *halakhah lema'aseh* marks stated law and applied law as
  different objects. Common law puts the rule in the decided cases. Every
  workshop runs demonstrate, attempt, correct. Polanyi's unsayable knowledge
  read plainly: the residual between rule and application, transmissible only by
  demonstration.
- **The name for the absorbed residual is wisdom**, used strictly rather than
  loosely. Aristotle's *phronesis*, concerned with particulars, unavailable to
  the young however brilliant at mathematics, because mathematics is rules and
  action is cases. Hebrew *chokhmah*, which enters the text applied to Bezalel
  cutting stone and working metal, is skill of the hand before it is anything
  abstract, and the wisdom books' characteristic unit, the *mashal*, is a case
  compressed to a line. Wisdom is the interpolation function over worked
  examples, and it is what the generator cannot state.
- **This completes the compression argument rather than undoing it.** The
  fractal coder's transformations are fitted against an actual image and carry a
  residual for what they cover badly; the Collage Theorem bounds how far the
  collage of examples may drift. Rules plus cases plus residual is the encoding.
  Keep the rules and lose the cases and you hold a decoder with no target and no
  convergence check, which describes a person who has read the manual and never
  held the tool.
- **The machines demonstrated it experimentally.** Few-shot prompting (Brown
  et al. 2020) and then the sharper result, chain-of-thought (Wei et al. 2022):
  examples showing the working beat examples showing only the answer, because an
  example of the output transmits the rule while an example of the process
  transmits its application. The Gemara shows the working; Snorri shows the
  working; the master at the bench would consider it absurd not to.
- Consequence for the Chapter 2 trade that its proponents have not drawn: if
  procedures stay in the weights and knowledge is handed over at runtime, the
  runtime store cannot be a pile of facts, because a procedure without its
  worked examples is the half that cannot be applied, and an intelligence
  holding that half is the figure the chapter introduces next.

New notes 19–24: Wittgenstein and Kripke, with the honest flag that Kripke's
reconstruction is contested as exegesis and that the point survives either
reading; *halakhah lema'aseh* and the *ma'aseh* genre (Steinsaltz, *Bava Batra*
130b); Schauer on precedent as demonstrated application plus Polanyi, using the
radiograph student rather than the swimmer; Aristotle *NE* VI 1142a, noted as
parallel to the Kabbalistic age rule later in the chapter; Exodus 31:1–5 and Fox
on *chokhmah* as expertise and the *mashal* as a form requiring the reader to
supply its situation; Brown et al. and Wei et al., with the complication that
some in-context benefit comes from format specification, noted as strengthening
rather than weakening the claim.

## Taglines

Chapter 4's tagline now leads with "The beauty the baud, the poetry of the
process." Chapter 2's records the near-miss. Updated in both the `.desc` file
and `README.md`.

## Build

Markdown sources only this pass. Neither `viking-poets.pdf` nor
`viking-poets.docx` was regenerated; run `make` locally to refresh both.
`book.typ`, `Makefile`, and `build.sh` untouched.

---

# 2026-08-16 — Compression pass

New material in Chapters 2 and 4 taking up algorithmic compressibility, fractal
encoding, and Walter van der Giessen's "Models Are Getting Dumber on Purpose"
(w4g1.dev, 2026-08-17). Additive only: no existing prose, argument, or citation
was altered, and no footnote was renumbered. New footnotes are appended at the
end of each chapter's note list, following the precedent already set by Ch. 2
n. 16 (Miller), which likewise appears out of text order.

## Chapter 4 — new section between "metaphor is king" and the Tolkien passage

- **What makes data compressible.** Kolmogorov complexity as the shortest
  program that regenerates the data; the counting argument that almost all
  strings are incompressible. Facts behave like a random string (no derivation,
  a million items costs a million items); procedures behave like pi (a short
  generator covering unbounded cases). This is the information-theoretic reason
  small reasoning models beat much larger ones at mathematics and lose to them
  at trivia.
- **Human procedure as generator.** Recipes, kata, legal maxims, checklists,
  liturgical order, apprenticeship sequence: each a small stored object that
  regenerates a large behavior. Traditions moving knowledge through a narrow
  channel always converge on procedure over inventory, because the inventory
  does not fit.
- **Recursive compression.** Fractal image compression (Barnsley 1988; Jacquin
  1992): store the transformations, not the pixels; decode by iterating to a
  fixed point from any starting image; the Collage Theorem bounds the error.
  Two properties carried forward: extreme ratios on self-similar material, and
  resolution independence, where detail appears at magnifications that were
  never stored.
- **The poem as iterated function system.** The skald holds substitution rules,
  not a kenning inventory; Snorri's *rekit* chains are one transformation
  applied to the output of another. Self-similarity at every scale: alliteration
  per line, dróttkvætt's internal rhymes per half-line, episode shaped like
  poem. Explains regeneration rather than lookup in oral recovery (Parry/Lord's
  singers converging to an attractor, not replaying a recording), and recasts
  Ch. 2's Torah cycle as a fractal zoom: a generator does not run out.
- **Skalds and shipwrights.** Viking ships were built from procedure, not plans:
  radially cleft planks following the grain, shell-first construction with
  frames fitted to the shape the planking found, each strake cut against its
  neighbor so a wrong plank announces itself the way a broken rhyme does. The
  same rules scaled from a farm boat to a sixty-man longship; the Skuldelev
  finds are one algorithm at different parameters. A resolution-independent
  generative encoding of a hull, carrying timber, iron, weather, and navigation
  knowledge, transmitted by apprenticeship. The same object as the poem, for the
  same reason, under the same constraint.
- Closes by pointing at the gap: the industry has rediscovered storing the
  generator and not yet storing it in checkable form.

New notes 14–18: Kolmogorov/Solomonoff/Chaitin (Li & Vitányi); Barnsley &
Sloan, *BYTE* 1988 and Jacquin, *IEEE TIP* 1992, with the honest note that
fractal compression lost the format war and that the relevant property is the
generator, not the commercial performance; Snorri's *Skáldskaparmál* (Faulkes);
Lord, *The Singer of Tales*, with the caveat that oral-formulaic theory applies
less cleanly to skaldic verse than to epic; Crumlin-Pedersen on Skuldelev.

## Chapter 2 — new section before "a deep structural parallel"

Takes up the van der Giessen post directly. Summarises its argument: reasoning
scores climbing as per-token compute falls while unaided factual recall stays
poor; facts costing roughly two bits per parameter (Allen-Zhu & Li 2024) against
procedures that compress to a short generator; "facts rot, procedures don't";
the harness carrying the knowledge; and hallucination becoming tractable once a
wrong answer has an address. Notes that this is the chapter's own architecture
argued from cost curves rather than scrolls, and counts it as convergence
evidence of the kind the book keeps collecting.

Then three qualifications, which is why the section sits mid-chapter rather than
serving as its conclusion:

1. **An address is not a provenance.** "A wrong answer has an address" is the
   *isnad* in engineering vocabulary, but a bare document pointer is half a
   citation; production retrieval keeps the chunk and discards who wrote it,
   when, and with what stake. Forward-references Ch. 6, since editable documents
   make editing the documents the attack.
2. **The trade leaves procedure in the unauditable store.** A wrong fact can now
   be opened; a wrong method still cannot. You cannot grep a reasoning habit.
   The traditions did not leave procedure in the practitioner's head either;
   they versified it. Forward-references Ch. 4.
3. **The surviving shape is the unlucky bard's.** Fluent breadth over verifiable
   depth is precisely Taliesin's figure. Not an argument against the trade, but
   an argument that the verification layers around it are now load-bearing.

New notes 17–18: van der Giessen, with the observation that his benchmark
figures will age within months while the structural argument will not, itself an
instance of his own thesis; Allen-Zhu & Li, arXiv:2404.05405, flagged as a
measurement of a storage regime rather than a law, with later work proposing
somewhat higher per-parameter estimates.

## Build

`viking-poets.docx` regenerated via pandoc. `viking-poets.pdf` NOT regenerated:
the Typst build needs `@preview/cmarker:0.1.1`, which was unreachable from the
build environment. Run `make pdf` locally to refresh it. Chapter-argument index
lines in both chapters were extended to cover the new material; `book.typ`,
`Makefile`, and `build.sh` are untouched.

---

# Revision pass — What the Viking Poets Knew

Editorial and fact-check pass over `chapters/`. Prose only; no argument, structure,
or citation content was altered. `book.typ`, `Makefile`, `build.sh`, `README.md`,
and `DESCRIPTION.md` are untouched. Full line-level diff in `REVISIONS.diff`.

## Fact-check (all verified against sources; nothing needed correcting)

Every post-cutoff claim in the manuscript holds up:

- **Gurnee et al., "Verbalizable Representations Form a Global Workspace in Language
  Models"** (Transformer Circuits, Anthropic, 2026-07-06). Title, date, J-lens/J-space
  characterization, the five functional properties, and the access-vs-phenomenal
  restriction are all stated correctly. URL `transformer-circuits.pub/2026/workspace`
  is live.
- **Karpathy LLM-wiki** (April 2, 2026 tweet, 16M+ views). Three-layer markdown/Obsidian
  architecture — immutable `raw/`, LLM-compiled `wiki/`, schema file — plus lint passes,
  described accurately.
- **MemPalace / Milla Jovovich + Ben Sigman.** The surprising attribution is real: the
  actress co-built it. 96.6% R@5 raw on LongMemEval, 100% with Haiku reranking, method
  of loci, verbatim storage — all correct.
- **OpenClaw.** Append-only log, curated long-term memory file, "memory flush" before
  compaction, and the three-phase "Dreaming" consolidation pass — all real and accurately
  described.
- **Karen Thomson, *The Decipherable Rigveda: The Earliest Indo-European Poetry***
  (Motilal Banarsidass). Title, publisher, the *grávan* = "a man who is singing" word
  study, and her Bristol/Warwick/Edinburgh training all match.

Classical/scientific claims spot-checked and sound as written: O'Keefe's 2014 Nobel for
place cells; the digamma recovered from Homeric meter (*woînos*, *wépos*, *androtēta*);
the boar's-tusk helmet in Mycenaean graves and Linear B; Ugaritic (1929) and Linear B
(1950s) as decipherment keys; Hygelac/Chlochilaicus in Gregory of Tours; Damasio's
somatic markers; Byzantine fault tolerance (Lamport 1982); Bitcoin (Nakamoto 2008). The
manuscript's own hedges on contested points (Haïk-Vantoura's decipherment, Delitzsch's
*edin*/Eden, the dating of the Song of Deborah, the boar's-tusk helmet as memory vs.
excavated object) are correctly placed.

## Style pass

**Em-dashes.** Removed all six prose em-dashes (all in Chapter 3), recast per house style
as commas, colons, or parentheses. Epigraph attribution dashes (`> — Author`) left in
place as a deliberate, consistent typographic convention.

**Staccato antithesis pairs.** Dissolved 24 clipped "X isn't Y. It's Z." / "Not X.
Structured Y." constructions across the introduction and Chapters 1, 2, 4, 5, 6, 7, and
the conclusion. Recasts vary — "not X but Y", semicolon merges, and full rewrites — to
avoid trading one machine cadence for another while keeping the direct register. The
argument's emphasis is preserved (e.g. "the disagreement isn't a failure of the system;
it *is* the system").

**Filler vocabulary.** "crucial" / "pivotal" in running prose and footnotes replaced with
"decisive" / "essential" / "central" / "the layer that matters most". A doubled "robust"
in Chapter 1 and two more in the conclusion varied to "durable". Left untouched:
technical uses ("error-correction robustness", "the encoding is so robust that
comprehension is not required"), the genuine metaphor "compressing a symphony into a
sentence", and the "Cannabis Synergy" paper title in a citation.

**Trailing whitespace** trimmed from chapter files.

Left deliberately intact: the attributed under-15-word quote in Chapter 7; the rhetorical
list cadence ("Standard intelligence tests: normal. Logical analysis: intact.") which is
voice, not antithesis; and all footnote scholarship.

## Rebuilding

The committed `viking-poets.pdf` / `viking-poets.docx` were removed because they no longer
match the corrected source. Regenerate them from `chapters/`:

    make            # PDF + DOCX via Typst / pandoc
    ./build.sh      # PDF only (typst compile book.typ book.pdf)
