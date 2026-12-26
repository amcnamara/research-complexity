# Signed CNF covers fail on every constant-density anchor in the strip

**HOST · family · candidate lower bound.** No polynomial cover exists for the [two anchor promises](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md). For every fixed $`0\lt\epsilon\lt1`$, all sufficiently large ambient lengths $n$ and **every** integer $`m/32\le p\le m/16`$, the total number of literal occurrences in any successful OR of signed CNFs is greater than

```math
2^{(1-\epsilon)c\log_2\log_2 m}
= n^{\Omega(\sqrt\ell\,\log_2\ell)},
\qquad L=\log_2 n,\quad \ell=\log_2 L .
```

This holds separately at each weight, allowing both signs everywhere, with no supplied counts or other signals. It uses only pivotal winners and false words missing **one** element of a witness. The ordinary circuit size of the seed is unrestricted in the argument. This is a lower bound on the signed source proposed for the fixed seed. The K3 negation budget, native graph bounds and unrestricted rank question remain unchanged.

## Why a winner survives simplification

Use the [Kardeş v1 seed and padding, §3](https://arxiv.org/pdf/2612.00464v1#page=6) at parameter one. Here $m$ is the least prime at least $`L^2\ell^3`$, $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log_2 m)`$. The seed $h$ tests containment of the image of $`1,\ldots,k`$ under a polynomial of degree below $c$ with at least $`\lceil k/2\rceil`$ distinct values. The fixed constants give $`c\log_2 m\le(1/2-\gamma)k`$ with $`\gamma\gt0`$.

1. Leave the image of a uniform random polynomial and an independent uniform set of $2k$ positions live. Fix exactly $`p-k`$ exterior ones. Interpolation bounds simultaneous inclusion of any $`j\le c`$ specified positions in the live set by $`(3k/m)^j`$.
2. [Biased switching](switching.md) makes every paid CNF a decision tree of depth below $c$ simultaneously with high probability. The code recovers queried positions without disclosing the live set. Controlling how many positions of a clause are live keeps the last query block within the interpolation budget. The exact exterior count costs a factor at most $`(m+1)^2`$.
3. [Minimize after restriction](cover.md). With high probability the fixed ones and the extra $2k$ positions together lack a linear fraction of each witness. Add a minimal part $K$ of the live polynomial image to that pool to obtain truth. Retain a witness and fill to weight $p$. Every position in $K$ is essential, and at least $k$ unused live positions are available for exchanges. Any accepting CNF path shorter than both sets misses a pair. Its exchange is a required loser with the same path.

The reservoir and minimality both matter. An exchange using a fixed bit could leave the restriction. A position of the original polynomial image could be absent from a second witness. The choice of $K$ after seeing the exterior is allowed because the short trees work on **all** completions. The [same law](cover.md#a-distribution-common-to-all-the-formulas) gives a vanishing probability of accepting the winner and rejecting its random exchange at these prices, also excluding pointwise bounded-error distributions over such covers.

## What is ruled out

The anchors start at $2k$ and advance by $`\lfloor pL/k\rfloor+1`$. Since $`2k=o(m)`$ and successive ratios are at most $`1+L/k+1/(2k)=1+o(1)`$, they hit the strip at every sufficiently large length. The promised losers allow up to $`\lceil2k/\log_2\ell\rceil+\lfloor L/\ell^6\rfloor`$ missing witness positions. Already a single anchor in the strip rules out one polynomial price across the list, including the stronger source of exact signed CNF covers everywhere.

* **Other weights.** The [density estimates](cover.md#decreasing-densities) extend the superpolynomial obstruction to any sequence with $`pk/(mL)\to\infty`$ and $`p/m\le2^{-1+\gamma}`$. The proof gives no general answer at $`p=O(mL/k)`$ or above that upper density. Very high layers can have empty promises.
* **Other sources.** The [conversion](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data) also permits certain residue tests supported on several regions inside clauses. The path argument depends on literal positions. An arbitrary such test lacks this clause encoding. Polynomial ordinary size $`C(h)`$ remains a separate open premise used for the even cuts in the [sparse construction](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md). The conversion as an implication is unaffected.
* **Scores.** With arbitrary positive even comparisons, [sublinear width](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/boundary.md) is equivalent there to polynomial ordinary size and a nondecreasing score of sublinear span whose threshold cuts use the raw positive five layers and which rises on every boundary edge. [Counting selections](choices.md) shows that with a polynomial clause list at least $`2^{(3/2-o(1))c\log_2\log_2 m}`$ different conjunctions are needed across winners, even for a score serving by deletion. Some winner also requires $`\Omega(\ell^{3/2}\log_2\ell)`$ distinct paid alternatives together, at each fixed polynomial price. The independent choices in the five layers can generate that many selections at small gate cost. Neither the sublinear score route nor $`O(m/L)`$ width for arbitrary ranks is settled.

The next useful distinction is whether the broader local linear tests can avoid the simultaneous short paths on the live image and reservoir. An extension that merely counts complete selections as separate gates would lose the five-layer price convention.

## Comparison with earlier results

**Cumulative deletions.** [ROOT, representation and claim](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/menu.md#the-representation-tested) proves $`H2^{H/d}\gt\epsilon_0 c`$ for $`1\le d\le c`$ on its own strip $`2am\le p\le3am`$ for sufficiently small fixed $a$, with $`H=\log_2 P_*`$. The common price $`P_*\ge n`$ bounds the paid gates, number of distinct cumulative deletion sets and number and size of signed sources per set. Before termination an actual proof's unexcused live negative requests each need a continuation enlarging the cumulative deletion set. There is a small allowance of excused requests. At depth $d$ or early termination, the residual must be true or have every extension at some feasible weight up to $d$ higher true. The [signed rejection requirement](https://github.com/amcnamara/research-complexity/blob/2b8bef1139eef9cfef7921bf52ff814e9a4faa34/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/requests.md#setup-and-exact-scope) applies to all residual seed no inputs of weight at least $`m/1024`$ on complementary signs. The cover here supplies none of these continuation guarantees and owes rejection only at weight $p$ on near-witness losers. We use no bound on the possible proofs of its CNFs. The ROOT inequality does not imply this result, and the present depth restriction does not bound ROOT's arbitrary signed DAGs.

**Sources and priority.** [CKR v2, Lemma 2.5 and Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=7) provide the interpolation estimate and the parameter margin for a monotone lower bound. [Lyu, CCC 2022, Lemmas 11 and 15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol234-ccc2022/LIPIcs.CCC.2022.34/LIPIcs.CCC.2022.34.pdf#page=13) correspond to [arXiv v1, Lemmas 5 and 6](https://arxiv.org/pdf/2301.10102v1#page=13). The switching argument here adapts that decoding to biased fixed bits, controls the live overshoot separately and conditions the exterior count. The earlier [clique switching estimate](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/switching.md) tracks vertices of live edges. Here simultaneous inclusion is on individual field positions. [SYNTH's comparison](https://github.com/amcnamara/research-complexity/blob/075da8b4ddde0724c39539f1286d8bd8a8681562/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-slices/fibers.md) with [Li and Zhong v1, §§3 and 6](https://arxiv.org/pdf/2610.27127v1#page=9) concerns transferring a restricted correlation estimate through a literal embedding. Our draw selects a winner after choosing the restriction. It requires no transfer of uniform mass from another function.

I searched the program and history index, public literature and academic graph for Harnik–Raz, bounded live sets, switching, signed CNFs, critical literals and depth-three bounds. I checked both citation directions where indexed, including the arXiv and DOI entries of Lyu and CKR, and the Kardeş preprint. S2AG CS v2 is partial through 2026-11-10, Crossref to arXiv through 2026-07, and arXiv metadata through 2026-12-25. Some local vectors were stale and Kardeş lacked a resolved S2AG corpus ID. No priority claim follows. The combined fixed-weight obstruction and selection bounds are candidate deductions pending independent review.

## Verification

* [Replay.lean](Replay.lean) proves identification of the first false clause from the known and rewritten literals, replay by induction under these block conditions, and uniqueness given the recorded old bits. Ordinal lookup is a fixed function. The validity of the encoded trace, probability law and cost estimates remain in the hand proof.
* [Exchange.lean](Exchange.lean) proves the deletion and one-missing witness implications given the pool minimality conditions, path invariance, necessity of reading one whole side and the length bound even with repeated queries. The existence estimates and padding sizes are hand arguments. All eight axiom reports under Lean 4.19.0 at trust zero use only `propext`, `Classical.choice` and `Quot.sound`.
* [replay.py](replay.py) checked 747 signed CNFs on four slots, 232,800 path replays and 187,648 exact weighted code inequalities at biases $`1/5,4/5`$ under a dependent live law. It includes overshoots and codes arising from several masks.
* [exchange.py](exchange.py) checked 26,624 path supports on three small systems. In a finite model over the field of order 43, it enumerated 1,849 polynomials, checked inclusion up to order two and tested 1,078 exchanges from reproducibly sampled restrictions. Of 44 usable draws, 42 required replacing the full exterior part of the planted image by a proper subset for minimality. These instances test the reasoning away from the asymptotic regime.

Replay from the checkout root with the pinned Lean toolchain.

```sh
set -e
p=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover
node graph/github_math.cjs "$p"/*.md
for f in "$p"/*.py
do python3 -B "$f"
done
(cd lean
 for f in "../$p"/*.lean
 do ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$f"
 done)
```
