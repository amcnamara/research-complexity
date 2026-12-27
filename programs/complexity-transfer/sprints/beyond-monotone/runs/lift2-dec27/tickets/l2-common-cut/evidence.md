# GLOBAL · One comparison for a binary span window

**Candidate for the circuit obligation.** A different subset-count threshold at every prefix still permits one wire map and one cut on a growing window, for every fixed $`0\lt\epsilon\lt1/4`$ at $`n=\lfloor P^\epsilon\rfloor`$. Short lists for whole transcript boundaries allow even a different arbitrary nonnegative real weighting at every boundary, for $`\epsilon\lt1/6`$. The question for arbitrary producers and arbitrary wire placement remains open.

There are two distinct barriers. A cheap physical producer obstructs **every** placement within a certain linear number of paired permissions. A rank obstruction permits **any** placement if enough logical variables occur only once, but that rank ordering itself is expensive. Neither is a counterexample with both unrestricted placement and the stipulated circuit cost.

## Fixed decision and scope

Use [the family and conventions of the residual comparison](../l2-residual/evidence.md) at `e638109d5b122b70c97ec46d6c94e7b47d3d9ee6`. At each sufficiently large order $v$ take the first valid labelled choice of [the four-regular host](../l2-uniform-host/proof.md) at `3b08d31999346ead42f6f26b64432e6cfdf6d510` with the charge only at the first core vertex, before all budgets, following [the shared cap comparison](../../reports/2026-12-27-170342-rank-budget.md) at `0a2da9124592e0ddc1f568b36a2af4256162a328`. The results apply to all compliant choices at those constants.

There are $`2v`$ edges and $`P=16v`$ ports. Accept every superset of any coherent row and reject every subset of any enabled Bob column. Allow arbitrary other outputs. The circuit is deterministic, with exact answers. Size $s$ counts all physical binary AND, binary OR and unary NOT gates once including every producer and input complement. Inputs, constants, wires, depth and fan-out are free. All logs are binary. Let $p$ be the actual NOT **inputs** in topological order, $`Q=2^k`$ for $k$ NOTs. We use $`s\le P^8`$, $`Q=o(P)`$ unless a result gives a wider range.

The target is the [binary span question](../l2-residual/span.md), one separately enabled bit per column, on any interval of at most $d$ consecutive weights. Let $`H(n,d)`$ be the worst minimum monotone binary size on such a window. For one chosen matrix and window, use one positive substitution into the two closures and require

```math
 \max_{\rm no}p\le a\le\min_{\rm yes}p .
```

A missing side imposes no constraint. The [first-difference comparison](scores.md) uses at most $`s-k`$ old binary gates and $k$ new binary gates. With wires the conclusion is exactly $`H(n,d)\le s`$. A map may be chosen anew for each matrix and window. The auxiliary [six equal-weight images](../l2-residual/span.md#six-equal-weights) witness membership **one word at a time** in the joint two-vertex task. There is no use of different comparisons for different words. A map built with additional monotone gates of cost $g$ gives only $`H\le s+g`$ with a uniform such bound. If no bound on $g$ is intended, [direct evaluation always gives a map](maps.md), even for the entire cube. On the interval the minimum extra cost lies between $`\max(0,h_I-s)`$ and $`h_I`$ for that instance's monotone window cost $`h_I`$.

## Positive results

In all three rows the window width can be $`d=\min(n+1,\lfloor c v/Q\rfloor)`$ with $`c\gt0`$ small enough. Each wire map preserves signs on the full cube and gives two-vertex coverage at interior weights. One arbitrary port per vertex is designated in advance. The other labels can be read individually. A score adds real functions of the local tables. The response to adding the designated port to a singleton is nonnegative. Hypotheses concern actual producer values, with no oracle gates.

| Argument | Hypothesis beyond the shared model | Example conclusion |
|---|---|---|
| [Charge the two sides of failed trials](scores.md) | At every ordinary prefix the next bit is ordered by the same fixed $J$ scores at equal visible labels. At most $B$ exceptional prefixes. Additional minor premise. | For $`B+1=O(P^{1-\eta})`$, $`0\lt\eta\le1`$, take $`\epsilon\lt\eta/(J+1)`$. Real coefficients can identify all individual bits. |
| [Certify adjacent rank boundaries](adaptive.md) | Input-dependent lists of at most $J$ scores in either direction, on the entire visible fiber of the promise, after omitting $B$ exceptional integer boundaries. | For a polynomial menu and $`B+1=O(P^\beta)`$, $`\beta+(2J+1)\epsilon\lt1/2`$ suffices. Each ordinary threshold of $p$ may use its own real weighted comparison. |
| [Certify conditional exits](prefix.md) | Fresh lists at each ordinary prefix, valid only there. Bound the product of distinct increment counts at late levels by (10). | For subsets and thresholds chosen anew at every prefix, polynomial menu and $`B+1=O(P^\beta)`$, take $`\beta+2\epsilon\lt1/2`$. No restriction on the increment alphabet is needed at early levels. |

The latter two proofs require only expansion for routing. They also allow some larger menus by (7) and (11). They assign many unary sites to each variable and to private dummy groups by a permutation fixed before observing the transcript. Two directions of exposure charge the waiting time to the first or last visit of a rank or prefix exit. This avoids a logarithmic loss per visit. At late levels only the actual path's lists need matching. If a first discrepancy occurs at an exceptional prefix, a new copy permanently passes its split by saving the high no or restoring the higher reference.

**Correction recorded in `e9898000335cb2771db7a7952c953736bf67b37d`.** The intermediate versions `d2aa4bfeb` and `4feec2450` enabled future dummy groups too early. The [finite regression](trials.py) reproduces a drop from 48 to 32 on the next trial. Keep those groups off until their copy becomes current. The earlier saved word is then contained in every future trial. This does not change the within-block estimates. Use the corrected versions for review.

The [bounded-exception argument](../../reports/2026-12-27-180342-prefixes.md) at `79f99408b301807cfc9377cbc7cce6b34a8452cb` uses exact agreement with a padding chain for a different observation class, including bounded tests and affine ranks. The present proofs allow heterogeneous increments or changing score lists, with different location, size and certificate requirements. There is no general inclusion. The [multiple-comparison argument](../../reports/2026-12-27-183342-windows.md) at `4f5ee7a28e1ffd46a61381279afed01ba3db5554` and [the mass argument](../../reports/2026-12-27-184842-hour-four.md) at `598f7b1fdf216aa9998e4e83838e3c3e425174c7` also address growing widths by combining tests. Here the answer at a successful trial is one fixed comparison.

## Adverse tests and missing implication

1. [Physical pairs](pairs.md) at `54b7c17d309aabb3e4e0b9d10cca4e3f1d1ea48d`. One fixed linear-size collection of pair conjunctions with arbitrary fillings is realizable in the host. Take the span predicate OR of logical pairs at middle weight. Counting touched physical pairs in bins of $`\lceil\log P\rceil`$ makes $`\max_{\rm no}p\gt\min_{\rm yes}p`$ on every correct wire assignment in that subcube, even with $`o(n)`$ additional positive binary gates. This covers arbitrary repetitions and permutations there. A separate decoding argument handles fixed programmable switch networks. The producer has $`Q=\Theta(P/\log P)`$. A legal full continuation exists at exponential size. In the direct subcube a full separator with $`4P^2`$ slack and $`2^{k_0}=o(P)`$ would suffice at the exact cap by sharing the NOTs across branches. The existence of that separator is open. Moving to other arms can make the original count constant.
2. [Relocation and rank](rank.md) at `7cbae57b81e5d93e0c84bdd3352f4a83c45b609d`. Use the binary rank $R$ of the enabled host columns. For every wire embedding of the middle layer anywhere, with $a$ logical pairs using their variables at most once, some no exceeds some yes in rank by $`\lfloor a/2\rfloor-1`$. Thus a short rank word could block such maps. [Repeating wires on spare edges](maps.md#why-extra-occurrences-change-the-algebraic-obstruction) cancels this obstruction on the middle layer. More importantly, under the separate Boolean full row rank premise the rank ordering is itself too costly. For each $`0\lt\lambda\lt1/2`$ some product-covered no has rank at least $`\lfloor P^\lambda\rfloor-1`$ above some product-covered yes but no higher transcript. This gives only **one pair**. It cannot be substituted for a whole window.
3. [Same-sign test](rank.md#a-cut-for-a-whole-cube-under-a-within-sign-order-condition). If at fixed visible labels the transcript respects large rank increases within each closure, one comparison would cover even the whole live span cube using separate programmed rank blocks. Under the same external premise this is impossible for all matrices at the cap. Thus any capped separator must sometimes reverse such a large rank difference **within** a closure, even when all visible labels agree. This restriction needs no bound on $k$.

The first missing implication is from a small shared producer network to one common placement and ordered extremes. For example, real weights chosen independently at every conditional prefix can make the product in (10) superpolynomial, and the adjacent-rank lists need not follow from such prefix-local tests. The next distinct test is whether the late levels can be matched without allocating one joint cell for every collection of their real increments. Neither an unrestricted negation lower bound nor a construction achieving a growing saving follows.

## Premises and status

The [checked comparison](../l2-check-uniform/review.md) at `a5152c21b5bcc4cd3d59f9aecc257d41ff818359` remains
$`\log_2(2C_k+1)\ge c(\log_2 v+v/2^k)`$, hence $`K_a(P)\ge\log_2 P-\log_2\log_2 P-O_a(1)`$, for minimum size $`C_k`$ with at most $k$ NOTs and minimum NOT count $`K_a`$ at cap $`P^a`$. Retain all three of its inputs.

* On one bounded-degree skeleton at each sufficiently large order $N$, for every integer size from $`\lceil\log_2 N\rceil`$ to $N$ there are disjoint induced expanders of that size covering a fixed positive fraction, with common expansion and degree bounds.
* [The fixed-alphabet Index lifting](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG) at alphabet $`2^{32784}`$ takes a rectangle DAG of size $u$ to rational polynomial calculus degree $`D=256\lceil\log_2(2u)\rceil`$.
* The connected rational Tseitin obstruction for at least four vertices and odd charge then gives minimum inclusive middle-third boundary at most $`3D`$.

These are retained premises of the baseline, without rebuilding the external release. The [minor theorem of Chuzhoy and Nimavat, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) additionally gives guests of vertices plus edges at most a fixed multiple of $`v/\log v`$ in a fixed-expansion bounded-degree host. It is used for the first row, the stronger gap option of (15) and the stated repeated-wire example. The [full row rank lower bound of Cavalar et al., v1, Theorem 4.16 and proof](https://arxiv.org/pdf/2512.19515v1#page=30) is a different premise used only in the physical rank exclusion and its consequences. It is applied on the entire Boolean cube, with no restriction to endpoint sizes. All new results here are hand deductions with the following limited checks. Independent verification and priority remain open.

## Verification by the author

* [Cut.lean](Cut.lean) checks seven finite deductions, including the mesh error, the two-sided squeeze, nonrepetition of exceptional boundaries, the exit count with repeated endpoints, summation of block prices, the waiting-time formula given equal expected gap sizes, and the four-word contradiction. [Rigidity.lean](Rigidity.lean) checks binary symmetric differences and the independent transversal and mate identities under the indicated subset-sum hypotheses. Across nine declarations the only reported axioms are `propext`, `Classical.choice` and `Quot.sound`. The stopping-time conditioning, graph embeddings, rank accounting, cost conversions and external inputs remain hand arguments.
* [trials.py](trials.py) enumerates 5,040 pad orders with 49,560 conditional hit times and 9,656 exact mean identities. After the regression control, 200 programmed examples each save a high no and restore a higher reference on the next trial. They test 6,000 window inputs and discard 313 candidate indices. These are finite examples of the decisions, without a check of asymptotic existence of the dispersed routing.
* [bank.py](bank.py) exhausts 46,656 three-pair wire maps. All 312 correct on the middle layer have the reversed order. There are 1,000 extra-gate controls. A separate order-69 four-regular completion verifies 781 positive and 243 negative words, 6,144 tied raw images and 16,384 source patterns. [mux.py](mux.py) checks 20 physical DAGs with 81,920 evaluations and at most 101 gates, including the branch NOT sharing of (6). It uses toy outside computations, without assuming a small actual separator.
* [rank.py](rank.py) checks 1,082,368 candidate systems after normalizing the independent transversal and target for two through four free pairs. Exactly one survives per order. On an order-220 completion it checks 1,024 signed words of three homogeneous blocks by raw port column rank. It also checks 198,626 weight-layer words of the repeated-wire control.

Replay from the repository root with Lean 4.19.0 and built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Set `PACKAGES` to the containing package directory if necessary.

```sh
set -e
t=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-common-cut
for f in trials bank mux rank
do
  python3 -B -Werror "$t/$f.py"
done
node graph/github_math.cjs "$t"/*.md
packages=${PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
export LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)"
for f in Cut Rigidity
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/$f.lean")
done
```

## Credit and coverage

The [port columns and affine guest](../l2-escape/projection.md) and [the total span extension](../l2-escape/bounds.md) are at `79d997fc471f24135a695d148b0d44f9291dbf96`. The [pruning calculation](../l2-parallel/regions.md) at `e81d1a9e16d5673c451458c10849096b6612f9f3` and [sparse tile routing](../l2-parallel/range.md) at `892cd5b3a95609da355eff602ee81fdeeebdcf5f` underlie the dispersed construction. Compare [weighted parallel tests](../l2-parallel/mixed.md) at `8e005d700b4b7aafffb1dc0eec668da60d1ef5bc`, [delayed permission choices](../l2-direct/observations.md) at `fbeae88f113c556000cfca2f6170ee53e00ff0aa` and [adaptive rank certificates](../l2-direct/adaptive.md) at `af686a76aa49bc666b7b97768c3ff778afc47d3c`. The [basis comparison](../l2-basis-gap/exchanges.md) at `46c4904ea066583da82fabfcad901c8cb70e8f27` identifies the external full rank function. The uses of a common permutation for many possible path lists, two-sided exposure at the conditional exits, the four-word count and the homogeneous coefficient-row test are the deductions proposed here.

[Amireddy, Jayasurya and Sarma, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) convert $k$ circuit negations into a monotone decision tree of height $`k+1`$ by querying the successive producers. That conversion alone gives no ordered window. [Kardeş, v1, Lemma 5.1 and Section 5](https://arxiv.org/pdf/2612.00464v1#page=10) give a monotone window construction costing $`n^{d+O(1)}(s+1)`$ for a monotone function computed at size $s$. The exponent depends on the width. The tests here use a given separator and seek to retain its actual size. The rearrangeable switching principle is classical, see [Beneš, 1964](https://doi.org/10.1002/j.1538-7305.1964.tb04102.x). The elementary two-color routing argument is included in [scores.md](scores.md). The preprint version of the full rank lower bound cited above is the one used, with [the published record here](https://doi.org/10.1145/3798129.3800911).

I searched the program, historical and semantic paper indexes for negation-limited circuits, decision trees, real thresholds, weight intervals and span. The historical graph reported staleness. I checked the shared academic index including S2AG CS of 10 November 2026, Crossref links of July 2026 and arXiv updates through 25 December 2026. I searched references and citations under arXiv and DOI identifiers for `2301.00136`, `2612.00464`, `1901.09349` and `2512.19515`, including [the decision-tree publication](https://doi.org/10.1007/978-3-030-58150-3_23) and the full rank proceedings identifier. For the window and minor preprints I found only arXiv DOI records in those searches. S2AG did not resolve the recent window paper. Selected OpenAlex coverage was dated 26 December. The Beneš DOI did not resolve in the offline graph and I inspected its publisher abstract. The [indexed span-program lead](https://doi.org/10.5281/zenodo.25224352) was unavailable for primary-text comparison. I have not reconciled all publication versions. This is a scope and verification record, with no claim of external priority.
