# One price that fixes the designated labels

**Confirmed for the four statements assigned.** The saving is simultaneous on one graph. The iteration recovers the known order of growth. The two-lift estimate depends on how many maximizing faces of the added polytope occur.

| Test | Verdict |
|---|---|
| (i) One child | Confirmed. One directional graph computes the entire smaller support on every real price, including ties. |
| (ii) Strict work | Confirmed. Some price exposing exactly the prescribed face has $`s\ge mk\min(k,\log m)/256`$ strict maxima, with child cost at most $`M-s`$. |
| (iii) Iteration | Confirmed. The resulting lower bound is $`\Omega(D_m\log D_m)`$. A higher unrestricted rate remains open. |
| (iv) Arbitrary lifts | Confirmed. $`L\le J2^T`$. One price attaining $T$ gives the required pair with at least $T$ inequalities saved. The correction for $J$ matters. |

**Pin and independence.** I checked [ir-restrict](../ir-restrict/result.md) at `3016b1d64cdf9fea2d0de844fb994892b43bacc4`, primarily [orders, sections 1–2](https://github.com/amcnamara/research-complexity/blob/3016b1d64cdf9fea2d0de844fb994892b43bacc4/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-restrict/orders.md) and the [lift argument in pinning, section 5](../ir-restrict/pinning.md#5-one-price-one-graph-two-separate-costs). All 16 pinned files matched their recorded hashes. The symbol $L$ below counts **all** faces containing $H$, as in the assignment. The source uses the same letter for a constructed subfamily. Both counting arguments extend to the entire interval.

I had previously reviewed the historical strict-path example and seen the brief, program ledgers, opening assignments and counting baseline. Before reading this parent I froze the threat of changing strict positions and switching summand optimizers. I then recorded a two-bit encoding, a construction with ties and an adverse lift example. This review covers the assigned zero pins. I give no verdict on the parent's upper bound for all projecting faces, general pinning theorem, weighted tests or disagreement claims.

## (i) Directional graph

Let $`C_m`$ be the hull of all binary words displayed by their singles and unordered pair products, with support $`h_m`$. Fix any $`1\le k\le m/2`$ labels to zero to define $H$. Count $M$ physical binary maxima once each in a finite acyclic scalar circuit with unrestricted signed real linear maps, sharing and skips. Write $`G(m)`$ for the minimum such count for exact support on the entire price space.

All logarithms are binary. Put $`n=m-k`$, $`D_m=m(m+1)/2`$, and write $P$ for projection to the retained singles and all their distinct pairs. Write $`F_C(q)`$ for the maximizing face of a polytope $C$ at price $q$. Maximizing minus the sum of the designated bits exposes $H$ exactly. Its image is $`C_n`$. The zero, singleton and doubleton words span the full display affinely, so prices constant on $H$ form the space $E$ with retained-only entries zero. Its dimension is $`d=D_m-D_n`$. The closed normal cone $K$ of $H$ has interior relative to $E$ given by strict loss on every outside word. Prices in the full closed cone expose precisely the faces containing $H$, allowing the zero price for the whole hull.

First homogenize if needed. Divide each signal on $`\lambda w`$ by $`\lambda\gt0`$ and let $`\lambda\to\infty`$. Induction removes all biases by continuity, preserves the physical graph and sends any bounded uniform absolute error to zero. All sign counts refer to this exact graph.

For **any** price $q$ exposing exactly $H$ and every retained price $u$,

```math
 \lim_{t\downarrow0}\frac{h_m(q+tP^\top u)-h_m(q)}{t}
 = \max_{v\in H} u\cdot Pv = h_n(u).
```

For each fixed direction every losing vertex stays below a winner for small positive steps. Through the graph, linear maps act on derivatives with unchanged coefficients. At a strict maximum, wire the winner's derivative directly to all consumers. At a tie use one shared maximum of the derivatives. These rules follow by subtracting the base value. The rules depend only on $q$ and give a single graph for all $u$, even though the step size can depend on $u$. Thus $s$ strict physical gates at this one price leave at most $`M-s`$, including bypasses and arbitrary signed reuse. There is no repair cost.

## (ii) From an interval of faces to one strict count

### Boundary records with varying strict positions

Take $s$ maximal in the relative interior of $K$. There are finitely many substitutions of slots for maxima. Avoid on $E$ the kernels of every resulting linear gap form nonzero there. The remaining generic interior points are dense up to the boundary. At any point attaining $s$, all strict comparisons persist nearby, so a generic point attains it too.

Choose for each face counted by $L$ a price exposing it and a sequence of generic interior points tending to that price. Pass to a constant ternary record along the sequence. The limiting record can only change strict signs to ties, by continuity. It identifies the exposed face because the derivative rules from (i), now in **all** ambient directions, compute its support function from the record. Restricting those directions to $E$ is unnecessary.

Read the generic record in physical order. Given the preceding signs, resolve preceding ties by the first slot. The next gap is a known linear form on $E$. If it vanishes identically, both the generic and limiting gates tie, at no information cost. Otherwise read one bit for its generic sign and one bit for whether that sign survives at the limit. Continue using the **generic** prefix even when a new tie appears. Zero padding to $s$ pairs is unambiguous because the scan knows when the $M$ gates end. This proves

```math
 L\le 4^s.
```

This addresses the frozen failure test. Different interior cells may spend their bits at entirely different gates. No union of strict sets was charged. In the pinned argument a common binary resolution would give the same forms at two generic points and hence the same ties and signs. The binary completion sets are therefore disjoint. For each record, a basis among newly zero forms recovers all new ties by span. The coarser two-bit estimate already suffices.

### Many faces containing the whole pinned cube

For $k=1$, scores $`-y\sum_{i\in S}x_i`$ on the pinned bit $y$ and retained bits $x$ distinguish all $`2^n`$ subsets by the winners at $y=1$. For $`k\ge2`$, use

```math
 r=\min(\lfloor k/2\rfloor,\lfloor\log n\rfloor),\quad
 p=2^r,\quad a=k-r,\quad B=\lfloor n/p\rfloor,\quad N=Bp .
```

Use $r$ pinned bits as an address $`0\le t\lt p`$, the other $a$ as selectors $`z_j`$ with sum $u$. Divide $N$ retained bits into $B$ blocks of size $p$. In every block independently for each selector $j$, assign the positions $`c_{ji}=0,\ldots,p-1`$ by a permutation. Ignore unused bits.

In the pinned score (3), $`(u-1)(pu-t)`$ is at least one unless all pins are zero or exactly one selector is on. Its penalty dominates the possible positive contribution. With a single selector on, the positive odd increments in each block sum to $`t^2`$. Prefixes through length $`p-1`$ recover even the last position by exclusion.

For an independent test, allow a tie at every address. Put $`W=N(p-1)+1`$ and use

```math
 \sum_{i=1}^N x_i\left(t-\sum_{j=1}^a z_jc_{ji}\right)
 -B\frac{t(t+1)}2-Nt(1-u)-Wu(u-1).
```

All terms are quadratic or linear on bits after reducing squares. With no selector the first sum is at most $Nt$ and all words with pins zero tie at zero. With $`u\ge2`$ the score is at most $`u(Nt-W(u-1))\lt0`$. With only selector $j$ active, each block contributes at most $`t(t+1)/2`$ before subtraction. Positive coefficients must be selected, negative ones omitted and zero coefficients are free. Every block maximum can be attained together. The first address at which a winning word can include bit $i$ is exactly $`c_{ji}`$. The winning vertices thus distinguish $`(p!)^{Ba}`$ faces, all containing $H$.

Since $`Bp\ge n/2\ge m/4`$, $`a\ge k/2`$, $`r\ge\min(k,\log m)/4`$ and $`\log(p!)\ge pr/4`$ by the last half of the factors (check $p=2$ directly), we get $`\log L\ge mk\min(k,\log m)/128`$. Combining with the record bound proves (ii) uniformly, including the separate one-bit case.

## (iii) Iteration and its scope

Start at length $m$. At current length $j$ above half the starting size take $`k_j=\lceil 2\log j\rceil`$, legal for sufficiently large $m$. Apply (i)–(ii) to a minimum circuit. The child bounds the smaller minimum from above, so

```math
 G(j)-G(j-k_j)\ge j k_j \log j/256 .
```

Stop on first reaching length at most $`m/2`$. Along this one chain $`\sum_j k_j\ge m/2`$ and each $`j\log j\ge (m/2)\log(m/2)`$. Telescoping proves $`G(m)=\Omega(m^2\log m)=\Omega(D_m\log D_m)`$. The proof needs no gate identification across steps.

**Check on the counting limit.** For the designated interval alone, the lower estimate on $`\log L`$ has the right order. Project onto the $d$ coordinates involving pins. Each face containing $H$ is recovered from a projected face since its exposing price lies in $E$. In this binary projection, sum $`d+1`$ affinely spanning vertices of a face, allowing repetitions. Equal sums put both lists in both faces by their common average and supporting equalities. Their affine hulls then coincide, so the faces coincide. Hence $`L\le(d+2)^d`$.

When $`k\le\log m`$, fix a pinned word $y$. The remaining score is affine in $x$ with linear fields $`w_i\cdot y`$. Record which of the $`2^k`$ pinned words admit a winner. For each $i$ also record the two vector sums of all $y$ with strictly positive and strictly negative field respectively. The positive sum determines the positive set. If two fields give the same sum, each positive set attains the maximum subset sum under the other field. It must therefore include every word positive for the other, giving equality by both inclusions. Apply this to the negatives as well. The signs determine all optimizing $x$ on every active word, including ties. This costs $`2^k+O(nk^2)`$ bits. Thus enlarging the family up to this entire interval cannot improve the order of the logarithmic count. There is no upper bound here on actual strict deletions.

## (iv) The lift estimate

Use fixed lifts of $Q$ and $`R=C_m+Q`$ with any real affine projections and free equations. An interior price with a locally constant maximizing face $A$ of $Q$ exposes $`H+A`$ on $R$. Such prices are dense up to the boundary of $K$. Avoid the finitely many equality hyperplanes of pairs of vertices of $Q$ whose scores differ on $E$. Vertices tied identically on $E$ need never separate.

Let $`U_A`$ be the **whole** preimage of $`H+A`$ inside the positive lift, and $`I_A`$ the inequalities tight throughout it. Count the distinct locally constant faces $A$ by $J$ and put $`T=\max_A |I_A|`$. For each face $`F\supseteq H`$, approach a price exposing $F$ by the preceding interior prices, passing to a fixed $A$ along a subsequence. At the limit $A$ still maximizes, possibly as part of a larger face. The limiting positive preimage contains $`U_A`$, so its tight set is a subset of $`I_A`$.

Two recovery checks are essential.

1. Average one feasible maximizer strict on each row outside the tight set, taking any maximizer if there are no such rows. At that average all those rows are strict together. If a feasible point satisfying the tight equalities lost value, moving the average slightly away from it would stay feasible and improve the objective. This recovers the entire maximizing preimage from its tight set, including unbounded fibers.
2. Its image recovers $F$. A point $`c\in C_m`$ wins exactly when $`c+Q`$ meets the positive maximizing face, since both support deficits are nonnegative and their sum must vanish.

Consequently

```math
 L\le \sum_A 2^{|I_A|}\le J2^T,\qquad T\ge\log L-\log J .
```

Choose **one** interior price attaining $T$. Impose its two maximizing equalities, replace every always-tight positive inequality by an equation, and keep all other rows if desired. The projections composed with $P$ now give $`P(A)`$ and $`C_n+P(A)`$. The support difference is $`h_n`$ at every price, with at least $T$ inequalities saved. This is a separate choice from the circuit price.

### Why switching matters

For $m=3$, fix the bit $y$ and take prices $`(\alpha,\beta,\gamma)`$ on $`y,yx_1,yx_2`$. The normal cone satisfies $`\alpha+\max(0,\beta)+\max(0,\gamma)\le0`$. Its section $`\alpha+(\beta+\gamma)/2=-1`$ is a square. The four rays, four facets, apex and cone give $L=10$. Add the unit segment in the $`yx_1`$ coordinate. The two stable choices split the square by $`\beta=0`$ into triangles. In the positive body's own facet description each resulting normal cone has three rays, giving $T=3$ and $J=2$. Hence $`2^T\lt L`$. Adjoining a fiber $`v\ge0`$ to this lift keeps its new row out of every whole-preimage tight set, even though it binds at a selected representative with $v=0$.

More generally, take $Q$ to be a small generic outward displacement of the facets of $`C_m`$. This is the same obstruction as the [published lift control](https://github.com/amcnamara/research-complexity/blob/f1c522bfeba055cef172ae590a237e35b29e8dad/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-lift/deletion.md#a-pair-on-which-no-choice-of-preimages-repairs-the-test). Here is a check via normal cones. Boundedness persists since the recession cone is unchanged. Avoid the finitely many consistency subspaces of dependent sets of active rows. The result is simple. Any new feasible basis was feasible at zero displacement, because there are finitely many bases and strict violations persist. Each new vertex cone is therefore contained in an old vertex cone. Thus the normal fan of $Q$ refines that of $`C_m`$, and their sum has the same simplicial fan as $Q$.

At a stable price the positive normal cone contains a relatively open patch of $E$ and lies in $K$, so has dimension $d$. In the native facet description this gives exactly $T=d$, even for logarithmically many pins. In any lift the codimension of the whole preimage is at least $d$ by surjectivity on affine hulls, and at most its tight count by the strict average argument. This example attains the dimension bound but its presentations may be expensive.

Thus the lift estimate gives the same order of saving as (ii) if, for example, $`J\le L^{1-\eta}`$ for fixed $`\eta\gt0`$. No such condition holds for all supplied pairs at logarithmic pin counts. A qualifying gain for minimum pairs remains open, as does an improvement over the counting rate for circuits.

## Verification and attribution

* [Compression.lean](Compression.lean) proves `decode`, `faceCount` and `tightCount` from the stated prefix, specialization, recovery and containment hypotheses. [Threshold.lean](Threshold.lean) proves `upper`, `canSelect` and `recoverOrder` for the alternative tied block. All six declarations report only `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19.0. The geometry, realization of the hypotheses, circuit semantics, whole construction and asymptotics are hand proofs.
* [stress.py](stress.py) enumerates all assignments in three tied constructions, finding 2, 16 and 576 distinct superfaces. It checks the split square with 12 distinct tight sets mapping to 10 target faces. The integer grid is a test. The square argument supplies completeness. I separately replayed the pinned `Orders.lean` and `orders.py` from `git show`. The three parent lemmas passed with the same axioms. **Coverage correction.** The three sweeps checked 16,384, 147,456 and 38,912 scores, totaling 202,752. The pinned note reports 192,752. The reported face counts and 2,046 translated designs agree with replay. This arithmetic error does not affect any of the four verdicts.
* The [previous counting review](https://github.com/amcnamara/research-complexity/blob/7995a80a3cfed3df6e40979c78ce22c4dbd83a79/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) gives the global rate, support recovery and sum encoding. [Earlier boundary packing](https://github.com/amcnamara/research-complexity/blob/85f24e283810b52202192252bb7704608827cd55/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/join-strict/packing.md) counts signs on a pyramid tie surface. Here one prescribed pinned copy must survive the deletion. The Boolean substitution bound in [Golovnev et al., TR16-119, Theorem 2](https://eccc.weizmann.ac.il/report/2016/119/download/#page=8) requires stable inner blocks. Pinning bits of an optimizing word supplies no such decomposition of the price inputs.
* [Castillo and Ferroni, v1, Theorem 3.1](https://arxiv.org/pdf/2608.27247v1#page=6) use triangular sums and permutations to expose facets in a different binary hull. [Kaibel and Weltge, v6, section 2](https://arxiv.org/pdf/1307.3543v6#page=2) use faces and lift incidences for the ordinary correlation polytope. Their exponential lower bound does not transfer to the pair by this argument. For the common refinement of normal fans see [Ardila et al., section 2.2](https://fardila.com/Articles/deformations.pdf#page=4). These are comparisons. Priority is open.

I searched the program and academic indexes for superfaces, correlation faces, face lattices and normal fan refinement, including semantic searches. Coverage included S2AG CS of 10 November 2026, arXiv updates through 29 December and July Crossref data. I sampled references and citations by arXiv identifier and available DOI. Coverage was incomplete, including unresolved S2AG matches for the triangular and deformation papers. No literature absence is assumed.

Replay from the root with the adjacent Mathlib cache.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-check-pins
python3 -B "$d/stress.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Compression Threshold; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
node graph/github_math.cjs "$d/review.md"
```
