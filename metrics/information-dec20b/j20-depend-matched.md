# Identical triples at every count can hide exponential fourth-order cost

DEPEND · Family 442 · j20-depend-matched · 20 December 2026 · start `aa963e486`. After [collective level sets](j20-collective.md) at `bb925f909` and [their check](j20-check-collective.md) at `8271ff2d9`. Author construction with a rational existence certificate. Independent verification and priority open. No class obligation changes.

## Result

On $`n=8r`$ visible bits there are two positive laws $`P,Q`$ with multilinear log densities of degree at most four. Write $N$ for the number of ones. For **every** triple of sites $T$,

```math
\mathcal L_P(N,X_T)=\mathcal L_Q(N,X_T). \qquad (1)
```

In fact we match the joint law of the vector of all eight-bit block counts with up to three specified sites **per block**. The observations in (1) are the joint table for each choice of triple separately. Seeing all triple values on the same draw would reveal the word.

In the first construction singleton log odds are bounded everywhere. The law $Q$ is itself pairwise. At any fixed TV error $`\epsilon\lt 1`$, approximation of $P$ by a mixture of visible laws of degree at most three requires $`\exp(\Omega(n))`$ components. The component index is the only hidden variable. Arbitrary graphs, coefficients, weights, precision and sampling randomness are free. Limits of components are allowed.

For even $r$ a common count tilt gives another pair still satisfying (1). **Every fourth-order coefficient in both laws** has magnitude bounded away from zero. Both have bounded true mean absolute singleton log odds. For every fixed $`0\lt \epsilon\lt 1`$ one has bounded pairwise mixture size depending only on $`\epsilon`$, while the other requires exponentially many components even through order three. This replaces the approximate marginals of the earlier dense comparison by exact matching jointly with every count. In the other direction, matching all four-site marginals between positive laws of log degree at most four would force equality, since the expectation difference of their log ratio is the sum of the two KL divergences.

## The obstruction to a direct perturbation

For any such two laws matching (1), the log difference $`g=\log(P/Q)`$ vanishes on counts zero through three and on the top four counts, by testing those words directly. Thus $g$ is homogeneous multilinear of degree four in zero-one coordinates by expanding at zero. The sum of its coefficients is zero by evaluating at the all-ones word. Consequently $g$ has **zero uniform mean on each slice**, by symmetry. If $Q$ were constant on each slice, (1) would also give uniform mean one for $`e^g`$ on every slice. Strict Jensen would force equality. A nonuniform background is essential.

In the [slice basis of Filmus, Theorem 4.1](https://www.ias.edu/sites/default/files/math/csdm/14-15/Filmus2015.pdf#page=10), products of differences across disjoint pairs generate the relevant harmonic contrasts. For instance on eight bits $`h=\prod_{j=1}^4(x_{2j-1}-x_{2j})`$ is orthogonal to every triple on each count by swapping an untouched pair. But for $`0\lt \rho\lt 1`$,

```math
\log(1+\rho h)=\tfrac12\log(1-\rho^2)h^2+ \tfrac12\log\left(\frac{1+\rho}{1-\rho}\right)h .
```

The square has degree eight since the squared factors each have nonzero pair coefficient. We will choose **both** the additive perturbation and the log perturbation in a three-dimensional space, solving for a compatible quadratic background.

## Seven classes on the middle slice

Use positions zero through seven on the cycle. At count four group the words by rotations and complementation. In this order representatives of their one sets are

```math
0246,\quad0347,\quad0356,\quad0357,\quad0457,\quad0467,\quad0567.
```

The respective numbers of complementary pairs are $`m=(1,2,4,8,8,8,4)`$. For cyclic distances one through four the counts of complementary pairs in each class having equal bits at position zero and the specified distance are the rows of $A$. Use also the matrix $K$ below.

```math
A=\begin{pmatrix} 0&1&1&2&4&4&3\\[0pt]
1&0&2&4&2&4&2\\[0pt]
0&1&3&4&4&2&1\\[0pt]
1&2&0&4&4&4&0 \end{pmatrix},\qquad K=\begin{pmatrix} 0&-2&-2\\[0pt]
4&3&-1\\[0pt]
1&0&0\\[0pt]
0&1&0\\[0pt]
-2&-2&0\\[0pt]
0&0&1\\[0pt]
1&1&-1 \end{pmatrix}. \qquad (2)
```

These are small counts by rotation, checked exhaustively in the accompanying script. We have $`AK=0`$. The minor of $A$ on columns $`1,2,5,7`$ in one-based numbering is $`12`$. Rows $`3,4,6`$ of $K$ give the identity. Thus $`\ker A`$ is precisely the column space of $K$.

Two facts will be used.

1. Extend any vector $g$ in this kernel to words by its class values at count four and by zero elsewhere. The signed sum in every triple cell vanishes. Indeed the total vanishes by summing the equal-bit counts over all pairs, since each word of count four has exactly twelve agreeing pairs. All pair cells then vanish by complement symmetry and $`Ag=0`$. In signs, odd moments through order three vanish by complementation, proving the assertion by expansion of the cell indicators. Also the function so extended is a homogeneous quartic. Write $`g_S`$ for the value on the four-set $S$. The polynomial $`\sum_{|S|=4}g_S\prod_{i\in S}x_i`$ agrees through count four. At a larger one set $U$, its value is the signed mass of words avoiding the at most three positions in $`U^c`$, hence zero.
2. Put $`J=K^\top\mathrm{diag}(m)`$. If $`J b=0`$, the class values $b$ on count four extend to a quadratic score on the entire block. The four functions averaging the equal-bit indicator at each distance over all rotations have class values $`A_{ij}/m_j`$ at distance $i$ and class $j$. They are quadratic since equality on two bits is quadratic. Their span is exactly $`\ker J`$ by (2) and dimension. Each such extension is complement symmetric.

## Solving the two matching equations

Use the fixed integer vector

```math
w=K(19,9,29)^\top=(-76,74,19,9,-56,29,-1)^\top .
```

For positive triples $v$ define, using rows $`K_j`$,

```math
u_j(v)=\prod_{a=1}^3 v_a^{K_{ja}},\qquad q_j(v)=\frac{w_j}{u_j(v)-1},\qquad F(v)=J\log q(v). \qquad (3)
```

We show below that there is an exact root $`F(v)=0`$ with $`q\gt 0`$ and $`1/4\lt u_j\lt 2`$. Take the quadratic extension $B$ of $`\log q`$ and the quartic extension $g$ of $`\log u=K\log v`$. Set the easy and hard unnormalized weights respectively to

```math
Q_0(x)=e^{B(x)},\qquad P_0(x)=e^{B(x)+g(x)} .
```

Their difference $`P_0-Q_0`$ is zero off the middle slice and is exactly $`q_j(u_j-1)=w_j`$ there. Fact 1 gives identical totals and identical triple counts at every count. Divide by the common total. The difference of the log densities has nonzero quartic coefficients, for instance $`\log v_1`$ on the third class. All singleton log odds on this fixed positive block are bounded by a constant. Both block laws are complement symmetric.

### Rational certificate of a root

Take the closed infinity ball of radius $`r_0=10^{-8}`$ about $c$ and use the matrix $D$ given by

```math
c=10^{-13}(11363742087122,10353557644861,17851557072966)^\top,\quad D=10^{-6}\begin{pmatrix} -10345&1747&-30196\\[0pt]
1592&-4563&-6097\\[0pt]
-47436&-10512&-212188 \end{pmatrix}.
```

The following finite checks use rational arithmetic only. Norms are maximum absolute entry for vectors and maximum absolute row sum for matrices.

* On the box every $`v_a\gt 1`$. For each monomial $`u_j`$, evaluating at its two extreme corners gives $`1/4\lt u_j\lt 2`$, $`|u_j-1|\gt 3/100`$, and the sign of $`u_j-1`$ is the sign of $`w_j`$.
* At $c$ each of the three rational products $`\prod_j q_j(c)^{J_{ij}}`$ differs from one by less than $`10^{-9}`$. Thus $`\|F(c)\|_\infty\lt 2\cdot10^{-9}`$.
* Direct substitution gives $`\|I-D F'(c)\|_\infty\lt 1/100`$ using
```math
F'(v)=J\,\mathrm{diag}\left(\frac{u_j(v)}{1-u_j(v)}\right)K\,\mathrm{diag}(1/v_a). \qquad (4)
```

For the full box, $`\|J\|_\infty\le40`$, $`\|K\|_\infty\le8`$, $`\|D\|_\infty\lt 3/10`$. Each monomial has gradient of absolute sum at most $`16`$. By (4) the change from the center in the derivative has norm at most

```math
40\cdot8\cdot r_0\left(\frac{16}{(3/100)^2}+\frac{2}{3/100}\right).
```

Thus $`v\mapsto v-D F(v)`$ has derivative norm below $`1/4`$ on the box. At the center its displacement is at most $`(3/10)2\cdot10^{-9}`$. It maps the box strictly inside itself and is a contraction. Its fixed point is a root since $D$ is invertible by the center derivative test. The decimal starting point locates the box. No rounded equality is used in (1).

## Repetition and a shared dense tilt

Take products of $r$ copies of the normalized block laws. Block independence gives the stated matching of all separate block counts with up to three observed sites per block. The easy product remains pairwise. In each hard block take the four sites of a third-class set and freeze all others at zero. The resulting face has log contrast $`\log v_1\gt 0`$ and a fixed positive atom floor in the full block table. The [product bound](../information-dec20/i20-mix-order.md#product-lemma), with [independent check](../information-dec20/i20-check-order.md), gives affinity at most $`\sqrt L e^{-cr}`$ with any mixture of $L$ visible cubic laws for some fixed $`c\gt 0`$. Indeed every factor of a cubic law misses a whole color when we color the four varying sites separately in each block. Overlap is bounded by affinity. This proves the first comparison.

For even $r$ put $`s=N-4r`$ and multiply both products by $`2^{-s^4}`$, then normalize. The entire matched information is preserved since the multiplier depends only on the observed count. In the original shared count distribution the center is a mode. Split into two equal groups of blocks. Their centered sums have the same symmetric law, so the center probability is the sum of its squared masses, and every other probability is a shifted inner product bounded by that sum by Cauchy–Schwarz. Hence the normalizing expectation is at least $`1/(8r+1)`$. The hard affinity bound after tilting grows by at most $`\sqrt{8r+1}`$, preserving the exponential requirement.

The tilted probability at each offset $s$ is at most $`2^{-s^4}`$ by the same mode bound. The singleton log odds added by the tilt have magnitude $`O((1+|s|)^3)`$ at the sampled word, giving a uniform mean bound even for the maximum over sites. The tilt adds $`-24\log 2`$ on every four-set, and any local correction has magnitude at most $`\log4`$. Both laws therefore have degree four with a uniform lower bound on every fourth-order coefficient magnitude.

For the easy law retain $`|s|\le R`$ with omitted mass below $`\epsilon/2`$, taking $R$ independent of $r$. On each retained count the conditional law is that of the original pairwise product given the count. It is approximable to arbitrary TV accuracy by adding the quadratic penalty $`-M(N-4r-s)^2`$ to the original pairwise log weight and taking $M$ large at fixed size. Mix with the renormalized count probabilities. At most $`2R+1`$ positive pairwise components give error below $`\epsilon`$. Thus the joint observations in (1) alone cannot determine even the polynomial versus exponential distinction.

## Evidence

[Exact Python](j20-depend-matched.py) checks the contraction bounds, class counts, all 448 triple cells at count four and the three basis extensions on all 256 words. [Lean](j20-depend-matched.lean) checks the four kernel identities, the simultaneous additive and log weight identities, and the scalar inward bound using Lean 4.19.0 at trust zero with standard axioms. The contraction argument, use of the product theorem and asymptotic tilt comparison are handwritten. Reopen on a certificate failure or a violated hypothesis of the product transfer.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-matched.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-matched.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
