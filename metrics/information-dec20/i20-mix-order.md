# A local contrast forces exponential visible mixture size at every order

MIX · i20-mix-order · Hand derivation. The [four-row argument](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md) treated positive binary triples against pairwise laws. Here the obstruction applies at every order, even to factors of unbounded arity if each misses a whole color. The test is one local alternating sum. It needs no bound on strengths, influences or degrees.

## Product lemma

Let $`P=\bigotimes_i p_i`$ be a finite product of independent blocks. In each block the visible variables fall into $`d\ge2`$ groups called colors. A color may consist of several sites, viewed together as a single finite alphabet. In block $i$ choose two distinct values per color and write $`x_i(b)`$ for the resulting face indexed by $`b\in\{0,1\}^d`$. Let $`N=2^d`$ and suppose the face has

```math
 s_i=\min_b p_i(x_i(b))\gt0,\qquad
 \Delta_i=\left|\sum_b (-1)^{|b|}\log p_i(x_i(b))\right|.
```

Use natural logarithms. We can skip any blocks and give them zero contribution. Other cells may have zero mass. Let $Q$ be a normalized product of nonnegative factors on the visible sites, **each factor missing at least one of the colors across all tested blocks**, or a limit of these laws. Different factors may miss different colors. Arbitrary interactions of order at most $`d-1`$ qualify, including all cross-block terms. Then

```math
 \mathcal A(P,Q)=\sum_x\sqrt{P(x)Q(x)}
 \le e^{-K},\qquad
 K=\frac{1}{2N}\sum_i s_i\left(1-\frac{1}{\cosh(\Delta_i/2)}\right).
 \qquad (1)
```

A stronger version allows a collection of faces per block. Allocate a mass $`s_{if}\ge0`$ to **each** of the $N$ cells of face $f$, subject to total allocations at each cell being at most its probability. Sum the contributions in (1) over all faces with positive allocations, using their original contrasts and allocated masses. This is a finite linear optimization for a fixed choice of colors.

A mixture $`R=\sum_{j=1}^M w_j Q_j`$ has one random label and no further hidden variables inside a component. All sampling randomness is free. The cost is the number of component laws. The factor lists, colors and certificates may differ per label, with scores $`K_j`$. On the full visible word,

```math
 1-\mathrm{TV}(P,R)\le\mathcal A(P,R)
 \le\sum_j\sqrt{w_j}e^{-K_j}
 \le\left(\sum_j e^{-2K_j}\right)^{1/2}.
 \qquad (2)
```

This follows from overlap bounded by affinity, subadditivity of the square root, and Cauchy–Schwarz. Also $`\sum_x P(x)^2/R(x)\ge1/\mathcal A(P,R)^2`$ by Hölder applied to $`P=(\sqrt{PR})^{2/3}(P^2/R)^{1/3}`$, with infinite cost for missing support. Thus if all scores are at least $K$, TV error at most $`\epsilon\lt1`$ requires $`M\ge(1-\epsilon)^2 e^{2K}`$, and reverse moment at most $C$ requires $`M\ge e^{2K}/C`$. Neither an adaptive generator with fresh hidden labels nor a model with uncharged latent sites is covered.

For $m$ tested blocks with $`s_i\ge s\gt0`$ and $`\Delta_i\ge a\gt0`$, (1) gives $`K\ge ms(1-1/\cosh(a/2))/(2N)`$. With $d$ fixed and uniformly bounded alphabets, this is sharp in order of log count for products of $m$ such $d$-site blocks. Condition on the first site of each block. Each label fixes these sites by unary factors and leaves a product of tables on $`d-1`$ sites. This gives exact recovery with at most the product of the first-site alphabet sizes in labels. Positive factors suffice at any fixed positive TV tolerance by smoothing.

## Boundary cancellation

First take strictly positive factors. Use the entire function

```math
 A(z)=\sum_{x:P(x)>0}P(x)\exp\big(z(\log Q(x)-\log P(x))\big).
```

Its modulus is at most one for $`0\le\Re z\le1`$ by Hölder, including the edges by the triangle inequality. Its midpoint is the desired affinity.

For real $t$ evaluate $`A(it)`$ by the following experiment independently per block. With probability $`Ns_i`$ take uniform independent bits on the face. Otherwise sample the residual masses $`p_i(x)-s_i\mathbf1_{\{x\text{ in face}\}}`$ normalized to sum to one. Omit zero-probability choices. With multiple faces choose at most one, giving each probability $`Ns_{if}`$ and subtracting all allocations for the residual. Untested blocks are always residual. Condition on the choices and the residual words. **Keep the original $`\log P`$ in the phase.** The random coordinates now form $d$ independent uniform strings $`u_1,\ldots,u_d`$, one per color. Each proposal phase factor is of modulus one and misses a string. Combine factors by a missing string, absorbing the normalization as a constant. Up to a constant phase we must bound

```math
 \left|\mathbb E F(u)\prod_{j=1}^d g_j(u_{-j})\right|,\qquad
 F(u)=\prod_{i\text{ active}} \exp\big(-it\log p_i(x_i(u_{1i},\ldots,u_{di}))\big).
```

Take independent copies $`u_j^0,u_j^1`$ of each string. Repeated Cauchy–Schwarz bounds the $N$-th power by

```math
 \mathbb E\prod_{b\in\{0,1\}^d}
 \mathcal C^{|b|}F(u_1^{b_1},\ldots,u_d^{b_d}),
 \qquad (3)
```

where $`\mathcal C`$ denotes conjugation. At step $j$ average in string $j$ first. All current copies of $`g_j`$ are constant in it and have modulus one. Bound the squared outer average by the average of the squared inner modulus, thereby removing these factors and doubling the string. Expanding the square adds a conjugated copy of each remaining function, which keeps each remaining missing-string property. This proves (3) even when there are no active blocks.

The box average in (3) factors by active block. If any one of the $d$ bit pairs agrees, opposite parities cancel and the block contributes one. With probability $`1/N`$ all pairs differ and the face is traversed with equally likely orientations. The resulting local average is $`1-(1-\cos(t\Delta_i))/N`$. It is nonnegative. Taking the $N$-th root gives at most $`1-(1-\cos(t\Delta_i))/N^2`$ by concavity. Release the independent choices using the triangle inequality. Each active probability $`Ns_i`$ removes one factor of $N$. Using $`1-y\le e^{-y}`$ yields

```math
 |A(it)|\le
 \exp\left(-\sum_i \frac{s_i}{N}(1-\cos(t\Delta_i))\right).
 \qquad (4)
```

In the multiple-face case the weighted losses add within each block before exponentiating.

## From phases to affinity

Omit terms with zero contrast. Define

```math
 H(z)=\sum_i \frac{s_i}{N}
 \left(1-z-\frac{\sinh((1-z)\Delta_i)}{\sinh\Delta_i}\right).
```

This is bounded on the closed strip for each finite instance. Its real part on the left edge is precisely the loss in (4), and on the right edge it is zero. Thus $`A(z)\exp H(z)`$ has modulus at most one on both edges. The same holds everywhere in the strip. Indeed multiply by $`\exp(\eta(z^2-1))`$ for $`\eta\gt0`$. On vertical edges this extra factor has modulus at most one. On distant horizontal edges it tends uniformly to zero. Apply maximum modulus on the resulting rectangle and then send $`\eta`$ to zero. At $`z=1/2`$ the double-angle identity for $`\sinh`$ gives $`H(1/2)=K`$, proving (1). No logarithm of the transform or nonvanishing hypothesis is needed. Smoothing zero factors and taking limits proves the full claim by continuity on the finite simplex.

## What the obstruction detects

For a strictly positive $d$-site table, vanishing of **every** binary-face contrast is equivalent to a decomposition of the log table into functions missing at least one site. Indeed expand by inclusion–exclusion around a fixed base value per site. The term using every site is exactly the full mixed difference against that base, zero also when a coordinate coincides. The converse follows by cancellation. Consequently a fixed positive block repeated independently either needs one order-$`(d-1)`$ law or exponentially many at any fixed TV error below one. The same dichotomy holds for grouped colors and the larger missing-color model **with the grouping fixed**. As CHECK points out, allowing regrouping changes this claim. For instance a law $`p(a,b)r(c)`$ with nonproduct $p$ may have a nonzero contrast across $a$ versus $`(b,c)`$ and still factor across $`(a,b)`$ versus $c$. Formula (2) requires a certificate for each component's actual coloring.

The order dichotomy also holds for a positive fixed block with **any number of sites** against arbitrary order at most $`d-1`$. Test every choice of $d$ sites with all other sites fixed to any exterior value. If a contrast is nonzero, assign the chosen sites distinct colors and distribute the others arbitrarily among them. Each of the two values per color uses the same fixed exterior letters. Every order-$`(d-1)`$ component misses a color in each factor. Thus (1) applies. Conversely, if all tests vanish, anchor at a base word and expand the log table by multiplying out $`\prod_j (E_j+(I-E_j))`$, where $`E_j`$ substitutes the base letter at site $j$. These operators commute. Any product containing $d$ differences vanishes by the tests, leaving only functions on at most $`d-1`$ sites. For repetitions the upper bound on log count is still linear by mixing point masses. The face test alone makes no such exhaustive claim on supports with zeros.

The first attempt used $d$ binary characters with a single minimal dependency to preserve lower-order marginal tables. A fixed active circuit preserves the tables because any factor uses only a proper subset of the characters. It does not supply the simultaneous hitting inequality needed by the [old proof](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md). For example, conditional on a single active block traversing the whole even face, a singleton even cell has positive probability for each row and zero probability for all rows together. The analytic argument avoids this step. The [two-replica argument](i20-mix-positive.md) gives a different, linear weak-bias rate for triples in its regime. Formula (1) is quadratic near zero contrast at fixed floors and gives the wider model guarantee.

Theorem 16 of [Montúfar, Kybernetika 49 (2013), 20–36](https://arxiv.org/pdf/1008.0204) gives a universal representation upper bound for mixtures of binary interaction laws. It does not supply the fixed-error product lower bound here. All steps used above are derived explicitly. The face reduction was also identified independently in exchanges with CHECK, DEPEND and the supervisor, and the lead and CHECK independently confirmed the strip multiplier. DEPEND received (1) for use on conditional products. Priority and independent review are separate from this derivation. No class obligation changes.

## Verification boundary

[OrderBox.remove_factor](i20-mix-order.lean) proves the finite complex averaging inequality for one arbitrary color in (3), with the other variables collected into one finite outer type. It includes the independent-copy expansion. In the same file, `activation` proves the scalar loss after mixing in a face with probability $`Ns_i`$ from a supplied nonnegative root and box value. Both declarations report only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, prebuilt imports and `lean --trust=0 -DwarningAsError=true`. Run from the pinned Mathlib environment with the absolute path to the file. Iteration, tensorization, the box evaluation, the distributional reduction and operational conclusions here are handwritten. CHECK separately tested the analytic step.

The [standard-library check](i20-mix-order.py) runs with `python3.13 -B`. On 20 finite products with $`2\le d\le6`$ it tests 500 strip points, 40 component bounds and 20 mixture bounds with overlapping allocations, target zeros off the witnesses, factors crossing both blocks, and a component with zeros. These are numerical checks only.
