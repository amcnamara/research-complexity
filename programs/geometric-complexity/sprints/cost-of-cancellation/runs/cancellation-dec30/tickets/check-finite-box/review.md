# CHECK on finite fractional menus

**Confirmed for the assigned statement.** Fix positive integers $`t,p,q`$, let $`n=t+p+q`$, $`D=n(n+1)/2`$, $`0\lt\delta\le1/128`$, $`P\gt pq(1+\delta)`$, and set

```math
 M=n^{(3+\log_2 7)/2}\log_2^2(2n).
```

Use the binary singles and unordered pairs $`c(y,x)`$, shared $`p\times q`$ weights $`X_{aj}\in[1-\delta,1+\delta]`$ and independent nonnegative splits of each edge at each selector. For their endpoint totals $`b_{iv}`$ the prices in $W$ give

```math
 w\cdot c(y,x)=P\left(1-\left(\sum_i y_i-1\right)^2\right)
    +\sum_{a,j}X_{aj}x_a x_j-\sum_{i,v}y_i b_{iv}x_v.
```

For every finite $`F\subseteq W`$ one can choose a relatively open neighborhood $`F\subseteq U\subseteq W`$, one nonempty real polytope $`Q\subseteq\mathbb R^D`$ and nonnegative functions $`f,g`$ with

```math
 f(w)\cdot g(c(y,x)+z)=P+h_Q(w)-w\cdot(c(y,x)+z)
 \qquad (w\in U,\ z\in Q).
```

Here $`h_Q(w)=\max_{u\in Q}w\cdot u`$. The affine lift of $Q$ and the common vector length each cost at most $`KM`$, counting inequalities with free equations, for an absolute $K$. All words, translations and ties are simultaneous. There is no bound on coefficient sizes. The choices of margin, coefficients and resulting bodies can depend on $F$.

## Source and independence

The complete [dense-mixtures result](../../results/dense-mixtures.json) and ticket were pinned at `663628d156324a360a8616f0441af114a80999f9`. The verdict covers [the finite neighborhood assertion (28)](../dense-mixtures/contraction.md) only. Its inputs are [the row definition (1) and table (2)](../dense-mixtures/variation.md#rows-winners-and-columns), the maximizing cut and updates (29)–(31), [the sums (15)–(16) and implementation steps 1–6](../dense-mixtures/thresholds.md), and the following two forward steps at `78a4dee43789f983ea8a8558456de85fb10e7b5c`.

* [Exact maxima](../paired-slack/mixtures.md#a-linear-test-at-exact-evaluations-of-maxima) give a support lower bound on gate variables. The reverse totals lie between one and their stated upper bounds, so any overestimate strict on both branches causes a strict excess. A tie can use either branch.
* [From prices to factors](../paired-slack/cone.md#proof-from-prices-to-factors) pays for each bad generator by a common scale and then uses homogeneous Farkas. The functional on that cone uses the visible sum alone. One multiplier choice per sum therefore suffices. The price bound is the penalty times the scale, even at scale zero.

The smaller-contrast hypothesis from the earlier threshold calculation is unnecessary for the **restricted** identity. The [cut and complexity check](cuts.md) proves the replacement and verifies both round counts. The argument below also bypasses the two forward steps by penalizing failed checks and constructing two compact images explicitly.

**Exposure.** This was a reused review. Earlier work on the same parent's sign and mean estimates exposed the finite-menu claim, summary, comparisons and several techniques, including contraction and blocking. The frozen test targeted ambiguous endpoint assignments, ties under perturbation, ill-separated switches, physical operation counts and collisions of sum columns. I retained the update after inspecting the pin. The separate half-gap estimate, blocks on one part alone, reverse splitting proof and exact adverse examples distinguish the reproduction. No verdict on the parent's other results follows.

## From the finite test to common columns

Let $C$ be the convex hull of all word vectors. The [cut test](cuts.md) uses $`O(M)`$ binary maxima and linear checks at unit scale. All intended prices pass, and every passing price has $`h_C(w)\le P`$. This implication also holds if edge splits are never reconstructed. The next steps explain why unchecked directions, real switches and ties do not spoil the lift.

### Global upper bound

Take $`\lambda`$ to be the coefficient of the first selector single divided by $P$. Homogenize every constant by multiplying it by $`\lambda`$. Check $`\lambda\ge0`$ and impose bounds $`|w_d|\le C_d\lambda`$ for finite coordinate bounds $`C_d`$ from the price pattern. This costs $`O(D)`$. For positive scale divide by it to recover the unit test. At zero scale $`w=0`$. Sum the positive parts of all violations, using both signs for equations, at the actual gate values. This gives a nonnegative homogeneous piecewise linear function $R$ on the entire price space with

```math
 R|_U=0,\quad \lambda|_U=1,\qquad
 R(w)=0\ \Longrightarrow\ h_C(w)\le P\lambda(w).
```

The extra cost is one maximum per inequality and two per equation. At points failing a guard no interpretation of the later tags as discrete data is needed.

Each choice of branches defines a closed polyhedral cone on which $R$ is linear. Ties may put a price in several cones. Take finitely many generators per cone, for instance the vertices after intersection with the unit cube centered at zero, which generate by rescaling. Choose $`\Lambda\gt0`$ larger than every ratio

```math
 \frac{u\cdot c(y,x)-P\lambda(u)}{R(u)}
```

over these generators $u$ with $`R(u)\gt0`$ and all words. The zero denominators already obey the bound. Conical combination for **each fixed word** proves

```math
 \Phi(w)=P\lambda(w)+\Lambda R(w)\ge h_C(w)
 \quad\text{everywhere},\qquad \Phi|_U=P .
```

The generators and words only justify one scalar, with no enumeration in the lift.

### Two bounded projections

Flatten the computation into $`G=O(M)`$ ordered binary gates, using signed linear substitutions. Write

```math
 h_i=\max_{k=0,1}L_{ik},\quad
 L_{ik}=a_{ik}\cdot w+\sum_{j\lt i}B_{ikj}h_j,\qquad
 \Phi=d\cdot w+\sum_i e_i h_i .
```

Choose reserves in reverse gate order,

```math
 T_i=1+|e_i|+\sum_{j\gt i}2T_j\max_{k=0,1}|B_{jki}|.
```

For $`\nu\in\{0,1\}`$ let $`K_\nu`$ be the image of the following constraints on branch masses $`p_{ik}`$ under the indicated affine projection,

```math
 p_{ik}\ge0,\qquad
 \sum_k p_{ik}=T_i+\nu e_i+\sum_{j\gt i,k} B_{jki}p_{jk},
 \qquad \pi_\nu(p)=\nu d+\sum_{i,k}p_{ik}a_{ik}.
```

Every total lies in $`[1,2T_i]`$. Indeed each later gate contributes in absolute value at most $`2T_j\max_k|B_{jki}|`$, and the reserve absorbs their sum and $`|e_i|`$. Backward induction permits any division of each nonnegative total, giving a nonempty bounded closed polyhedron with $`2G`$ inequalities. For any feasible division, collecting the coefficient of each $`h_i`$ yields

```math
 \sum_{i,k}p_{ik}(h_i-L_{ik})
 =\nu d\cdot w+\sum_i(T_i+\nu e_i)h_i-w\cdot\pi_\nu(p).
```

The left side is nonnegative and becomes zero by routing every total to an active branch, including at ties. Thus the first two terms on the right give $`h_{K_\nu}(w)`$. With $`Q=K_0`$ the support difference is exactly $`\Phi`$. Separation gives $`C+Q\subseteq K_1`$ from the global upper bound.

For each visible sum $v$ fix the minimum Euclidean norm lift $`p(v)`$ under $`\pi_1`$. It exists and is unique by compactness and strict convexity of squared norm on the fiber. Set $`g(v)=p(v)`$ and $`f(w)=(h_i-L_{ik})_{ik}`$. The identity with $`\nu=1`$ now gives the claimed equality on $U$. The maximizer routing was used to compute supports only. The fixed column remains feasible for every row and depends on neither the decomposition of $v$ nor any tie choice. Both costs are bounded by $`2G`$.

## Adverse cases and replay

[Independent executable checks](checks.py) use integer units or exact fractions. There is no numerical tolerance.

* Enumerating the small grids gives 6,596 instances and 16,968 maximizing cuts, with positive optimum in 1,948 instances. Each round is checked against **every** maximizer there. Two opposite edge cycles and the equal half-split give identical totals at the unit center. Both unshifted rounding at boundaries and shifted rounding were tested for the cut calculation.
* With 131 labels per part, pick the first 130 on each side. Use weight $`129/128`$ inside and $`127/128`$ elsewhere. The distinguished inside label on each side gets its entire internal incident weight except half of their mutual edge. Split remaining internal edges evenly and give crossing edges to their outside endpoints. The two outside labels share their mutual edge equally. Both initial orders miss the maximizing cut and both initial integer tests exclude it. Moving $`1/512`$ of each distinguished total to the corresponding outside label gives an infeasible table whose optimum is $`1/256`$, since no cut can gain more. Both exact final comparisons pass.
* With 256 labels per part, two equal groups on each side, low diagonal blocks, high off-diagonal blocks and half-splits, the restricted score is strictly below the free score twice, counting both orientations. The maximum is exact. These two large experiments use certified optima and track a specified maximizer.
* The guard check includes transfers approaching the tied center through 127 binary scales, both sides of a guard and the boundary itself. A raw value exactly on a translated grid point fails the guard, as intended. The block tests compare 648 signed and unsigned queries with direct sums, including padding and repeated addresses. Built-in sorting models the sorted order. Network size comes from the theorem.
* For three bits a small full support circuit and two extra gates with signed reuse give 64 decompositions of 36 sums. The same saved split for each sum passes all 324 price-column identities. This is a finite test of the lifting identity. The all-column guarantee comes from the proof above.

Run from the repository root with the checkout's Lean 4.19.0 toolchain and built math dependencies.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-finite-box
python3 -B "$d/checks.py"
for f in Correction Prefix Flows; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
```

[Correction](Correction.lean) proves the inversion charge, nearest bound, update and aggregation from the cut and perturbation hypotheses. [Prefix](Prefix.lean) proves the final order and integer comparisons from the error bounds, and the attainable row contribution for arbitrary finite weights and ranks. [Flows](Flows.lean) proves the signed contribution bound, reserve inequality and telescoping identity for arbitrary finite index sets with the balance equations. Every printed axiom set is `propext, Classical.choice, Quot.sound`. The optimality argument, iteration, aggregation of rows into prefixes, neighborhood, circuit construction and size, generation of cones, backward induction and separation are mathematical arguments outside these formal statements.

I also replayed `contraction_check.py`, `threshold_check.py`, `Contraction.lean` and `Thresholds.lean` from the pin. The first script checked 3,280 cut instances with 6,960 maximizing cuts tracked. The second checked 14,561 threshold instances and 4,096 seven-product blocks. The Lean statements passed with the same axioms. For example, after defining the shell variable above, run

```sh
s=663628d156324a360a8616f0441af114a80999f9
parent="${d%/*}/dense-mixtures"
for file in contraction_check.py threshold_check.py; do
  git show "$s:$parent/$file" | python3 -B - || exit 1
done
for file in Contraction.lean Thresholds.lean; do
  git show "$s:$parent/$file" | (cd lean && \
    LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin) || exit 1
done
```

## Sources and remaining decision

* [Ajtai, Komlós and Szemerédi, journal](https://doi.org/10.1007/BF02579338) and [conference](https://doi.org/10.1145/800061.808726) supply the sorting result. The [authors' abstract](https://www.researchwithrutgers.org/en/publications/sorting-in-c-log-n-parallel-steps/) specifies fixed comparisons. [Goemans, pp. 1–3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=1) uses that bound for the [permutahedron lift](https://doi.org/10.1007/s10107-014-0757-1). Here each comparator also carries bounded signed data. This review relies on the sorting theorem and does not reproduce its construction.
* [Matoušek's dominance product](https://doi.org/10.1016/0020-0190(91)90071-O) is the blocking precedent. The account checked is Gold and Sharir, §4, [Theorem 14 in v2](https://arxiv.org/pdf/1605.08107v2#page=9) and [Theorem 13 in ISAAC](https://drops.dagstuhl.de/storage/00lipics/lipics-vol092-isaac2017/LIPIcs.ISAAC.2017.39/LIPIcs.ISAAC.2017.39.pdf#page=8). Here only one factor is discrete, so the argument charges the bits of each integer leaf of [Strassen's recursion](https://doi.org/10.1007/BF02165411) and both lookups for each remaining term.
* [Hertrich and Loho, v4, Proposition 4.2 and Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) split a signed maxout computation and bound virtual extension complexity from a circuit for a support function. The locators refer to the preprint, with [journal metadata](https://doi.org/10.1137/25M180130X) checked separately. [Black, Hertrich, Kober and Loho, v1, Proposition 1.4 and §2](https://arxiv.org/pdf/2610.15909v1#page=4) apply this principle to a different support problem. Here the global function can strictly exceed the desired support. The conclusion uses containment and exactness only on tested prices.

Priority remains open. Searches included local program history, semantic matches and academic titles for virtual lifts, sorting, weighted dominance and slack, and sampled incoming and outgoing references under the listed identifiers, including preprint and published records where available. The [offline sources](../../../../../../../../graph/knowledge/README.md#coverage-and-attribution) were S2AG CS v2 of 2026-11-10 (both endpoints filtered, citing years from 2020, abstracts from 2018), arXiv release 316 updated through 2026-12-29 and the July 2026 Crossref/DataCite links to arXiv. Some DOI joins are missing, including Strassen in the local S2AG lookup. Several live citation refreshes were pending or failed. The original dominance paper was checked bibliographically. These limitations affect attribution.

**Decision for the slack investigation.** A predetermined finite menu of these rows cannot force a near-cubic width against a designer who chooses the summand afterwards. In particular the bound is below $`n^3/\log^c(2n)`$ asymptotically for every fixed $c$. For the entire continuum, an endpoint can be assigned a total at a grid boundary even for unit weights. A next test is whether one can bound the diameter of the summands after translation, uniformly as the menu becomes dense, while keeping the coefficient of the word slack equal to one. Shrinking margins provide no such bound here. The minimum on the continuum, the cost of an exact lift of the whole sum, coefficient complexity and unrestricted correlation support remain outside this verdict.
