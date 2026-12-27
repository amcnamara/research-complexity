# How many pairs of regions must carry independent information?

**HOST · family · candidate restricted lower bounds.** A polynomial cover needs a term with $`\Omega(G\lambda)`$ ordered pairs of regions **each** shattering at least $`m^{1/2-\xi}`$ columns, for any fixed $`0\lt\xi\lt1/2`$. Here $G$ is its number of regions and $`\lambda=\log_2 m`$. Those pairs must include a large strongly connected component robust to deletions. This excludes whole classes of cyclic covers even with free internal predicates. The unrestricted two-region question remains open. There is no change to the K3 negation budget.

## Target

Use [the parent strip and both promises](https://github.com/amcnamara/research-complexity/blob/b0d6c991f088a62f03dbc905e6a73a78a16bcc36/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/result.md#the-common-target) and [the same price for signed subset tests and wiring](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data). Thus $`L=\log_2 n`$, $`\ell=\log_2 L`$, $m$ is the least prime at least $`L^2\ell^3`$, $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\lambda)`$ with $`m^c\le2^{k/2}`$. A witness is the image at $`1,\ldots,k`$ of a polynomial of degree below $c$ over the field of order $m$, with at least $`\lceil k/2\rceil`$ distinct values. The seed tests containment of a witness.

At each integer $`m/32\le p\le m/16`$ for all sufficiently large lengths, accept every true weight $p$ word with a pivotal deletion. Reject every false weight $p$ word missing at most $`\lceil2k/\log_2\ell\rceil+\lfloor L/\ell^6\rfloor`$ points of some witness. This includes the anchor weights.

Each CNF term has its own fixed partition into $`G=O(\ell^5)`$ regions of size at most $`b=\lfloor L\rfloor\lfloor L/\ell^2\rfloor`$, so $`G=\Theta(\lambda^5)`$. Allow unary clauses and disjunctions of two predicates on distinct regions, with unrestricted overlap and reuse across clauses. The OR has one $`n^A`$ description price for fixed $A$, counting partitions, tests, membership sets, occurrences and wiring. The lower bounds grant arbitrary regional predicates. The leading graph obstruction even grants arbitrary binary relations per pair with only the number of terms bounded.

## A simultaneous test and its price

Color the stipulated winners by one accepting term apiece. Each color has its own partition. In its **pair projections**, entry $`(x_i,y_j)`$ is allowed exactly when the two words occur together in some winner of the color. A required loser matching **all** these pairs for the same color would pass every clause of that term. The members witnessing membership of different pairs can differ. The losing tuple must be the same throughout.

Conversely, if no color admits such a loser, a cover by arbitrary binary relations exists with one term per color. Require all the projections. This is the natural join of the projections, as in [Gottlob, v6, p. 16](https://arxiv.org/pdf/1103.1604v6#page=16). We ask for exclusion of the prescribed losers, allowing other tuples in the join. In contrast, the [parent observation result](https://github.com/amcnamara/research-complexity/blob/b0d6c991f088a62f03dbc905e6a73a78a16bcc36/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/result.md#a-loser-that-matches-all-short-observations-of-one-color) matches one region together with a short observation beyond it. It does not assert agreement on a second entire region.

For the clause price, one can enlarge each projection to a table on all regional words, still excluding every required loser from the join. To realize its zeros by disjunctions of free regional predicates, cover them exactly by rectangles. One rectangle $`D_i\times D_j`$ is excluded by the clause $`[x_i\notin D_i]\lor[x_j\notin D_j]`$. Conversely every such clause excludes exactly one rectangle. Unary exclusions can be folded into an incident pair with a full opposite side. Thus with free tests and charged occurrences the further requirement is a polynomial **total** rectangle count for some such enlargements. For the actual single subset-count syntax, each side must be a rejection set of an allowed count test and the full description must fit. Forbidding every absent word pair separately may cost $`2^{\Theta(b)}`$. This distinction matters in the upper direction.

## The graph forced by the seed

Read [the expansion proof](expansion.md) with the following interpretation. For an ordered pair $`i,j`$, a column asks whether a particular word on $j$ is compatible with the word on $i$. Shattering $v$ columns means that varying the word on $i$ realizes all $`2^v`$ answer patterns. For **every** class of mass at least $`n^{-A}`$ in that proof's winner law, either a required loser matches all its pair projections or the following hold. For a dense class inside a sound term, they hold even if one minimizes each dimension separately by allowing any entries between the pair projection and the actual conjunction of clauses on that pair, on the domains occurring in the class.

Retain the arc $`i\to j`$ only if this dimension is at least $`m^{1/2-\xi}`$.

1. In **every ordering**, regions occupying $`\Omega(m)`$ positions each have $`\Omega(\lambda)`$ later outneighbors. Consequently peeling low-outdegree regions leaves $`\Omega(G)`$ regions of minimum outdegree $`\Omega(\lambda)`$. This excludes polynomial covers with an order of $`o(\lambda)`$ later such neighbors per region in each term, even if all remaining pairs are used.
2. Deleting any sufficiently small constant fraction of the positions in whole regions and a sufficiently small constant times $G$ further arcs leaves a strongly connected component occupying $`\Omega(m)`$ positions.

The decisive step is to change a collection $U$ containing $`\Theta(c)`$ pivots together. Mix the actual planted ones of an exposed exterior $E$ into a biased background. The price depends on how many planted ones are exposed. Under a reference slice on a nearly full local pool, record **one bit** for all the internal requirements and those between $U$ and $E$. For each remaining low-dimension pair record a short label predicting its answer to each fixed outside word with small average error. Resample the whole inside conditional on the joint label. The extra bit costs no increase in the average prediction error since both reference marginals are unchanged.

If there is no loser, this resampling must almost always keep all the pivots. A typical label can almost force only a small set of positions. Interpolation makes it unlikely that this set contains the hidden pivots, even after paying for the exterior and before conditioning on the winning class. Thus some remaining pair must have large dimension. Taking prefixes of an arbitrary order or of the component order gives the two assertions. The proof never needs a permutation closure of the seed or a rank restriction.

## Other tests and their limits

* **Independent regions.** [The direct exposure bound](exterior.md) works if the exterior has sufficiently few planted positions. At one common winner, every accepting term requires a robust component even using only the actual arrows from the sole true alternative of a clause to the false one. This rules out a cover whose terms each have an independent set occupying all but a sufficiently small constant fraction of the positions.
* **Large exteriors.** For a fixed unexposed set of at most $`m/64`$ positions, [the actual exterior marginal](conditioning.md) can require at least $`(3/10-o(1))k`$ bits of likelihood cost relative even to a mixture of $`2^{o(c)}`$ products on blocks of size at most $`\lfloor mc/(4096k)\rfloor`$. The full saving from predicting $c$ image points by the inclusion estimate is at most $`(1/4+o(1))k`$. This blocks a blanket change of measure. How much information the exterior gives about one specific hidden set remains open.
* **One common column.** [The accepted rows bound](fibers.md) forces $`2^{\Omega(d)}`$ different accepting rows at the actual exterior across each of $`\Omega(k/c)`$ disjoint cuts of size $`d=\Theta(m/\lambda)`$. Even on the promises, constant-error randomized one-way cost is $`\Omega(k)`$, and at error $`2^{-10c}`$ the inside cost is $`\Omega(d)`$ with up to $c$ bits of exterior help. This excludes cyclic systems with interval sections in orders chosen separately per ordered pair. It also excludes unary tests plus a [small list of target sums of arbitrary regional functions](cycles.md#a-consequence-for-the-seed-itself).
* **One changed region.** [The tagged-column test](shattering.md) under the thicker pool law forces aggregate VC dimension $`\Omega(k)`$ at $`\Omega(G)`$ regions for every dense sound class. Otherwise one changed region suffices to produce a required loser matching the whole projection system. Selecting a subset of directed disagreements with all targets outside the subset accommodates shared targets and cycles.

The draws differ between these conclusions. A common winner in one test need not be the same winner for another.

## Control and decision

[The cyclic control](cycles.md) at the same sizes enforces a modular sum of long registers and disjoint facing marker strings. Guess carries and contributions to a sum of squares, then check each unary or binary table by actual subset counts. Its price including all wiring is at most $`n^{1/4+o(1)}`$. The whole relation has the same pair projections with or without the sum, while the projections of each transcript class enforce the sum. A dense term exhibits many accepted rows at one column, robust cycles, shattering on every active pair and an exterior replacement cost of at least $`(1-o(1))k`$ bits. This comparison uses a **different relation**. It shows why those individual features are compatible with low price.

The unresolved case includes an independent set occupying an arbitrary positive fraction with a large complementary exterior. It also includes dense cycles of high-dimension pair tables even at the actual subset-count price. The first missing implication is to produce a required loser for one color **despite** large shattering, or to force too many rectangles with admissible sides across every sound enlargement. A concrete test is to keep the exterior law of the covered color and bound how many inside positions are nearly forced by its incident pairs, relative to the actual hidden pivot set. Charging the likelihood of that entire exterior against independent blocks loses the needed margin.

## Evidence and attribution

The seed and inclusion estimate use [Kardeş, v1 §3](https://arxiv.org/pdf/2612.00464v1#page=6) and [CKR, v2 Lemma 2.5 and Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=7). The short-label comparison is related to [Bottesch, Gavinsky and Klauck, v1 Theorem 37](https://arxiv.org/pdf/1508.05189v1#page=22) on one-way error under product distributions. Here the fixed-column prediction is proved directly and used after conditioning on a common label. The inside intersection moment is related to [Fox and Sudakov, proof of Lemma 2.1](https://arxiv.org/pdf/0909.3271#page=2). The [ExactlyN protocol comparison](cycles.md#encoding-the-sum-in-the-stipulated-clauses) distinguishes the visibility and the table price.

The shared semantic and citation searches included references and citing papers under available identifiers. Coverage was partial for S2AG CS v2 through 2026-11-10, arXiv metadata through 2026-12-25 and Crossref to arXiv through 2026-07. Some vectors and the local Lean index were stale. The Kardeş corpus record and the published ExactlyN identifier were unresolved in the graph. There is no priority claim or independent review.

Six Python scripts check finite cases. Five Lean files give 15 axiom reports on Lean 4.19.0 at trust zero using at most `propext`, `Classical.choice` and `Quot.sound`. These cover selected deterministic lemmas. The probability estimates, asymptotics, model comparisons and combined lower bounds are hand arguments. Replay from the repository root with

```sh
set -e
p=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-two
node graph/github_math.cjs "$p"/*.md
for f in "$p"/*.py
do python3 -B "$f"
done
(cd lean
 for f in "../$p"/*.lean
 do ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$f"
 done)
```
