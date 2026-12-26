# Sharp order of the reached transition count

**Update to the two ranges.** A one-sided certificate at the first differing guard removes the intermediate gap left by [the fixed-depth examples](depth.md#additional-nots-beyond-the-first-search). Use the [frozen test hypotheses](reached.md) for $`q\ge1`$, depth $`h\ge1`$, and $`2^q`$ polynomial. Define

```math
M=(\log_2 N)^{h-1},\qquad
B_h(N,q)=\sum_{i=1}^q\min(2^{i-1},M). \qquad (18)
```

Then $`R\le J=O(B_h(N,q))`$ with constants depending on the fixed depth and polynomial size bound. This order is attained for **every** $q$ by laws in this guard model. Even in the presence of a pointwise advantage premise, one may obtain the same worst-case order by reducing any available advantage by a factor of two. This is a statement about the transition charge. It supplies no necessity theorem about all positive band simulations.

## Upper bound, level by level

In the arrival experiment of [equation (2)](reached.md#reached-transitions-only), let $`J_i`$ charge a change only when $i$ is the **first** differing bit. These disjoint charges sum to $J$. On a full chain the earlier answer prefix increases lexicographically, so each earlier prefix occupies an interval. Within that interval the next guard is increasing and can switch at most once. This gives $`J_i\le2^{i-1}`$, also on the shorter density interval.

The second bound is uniform in $i$. For a fixed draw and density $p$ let $`I_i(p)`$ sum, over pool positions $e$, the probability of first difference $i$ between the two settings of $e$, with other positions filled at bias $p$. As for the whole transcript, integrating the mean of $`I_i(p)`$ gives $`J_i`$. For any product restriction with retention $`\lambda`$ and fixed bits of the same bias,

```math
\mathbb E_\rho I_i(p\,;\,\rho)=\lambda I_i(p).
```

Indeed each position survives independently of the other completed bits, and the comparison at the same two completed words keeps the same first difference.

Stop [the depth reduction](influence.md#depth-reduction-and-sensitivity) **before** its final restriction. For $`h\ge2`$ this uses one constant retention and $`h-2`$ retentions of order $`1/\log V`$. For $`h=1`$ take no restriction. The resulting parameters are

```math
\begin{array}{c|c|c}
 & \lambda & \text{width }w\\[0pt]
h=1 & 1 & 1\\[0pt]
h\ge2 & \Theta((\log V)^{-(h-2)}) & O(\log V).
\end{array}
```

Except with joint probability at most $`2V^{-6}`$, every frozen test is a DNF or CNF of width at most $w$ on the live variables. For a gate with both descriptions fix one in advance. The final adaptive encoding is unnecessary for this argument. Only the single-test case of the switching estimate and the level union bounds are used.

**Charge a pair to one endpoint.** Take a successful restriction. For each unordered adjacent pair with first difference $i$, both words reach exactly the same test at level $i$. If it is a DNF, charge the endpoint with value one. If it is a CNF, charge the endpoint with value zero. At a fixed word $x$ **one** certificate of at most $w$ positions suffices for all incident pairs charged at this level. Use any satisfied term or falsified clause of the reached test. Every charged edge has to flip a position of that certificate, since the same test must change. If no charge arrives use the empty set. This works for signed residual formulas.

For product mass $`\mu`$ on the live cube, with $`1/8\le p\le1/4`$, the two endpoint masses together are at most eight times the mass of the charged word. Their sum is exactly the mass of the other bits used in $`I_i`$. Summing over all pairs gives

```math
I_i(p\,;\,\rho)\le 8\sum_x\mu(x)\,w=8w.
```

On failure use the number $L$ of pool positions. Since $`\lambda`$ is deterministic and all restriction stages are sampled even on failure, $`\lambda\mathbb E I_i(p)\le8w+2LV^{-6}`$, now averaging the original draws. Thus $`J_i=O(M)`$, including the depth-one case. Summing the smaller bound at each level proves the upper estimate for (18). The first-difference condition is essential for knowing the other endpoint uses the same test.

## Matching examples

Let $`q_0=\lfloor\log_2(M+1)\rfloor`$. For $`h\ge2`$,

```math
B_h(N,q)\asymp
\begin{cases}
2^q-1,& q\le q_0,\\[0pt]
(1+q-q_0)M,& q\gt q_0.
\end{cases} \qquad (19)
```

For $`q\le q_0`$ every term is uncapped, giving equality in the first line. Through $`q_0`$ the sum is $`2^{q_0}-1=\Theta(M)`$. Each further summand lies between $`M/2`$ and $M$.

For $`q\le q_0`$ use the [nested family](depth.md#one-ordered-family-in-a-single-draw) without a band hypothesis. Choose independent fair labels for all $`K+1`$ buckets and select by the positive bucket selectors following (17). At a given central edge take the nearest grid index $j$ as in [the comparison proof](depth.md#comparison-law-at-depth-h). The probability of changing test $`A_j`$ is $`\Theta(K/N)`$ by (16) and monotonicity. When $`A_j`$ changes, the two buckets differ, hence the probability of a drop conditional on them is $`1/4`$. This gives $`\Omega(K/N)`$ drop probability per central edge with mean $`1/2`$ on every word.

For $`q=q_0+r`$, $`r\ge1`$, use [the additional tests](depth.md#additional-nots-beyond-the-first-search). The fair distribution there has drop probability $`\Omega(rM/N)`$ at each central edge. For $`h=1`$ use parity of $q$ distinct uniformly sampled raw positions and a fair choice of polarity. Each position is selected with probability $`q/N`$, so the drop probability is $`q/(2N)`$, matching $`B_1(N,q)=q`$.

All these bounds hold for each central edge **before** restriction. Since the pool lies entirely in the promise and $`L=\Theta(N)`$, integration gives $`R=\Omega(B_h(N,q))`$ as well as the same order for the count of actual drops. Mixing any of the fair controls equally with any successful law within the same depth and count budgets preserves half the original advantage and half the drop bound. The [additive correction argument](calibration.md#which-repairs-this-limits) therefore forces oscillation $`\Omega(s B_h(N,q)/N)`$ across span $s$ for these laws under independent injective restrictions. Only the correction and transition statements have this full-range match.

## Verification

[Level.lean](Level.lean) checks inclusion in a single certificate and the weighted incidence inequality with arbitrary finite coordinates and word space. A direction has a permutation exchanging endpoints. The finite sum pays both endpoint masses, and the hypothesis on the other endpoint is the factor seven supplied by the bias range. Both printed axiom sets use only propext, Classical.choice and Quot.sound with the [same setup](reached.md#verification). [level.py](level.py) checks 64 two-test trees, 1,032 adjacent first differences, five product measures and 1,536 chain traversals. The transfer through restrictions, integration and asymptotic sharpness are hand proofs.
