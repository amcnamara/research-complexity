# The three-block exponent from nested affine hulls

DEPEND · `cr-plane-gap` · [reuse](../../../../../../OBLIGATIONS.md) · candidate hand proof.

## The criterion

Use [the visible quadratic model](reverse.md#statement) at `f9cc1edf0c59fd66aee17930e449b961a819b5f2`. There are three blocks of $n$ signs each. The word target is uniform within each negative-count parity cell, with cell masses $`p_i`$ on $`G=\mathbb F_2^3`$. There is one prechosen list of normalized real exponential quadratics on all visible signs, allowing limits, arbitrary fixed mixing probabilities and full redesign by label, including all interactions across blocks. No auxiliaries, observations or free seeds. Let $K$ be its minimum length at whole-word TV at most $`\epsilon`$.

Let $`\mathcal A_j`$ be the convex hull of the uniform laws on affine subspaces of **codimension** $j$ in $G$. Write $`d_j=\mathrm{TV}(p,\mathcal A_j)`$ for minimum TV distance. These sets are nested by splitting an affine subspace into its two parallel halves.

| $j$ | Generators | Distance |
|---|---|---|
| 0 | Uniform law on $G$ | $`d_0=\tfrac12\sum_i\lvert p_i-1/8\rvert`$ |
| 1 | Fourteen uniform planes | $`d_1`$, a linear program on eight cells |
| 2 | Twenty-eight uniform pairs | $`d_2=\max(0,\max_i p_i-1/2)`$ |
| 3 | Eight point masses | $`d_3=0`$ |

For $`d_2`$, any law with all masses at most half is a mixture of pairs by the antipodal interval argument in [the product proof](reverse.md#bounding-the-test-on-a-product). Any excess of the unique heavier cell must and can be moved to the others.

For **every fixed profile** and fixed $`0\lt\epsilon\lt1`$, including $`1/100`$,

```math
 j_*=\min\{j:d_j\le\epsilon\},
 \qquad \lim_{n\to\infty}\frac{\log K}{\log n}=\frac{j_*}{2}. \qquad (9)
```

If $`j_*=0`$, one label suffices. Otherwise

```math
 \Omega(n^{j_*/2})\le K\le O((n\log(2n))^{j_*/2}).
```

With $`d_{j_*}\lt\epsilon`$ the log factor drops out. In particular, **distance to the plane hull decides the sublinear versus at least linear transition**. To distinguish one label from the square-root exponent, or the linear exponent from $`3/2`$, use the other distances too. For example, a plane and the uniform law both have $`d_1=0`$ and have different exponents at the assigned tolerance.

The main new estimate is uniform even when $p$ depends on $n$. Put $`\rho=\max_i p_i`$ and $`b_n=2^{-n}\binom n{\lfloor n/2\rfloor}`$. Then

```math
 d_1 \le \epsilon+24K\rho\, b_n^3\sqrt{3n-1}. \qquad (10)
```

Thus any fixed positive gap above the tolerance costs at least order $n$. All profiles with $`d_1\le\epsilon`$ admit a sublinear list, including equality. The estimate uses one whole-word TV allowance, even if the nearest plane mixture requires changing many cells at once.

## Which nonnegative tests are needed?

For an eight-vector $w$, write $`w(H)=\sum_{i\in H}w_i`$. Consider the compact polytope

```math
 \mathcal W=\{w\ge0:w(H)\le4\ \text{for every affine plane }H\}.
```

These are all nonnegative scores with average at most one on every plane. Bounding each facet violation of the plane hull by its own TV allowance would not by itself bound the distance. We will control this whole polytope on the same clipped word masses.

For a vertex with $k$ positive coordinates, at least $k$ independent plane equalities are needed on the support. Otherwise a nonzero perturbation supported there preserves the equalities and is feasible for either sign at small size. If both orientations of any plane equation are tight, then $`w(G)=8`$ and every plane is tight. All seven nonconstant binary characters then have zero coefficient, forcing the all-ones vector. Otherwise at most seven planes are tight.

The following list contains every vertex, up to entries bounded above by the all-ones vector. Here $`e_i`$ denotes a coordinate vector and $`1_S`$ a set indicator. In the last two rows $`z\in H`$, $`T=H\setminus\{z\}`$ and $`O=G\setminus H`$.

| Support | Score |
|---|---|
| One cell | $`4e_i`$ |
| Four cells forming an affine simplex $S$ | $`(4/3)1_S`$ |
| Five cells | $`2e_z+1_O`$ |
| Seven cells | $`(4/3)1_T+(2/3)1_O`$ |

**Up through four cells.** If the support lies in a plane, only the total bound four matters, giving zero or a singleton vertex. Any triple lies in a plane. On a nonplanar four-set every triple is cut out by a plane and each smaller intersection is contained in a triple. All four triple inequalities must be tight, forcing the four entries to equal $`4/3`$.

**Five cells.** The three zeros complete to a plane $H$ with fourth cell $z$. The other four values $`v_i`$ lie in $O$. Writing $`u=w_z`$, the relevant inequalities are

```math
 \sum_i v_i\le4,\qquad u+v_i+v_j\le4\quad(i\ne j).
```

Each exterior pair completes with $z$ to a plane, and every nonparallel plane meets $O$ in two cells. At least four pair constraints must be tight. If one exterior value is uniquely largest, at most three pairs can attain the largest sum. If the maximum is attained by two or three values, at most three pairs again attain it. Thus all four values coincide. The pair constraints alone leave a common shift of the $`v_i`$ offset by twice the opposite shift of $u$. The total constraint must be tight, giving $`v_i=1`$ and $`u=2`$.

**Six cells.** The two zeros form a pair of difference $`v\ne0`$. The six positive entries form three more pairs of difference $v$, with sums $`s_1,s_2,s_3`$. Planes invariant by this translation give $`s_i+s_j\le4`$ for distinct indices and the weaker single-sum bounds. Each other plane chooses one cell per pair, including one zero. Every choice of three positive representatives occurs, since their sum lies in the zero pair by reduction modulo the direction $v$. Thus all eight triple sums are bounded by four.

If there are $l$ tied positive pairs, the tight triples have rank at most $`1+l`$. Each must choose a largest element in every pair, and one starting row plus the $l$ possible pair differences span their rows. For $`l\le1`$ the combined rank is at most five. For $`l=2`$ rank six would need all three pair-sum inequalities tight. Then each $`s_i=2`$, and even a maximum triple has sum strictly below four by positivity in the untied pair. For $`l=3`$ each triple has sum at most three by adding the pair-sum inequalities and dividing by four. There is no six-cell vertex.

**Seven cells.** Exactly one plane in each direction is tight. Write $`m=w(G)/8\lt1`$ and $`\chi_a(i)=(-1)^{a\cdot i}`$. The normalized Fourier coefficients in all seven nonzero directions have magnitude $`1-m`$, since the two plane sums are four and $`8m-4`$. Hence

```math
 w_i=m+(1-m)\sum_{a\ne0} s_a\chi_a(i),\qquad s_a\in\{-1,1\}.
```

Apply [the supervisor's sign classification](../../reports/2026-12-26-070558-planes.md#all-the-signs-of-the-fourier-transform) from `a054637fda21dee90c37630e3d1e8b8c4787d0d3`. Indeed the sixteen vectors $`\pm(\chi_a(z))_{a\ne0}`$ have mutual Hamming distance at least three. Their radius-one balls partition all 128 sign vectors. A positive center gives character sums seven at $z$ and minus one elsewhere. Flipping one coordinate gives five at $z$, minus three on the other three cells of that coordinate's plane through $z$, and one outside. Neither minimum is unique. Negating these cases gives a unique minimum. Setting it to zero in $w$ gives respectively the all-ones vector except for zero at $z$, or the seven-cell row in the table. This finishes the classification.

## One bound for all the tests

Write $`A_i,F_i,t,M`$ as in [the clipped comparison](reverse.md#what-to-clip). For any one weighted quadratic at any three block lengths, even with empty blocks,

```math
 w\cdot A\le F_G+3Mt \qquad (w\in\mathcal W). \qquad (11)
```

It suffices to prove this on vertices. Use $`A_i\le F_i`$ throughout, which also handles any score dominated by ones.

1. The [reviewed quarter inequality](../cr-thresholds/review.md#verdict) at `da940943257207aec5d2839e593d6920dd0b27ca` gives $`4A_i-F_G\le3Mt`$ by charging the other cells and using $`A_i\le F_i`$.
2. For a simplex $S$ the [four within-plane comparisons](../cr-simplex/simplex.md#four-tests-on-one-list) at `0d9a4bb25aae424787e878254bd6708e5960c621` give $`A_S-3F_{G\setminus S}\le4Mt`$. Each outside cell belongs to three of the four separating planes. Affine relabeling preserves incidences and all the planes are allowed. Thus $`(4/3)A_S-F_G\le4Mt/3`$.
3. For the five-cell test, $`2A_z+A_O-F_G\le A_z-F_T\le Mt`$ by the [within-plane bound (3)](../cr-simplex/simplex.md#a-comparison-inside-one-plane).
4. For the seven-cell test, [the reverse comparison (2)](reverse.md#what-to-clip) gives

```math
 \frac43 A_T+\frac23 A_O-F_G
 \le \frac{2A_T-F_G-2F_z}{3}\le\frac43 Mt .
```

This proves (11) by linearity. Both directions of the comparison on a plane enter the argument.

## From overlap to distance

Take any qualifying mixture $Q$ and let $`u_i`$ be the mass in cell $i$ of the pointwise minimum of $P$ and $Q$. Then $`0\le u\le p`$ and $`u(G)\ge 1-\epsilon`$. Use $`t=8\rho\,2^{-3n}`$ on all weighted components. Each target atom is at most $t$, so the sum of their clipped profiles dominates $u$ coordinatewise. By (11),

```math
 w\cdot u\le 1+\delta,\qquad
 \delta=3KMt,\qquad w\in\mathcal W .
```

There must be some $`q\in\mathcal A_1`$ with $`u\le(1+\delta)q`$. Otherwise strictly separate $u$ from the closed convex set $`(1+\delta)\mathcal A_1-\mathbb R_{\ge0}^8`$. A separating vector with larger value at $u$ has to be nonnegative by the downward rays. Its maximum plane average is positive and normalizing this average to one contradicts the displayed inequality. Equivalently, take the vector from a nearest point of that set to $u$ and use the first variation along each line segment in the set.

Thus $`\min(p_i,q_i)\ge u_i/(1+\delta)`$ in every cell, giving

```math
 d_1\le 1-\frac{1-\epsilon}{1+\delta}\le\epsilon+\delta .
```

With $`M=B_n^3\sqrt{3n-1}`$ this proves (10). The passage through word overlap permits unrestricted nonuniformity within a cell of the approximation.

## The other two lower bounds

For the pair hull use the [half test](../cr-pairing/review.md) at `25c4fde753344fcd173c3b4d536c6317efa3e761` with three blocks, or the case $`p_0=2`$ of the reviewed dyadic test. On the heaviest cell $i$, $`2A_i\le F_G+B_n^3 t`$. Summing gives

```math
 d_2\le\epsilon+4K\rho\, b_n^3. \qquad (12)
```

For distance from uniform we need a comparison between **any two** labels $`i\ne j`$. Let the changed blocks be those indexed by ones in $`i+j`$. In each of the $n$ positions leave one sign in a changed block free. Fix the ratios of the signs at the same position in the other changed blocks to this free sign. Fix all signs in unchanged blocks. There are $`2^{2n}`$ choices of fixed data, and each restricted score is a real quadratic in $n$ signs. The two resulting parity labels differ by $`i+j`$. If one is $i$, the other is $j$. The single-block half test therefore gives $`A_i\le F_j+2^{2n}B_n t`$ after summing over the restrictions. No side information is given to the sampler.

Include $`A_i\le F_i`$ and average over $j$. For the set $`S=\{i:p_i\gt1/8\}`$, sum over $`i\in S`$ and over labels. With $`|S|\le8`$ and the same cap, the overlap on $S$ gives

```math
 d_0=p(S)-|S|/8\le\epsilon+56K\rho\, b_n . \qquad (13)
```

Since $`b_n=\Theta(n^{-1/2})`$, (10), (12) and (13) give the lower half of (9) whenever the preceding distance has a fixed gap. The finite inequalities still hold for varying profiles. A vanishing gap alone need not give the same lower power.

## Achievability and dependence of the equations

A law uniform within cells lifts profile TV exactly. Pick a closest profile in $`\mathcal A_{j_*}`$. The case zero uses a constant score. With positive slack each affine generator uses $`j_*`$ independent parity equations. Use one integer count of negative signs per equation, over the union of all participating blocks. The counts can overlap. Under fair signs each has variance at most $`3n/4`$. Under the affine law the density relative to fair signs is at most $`2^{j_*}`$. Keep realized tuples within $`C\sqrt n`$ of each fair mean. Chebyshev and a union bound make the lost probability smaller than half the slack for large enough fixed $C$. Choose the generator and tuple as **one** label with the generator's weight times its renormalized tuple probability. A negative multiple of the sum of squared deviations from that tuple is a visible quadratic. There is at least one word on the tuple, and all other words pay at least the chosen strength. Strength $`3n\ln2+\ln(2/\text{slack})`$ suffices for TV at most half the slack. There are constantly many generators.

If $`d_{j_*}=\epsilon\gt0`$, apply [the repair at equality](../cr-dyadic/boundary.md#the-extra-margin-in-the-dyadic-test-is-necessary) at `2175ae04a7ec2e3400d5d4f5dd4463a6f412f637` with $`m=3`$ and dimension $`3-j_*`$. For clarity, take a cell with deficit at least $`\epsilon/8`$ between the target and the chosen profile. Inside it a most probable three-count tuple has conditional mass $`\mu\ge(n+1)^{-3}`$. Mix the lifted approximation with the uniform law on this tuple at weight $`\alpha=\epsilon\mu/8`$. Its weighted density fits pointwise under the deficit. The overlap increases to at least $`(1-\alpha)(1-\epsilon)+\alpha`$, leaving slack at least $`\epsilon^2/(8(n+1)^3)`$. The fair binomial tail at radius $w$ is bounded by $`2\exp(-2w^2/(3n))`$ as in the cited proof. Radius $`O_\epsilon(\sqrt{n\log(2n)})`$ and finite penalties now suffice, paying for that one extra tuple as well. This proves (9).

**Control at the same sites and TV $`1/100`$.** Use three homogeneous equations in each case, specifying rows in binary order. A row such as `110` requires even total negative count in blocks one and two. In both cases sample uniformly on all satisfying words.

| Rows | Rank | Supported cells | Minimum labels |
|---|---|---|---|
| `110`, `011`, `101` | 2 | `000`, `111` | $`\Theta(n)`$ |
| `110`, `011`, `111` | 3 | `000` | $`\Theta(n^{3/2})`$ |

In the first row the third equation is the sum of the first two. Every plane puts at most half its mass on the two cells, so $`d_1\ge1/2`$ and $`d_2=0`$. In the second row the third equation is independent, so $`d_2=1/2`$. The respective costs are for one freely redesigned list on the same $`3n`$ visible signs. The upper bound uses only independent counts, and the lower bound assumes no count structure at all.
