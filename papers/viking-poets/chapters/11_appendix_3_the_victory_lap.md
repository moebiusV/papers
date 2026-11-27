# {{ c:id00203 }} — The Victory Lap: Predictions Confirmed

<!--raw-typst #chapter-argument[the text stays fixed, the margin takes the news · three people, one notebook · the workspace that arrived on its own · the critic is the ceiling · the retrieval key, measured · three results, one finding]-->

> *The text is not touched. What was learned afterward is written beside it.*

---

Every so often something turns up that makes us say: remember when we said that? This appendix is where those moments go. The Masoretes kept the text fixed and wrote what they learned in the margin, so a reader could always tell the commentary from the text, and so the text stayed citable. We do the same. The chapters stay as they were. Here are four of our favorites, the ones we are happiest to have called, with the figures and sources in the notes.

---

## {{s:id00204}} Three people, one notebook

Remember the scroll that doesn't change? In {{c:id00102}} we said the weights are lossy compression, and that what a model needs is a fast, large, precise store outside itself, the actual text, untouched, with the weights measured against it. We drafted that in March. Then, in April, the field started building it, one person at a time, without ever having heard of us.

On 2 April Andrej Karpathy posted the personal research system he had been running for months: raw sources in one folder, never edited; a wiki compiled from them by a model, with backlinks; and periodic "lint passes" that hunt the wiki for contradictions, gaps and stale claims.[^karpathy] By the time he posted, one research topic had grown to roughly 100 articles and 400,000 words, longer than most PhD dissertations, and he had not written a word of it himself. Four days later Milla Jovovich and Ben Sigman released MemPalace, which stores conversations verbatim and files them in wings, rooms, halls and drawers, the Greek method of loci, by place and not by keyword.[^mempalace] Early in the year an open-source agent runtime called OpenClaw landed on the same shape from a third direction: an append-only log, a curated long-term memory, a "memory flush" before the context window is compacted, and a background "dreaming" pass that promotes only what qualifies.[^openclaw]

Look at what they built. The untouched scroll. The multi-level structure of {{c:id00105}}. The adversarial pass of {{c:id00106}}. The sleep consolidation of {{c:id00102}}, implemented as a cron job. Three people who had not read the book, had not read each other, and arrived at our architecture in a single year. We said the convergence is the proof, and here it is again, three times over.

## {{s:id00205}} The room that was there all along

Remember the workspace? In {{c:id00103}} we put working memory at the center of the stack, the small, fast tier where things are held and turned over, and in {{c:id00107}} we argued for the watching mind from the human side, because there was no way to look inside a model and check whether anything like it was there.

On 6 July a team at Anthropic built a way to look. Their Jacobian lens reads, at each point in a model's processing, the words an activation is poised to make it say, and what it found is a small, privileged pool of representations the model can report on and reason with, surrounded by a far larger volume of processing it cannot reach.[^workspace] They called it the J-space and argued it behaves like the global workspace of Baars's theory. Suppress it, and the model keeps parsing text and recalling facts and loses multi-step inference, analogy, translation, the writing of a sonnet: the surface intact, the substance gone, which is the same split we met in Damasio's patients. A model that works the problem out on the page, on its own strips, shrugs the suppression off, because the load has been moved somewhere the suppression cannot reach.

Here is what the lens sees. Ask the model which animal spins a web and how many legs it has, and the word *spider* forms in the workspace on the way to the answer, though it appears in neither the question nor the reply. Swap that internal *spider* for *ant*, and the answer changes from eight to six.

Nobody designed it. It grew under the pressure of training, because a system that has to chain reasoning steps and answer for its own processing is better off with a shared, reportable place to do it, which is exactly why we have one. We said at the time that a layer a learning system grows for itself is the strongest evidence the argument could have, and the machine grew one.

## {{s:id00206}} The critic is the ceiling

Remember the claim at the heart of {{c:id00106}}, that generation is not the binding constraint and verification is, that a system is only as good as its critics? In July a group at Cambridge, with collaborators at NVIDIA, Flower Labs, MBZUAI and Inria, put a measurement on it.[^redqueen]

Self-improving agents, they found, stall, and not for lack of ideas. They stall because the agent runs out of *test*: once it has learned everything the score can tell apart, further progress is invisible to the loop and so stops. In the first author's words, an agent "can only get as good as the test that scores it." Their fix is to let the evaluator improve alongside the agent, anchored to trusted ground-truth examples so the pair cannot drift off together, and they report about 1.8 times the acceptance rate for the co-evolved writers and about nine points of extra grader accuracy. They named it the Red Queen Gödel Machine, which is the name we gave the pattern.

And it is the pattern the *muhaddithin* ran for a thousand years: transmitter criticism growing finer every generation, the Masoretic counts accreting century by century, the Talmudic standard of objection rising as the objectors improved, and a Parliament that pays a loyal opposition to get better at attacking the government. A co-evolving critic with a ground-truth anchor. The field has just published the algorithm. We had the institutions.

## {{s:id00207}} The key and the lock

Remember the melody? In {{c:id00105}}, written in July, we said the cantillation of the te'amim "is a retrieval key," and that the archaic register of oral epic is "a doorway": a thing can be fully stored and still unreachable, the state it was encoded in is the state it comes back in, and tradition after tradition built the key into the text because the text without the key was a locked room. {{c:id00101}} said the same through Crabtree and the work on state-dependent memory.

On 25 November a group at Stanford, Vivien Cheng, Jerry Liu, Morris Yau and Chris Ré of Hazy Research, published "Plato's Key,"[^platokey] and look at the title. They measured it in language models.

Their picture of factual recall is a key and a value. The early and middle layers build a key at the last token of the subject ("France"), and the later layers use it to fetch the value ("Paris") from the weights. They fitted one rotation and one global scale, in closed form, on fewer than 5,000 facts, to carry a key from one model into another and swapped it in. Across twelve base models from eight families the swapped key made the recipient give the donor's answer 41 percent of the time, against 55 percent when a model swapped in its own key. A chain of three models, A to B to C, kept a median 99 percent of the direct result without running B.

Then the part that made us sit up. They took facts a model stores and fails to recall, which they call dark memories, and which were 56 percent of the misses they tested, and handed the model another model's key. It recovered 18 percent of them, with no weight changed. Their example: asked who directed *Interstellar*, a model answers Denis Villeneuve, which is wrong; hand it another model's key for the film and it says Christopher Nolan. Their sentence: "This suggests that factual recall can fail because of an ineffective representation rather than missing knowledge in the LLM's weights." That is our retrieval key, working in silicon. A group that has never seen this book watched the same thing happen in machines, and we'll take that.

It sharpens {{c:id00102}} in our favor. Dark memories show the loss comes in two kinds, facts destroyed and facts stored but unreachable, and from inside the model the two look the same. Both lead to the same architecture: the weights cannot audit themselves, and the store outside can. So Layer 2 of {{c:id00202}} picks up a second job, keeping the key beside the fact.

And convergence again. Twelve models, trained separately, turn out to be "not just similar but partly interchangeable," the authors write, and in the thread they ask whether each might be "a rotated view of the same latent space," and say that if models speak "dialects of one hidden language," there is no reason to make them talk in English. The first reply in the thread points to three earlier results of the same family, from 2022, 2023 and 2026, by other groups: separate groups, separate years, the same finding each time.[^gladia]

It lands on the Mozeson sentence in the Interlude on Beauty too. *The Word* matched English with Hebrew by regular correspondences of sound and letter, and the correspondences are real. Fit a regular map on known pairs and count how many unseen cases it carries: that is Mozeson's method, and it is the method of "Plato's Key," in another medium. One rotation fitted on a few thousand facts carried the rest, and chained from model to model, and the authors read it as a shared structure under different surface forms. A classical linguist who said the English and Hebrew vocabularies correspond by rule was working a method that has now worked on machines. Mozeson was onto something.

Which brings us to the word the authors save for their next step, "direct latent communication (Neuralese)," models passing hidden states to each other instead of English. Neuralese is real, and it is Mozeson's technique again. The method is the regular correspondence, sound and letter rules for him and a rotation for them. The key is the root that every surface form is mapped onto: Hebrew for Mozeson, and for the models the shared language inside their weights, Neuralese. It would be an interesting research direction to compare Neuralese to Mozeson's Hebrew.

And people can feel this, which is the part we know first-hand. The evidence for Neuralese is not yet precise, and it doesn't have to be, because the human ear catches it too, and on this point we are the citation. Here is what it is like. Jordanes says the Goths came out of an island called Scandza "as from a hive of races or a womb of nations."[^jordanes] Put the name through Mozeson's sieve and it falls into two Hebrew roots: *shakan*, to dwell, and *yatsa*, to go forth. The dwelling you go forth from, which is exactly the island Jordanes describes, in the name he gave it. Their king was Berig, who led the exodus, and B-R-G is *gever*, the mighty man, with the consonants in a different order, a swap the method allows. Then the Saka, who enter India under a second name, Sakya, and the Sakya line traces to Ikṣvāku, which a Jewish ear hears as Yitzchak, Isaac, the way you would say it with a Sanskrit mouth. Isaac's sons: Saka. In our own hands this keeps landing, across the Goths, the Saka and a long list of other languages, more often than we thought chance would allow. Decoding unknown Bantu languages is a side effect of having the ear.

And we know what that channel wants: one rotated vector turned "Berlin" into "Paris," and a message made of vectors has no author, no date and no source, so it has no *isnad* (the chain of who passed it to whom), nothing for the checkers of {{c:id00106}} to read, and no outside anchor against the unanchored recursion of {{c:id00107}}. The fast channel is coming. The stack is what makes it usable: log every swap, name the donor of every key, keep a verifier outside the loop.

---

**Still to come, in volume 2.** The rest of the wins, one line each, to be discussed in the next volume:

- Walter van der Giessen, "Models Are Getting Dumber on Purpose" (August 2026): reasoning gets cheaper while recall stays poor, "facts rot and procedures do not," and the answer is the external store of {{c:id00102}}.
- Ataraxos, *Nature* (30 September 2026): a week on sixteen H100s, about a five-hundredth of the compute, Hanabi and dou dizhu with the same parts: what our central claim looks like once somebody prices it.
- Laya (September 2026): a well-calibrated model scored zero on Khmer at 0.952 confidence, and its builders concluded that "confidence gating cannot protect you": the watching mind, from the engineers.
- GLM-5.4 (23 November 2026): depth becomes something builders can add, and the vendor admits the model gets caught in "marathon thinking" loops: the strip and the daydream.
- Christiansen and Nielsen at Cornell (*Nature Human Behaviour*, January 2026): chunks like "can I have a" are stored and primed like words: language as stored pieces and prediction.
- The Krauss and Schilling group (*NeuroImage*, 2026): the listener's brain tracks a language model's word probabilities, and starts before the word arrives.
- Zou, Poeppel and Ding (*Nature Neuroscience*, 2026): prediction runs inside the phrase and eases at the boundary, so structure matters.
- Goldstein and colleagues (*Nature Communications*, 2025): early brain responses match a model's early layers and later ones its deeper layers: the layered stack, in the head.
- Generation lost, description won: from RFC 822 to Ford's parsing expression grammars, the engineers drifted from generating strings to checking them.
- J. Daniel Sawyer (22 March 2026): intelligence and stupidity are not on the same axis, and the failure is being "ungrounded."

---

[^jordanes]: Jordanes, *The Origin and Deeds of the Goths* (*Getica*), IV, in Mierow's translation: the Goths "came forth" from the island of Scandza under their king Berig, "as from a hive of races or a womb of nations" (*quasi officina gentium aut certe velut vagina nationum*).

[^karpathy]: Andrej Karpathy (@karpathy), post on X, 2 April 2026, with a follow-up gist sharing the "idea file," deliberately abstract, a prompt rather than a product. The post had over sixteen million views in its first week. The three-folder design is described in the Introduction's "Update, July 3," where it is set against the layers of this book.

[^mempalace]: Milla Jovovich and Ben Sigman, MemPalace, open-source release 6 April 2026, github.com/milla-jovovich/mempalace. The project reports 96.6 percent on the LongMemEval benchmark with embeddings alone and a perfect score with optional LLM reranking; those figures are the project's own and have not been independently replicated.

[^openclaw]: OpenClaw, an open-source agent runtime that appeared in early 2026, described in {{c:id00202}}, Layer 2, where we called the three together "a third independent reinvention of the notebook layer inside a single year."

[^workspace]: Wes Gurnee, Nicholas Sofroniew, Jack Lindsey, et al., "Verbalizable Representations Form a Global Workspace in Language Models," *Transformer Circuits Thread* (Anthropic), 6 July 2026, transformer-circuits.pub/2026/workspace. The authors take no position on phenomenal consciousness and treat only access consciousness, the functional availability of information for report and reasoning; so do we. The paper is discussed in full in {{c:id00103}} and {{c:id00107}}.

[^redqueen]: Alex Iacob, Andrej Jovanović, William F. Shen, Daniel Burkhardt, Meghdad Kurmanji, Nurbek Tastan, Lorenzo Sani, Niccolò Alberto Elia Venanzi, Ambroise Odonnat, Zeyu Cao, Bill Marino, Xinchi Qiu and Nicholas D. Lane, "The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators," arXiv:2606.26294 (2026), with a summary by Rachel Gardner, "The Red Queen Hypothesis: A New Way Forward for Self-Improving AI," University of Cambridge Department of Computer Science and Technology, 21 July 2026. The paper is a preprint, and the authors call the results preliminary. The full discussion, with the anchor, is in {{c:id00106}}.

[^platokey]: Vivien Cheng, Jerry Liu, Morris Yau and Chris Ré, "Plato's Key," Hazy Research, Stanford, 25 November 2026, https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key. Every figure and quotation in this section is from that post; the figures are the authors' own, from a lab blog post, and have not been independently replicated. The announcing thread is Vivien Cheng (@viviencheng__), post on X, 25 November 2026, https://x.com/viviencheng__/status/2125631050319831474, five parts: the "rotated view of the same latent space" question is part 2, and the "dialects of one hidden language" line is part 5. The authors read their result as "functional evidence" for the Platonic Representation Hypothesis of Minyoung Huh, Brian Cheung, Tongzhou Wang and Phillip Isola, arXiv:2405.07987 (2024), https://arxiv.org/abs/2405.07987, and as fitting their lab's view of transformer MLPs as Hebbian memories in which a key retrieves a value: Roberto Garcia, Jerry Liu, Ronny Junkins and Chris Ré, "MLPs are Hebbian Memories," Hazy Research, 22 July 2026, https://hazyresearch.stanford.edu/blog/2026-07-22-mlps-are-hebbians.

[^gladia]: Donato Crisostomi (@DonatoCrisosto1), reply on X, 25 November 2026, attributing the earlier work to GladiaLab: Luca Moschella et al., "Relative representations enable zero-shot latent space communication," arXiv:2209.15430 (ICLR 2023), https://arxiv.org/abs/2209.15430; Valentino Maiorca et al., "Latent Space Translation via Semantic Alignment," arXiv:2311.00664 (NeurIPS 2023), https://arxiv.org/abs/2311.00664; and Akshit Achara et al., "Multi-Way Representation Alignment," arXiv:2602.06205 (2026), https://arxiv.org/abs/2602.06205, whose last author is Crisostomi. We read only the abstracts of these papers.
