# Ordinary rank suffices on every full optimizer region

**Confirmed** for the local statement in [SWITCH, equation (1)](https://github.com/amcnamara/research-complexity/blob/f3280aebbcf669d73a6d2855a89386d02aa496e0/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-local/local.md) at `f3280aebbcf669d73a6d2855a89386d02aa496e0`. There is a single nonempty real polytope $Q$ in the specified space with

```math
\mathrm{xc}(Q)=n^{O(1)},\qquad
\max_{z\in Q}\mathrm{rank}_+(G|_{K^Q_z})=d=\mathrm{rank}(G).
```

This result needs no prior joint factorization. It uses the external preprint V4 as detailed below. Each full-dimensional region attains equality. Every region includes its ties, uses all words and has a single column map on that region. The empty restriction costs zero. Maps may vary across regions. The proof supplies no polynomial bound on a dictionary shared across them.

**Exposure and test.** Before the freeze I had reviewed mixed cuts, fixed prices, signed rank, bounded patterns, binary arrays, simultaneous kernel ranks and the conditional optimizer-region redesign. I knew the latter's multiplier and basis arguments, the small-cell objection and the earlier shared model. Earlier snippets and listings could have exposed related work. I froze the positive-pair test before receiving the revision. The one source in the pin matched its hash. I reviewed only the regional statement.

## Coordinates and the two small layers

Use $`r=\lfloor n/12\rfloor\ge1`$, $`k=3r`$ and $`D=n(n+1)/2`$. Each price has coefficients $`-1,1`$ at $`t,st`$, coefficients $`1,-1`$ at $`tv_i,sv_i`$ for $`i\in A`$ and coefficient $`-1`$ on the label pairs within $A$. All other coefficients are zero. For a mixture $`\lambda`$ of these masks use $`u_\lambda=\sum_A\lambda_Au_A`$ and $`K^Q_z=\{\lambda:u_\lambda(z)=h_Q(u_\lambda)\}`$. Each cell is a closed convex polytope in the simplex since only comparisons with the finitely many vertices matter.

For a word $x$ let $`p(x)`$ list the single bits and distinct pair products, so $`G_\lambda(x)=-u_\lambda(p(x))`$. Writing $V$ for the labels set in the word, $`j=|A\cap V|`$ and $`s,t`$ for the two designated bits, the pure loss is $`t(1-s)+(s-t)j+\binom j2`$. All four modes are nonnegative at every integer hit count. With $`r\ge2`$, let $`w_{ij}=\Pr_\lambda(i,j\in A)`$ and $`L=r(r-1)`$. For every word $x$,

```math
L G_\lambda(x)= b_x^\top w,\qquad
b_{x,ij}=2t(1-s)+r(s-t)(v_i+v_j)+L v_i v_j .
```

Indeed the sum of the pair frequencies is $`L/2`$ and the sum at a label is $`r-1`$ times its single frequency. Mode $`(0,0)`$ on two labels gives the individual pair columns. They are independent. If coefficients $`c_{ij}`$ sum to zero on every mask, swapping labels $`i,j`$ shows that the differences $`c_{ih}-c_{jh}`$ sum to zero on every set of $`r-1`$ remaining labels. Swapping within those sets forces the differences to be constant in $h$, hence zero. There are enough remaining labels since $`k=3r`$. Symmetry then makes all coefficients equal and hence zero. Therefore $`d=\binom k2`$.

At $`r=1`$ the three singleton frequencies appear in mode $`(1,0)`$, so $`d=3`$. At $`r=2`$ the rank is 15. In both cases the number of pure masks equals $d$. Take $`Q=\{0\}`$, use the mixture weights as row coefficients and the pure losses as column functions. This handles the singleton case without needing any nonzero label-pair prices. If one uses the pin's projection there, the frequency slots must be $`tv_i`$ with positive sign or $`sv_i`$ with negative sign. The remaining argument uses $`r\ge3`$.

## Exact geometric input and cost

I used [Black, Hertrich, Kober, Loho and Stargalla, Hexagon v1, 4 December 2026](https://hexagonmath.org/2612.00451v1), registered as [V4, EXTERNAL-PREPRINT](https://github.com/amcnamara/research-complexity/blob/f3280aebbcf669d73a6d2855a89386d02aa496e0/programs/geometric-complexity/LITERATURE.md). The following is the structural consequence of the intermediate signals that the review needs. Knowing the value of the last output alone would not give it.

Take the least power of two $`U\ge(n+2)^2`$ and set $`H=2dU`$, $`C=2(8H+1)`$. We have $`\|b_x\|_1\le H`$ by the entry formula. Our $H$ and $C$ are the preprint's $B$ and $`2N`$ respectively. In the rest of the proof $`v_i`$ denotes a direction vector. All bits have already been absorbed into $`b_x`$. The identically zero function in dimension $d$ is homogeneous with integer slopes in the prescribed box and constant zero evaluation. Keep the unsimplified copies in the construction. Their graphs consist of homogeneous linear operations and binary maxima, including minima by negation. They have polynomial total size in $d$ and $`\log U`$.

Each copy has residual signals $`R_0=w,R_1,\ldots,R_d`$. Retain also $`a_i=\|R_{i-1}\|_\infty`$ through $`i=d+1`$. At every input there exists a copy with $`h\le d`$ nonzero rounds, $`R_h=0`$, and integers $`q_i\ge1`$, $`v_i\in\mathbb Z^d`$ such that

```math
R_i=q_i R_{i-1}-a_i v_i,\qquad
C a_{i+1}\lt a_i\quad(1\le i\le h). \qquad (1)
```

The possible integer data are finite for each fixed input size since the represented words have fixed lengths. The sources for this use are [Lemma 4.3, p. 10](https://hexagonmath.org/pdf/2612.00451v1#page=10), [the signals in (27), p. 18](https://hexagonmath.org/pdf/2612.00451v1#page=18), [the induction in Lemma 8.1, p. 19](https://hexagonmath.org/pdf/2612.00451v1#page=19), [Lemma 8.3, p. 20](https://hexagonmath.org/pdf/2612.00451v1#page=20) and [Proposition 8.5, p. 21](https://hexagonmath.org/pdf/2612.00451v1#page=21). In particular the list has $`2\binom d2+1`$ copies and at most $`\binom d2`$ fail the sufficient condition. The induction identifies the intermediate residuals of a successful copy. Retaining them costs no extra copies. I checked the transfer against these source statements and their use of the intermediate signals. The preprint itself is an external input.

### Keeping every comparison on the region

Append $`\max(0,Ca_{i+1}-a_i)`$ at every step of every copy. The extra comparisons, including final norms if necessary, have polynomial total size. Apply the [comparison lift](https://github.com/amcnamara/research-complexity/blob/bf5229212ec1f5fc239a07d4402b133619feb174/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/common-box-rank/refinement.md#a-polytope-retaining-every-comparison). I checked its accounting with shared gates as follows.

Write each signal as a difference of convex homogeneous functions. At a linear gate split signs and exchange the two parts on negative weights. At a maximum with inputs $`a^+-a^-`$ and $`b^+-b^-`$ use

```math
\max(a^++b^-,b^++a^-)-(a^-+b^-).
```

Charge the sum of the positive outputs of **all** maximum gates, including the added comparisons. If there are $g$ maxima, use free variables $y$ for them, imposing the two lower bounds for each. After linear substitutions each right side is linear in the input and nondecreasing in earlier variables. Hence true evaluation is the componentwise minimum by induction. In matrix form the minimum of $`\mathbf1^\top y`$ subject to $`Ay\ge Bw`$ is the stated sum. The dual gives the support of

```math
K=\{B^\top z:A^\top z=\mathbf1,\ z\ge0\}.
```

The minimum is finite and attained for every input. The dual is feasible, and its polyhedral image is bounded because the support is finite in every direction. Thus $K$ is a nonempty polytope and costs at most $`2g`$ inequalities even if fibers are unbounded. Embed each coordinate of $K$ with reversed sign in its label-pair slot and set the other physical coordinates to zero. This gives the required $Q$ since the mixed prices there are $`-w_{ij}`$.

On a winning cell of any point the support sum equals one linear functional of $w$, hence is affine in the mixture. All convexity gaps of its summands on every segment are nonnegative and sum to zero. Each summand is therefore affine on the cell. The same holds for both parts of every original signal by induction. This includes nonvertex winners and all boundary ties.

## A single cone on the closed cell

Here is my independent check of the quantifier over mixtures. Fix a nonempty cell. Cover it by sets labeled by the successful copy, length $h$ and integer data of (1). These labels are finite, even if there are many more labels than gates. One of the sets spans the affine hull of the cell. Otherwise finitely many proper affine subspaces would cover a relative open set. This also works in dimension zero.

Fix that label. For this copy each coordinate of the residual equations and the terminal condition is an affine equality on the spanning set and so on the entire cell. Each added comparison output through $h$ vanishes there and hence throughout the cell. Consequently everywhere on the cell

```math
R_0=w,\quad R_i=q_iR_{i-1}-a_i v_i,\quad R_h=0,\quad
a_{h+1}=0,\quad \Delta_i=a_i-Ca_{i+1}\ge0 . \qquad (2)
```

The witness set still gives strict contraction at a point for the sign check. At other points some scales may vanish. The argument never requires the chosen copy to be successful there in the sense of the preprint.

I also checked the pin's relative interior reasoning. For the residual words, the bit ranges persist in all copies by [Lemmas 6.1–6.2 and (21)](https://hexagonmath.org/pdf/2612.00451v1#page=15). In particular clipping a state bit to the next nonnegative scale stays in range even on an inexact round. On a region of affinity an endpoint at a relative interior point fixes the same endpoint throughout by nonnegativity of the bit and of its slack. Equations (19), (20) and (27) implement the claimed equality at those endpoints, using the residual's own norm as the bound. If that norm vanishes the residual and its update are zero. The spanning argument above avoids relying on the behavior of represented words away from the witness set.

### Positivity without a sign choice on the boundary

Put $`P_0=1`$ and $`P_i=\prod_{j=1}^i q_j`$. From (2) we get $`w=\sum_{j=1}^h a_j v_j/P_j`$. Substituting $`a_j=\sum_{i=j}^h C^{i-j}\Delta_i`$ gives

```math
w=\sum_{i=1}^h\Delta_i W_i,\qquad
W_i=\sum_{j=1}^i C^{i-j}\frac{v_j}{P_j}. \qquad (3)
```

At any one witness row in (1), $`\|v_j\|_\infty\le q_j`$. In fact the norm of the difference from $`q_jR_{j-1}/a_j`$ is strictly less than one, and $`v_j`$ is integral. Fix a word column $`b=b_x`$. Its dot product with $w$ is nonnegative. If $p$ is the first nonzero index of $`b^\top v_p`$, then $`b^\top R_{p-1}=P_{p-1}b^\top w\ge0`$ at this witness. The inequality $`b^\top v_p\le-1`$ would force $`b^\top R_p\ge a_p`$, whereas $`|b^\top R_p|\le H a_{p+1}\lt a_p`$. Thus $`b^\top v_p\ge1`$.

For $`i\ge p`$ the leading term in $`b^\top W_i`$ is at least $`C^{i-p}/P_p`$. The absolute sum of all subsequent terms is at most

```math
\sum_{j=p+1}^i C^{i-j}\frac{H q_j}{P_j}
 \le \frac{C^{i-p}}{P_p}\sum_{s=1}^{i-p}\frac H{C^s}
 \le \frac{C^{i-p}}{P_p}\frac H{C-1}
 \lt \frac{C^{i-p}}{P_p}.
```

Here $`P_{j-1}\ge P_p`$ absorbs the possibly large multiplier. Earlier dot products are zero, as are all dot products if there is no such $p$. This proves nonnegativity and persistence of positivity by a direct tail estimate.

With rows $`(\Delta_i)_i`$ and fixed word columns $`(b_x^\top W_i/L)_i`$, (3) is now an exact nonnegative factorization on the whole cell of width at most $`h\le d`$. The pin's $`Z_i=P_i W_i`$ gives the equivalent recurrence $`Z_i=v_i+Cq_iZ_{i-1}`$. Set $`Z_0=0`$ and divide each weight by $`P_i`$. The multiplier on the old vector is essential for this argument.

Finally the finitely many vertex regions cover the mixture simplex. Some have full relative dimension. On every full region the target rows affinely span all rows because they are an affine image of the mixtures. The ordinary rank there is $d$, so nonnegative rank is at least $d$. This proves equality for the maximum, using only the polynomial cost of the shared comparison lift. The polynomial count concerns the lift alone. No global set of word generators is required by the statement.

## Adverse test with all pair frequencies positive

Use $`n=36,r=3,k=9,d=36`$ and number the labels from zero. On the uniform distribution of the 70 triples crossing a fixed four-five split every pair frequency is positive. Yet mode $`(0,1)`$ with either side as the word vanishes. The loss is exactly the indicator of a monochromatic triple, so the two sides give identical functions. The first test reveals a hidden zero but does not separate two directions. I strengthened it to several simultaneous splits.

Use four disjoint pairs $`\{2i,2i+1\}`$ for $`0\le i\lt4`$ and the spare label 8. Let $S$ consist of the 28 triples containing a full pair and let $o$ be their uniform average. All pair frequencies at $o$ are at least $`1/28`$. The base rank in pair coordinates is 25. The four triples using label 8 give four independent directions on its incident coordinates. For each of the six unordered pairs of groups, project their four triples onto the four cross edges. This gives the two row and two column indicators of a two-by-two array, of rank three. The single relation in that projection lifts to twice the difference of the two internal pair indicators. Across all six arrays these differences span dimension three. The total is $`4+6\cdot3+3=25`$, also the rank on the target. For $`0\lt\epsilon\lt1`$ take rows

```math
\lambda_A=(1-\epsilon)o+\epsilon e_A .
```

The rows with $`A\in S`$ still span dimension 25 because their mean is $o$ and subtraction recovers all original differences. All these mixtures and those below have positive pair frequencies. They approach the same point as $`\epsilon\to0`$.

For each of the 16 bit strings $b$ of length four use mode $`(0,1)`$ and word set $`V_b=\{2i+b_i:0\le i\lt4\}`$. Its column vanishes on all base triples. In each two-bit group of indices $`(0,1),(2,3)`$ choose the first index if the two bits agree and the second otherwise. Form $`A_b`$ from label 8 and the two labels opposite the word choices at the selected indices. Mark the entry of column $b$ at $`\lambda_{A_b}`$.

On this row a column $c$ from the same list is positive exactly when it agrees with $b$ on the two selected indices. Thus each marked entry is positive and each row has four positive columns on this list. For distinct strings choose a group where they differ. If both bits differ, either selected index witnesses disagreement. If just one differs, the two strings select opposite indices in that group and one selects the changed bit. At least one cross entry vanishes. In particular the 16 supports are distinct and pairwise incomparable.

Any factor serving one mark must vanish on all 28 base rows because that word is zero there. It cannot serve another mark. Hence the 16 products for the marks are disjoint from the products needed to give rank 25 on the base. **Any region containing these rows would need at least 41 products.** This remains true in a neighborhood with every pair frequency bounded away from zero.

The proposed cone passes the test. For each word its positive coordinates form a suffix by (3). Two rows supported on the same cone have nested sets of positive word entries, since the largest positive row index determines that set. In particular no two marked rows can share a winner of the constructed body. This argument applies even on a tie.

### Checking the multiplier on a fixed segment

The exact test also uses segments from $o$ toward individual marked directions. Write $`w_A`$ for the pure pair vector, $`B=\{0,1,8\}`$ and let $A$ be a marked triple. Use the mixture $`o+t(e_A-e_B)`$ for $`0\le t\le1/(28C)`$. Test the factorization identity with the given two directions

```math
q_1=7,\quad v_1=\sum_{F\in S} w_F,\qquad
q_2=2C,\quad v_2=q_2(w_A-w_B).
```

The scales are $`1/4,7t,0`$. The two endpoints make different row coefficients vanish. The test checks all 2,048 word assignments of the displayed bits on each of 16 segments at four parameters. The identity holds at all 131,072 entries. Omitting $`q_2`$ from the coefficient of the old direction gives a negative column value in 48 word-direction pairs. These are fixed test directions for the geometric identity. There is no assertion that the external graph selects them.

## Coverage, related work and limits

[positive_pairs.py](positive_pairs.py) uses integer arithmetic and cleared denominators. In addition to the tests above it verifies the coefficient formulas, norm bounds and row ranks on the three smallest layers. The counts of pure word entries are 96, 3,840 and 172,032. Unused bits do not enter the prices.

[RegionCone.lean](RegionCone.lean) verifies five steps. The first extends affine zeros from a spanning set. The second checks the telescoping formula for the pin's cumulative directions. The next two prove the sign invariant and its iteration, with strict inequalities needed at just the witness row. The final lemma excludes two positive entries with both cross entries zero from a cone with nested positive supports. The reports used only `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19.0. The external input, lift construction and bound, existence of a spanning set with one label, the rank argument and their assembly are by hand.

Run at the checkout root with the local mathlib build available.

```sh
set -eo pipefail
python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-local/positive_pairs.py
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-local/RegionCone.lean"
)
```

The [preceding regional check](https://github.com/amcnamara/research-complexity/blob/a5194517927facd9898cd69ab70ea4b9ee83f094/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-regions/review.md) assumes a joint table and accounts for its redesign. Here the lift comes from the comparison graph alone. [Hertrich and Loho, v4, 28 May 2026, Theorem 4.1 and Proposition 4.2, p. 12](https://arxiv.org/pdf/2411.03006v4#page=12) supply related background on signed networks and virtual formulations. The [earlier comparison lift](https://github.com/amcnamara/research-complexity/blob/bf5229212ec1f5fc239a07d4402b133619feb174/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/common-box-rank/refinement.md#a-polytope-retaining-every-comparison) explains why one must retain intermediate comparisons when using that idea. The [restricted rank interpretation of Gillis and Glineur, Theorem 1, p. 4](https://arxiv.org/pdf/1009.0880v1#page=4) concerns nested polytopes. The present check needs one affordable polytope inducing all the regions.

I compared shared program, historical and semantic matches for region ranks, comparison lifts, simplicial cones and residual directions. The historical local index warned of staleness. Academic coverage included CS S2AG of 10 November 2026, arXiv 316 through 29 December, July 2026 Crossref links and selected updates. I sampled reference and citation links for `arXiv:2411.03006` and its [published identifier](https://doi.org/10.1137/25M180130X). The links differ by source. The V4 title did not resolve in the local title search. Its identifier is on Hexagon, and the same digits on arXiv refer to a different article. I checked the original Hexagon version and looked for later versions and corrections. I did not establish complete citation coverage or priority.

This verdict concerns only the stated local maximum on the common-winner prices. It would need reconsideration if the retained residual property or the polynomial size of the cited preprint construction were withdrawn. Whether all the regions can share a cheap dictionary with every losing translation present remains open.
