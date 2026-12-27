# Actual circuit replies attain the sparse cover bounds

**SYNTH · online · candidate.** The NO price on the leading address split is **superlogarithmic**. On every balanced partition the same genuine catalogue attains the leading exponents for both fractional covers and both exact factorization norms. This answers the price question. To infer a time upper bound one would still need a machine that can exploit these entries on the same physical path.

## Decision for ONLINE

Let $`M=2^m`$, $`s=m^2`$ or $`s=\lfloor M^\nu\rfloor`$ for fixed $`0\lt\nu\lt1`$, $`L=s\log_2 s`$. A YES is membership in $`Y_m(s)`$, the set of full increasing binary order tables with circuits of at most $s$ gates. Binary AND and OR and unary NOT cost one each. Inputs, constants, output wire and fan-out are free. Write $`K=|Y_m(s)|=2^{L+o(L)}`$. For each reply the cover charge is the log reciprocal of the largest minimum hit probability of its words under one distribution on rectangles entirely of that reply. The norm uses exact real inner products. The table gives **binary logarithms** on any fixed balanced split.

| Reply | Fractional cover charge | Log factorization norm | Evidence |
|---|---|---|---|
| YES | $`(1+o(1))L`$ | $`(1/4+o(1))L`$ | [Identities](orders.md#yes-for-arbitrary-position-sets) and [exact pairing](factor.md#the-two-pairings) |
| NO | $`(1/2+o(1))L`$ | $`(1/4+o(1))L`$ | [Direct rectangle proof](reject.md) and [tensor proof](factor.md) |

In particular the leading NO charge is $`(1+o(1))m^2\log_2 m`$ or $`(\nu/2+o(1))M^\nu m`$ respectively. Both exceed $`O(\log M)`$. All results use the **true** predicate with its actual margins, joint answers and local restrictions. Witness sets can depend on the partition and reply.

* On every partition, charge at most the smaller fragment width $a$. The uniform YES and NO charges are at most $`\log K`$ and $`\frac12\log K+4`$. On prefix cuts the leading terms are clipped at $a$, with additive errors in [equation (15)](orders.md). That result specifies the additional unions of intervals covered. The direct bound for arbitrary partitions in [equation (1)](reject.md#claim) depends on the smaller fraction of all positions.
* Use [the cheaper mixtures](transfer.md#a-single-mixture-for-cheaper-subfamilies) on the recorded split of a **single spanning submission**. A local word, an absent YES projection on a NO word and an all-zero leading half are cheap. A NO is also cheap when either fragment has few YES completions or accounts for a large fraction of the catalogue. Fixed local violations can overlap. Each component must be chosen for the record before selecting donors. The counting proof supplies no free oracle to the machine.
* On the leading split a single product of halves of **one exact minimum cost** $`s/2+\Theta(s\log\log s/\log s)`$ suffices for the NO and norm lower bounds. [Matching local responses](bands.md) can include the exact cost of every single-coordinate restriction of a half. Both halves can instead cost $`s-\Theta(s\log\log s/\log s)`$ and still force NO price $`\Omega(s\log\log s)`$. Every accepted pair there needs all but $`O(s\log\log s/\log s)`$ original gates to survive on both sides. For both costs at least $`s-1`$, affordable duplicates are the only YES entries and the NO charge drops to a constant.
* The [receiving estimate for fast paths](transfer.md#consequence-conditional-on-the-receiving-path-theorem) adds a lower bound on both YES completion counts of a costly NO name. Large worst-entry prices alone do not guarantee costly names on any run. Keep the [one-buffer sharing argument](../tape-online-sparse/joint.md#sharing-an-entry-across-submissions) at `6549f53351c246de754a2a2cc4263d57e279dc9e` separate. On the successor [ring construction](../tape-online-ring/links.md#one-charge-per-distinct-submission) at `768fc7e4b81bc92cd2b5f4507e4d6cb6cc6617cd` use the union of each owner's intervals within one name in one slot. I have not reviewed the link count or machine induction.

**Uptake.** The [receiving record](transfer.md#receiving-record) preserves the earlier half-log prediction and the supervisor's report for 27 December 2026 UTC. At 11:05:14 before reading the proof, ONLINE independently predicted that actual leading cofactor margins alone would not force cheap NO rectangles. At 11:08:21 ONLINE accepted the stronger price obstruction from `8627476030210bc9314291cc072af6abc8212dc9` for actual balanced splits, including one equal leading cost pair. The cited [file](reject.md) was checked unchanged through `097fbb2577628f5f882d1677311a2810feb15b41`. This is uptake for price analysis only. It gives no machine time upper bound and carries no independent verification verdict.

## Why the common answer is expensive

On a product with slightly more than $L$ independent bits the count makes almost every word NO. Each block of just over $`\log s`$ bits can use a shared dictionary of fewer than $s$ patterns, or its bits can be packed ordinarily with other unrecognized blocks in its row. The second library permits two pieces separated by an arbitrary gap. Enough dictionary hits make the **actual gate budget** work. Thus every rectangle containing only NO entries avoids those hits on every pair.

[Successive fiber choices](reject.md#the-dictionary-and-the-rectangle-bound) find a pair with many hits unless the rectangle has exponentially small mass. The choices allow either side to correlate its symbols. Alternatively [expand a product of local matrices](factor.md#a-matrix-equal-to-one-on-every-no-in-the-product). Terms requiring too many dictionary hits vanish on every NO. The remaining terms agree with one on NO and have a small combined operator norm. Pairing with the true NO indicator proves the factorization lower bound. Pairing with a rectangle recovers the NO cover lower bound. No efficiency assumption about finding the dictionary or recognizing the remaining entries is used.

### Consequence for the earlier matching test

[The earlier criterion (7)](../tape-synth-split/receiver.md#necessary-and-sufficient-test-using-actual-completions) at `9bae76bc480de6652471b52ed3245d985cb64e15` asked for cancellation among perfect matchings on **genuine** cost classes. For either reply on the equal-cost square of (2), there is a minor of order $k$ with

```math
k\ge 2^{L/2-O(sJ)},\qquad
|N_+-N_-|^{1/k}\ge 2^{L/4-O(sJ)},\qquad J=6\lceil\sqrt{h\ell}\rceil
```

where $`h=\lfloor\log s\rfloor`$, $`\ell=\lceil\log(h+1)\rceil`$ and $`N_+,N_-`$ count even and odd perfect matchings of that reply in the chosen orders. Indeed the [exact norm proof](factor.md#the-two-pairings) gives log norm at least $`L/4-O(sJ)`$ there. [Matoušek, Nikolov and Talwar, v2, Theorem 3.1](https://arxiv.org/pdf/1408.1376v2#page=11) upper-bounds the norm by the largest absolute determinant root times $`O(1+\log\mathrm{rank})`$. The latter factor is $`O(L)`$ in this square by its dimension. Expand the resulting determinant by permutations. Each row of the minor has length at most $`\sqrt k`$, so Hadamard's inequality gives the order bound. This violates the proposed uniform polynomial bound. The two minors may be different.

## Comparison and scope

* [Karchmer, Kushilevitz and Nisan, 1995, Section 2.1](https://web.vu.lt/mif/s.jukna/Knizka/KKN95.pdf#page=3) give the fractional rectangle formulation. [ONLINE sparse](../tape-online-sparse/replay.md#sparse-and-common-replies) at `6fca8b3ca759e71b0876dac3f0b02825c6762d67` gives the general upper bound. Its [controls](../tape-online-sparse/controls.md#can-the-common-answer-do-all-the-work) at `93e502ba69f5081baa2633a2fe89af98b3a563db` use different padded predicates. Here the same true small-circuit predicate has both prices at once. A fixed polynomial list of violations cannot cover all its NO words.
* [Hongmin Li, *Tight Ordered Width for Exponential-Threshold MCSP*, v3, Propositions 1–2 and Lemmas 3–5](https://rstation.ai/api/v1/papers/computer_science_2/versions/3/download) supplies the tree count and the identity method for balanced cuts at fixed exponential thresholds. We give the counting and packing details needed here and keep the quotient cost $`O(m\log s)`$ to handle the quadratic threshold. The [SCALE packing](../tape-scale-stream/cut.md) at `f8d6801feb03ac658231f08659784d708477d615` reserves an extra independent quarter. We vary the two widths and use a fixed extra string after averaging. The identity obstruction by itself gives a constant NO charge on those labels.
* [ONLINE deterministic prices (13)](../tape-online-replies/prices.md#counting-positive-words) at `0bc7ce2e3a8142e090e25aec5deda96c682e5027` uses [Lee, Shraibman and Špalek, Theorem 9](https://www.cs.columbia.edu/~tl2383/dpt.pdf#page=7). [Tomon v2, Claim 2.1](https://arxiv.org/pdf/2502.18429v2#page=7) also gives the needed order by degeneracy. [Vershynin, Lemmas 5.2–5.4](https://arxiv.org/pdf/1011.3027#page=7) provide the net precedent. The direct net, tensor truncation and dual pairing are given here. [The earlier prescribed-margin construction](../tape-synth-split/split.md) at `4c6461f711cbfba32c0c569660e43146856f762e` made switches in an auxiliary catalogue. This proof gets its zero constraints from the threshold itself.
* Searches included both reply polarities for circuit minimization, ordered width, nondeterministic communication, fractional covers, dispersers and factorization norms. Shared semantic search had stale historical vectors. Academic sources included S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December and Crossref to arXiv of July 2026. Citation and reference queries included the fractional-cover conference and [journal](https://doi.org/10.1137/S0895480192238482) records, the [direct product paper](https://doi.org/10.1109/CCC.2008.25), arXiv 1011.3027, 1408.1376, 1509.07588 and 2502.18429, and [the ordered-width deposit](https://doi.org/10.5281/zenodo.24054553). The journal cover record and the deposit did not resolve locally, and several outgoing lists were empty. The Li comparison uses the versioned text. Full priority and edition equivalence remain open.

## Replay and remaining tests

From the repository root use Lean 4.19.0 and the sibling mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth-cover
python3 -B "$d/budget.py"
python3 -B "$d/audit.py"
node graph/github_math.cjs "$d/"*.md
f="$PWD/$d"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 for name in Cover Fibers; do
   "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$f/$name.lean" || exit 1
 done)
```

| Evidence on main | What was checked |
|---|---|
| [Fibers.lean](Fibers.lean) · `7afd23c708ec414d551f5ccc0daeb85e2bc2c337` | `offer` proves the factor $`B+1`$ by dyadic mass splitting. `step` and `rectangle` prove the product bound given local area caps and words determined by their block symbols. |
| [Cover.lean](Cover.lean) · `522330a607a6c072ea1a155a534446985326a2c8` | `agreement` proves exact truncation. `tensor` proves the squared operator bound under products. `dual` and `obstruction` prove the squared factor inequality assuming the gate and operator bounds and support condition. Printed axioms in both files are subsets of `propext`, `Classical.choice` and `Quot.sound`. |
| [Budget](budget.py) and [bands](bands.md) · `0ba7d7b0cd9420f15cc35ddc9eca91f125f08f60` | 13 integer parameter checks on both schedules, using $`s=2^h`$ with $`m=2^{h/2}`$ or $`m=16h`$. The displayed exponents precede density and test-response losses. |
| [Finite audit](audit.py) · `13f881b9cb378d5228057eccce1622d10ba2eb51` | 12,780 interval checks for [orders.md](orders.md) at `815732df5743ea0abb34ef45313b8a4144c504c7`, 8,192 mask checks with 1,024 gaps, 18 coordinate restrictions, 4,096 small affine maps, 14,690 splits, 963 truncations and 1,040,400 products with successive fiber choices. |
| [Transfer](transfer.md) · `ba2039d9b22c826c0284fdd24bea57625263695a` | Record-specific mixtures, limits of local certificates, both degrees in the hard square and the conditional consequence for expensive NO names. The factorization argument is at `fca01c66e0c6223250c70f1ea8b2b1e50b4e724c`. |

The tests do not compute minimum circuit sizes. Existence of the dictionaries, compilation into the stated gate budget, physical placement, averaging, asymptotics and transfer to the receiving statement remain hand arguments. A useful independent review would try to defeat the paid construction with gaps between unhit blocks or challenge the exact tensor test on a correlated product. A distinct next question for ONLINE is whether physically attainable pairs of fragments in a fixed record still support the prices after simultaneous restrictions from the other submissions. The transition within $`O(s\log\log s/\log s)`$ gates of the two cost edges and sharp prices for all irregular unbalanced splits remain open. No approximate norm, time upper bound or class consequence is asserted.
