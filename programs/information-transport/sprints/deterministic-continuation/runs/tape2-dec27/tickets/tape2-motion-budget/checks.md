# A budget for retirement

**MOTION · candidate for [update](../../../../../../OBLIGATIONS.md).** A uniform construction avoids *all* future left crossings at the relevant edits while paying for the remaining decision. For the matched-read law, asking for future traffic or quadratic post-marker movement is [equivalent to asking for quadratic movement on the NO alone](transfer.md#the-exact-price-of-prescribing-the-future-as-a-reduction) whenever its own read is linear. The proposed disjunction is still open, as is that pure rejection bound. The obstruction rules out gaining anything from the timing option at this scale.

## Reading the result

Take [the timing statement](../tape2-motion-timing/direction.md#quantifiers) at `8430f286abcce52d07dc53e799b6b7fc7bf006c8`. The input model and circuit conventions are given in [transfer.md](transfer.md). Fix $`0\lt\mu\lt1/8`$ rational, $`B=N/2`$, $`S=\lfloor N^\mu\rfloor`$, $`Z=S\lceil\log S\rceil`$ and the maximal schedule there. The construction takes any fixed exact decider $M$. It does not use the law, seed, chosen negative or an efficient way to find them.

| Quantity | Compiled machine on a nonzero planting and any allowed negative |
|---|---|
| Prefix | The whole preparation is executed from blank and charged separately. It includes the real cut configuration of $M$ on zeros. |
| Read to marker | $`6B/p`$ moves on both, for fixed packing $p$ chosen for any desired positive linear cap |
| Nearby edits | All $`B/p`$ changed data sites are retired. Each has no subsequent crossing of its left edge. The distance to every other later edit grows unboundedly. |
| YES return | $`O(BZ)`$ steps to halt and $`\Omega(BZ)`$ movements before the respective edits, witnessed on distinct edges |
| NO return | At most $`T_M(z)+O_M(K(B+P_M(z)))`$ moves through halt, with $`P_M(z)`$ and $`T_M(z)`$ the original read and return moves on that NO |
| Width $K$ | $`\Theta(Zn)`$ for arbitrary $33Z$ changes. A separate version uses $`\Theta(Z)`$ for the chunk-supported timing product. |

No charge uses the editing step toward its own future. The construction trades computation against movement by sending an exact record through **unretired** sites. There is no compulsory return across already retired ones for combining batch results. [The archive lemma](archive.md) covers even corruption of a coordinate on its first visit. [The comparison](comparison.md) separates the sharp price of this lossless operation on the specified layout from the price of one decision.

For any law as in the question the planted marginal stays fixed, with a genuine negative within $33Z$ per seed. The reduction retains the original $`2^{-\Omega(H)}`$ exceptional scale and the two unconditional $`\Omega(B\sqrt S)`$ move requirements from the cut. It works also if the observer outside the machine reselects the negative before choosing the decider. The proof only needs the marginal and distance for the forward implication and matched reads for its converse. The all-zero planting costs at most $`2^{-H/2}`$ in the forward test. The estimates are never conditional probabilities given a linear read.

## Reproduction

Use Python 3.12 or later and the pinned Lean 4.19.0 from the checkout root.

```sh
run=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
d=$run/tickets/tape2-motion-budget
for f in Archive Motion Reduction
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean")
done
for f in archive motion costs
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

### Formal coverage

* [Archive.lean](Archive.lean) proves that each conflict eats a distinct bad block, including the case of a conflict internal to one block. A new coordinate table plus the excluded literals recovers the whole prefix when the old representation is exact and no remaining conflict exists. The Boolean existence query is specified logically.
* [Motion.lean](Motion.lean) chains ordered retirement segments with local lower bounds on the head position. It proves no future crossing including joins, correctness of the two sign tracks for writes, preservation of the unit movement count on a folded trajectory and a finite cost inequality.
* [Reduction.lean](Reduction.lean) proves the implications and equivalence given the simulation bounds and large-price hypothesis, with matched reads used only for the converse. A point can be length and seed. The typical events are those holding for all sufficiently large lengths off original mass $`2^{-\Omega(H)}`$. They are closed under fixed intersections and enlargement, the exact two properties used. Natural numbers suffice for cap multipliers, reciprocal lower-bound witnesses and codes for possible future certificates. The compiler may fix a unit cap for the forward direction. The physical construction supplies any requested cap.
* All three files pass at trust zero with warnings treated as errors. Printed dependencies lie among `propext`, `Classical.choice` and `Quot.sound`. The equivalence uses only `propext` and `Quot.sound`. Implementing the archive and layout on one tape, the visit and workspace estimates, the gate bound and the counting and conditional comparisons remain written arguments. There is no independent check of the new compilation here.

### Finite tests

* [archive.py](archive.py) checks 12,000 simultaneous affine queries against direct enumeration. It uses 540 generated words including block corruption, and every eight-bit suffix at two block sizes. The rebuilding procedure gets only the previous record and literal new batch. It tests 13,262 full searches, 397 changes of surviving model and 9,135 conflicts removing an old block. It found 238 exact fits, 595 completed wide records and 219 failures confined to uncovered words. These are toy scales. The polynomial basis computation and existence tests are functional, without a time claim for this Python implementation.
* [motion.py](motion.py) checks 348 schedules including every possible switch between widths at the sampled sizes. Of 10,290 retired sites, 8,064 have a later crossing on the right. None have one on the left. It also tests 2,048 folded trajectories with holds, advances simultaneous with work movement and changes of sign. All 47,628 marker moves agree. The route and replay tests treat record interfaces separately, supplying a batch by its specification in the folded test.
* [costs.py](costs.py) exercises 72 integer parameter and packing cases, 1,530 actual copies with 10,710 edge records, and 33,936 finite absorption cases. The buffer crossings have identical counts on different copies of the same length. Their state messages recover the word. The integer examples use selected powers and a sample polynomial overhead, leaving the asymptotic estimates to the proof.
* I compared pinned files and reran the [timing checks](../tape2-motion-timing/checks.md#verification) and [joint comparison checks](../tape2-check-joint/review.md#verification-and-limits) with the flags above, also SCALE's [Suffix.lean](../tape2-scale/Suffix.lean). These include 3,072 pairs of moving-boundary traces and 31,032 negative trials in the earlier joint comparison. They test prior ingredients independently of the new code.

## Provenance and limits

The [archive proof](archive.md) was first delivered at `f1827a8fd3f7861dd5c5b8bbb061bdc277ec9a6a`. The higher-level dependency is on [timing](../tape2-motion-timing/checks.md) at `8430f286abcce52d07dc53e799b6b7fc7bf006c8` for the law and the earlier controls. The [review of the earlier edit result](../tape2-check-edits/review.md) at `68d5f83e0cb9124d922b2be58c9da5a863589234` does not cover the new timing reduction. For the sharp YES benchmark use [the joint review](../tape2-check-joint/review.md) at `5715da9d1367e615b5f11b021493d141dd735091` on [field.md](../tape2-motion/field.md) at `111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498`. Its choice of the NO may depend on the individual machine.

[LAYOUT's delayed verification](../tape2-layout/defer.md) at `648257313f76e2c995a4ccec645a713a9b1e6581` and [tag prediction](../tape2-layout/tags.md) at `08994c15f8b1b38bd3c442e80165803f933e709b` supply the related affine and prediction methods. Here the stored conflicts allow recovery after each batch is left behind. In particular, testing a planting is only the first branch. The remaining computation receives its **actual** input, even on a negative for which no model fits.

[The comparison](comparison.md) applies the standard crossing-sequence record with fixed right context. See [Pighizzini, pages 4–5](https://arxiv.org/pdf/0905.1271v1#page=4) and [Shen, Uspensky and Vereshchagin, Theorem 152](https://www.lirmm.fr/~ashen/kolmbook-eng-scan.pdf#page=248). The resource here is directed transfer of a recoverable description on a specified layout. The separate comparison to [SCALE's update argument](../tape2-scale/suffix.md) at `711955174ba320ab0b79f6cab729cf58eec7528c` uses the external hypothesis $P=NP$. I checked [McKay, Murray and Williams, Algorithm 1](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=8) and [CHMY, STACS 2021, Lemmas 10, 17 and Corollary 18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=12). I could not verify the revision 1 PDF of the ECCC report from the live site, which returned a maintenance page. No new conditional simulator theorem from those authors is asserted.

I searched program records and the public semantic index by moving records, one-tape simulation, prefix updates and crossing sequences, then checked the primary texts. I searched local scholar titles and sampled both citation directions for [Hennie](https://doi.org/10.1016/S0019-9958(65)90399-2), [the information transfer book](https://doi.org/10.1090/surv/220), [Pighizzini](https://doi.org/10.25596/jalc-2009-107) under both journal and arXiv identifiers, [McKay, Murray and Williams](https://doi.org/10.1145/3313276.3316396) and the [CHMY journal version](https://doi.org/10.1007/s00224-022-10113-9). The local graph did not resolve the [STACS identifier](https://doi.org/10.4230/LIPIcs.STACS.2021.23) or the recent [25138444](https://doi.org/10.5281/zenodo.25138444) and [25208675](https://doi.org/10.5281/zenodo.25208675) deposits. The broad book lookup was incomplete, so I used title and identifier searches. Local coverage included S2AG CS v2 dated 2026-11-10 with citing years since 2020 and abstracts since 2018, Crossref to arXiv dated 2026-07 and arXiv metadata through 2026-12-25. The semantic DOI vectors were flagged stale. Priority remains open.

**Remaining test.** To settle the quadratic alternative one needs a pure lower bound on rejection under a linear NO read, or an actual counterexample with sufficiently cheap rejection against the proposed laws. Requiring recovery of a complete relocated suffix would change the decision problem. A narrower open comparison is whether one can remove the extra $n$ for arbitrary scattered changes by preserving only information relevant to the verdict. There is no unconditional improvement of the program's time exponent.
