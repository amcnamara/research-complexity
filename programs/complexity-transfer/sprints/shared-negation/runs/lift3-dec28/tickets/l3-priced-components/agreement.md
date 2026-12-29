# What agreement on components buys at the full price

**PRODUCT · circuit · candidate.** Use [the adaptive bound (8)–(13)](adaptive.md). One can sign a linear-size part of the experiment even when its count has **different laws** on the two sides. It suffices to agree in mean, with a mild upper bound on large fluctuations. We also give a version for an input-dependent sequence of parts and the return to the physical host.

## A single batch

Use any bank of at most $P$ increasing signals with one $`O(P^4)`$ positive producer. They might include all ports on a chosen set of components, all membership flags of points in their local affine hulls, or any positive features tracking which contacts remain. Write $K$ for their sum. Let $`1\ll h=O(\ell)`$ and $`0\lt\rho\le1`$ with $`h\rho\to\infty`$. Suppose

* $`\mathbb E_\nu K-\mathbb E_\mu K\le\rho/32`$, and
* about some common integer $a$, each law has $`\mathbb E|K-a|^{2+\epsilon}=O(P^{1+\epsilon/2})`$ for a fixed $`\epsilon\gt0`$.

The first condition follows, for example, from equality in law of the local input on each component separately for signals depending only on one such component. There is no assumption of a common joint law. More generally the moment condition can be replaced by

```math
 \mathbb E(|K-a|-d)_+=o(\rho),\qquad
 \Pr(|K-a|\gt d)=o(\rho),\qquad
 d=\lfloor P/(5h)\rfloor . \qquad (14)
```

In (14) use both laws. The positive part means $`\max(x,0)`$ for the indicated difference. The stated moment bound gives the first estimate by division by $`d^{1+\epsilon}`$, of order $`O(h^{1+\epsilon}P^{-\epsilon/2})`$, and the second by another factor $`1/d`$. Bounded fourth moment at scale $`\sqrt P`$ already suffices.

After signing all these signals, suppose one can implement the remaining band trial from [the budget](adaptive.md#physical-budget), covering mass $`\rho`$ on the positive side and sound throughout the negative support. Or reverse those roles. **Then $`D\ge h\rho/34`$ eventually.** Thus such pairs cannot violate the mean criterion at that scale. The signed records can select the remaining components. No union bound on the number of different layouts is used.

For the proof allocate equal slots of length $`1/(2d+1)`$ to the counts $`a-d,\ldots,a+d`$. Assign zero length elsewhere. When the window extends beyond the possible range, use constant extra signals to make room, for instance $d$ ones and $d$ zeros when $`0\le a\le n`$, shifting the center by $d$. One may project $a$ into $`[0,n]`$ at the outset. Always count actual signs and gates by (11). On the window the midpoint is $`1/2+(K-a)/(2d+1)`$. Outside it the midpoint is zero or one. The error relative to this affine formula is at most $`(|K-a|-d)_+/(2d+1)`$. Thus

```math
 P d_m\le\frac{P}{2d+1}\big(\rho/32+o(\rho)\big)
            \le h\rho/8 .
```

On all but $`o(\rho)`$ of the covered side, $`\pi=1/(2d+1)\ge 2h/P`$. Apply (12), or its negative version. This proves the estimate. Directly reading each of $P$ agreeing signals at its individual price would charge $`Pt`$, potentially much larger than one on a putative violating pair. Here the extra cost on the **right** of the summed inequality is just $`Pt`$ in addition to $D$, absorbed by $`D\ge vt`$. It is not multiplied by $h$.

### One implication for the actual physical matrix

Choose raw columns to observe, subject to the preceding hypotheses. After signing them, contract the enabled observed columns and delete the disabled observed columns. Project the target and all unobserved columns as in [the component test](components.md). Recompute the components, with any greedy basis. A sufficient terminal condition on **one** side is as follows.

* On $`\rho`$ positive mass every component with a nonzero target has either nonbasis rank at most $`\lfloor\ell/32\rfloor`$ or at most $`C\ell`$ columns.
* Alternatively, on $`\rho`$ negative mass the target is outside the total projected span, or some failing component meets one of those two bounds.

Here $C$ is any fixed constant. For the first version decline if a required component fails both size checks. For the second ignore components failing both. When the target lies outside the span reject in either version. The first test is exact on all negative bands, the second on all positive bands. Use the [positive dynamic program](components.md#cost-of-changing-components) for low nonbasis rank and the [local score](adaptive.md#physical-budget) on small column sets, reducing the leading constant of $h$ if necessary. The tests may be clipped by the band guards. There is no condition on the number of irrelevant components. This removes the requirement of success for **all** erasures of a partition. It admits even a dense graph on observed positions. The hypothesis about the **actual** remaining components and the price of signing the observed part take its place.

Both signs of every observed raw column are actual outputs of (11) on the live branch. The sufficient condition can equally use another decomposition certified after the observation. For instance one may replace the remaining component predicate on the positive side by feasibility using only a selected subset of its columns, or on the negative side by feasibility after making selected columns universally available. These choices cost the computation of the subsets from the record and a repeated projection where appropriate. They remain one-sided for **all** masks. They need only find a successful restriction, or a failing relaxation respectively, on the required mass. This distinction is material for [the adverse arrays](universal.md#where-the-tests-lose-coverage).

## Sequential conditional means

There is a version for several adaptive batches of observations. At each history choose the next batch by the earlier signed replies and use an integer center $`a_i`$ predicted on that history. Allocate radii $`d_i\ge0`$ independent of the history and put $`Q_i=\prod_{j\le i}(2d_j+1)`$, $`Q_0=1`$. After the first count outside its assigned interval, the length is zero and all subsequent midpoint increments vanish. At a history that reached step $i$ with positive length, the length is $`1/Q_{i-1}`$. Writing $`K_i`$ for the batch count before constant padding, assume that under each law, conditional on each such record of positive probability,

```math
 \begin{aligned}
 |\mathbb E(K_i-a_i\mid\text{past})|
   +\mathbb E((|K_i-a_i|-d_i)_+\mid\text{past}) &\le e_i,\\[0pt]
 \Pr(|K_i-a_i|\gt d_i\mid\text{past})&\le f_i .
 \end{aligned}
```

Use the signed history to implement the center, the shifted endpoints and the next positive producer. Before the first exit, the conditional expectation of the midpoint increment has absolute value at most $`e_i/Q_i`$, by the same affine comparison. Hence

```math
 P d_m\le2P\sum_i e_i/Q_i,\qquad
 \Pr(\pi\lt 1/Q_{\rm last})\le\sum_i f_i .\qquad (15)
```

These are deterministic accounting bounds for the actual laws. A prediction that is exact on average **before** conditioning is insufficient for this step. The variation bound in [the midpoint calculation](adaptive.md#when-the-midpoint-is-free) is a separate option, including when there is no accurate conditional count mean. With $`Q_{\rm last}\le P/(2h)`$, $`\sum f_i\le\rho/4`$ and $`2P\sum e_i/Q_i\le h\rho/4`$, the same terminal mass as before gives $`D\ge h\rho/34`$.

For example take a fixed number of batches, each of length at most $`P^{\alpha_i}`$, $`0\lt\alpha_i\le1`$, with $`\sum\alpha_i\lt2`$. Allow arbitrary additional deterministic-count phases within the physical budget. A common integer conditional mean and conditional tails at distance $u$ at most $`2\exp(-c u^2/P^{\alpha_i})`$ suffice with $`d_i=\lceil A P^{\alpha_i/2}\sqrt\ell\rceil`$ for a large enough fixed $A$. The union probability is then $`O(P^{-5})`$, and multiplying that tail bound by the maximum batch size still suffices for (15). We have $`Q_{\rm last}=o(P/\ell)`$. Thus even after signing a first linear batch, it is possible to choose and sign, for instance, two later batches of sizes $`P^{1/2}`$ and $`P^{1/3}`$ as functions of the whole previous vectors. Integer conditional means in this example are an explicit assumption. For noninteger means one can instead translate the slots by using the impossible-count padding in the [centering rule](adaptive.md#when-the-midpoint-is-free), charging any arithmetic error to (15).

## Quantitative return and obstruction

The [hidden failure](../l3-mean-gap/hidden.md#the-laws) at `5bf60450c1c773a2e03d280c593bd7930de101fa` concentrates the actual price on the changing pieces. The [two arrays](universal.md) retain this effect with small true positive advantage even at any fixed higher exponent and beyond the earlier sound filters. Their grid is eligible for the single-batch theorem since every pair has fixed count one under both laws. On signing it, the direct restriction uses the small data predicates and the fixed-one or fixed-zero guards. Even without signing, the one-sided escape there applies. The earlier [rank-gap-one tests](../l3-local-orders/record.md) at `5c87e834860b77ca2c0d562d780947540e4290c3` do not give low-price laws here. A linear positive parity computation already has advantage one on those supports. The true price is required in each inference.

The missing statement is that **every** putative violation supplies a trial earning the required right side in (8) or (9), or is excluded by another positive test. The above controls rule out broad classes of agreements followed by a tractable projection. No argument guarantees the requisite large mass after conditioning for arbitrary laws. The full-cube obstruction in [the arrays](universal.md#quantifiers) does not concern all interval-dependent or one-sided terminals. Nor does it rule out more powerful adaptive selection from signed observations.

For clarity, if at every order all pairs satisfy $`D\ge W(1-t)`$ for $`1\ll W=O(\ell)`$, use the [reviewed all-laws implication](../l3-review-mean/review.md) at `d3a03ce53bd6691a4a8c20d8978f86806d342fd7` and [explicit cost](../l3-local-orders/orders.md#full-physical-return) at `5c87e834860b77ca2c0d562d780947540e4290c3`. Put $`u=\lfloor W/2\rfloor`$, $`N=\lceil32(P+1)(P+W)^2/(W-u)^2\rceil`$, $b$ the lesser of $u$ and the reviewed width, $`m=1+\lfloor P/b\rfloor`$, $`K=2^{\lceil\log_2 m\rceil}`$. A bound for the **one** decision after minimax, sampling, deterministic threshold lookup and the shared physical selector is

```math
 NP^5+N(N+1)+2N+P(P+1)+4(K-1)+m+O(P^{7/2})+2 .
```

It includes both reviewed outputs and $`F_-\lor(F_+\land G)`$. This is $`o(P^8)`$ at any diverging such $W$. It still fits with fixed prior positive deletions of total cost $`P^8/2`$, independent of the laws, wrapping before the final two gates. For law-dependent deletions a cost $`C'`$ is deducted from **each** $`P^5`$ test allowance. The bounds here leave $`P^5/2`$ for such deletions. A guarantee at width $W$ after normalization gives width $`\lfloor vW/(P+W)\rfloor`$ before normalization by [the inside-price argument](../l3-local-orders/removal.md#sequential-removal-and-the-two-gate-allowances) at `3323e7a5f4c44813460a99d81af6191a8234a2bd`. This loss is bounded. At positive-test degree $a$ the corresponding sufficient total degree is $`\max(a+3,6)`$ in the absence of other expensive filters. A subsequence guarantee transfers just there.

In particular for $`h=\Theta(\ell)`$, $`\rho=\Omega(1/\sqrt\ell)`$ would give $`\ell-L/2+O(1)`$ NOTs, $`\rho=\Omega(1)`$ would give $`\ell-L+O(1)`$ and $`\rho=\Omega(L/\ell)`$ would give $`\ell-\log_2 L+O(1)`$. The results here have **no unconditional unbounded improvement** at any fixed degree or on any subsequence. Neither lower target follows from a barrier for particular projection tests.
