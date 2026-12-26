# One rank for all matching images

**Confirmed for the two finite implications.** I checked [the rank argument](https://github.com/amcnamara/research-complexity/blob/5209422955b2c07b2fd943ffcd7e1af8b507d87a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md#from-absence-of-a-list-to-one-rank) and [the comparison model](https://github.com/amcnamara/research-complexity/blob/5209422955b2c07b2fd943ffcd7e1af8b507d87a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/product.md) at `5209422955b2c07b2fd943ffcd7e1af8b507d87a` via `git show`. The level test is specific to a projection and a rank. The common object is the rank on the whole labelled cube.

Use native HALF-CLIQUE on $`N=\binom V2`$ edges with threshold $`\lceil V/2\rceil`$. Fix $`2\le L\le N`$, integral price $`s\ge0`$ and $`0\lt\epsilon\lt1`$. Write

```math
M=\left\lceil 64(N+1)L^2/\epsilon^2\right\rceil,\qquad B=Ms+2M^2.
```

* Absence of an admissible list of $L$ pairs gives a rank with values in $`\{0,\ldots,L-1\}`$. Its cuts together cost at most $`B+L`$. Each projected level has an exact agreement test of cost at most $B$.
* Conversely, individual prices at most $p$ for all those cuts and agreement tests exclude every such list if $`s\ge3p+2`$ and $`(2L-1)\epsilon\lt1`$.

All tests are positive. Each binary AND or OR costs one. Constants, wires, fan-out and repeated reads are free. Depth and sharing are unrestricted. The circuits are nonuniform. The stated level budget applies separately to each test.

## Independent derivation

Let $`\mathcal C`$ contain all single-component pairs of yes and no laws on the same allowed image that pass every test of price at most $s$ with directed drop at most $`\epsilon`$. The source graphs are simple bipartite graphs with equal shores, maximum degree three and essential edge flags. Each projection replaces native edges by constants or positive flags and realizes matching on the full flag cube. All flags occur, so one representative wire per flag recovers the inputs even with repetitions. Thus any law on the image lifts, with its sign, and substitution works in both directions at the same price.

There are only finitely many image subsets of the native cube and finitely many test truth tables. For each image the laws obey finitely many closed linear constraints in two simplices. The convex hull $K$ of their union is compact when nonempty, since it is the hull of finitely many vertices. It gives exactly the finite mixtures with the same index weights on both signs. An admissible list chooses $L$ pairs from $K$. The drop of any such test from $`Q_i`$ to $`P_{i+1}`$ must also be at most $`\epsilon`$ for every $`1\le i\lt L`$. Those comparisons reuse the actual laws of the pairs.

### A single distribution over links and tests

Here is a direct separation argument for both uses of minimax. For any nonempty compact convex set of gap vectors with no vector coordinatewise at most $`\epsilon`$, pick $z$ minimizing $`\sum_d (z_d-\epsilon)_+^2`$. Put $`w_d=(z_d-\epsilon)_+`$. This vector is nonzero. Differentiation from $z$ toward any feasible $y$ gives $`w\cdot(y-z)\ge0`$. Hence

```math
\frac{w\cdot y}{\sum_d w_d}
\ \ge\ \epsilon+\frac{\sum_d w_d^2}{\sum_d w_d}
\ \gt\ \epsilon .
```

For nonempty $K$, use the linear image of $`K^L`$ with coordinates

```math
y_{i,G}=\mathbb E_{Q_i}G-\mathbb E_{P_{i+1}}G,
\qquad 1\le i\lt L,\qquad \mathrm{cost}(G)\le s .
```

No list means precisely that this gap set satisfies the hypothesis. The resulting probability vector works against all tuples. Each interior pair supplies one law for the preceding comparison and the other for the following comparison, with the pair tied by membership in $K$.

Draw $M$ independent columns from that vector. Let $`H_i(x)`$ be the number assigned to link $i$ whose test accepts $x$. Use $`H_0=H_L=0`$. The summands are indicators, including zeros from draws assigned elsewhere. For every link and word simultaneously the error in $`H_i(x)/M`$ from its mean is at most $`\epsilon/(4L)`$ for some draw. The two-sided failure bound is

```math
2L\,2^N\exp\!\left(-M\epsilon^2/(8L^2)\right)
\le 2L\,2^N e^{-8(N+1)}\lt 1 .
```

Here $`L\le N\le2^N`$. The bounded-variable estimate used here and below follows by taking the log moment generating function of a centered variable of range length $d$. Its second derivative is a tilted variance at most $`d^2/4`$ by comparison with the interval midpoint. Integrating twice and applying the exponential moment bound to the independent sum gives a one-sided mean tail $`\exp(-2Mu^2/d^2)`$ at deviation $u$.

Fix the draw. Averaging the pointwise errors against any laws loses at most $`2(L-1)\epsilon/(4L)`$ in the normalized score. The total stays strictly positive on every tuple, even when the initial separation above $`\epsilon`$ was tiny. This avoids a union bound over laws, projections or polytope vertices.

### Turning that draw into all cuts

Set $`p_0=0`$ and define

```math
a_i=\min_{(P,Q)\in\mathcal C}
\big(\mathbb E_Q H_i-\mathbb E_P H_{i-1}\big),\qquad
p_i=p_{i-1}+a_i
\quad(1\le i\le L).
```

The unnormalized score is the sum of precisely these expressions before minimization. The tuple domain is a product over **pairs**, so each term attains its minimum independently. A linear functional has the same minimum over $K$ and its generators. Thus $`p_L\gt0`$, even though increments may have either sign.

Put $`A_i=[H_i\ge\lceil p_i\rceil]`$. This is exactly comparison with the real threshold because the counts are integral. Thresholds at or below zero or above the largest possible count give constants. In particular, $`A_0=1`$ and $`A_L=0`$. Use the length $r$ of the initial run of successes starting at $`A_1`$. Then $`[r\ge j]=\bigwedge_{i=1}^j A_i`$ on the full cube. The individual $`A_i`$ need not be nested.

If both laws of a component in $`\mathcal C`$ were supported at rank $`i-1`$, then every yes word of positive mass would pass $`A_{i-1}`$ and every no word of positive mass would fail $`A_i`$. This gives

```math
\mathbb E_Q H_i-\mathbb E_P H_{i-1}
\lt p_i-p_{i-1}=a_i .
```

Strictness holds even at integral thresholds. This contradiction concerns every fresh pair on a cell. Conditioning a previously hard pair on that cell would require an extra argument.

For link $i$ with $`m_i`$ samples, count by thresholds on the first $j$ sampled bits $`b_1,\ldots,b_j`$. The entry for at least $k$ ones is

```math
T_{j,k}=T_{j-1,k}\lor (b_j\land T_{j-1,k-1}).
```

Use constants for $`k=0`$ and $`k\gt j`$. At most $`2m_i^2`$ gates suffice for the table. Since $`\sum_i m_i=M`$, all tables together cost at most $`2M^2`$. The sampled tests cost at most $`Ms`$ and prefix ANDs at most $L$ additional gates. Shared outputs feed all required cuts.

### Local agreement

If $`\mathcal C`$ is empty start here with $`r=0`$. Otherwise use the rank just constructed. On any fixed projection and rank, a missing sign allows a constant. With both signs present, take the gap vector over tests on **arbitrary pairs of laws** on the two sign sets of the cell, ordered yes then no. This is another compact convex image, now of a product of two simplices. A vector with all coordinates at most $`\epsilon`$ would be a forbidden component. Direct separation as above gives one test distribution with mean drop greater than $`\epsilon`$ on every point pair.

For $M$ independent tests, a point pair loses strict vote separation with probability at most $`\exp(-M\epsilon^2/2)`$ since the vote difference has range length two. There are at most $`2^{2N}`$ pairs, and $`2^{2N}\exp(-32(N+1)L^2)\lt1`$. Choose one successful draw for this cell. The threshold one above the largest no count accepts all yes words. The same counting table gives price $B$. This second draw may change with the image and level.

### Converse

Write $`D_j=[r\ge j]`$, with $`D_0=1`$ and $`D_L=0`$. For pair $i$ in a proposed list, use [the clipped test (25)](https://github.com/amcnamara/research-complexity/blob/5209422955b2c07b2fd943ffcd7e1af8b507d87a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md#ranks-exclude-lists-at-the-same-length) in each component with its own projection $`\pi`$,

```math
D_i\lor(D_{i-1}\land C_{\pi,i-1}).
```

Below rank $`i-1`$ it rejects, above that rank it accepts, and at that rank it gives the correct bit. On the component's yes support it equals $`D_{i-1}`$, and on its no support it equals $`D_i`$. The individual bounds give price at most $`3p+2`$ even without sharing. Apply the forward inequality before averaging with the common weights. Use just the common cut on the intervening link. Thus

```math
\begin{aligned}
\mathbb E_{P_i}D_{i-1}&\le\mathbb E_{Q_i}D_i+\epsilon &&(1\le i\le L),\\[0pt]
\mathbb E_{Q_i}D_i&\le\mathbb E_{P_{i+1}}D_i+\epsilon &&(1\le i\lt L).
\end{aligned}
```

Every interior expectation cancels. The endpoints force $`1\le(2L-1)\epsilon`$, contradicting the assigned strict inequality. This uses a single cut index per pair and works with arbitrary off-promise answers.

## Frozen challenge and results

The first test asked whether overlapping images could make the intervening links feasible separately but incompatible for one middle mixture. I also checked fractional thresholds, nonnested cuts, end ranks, different off-promise answers, repeated flags, zero price, small tolerance and joint cost.

[The exact control](controls.py) uses $`V=26`$, $`N=325`$, $`L=3`$, $`s=0`$ and $`\epsilon=5/64`$. Take three disjoint copies of $`K_{2,2}`$. In the native graph use twelve leaves, one per flag. Join leaves for disjoint host edges. A selector reads the twelve flags on its incident leaf edges. Add six universal vertices within this block. The other seven vertices form a separate block with a single possible edge. Projection A fixes this edge low and B repeats flag zero there. Every clique uses at most six leaves. A clique of size thirteen therefore needs all six universal vertices, the selector and six compatible selected leaves, exactly a perfect matching. Every flag belongs to a perfect matching and is essential by deleting it from that matching. The two images intersect in 2,048 words.

In one copy write $D$ for a uniform diagonal matching, $R$ for a uniform full row and $F$ for all four edges. Use independent choices and, within each row of the table, a uniform swap of the first two blocks on each side.

| Pair | Yes blocks | No blocks | Yes mean on each of the first eight wires | No mean |
|---|---|---|---|---|
| A | $`(D,D,D)`$ | $`(F,R,D)`$ | $`1/2`$ | $`3/4`$ |
| B | $`(F,D,D)`$ | $`(F,F,R)`$ | $`3/4`$ | $1$ |

Restrict the game temporarily to the convex hull of these two pairs. The forward gaps vanish at price zero. Each intervening link alone can use A then B. For middle mass $t$ on B, even the best endpoints leave the first drop at least $`(1-t)/4`$ and the second at least $`t/4`$. They require $`t\ge11/16`$ and $`t\le5/16`$, respectively. The optimum maximum drop is $`1/8`$, attained with A first, B last and $`t=1/2`$. Testing wire zero on link one or wire one on link two with equal probabilities certifies the same lower bound.

Here $`M=30{,}765{,}220`$. Perturb the equal draw counts to $`a=M/2-1`$, $`b=M/2+1`$. The counts stay within the allowed tolerance after normalization. The code checks all eight extreme tuples and obtains

```math
(p_0,p_1,p_2,p_3)=(0,3a/4,(a+3b)/4,a/4).
```

Rounding the thresholds gives the two raw wire bits. The second can pass while the first fails, so the prefix AND matters. The script also checks all 24,576 combinations of image, flag word and clipping index. Specializing the local matching formula to its level, with an extra OR of the spare edge in image A, produces 1,274 off-level errors and 1,803 wrong-image errors on the designated level. All clipped identities hold on the correct image. These formula checks are separate from the zero-gate gap computation.

**Why the unrestricted component set matters.** Hold the first two blocks fixed at diagonal matchings with flag zero absent, in image A. Use $D$ versus $R$ on the last block. The two laws have identical wire means and both have rank zero for the draw above. Repeating them gives a valid full-game list. This deliberately breaks the attempted inference from ruling out a list on the restricted hull to level correctness for the whole image. The pinned argument uses the full hull.

At the other extreme, $`V=3`$ gives the OR on three edges. Every yes law has some wire mean at least $`1/3`$ and every no law is at zero. At the same tolerance $`\mathcal C`$ is empty already for free wires. Rank zero and a two-gate OR work. The analytic bounds above include $`L=2`$, arbitrarily small positive tolerance and integral count ties.

## Verification, exposure and related work

**Formal coverage.** [Common.lean](Common.lean) proves `noCommonLevel` from the one-step expectation bound for arbitrary finite probability weights, including zero weights. Its threshold parameter is called $a$ there. It proves `clip` with a free Boolean answer outside the chosen rank, and `chain` from the two families of inequalities, using last pair index $`L-1`$ in zero-based numbering. These are partial formal checks. Projection semantics, convex separation, the sampling estimates, construction of the thresholds, gate counts and passage from component tests to expectations are mathematical arguments above. The Python checks use exact rational means and counts on the stated instance. Neither proof requires a matching lower bound or any other conjectural premise.

Replay at the repository root with the checkout's Lean 4.19.0 and mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The three `#print axioms` reports each list `propext`, `Classical.choice` and `Quot.sound`.

```sh
export LEAN_PATH="$(python3 -c 'from pathlib import Path;print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-common/Common.lean)
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-common/controls.py
```

**Prior exposure.** This is a returning reviewer. Earlier reviews covered partitions, K3, matching, arity, native projections, signed gates, Hall conditions, expansion, distance, covers, one-edge joins, rank restrictions and movement. I knew directed gaps, the shared-law convention, minimax, threshold amplification and related rank arguments. I froze the challenge and this exposure before opening new evidence or program state for this assignment. The additional parent file `controls.md` at `06c26c50381ba0599bc7937c8dc903b741bad739` is outside the pin and verdict.

**Comparison.** [Sheshadri, v2, Theorem 17, p. 30](https://arxiv.org/pdf/2608.07611v2#page=30) uses a shared prefix for disjoint copies with ordered intervening steps. [Fathi, p. 12, Lemma 12 and the paragraph on separation by minimax](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12) gives quota-tree lists and the two-sign separation argument used for a fixed cell. I checked the latter in the shared full-text index. The [earlier alternating game](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md#proof) and [invariant game](https://github.com/amcnamara/research-complexity/blob/812796edf796c3aa0156c0505055ea0110ddd988/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/game.md#averaging-the-alternating-game) use separately chosen positions. The [native two-set estimate (11)](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md#recovering-positive-separators) also separates one pair of sets. Here the first separation is over intact forward pairs, followed by separate agreement tests at the common rank.

**Priority remains open.** I searched the shared program, historical and public indexes for alternating laws, minimax, monotone circuits and rank, and checked primary text and citation lookups. Historical vectors were stale. The partial citation graph includes S2AG CS dated 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref to arXiv through July 2026 and arXiv metadata through 2026-12-25. The Fathi DOI had no resolved citation neighborhood. The Sheshadri identifier also matched an unrelated quintic-forms record in S2AG, which I discarded. The separate Hexagon reference in the earlier game could not be verified via the same number on arXiv. No priority inference uses these gaps.

**Scope.** The finite implications stand for the specified native model. They do not decide whether the list premise or a cheap rank holds at any proposed scale. Weight restrictions, changes of price or length, applications and later additions are outside this review.
