# Many asymmetric records in a minimum binary circuit

**Counterexample to charging deviations across slices.** There is one binary path polytope and one *minimum* signed affine and binary maximum circuit for its support on all real prices. For $b$ rows, $b$ columns and $`q=\Theta(b)`$ data columns it has $`G=\Theta(qb\log b)`$ physical maxima. It carries the exact repeated numerical differences for **all partial permutations** on the square, with a common graph and actual fixed continuations at each tested tuple. On exponentially many overlapping permutation slices simultaneously, a positive fraction of the **same** gates can disagree with equivariant predictions. The gates counted have nonzero forward variation and nonzero backward response on the selected executions.

A second version identifies the internal prices on two copies. It costs less than twice optimum and keeps the **ambient vertex differences themselves** fixed for each address. The test prices still use route-dependent offsets. The graph computes path support, with a different absolute slack table from correlation support. These distinctions delimit the inference being refuted.

## One binary hull and one price per partial permutation

Let $A$ be a $`b\times b`$ zero-one partial permutation, with at most one one in each row and column. Use $`X\in(l,u)^{b\times q}`$ for fixed $`0\lt l\lt u`$. Pad to $`N=2^{\lceil\log_2(2b)\rceil}`$ and extend the matching to a bijection $`\pi_A`$ from outputs to inputs. An unmatched real output receives a dummy input. Make the choices once, independent of which slice contains $A$. Give dummy inputs value zero.

Use a Beneš network of $N$ wires, with $`L=2\log_2 N-1`$ stages of two-by-two switches. Each switch gives both possible incoming arcs to each output. For each $A$ choose a setting routing $`\pi_A`$. Recall the [classical recursion described in Kannan, pp. 3–4](https://arxiv.org/pdf/cs/0309006v4#page=4). Pair inputs and outputs. The demands between pairs form a bipartite multigraph of degree two. Alternate colors around each cycle, including double edges. Each color is then a bijection at half scale, using a separate subnetwork between the first and last stages. Two wires need one stage. This proves the required routing and stage count.

For each data column $j$ use a plus and a blank copy of this layered graph. All copies share just a source and a sink. Include one arc from the source to each input, and one from each output to the sink, in each copy. Take the convex hull of source-to-sink path incidence vectors with independent arc prices.

Fix $`P\gt u`$. Use these prices, with no dependencies on other test rows or subsequent directions.

* Source prices in plus copy $j$ are $`X_{aj}`$ on real inputs. All other source prices are zero.
* At every switch both copies use the fixed routing of $A$. A selected arc has price zero and the alternative has price $-P$.
* At real output $i$ the plus exit has price $`-(AX)_{ij}`$ and the blank exit price zero. Every dummy exit in either copy costs $-P$.

At each wire there is a unique best path from the source. Its internal cost is zero. A path with a rejection has total before the exit at most $`u-P\lt0`$. Thus all $`2bq`$ selected paths ending at real outputs tie at zero, and these are exactly the winners. These statements hold on the **whole** weight box. They survive arbitrary choices of relative open patches.

### Cost under redesign

Compute the longest path value at each wire using one maximum per merge, then take a binary maximum over all exits. This computes scalar support for all real arc prices, retaining both slots whenever tied. One can put real exits first in a final chain. The counts are

```math
E=2q(2N+2NL),\qquad V=2+2qN(L+1),\qquad G=2qNL+2qN-1=E-V+1.
```

Here $E,V$ count arcs and vertices. The binary hull is the nonnegative unit flow polytope by acyclicity and path decomposition. Every arc is on a path, so averaging all paths gives strict positivity. The independent flow equations have rank $V-1$ by connectedness. Thus the affine dimension is exactly $G$.

For any other signed graph replace each binary maximum by one slot plus a positive part of the slot difference. After collecting affine wires there is one direct input row per positive part. All gradients on open pieces lie in the span of these rows translated by the direct output row, by substitution in topological order. Every vertex wins on an open set. Hence the dimension requires at least $G$ physical maxima under **any** redesign. This also holds for bounded absolute error on all real prices by positive scaling and dropping biases. We assert exact records for the displayed implementation.

## Genuine continuations and common numerical values

Write $`w_A(X)`$ for the displayed price. At tuple $B$ use the winning blank and plus paths to exit $i$ in column $j$ as $`p_{B,ij}^-`$ and $`p_{B,ij}^+`$. Each is exposed uniquely by a small increase in its exit price. Further generic perturbations leave it uniquely optimal, giving actual ambient open continuations. They may be fixed once per $B,i,j$ and sign. They are compatible on the entire test box for $B$ by constancy of the record. Any ambient equalities persisting on a full-dimensional open cell can use either identical slot consistently.

At a different tuple $A$, both specified paths use the same number $h$ of rejected internal arcs. Their scores are respectively $-Ph$ and $`-Ph+(BX)_{ij}-(AX)_{ij}`$. Consequently

```math
w_A(X)\cdot(p_{B,ij}^--p_{B,ij}^+)=((A-B)X)_{ij}
```

**in values**, including all offsets. The columns used against every row are the same. There is no choice of path after seeing $A$.

To see the numerical slot test directly, at each merge store the two nonnegative residuals, best value minus each proposed incoming value. Put a slot in $`I_A`$ just when its residual is positive, using a fixed order. This is the [two-slot convention](../ordered-residuals/residuals.md#signed-pairing-and-triangular-coupling) at `5c656217e2a859aea5b65923c7c8701a2c3900ef` up to a fixed naming of positions. The cost of a path below the best value telescopes as the sum of the residuals for its chosen inputs, including the final chain. In the blank-minus-plus score difference, use plus path coefficients $+1$ and blank path coefficients $-1$ in that residual sum. Common terms cancel. These are genuine differences of backward coefficients because an execution of a longest-path maximum passes one unit along just its selected path.

Let $`U_A`$ be the residual derivatives in $X$ and $`V_B`$ the fixed signed column coefficients. Then $`V_B^\top U_A`$ maps $X$ to $`(A-B)X`$. The forward rows outside $`I_A`$ vanish and the backward rows on $`I_B`$ vanish. Thus the example satisfies the separated numerical maps in a single triangular circuit. It does not assume that arbitrary masks have a numerical realization.

### Identifying arc prices

Now identify the internal arc prices on corresponding plus and blank copies for each $j$, leaving the source and exit arcs independent. The projected path vertices are still binary since no path uses both copies. Exit and source coordinates and the chosen route recover each path. The same graph and test values work verbatim. The plus and blank paths at $B,i,j$ use the same internal arcs after identification. Their ambient difference is just the difference of two source coordinates for $`\pi_B(i),j`$ plus that of two exits for $i,j$. In particular it is **identical across all contexts with the same matched address**. The continuations in the graph can still vary with the other matched pairs.

Restricting to plus copies alone gives dimension $`qN(L+1)-1`$ as above. One blank path lies outside that affine hull by its exit. Hence every redesign needs at least $`qN(L+1)`$ maxima and the displayed cost is strictly less than twice minimum. The independently priced version gives exact minimality. Both examples are fixed deterministic binary hulls with linear-size affine wiring in $G$.

## The same gates disagree on overlapping slices

Take any square with row set $R$ and column set $C$ of size $`b/2\le m\le b`$. Use the $m!$ matchings there, zero outside. An equivariant prediction $`J_\pi`$ on $a=2G$ positions is any multiset of Boolean membership functions on these matchings invariant under independent relabelings of $R$ and $C$. It may reorder positions arbitrarily for each relabeling. Fix one such predictor **per square** before sampling. There is no requirement that the predictors on different squares agree.

Use the small-orbit implication in the [Hamming report, proof of (5)](../../reports/2026-12-30-075327-hamming.md#why-a-small-invariant-family-changes-little) at `ff6899888e36814958d2dd2fe5b50cc579904cb4`. For $`m\ge13`$ and $`a\lt\binom m3`$, satisfied here eventually, two matchings of the same parity have

```math
|J_\pi\mathbin{\triangle}J_\sigma|\le 2a/m .
```

For clarity, the external input is [Kaibel, Pashkovich and Theis v3, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15) with parameter three. Apply it to each side of a membership function's stabilizer separately. A smallest supporting label set of size at most three on that side is unique, since two such sets may be intersected by generating the alternating group on the union of their complements. The complements share at least two labels, and three-cycles on those two and any third generate the alternating group. Thus a support of size three would have at least $`\binom m3`$ images. With both supports nonempty the two orbit counts multiply, forcing a singleton on each side. At fixed parity the function is constant when a support is empty, and otherwise depends only on the incidence of that pair. Indeed the two even stabilizers are transitive on each of the two incidences within a parity class by aligning the image of the fixed row and then the remaining rows. Each pair occurs in at most $`a/m^2`$ positions by invariance and multiplicities. At most $2m$ incidences change. This proves the implication.

For a matching $`\pi`$, count only the merge gates traversed by its matched **plus** paths. There are exactly $qmL$ of these, with no repetitions since the selected switches are bijections. Their gaps are strict. The derivative on the positive residual is nonzero, since the chosen source is real and the competing predecessor traces to a different real or dummy input. On the other slot there is unit backward response for the matched path pair. Let $`e^*_\pi`$ count gates in this list where the predicted two-position pattern differs from the actual one.

Choose any reference predictor value per parity, turning each two-position pattern into a predicted predecessor, arbitrarily on invalid patterns. On the visited gates at most $`e^*_\pi+2a/m`$ predecessor predictions fail. For $`e^*_\pi\le qmL/64`$ and large $b$, some column $j$ thus has at most $mL/32$ mistakes, since $`2a/m=o(qmL)`$.

For that column visit the matched output wires in a fixed order, going backwards one path at a time. Start with its output and use the reference prediction at the current wire, switching it exactly at the recorded mistake times. The next wire is thus known, even though it depends on earlier mistakes. After $L$ steps the decoded input determines the matched column. No visited locations need be sent. With $`H_2`$ binary entropy, this proves

```math
\Pr_\pi[e^*_\pi\le qmL/64]\le\frac{2q}{m!}\sum_{h\le mL/32}\binom{mL}{h}\le\frac{2q\,2^{mL H_2(1/32)}}{m!}=2^{-\Omega(m\log m)} .
```

Here $`L=2\log_2 m+O(1)`$ and $`2H_2(1/32)\lt1`$. This strengthens the order of the deviation estimate for this particular implementation. For an arbitrary redesign with the same order of cost, the numerical difference identity still holds for its true endpoint gradients. Thus [the report's (4)–(5)](../../reports/2026-12-30-075327-hamming.md#a-quantitative-cost-of-breaking-symmetry) still give order $qm$ deviations for almost all matchings on each square, with arbitrary realizing patches.

Finally take **one uniform full permutation** on the $b$ labels. For every $R$ in the stated range restrict it to $R$ and its image $C$, zero elsewhere. Conditional on that image the restriction is uniform on the square. A union bound over at most $`2^b`$ row sets gives simultaneous success with probability $`1-2^{-\Omega(b\log b)}`$. One can also union over a preselected list of $`2^{o(b\log b)}`$ predictor systems. Since $`qmL=\Theta(G)`$, incidence averaging implies a positive fraction of the same $G$ physical gates are live and disagree on a positive fraction of the slices. For example, if the average disagreeing fraction is at least $c$, at least $c/2$ of gates disagree on at least $c/2$ of the slices. Multiplying deviations by slice count would overcharge even a minimum implementation.

## The absent condition

If two settings route the same pair differently then at least one arc on the old path loses under the new setting. Its blank score becomes strictly negative. For the repeated correlation experiment an empty-right prefix with one selected left label remains optimal whenever that row keeps its matched label. In particular the exact absolute slack of that vertex on all other rows is not supplied by the paired difference identity. The switch offsets here are fixed by the full tuple. They are not asserted to be a common affine map of the original repeated-order prices. No inexpensive correlation circuit or Hamming factorization is inferred.

The [earlier split graph](../ordered-residuals/controls.md) at `80d0df1767671facd1e319a1d6ae21d9fc8e574b` has minimum dimension cost and dense incidence but distinguishes its numerical maps from repeated right actions. This control realizes the repeated actions on every partial permutation, including overlapping slices. Beneš routing and longest-path support are classical. Priority for the simultaneous deduction is open.

## Replay

[paths.py](paths.py) checks all 209 partial matchings at $b=q=4$ with $N=8$ wires. The independent dimension and comparison count both equal 383. It checks 698,896 cross-price values, 2,795,584 within-column derivative entries, backward decoding with a fixed predictor and two distinct routes for one fixed matched pair. Cross-column entries vanish by independent copies. [Routes.lean](Routes.lean) verifies the two-copy telescoping sum and the mistake count given deterministic transitions and distinguishable final states. Both theorems report `propext`, `Classical.choice` and `Quot.sound`. Routing, graph realization, minimality, the small-orbit application and asymptotics are hand arguments.
