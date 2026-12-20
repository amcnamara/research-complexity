# Positive-part simulation of a signed word table

RANK · `i20-rank-repair` · 20 December 2026 · start `f83582319` · [valid-law compiler](i20-rank-search.md) at `53665e3ee` · [local variation certificates](i20-rank-realization.md) at `f4ba612aa`

**Result.** Let $M$ be a rational signed table of words of length $`N\ge1`$, given by an initial column, a list of rational letter matrices per position and a final row, as in the valid-law compiler. Require only $`\sum_w M(w)=1`$. Set

```math
M_+(w)=\max\{M(w),0\},\quad
\mu=\sum_w\max\{-M(w),0\},\quad
V=\sum_w|M(w)|=1+2\mu .
```

Let $r$ be the maximum ordinary rank of the full prefix-versus-suffix tables. For fixed $r$ and rational $`0\lt\varepsilon\le1`$, one can deterministically construct a sequential stochastic generator of law $Q$ in polynomial bit time in the explicit input length and $`1/\varepsilon`$, with

```math
\mathrm{TV}\!\left(Q,\frac{M_+}{1+\mu}\right)\le\varepsilon,\qquad
\mu\le\frac12\sum_w|M(w)-Q(w)|\le\mu+\varepsilon .
```

The generator needs $`O_r((N/\varepsilon)^{(r-1)/2})`$ persistent labels. This includes the sign information. Fresh randomness is local. There is no readback of history, free shared seed, whole-word rejection or uncharged persistent workspace. Position and horizon may determine the kernels. Adding a position label for a homogeneous implementation costs at most a factor $`N+1`$. The result does not need a bound or prior estimate on $`\mu`$. Even if some prefixes have exactly zero signed mass, their positive leaves need not be lost.

If $M$ approximates an unknown probability law $P$ to half absolute error $`\beta`$, then $`\mu\le\beta`$ and $`\mathrm{TV}(P,Q)\le 2\beta+\varepsilon`$. If validity is known, the [parent](i20-rank-search.md) saves half a power in the label count for ranks at least two.

## Representation and the absolute suffix norm

Use ordinary minimal row coordinates. At cut $t$ let $`X_t`$ be the span of the suffix tables obtained by fixing a prefix, in real coordinates of dimension $`b_t\le r`$. Write $`T_{t,a}:X_t\to X_{t+1}`$ for restriction to suffixes beginning in $a$, with that letter then deleted. The initial and final spaces are scalar, with initial coordinate one and final coordinate the word weight.

One can compute these coordinates without listing the words. Retain a basis of actual suffix tests in the original representation as in [the backward step](i20-rank-search.md#backward-linear-algebra-only). Starting with the original initial column, apply all letters to the current basis of actual prefix columns. Select children independent when evaluated on the next suffix tests and choose matching independent tests. The resulting square minor identifies coordinates on the observable span. All discarded relations persist on extension because of suffix restriction. This argument includes signed and zero-mass rows. Use total mass as initial test and the terminal row as final test.

Define $`h_t(x)`$ to be the absolute sum of the full suffix row represented by $x$. This is a norm because we have removed unobservable directions. It obeys

```math
h_N(x)=|x|,\qquad h_t(x)=\sum_a h_{t+1}(T_{t,a}x),\qquad h_0(1)=V .
```

Dividing by the **signed** sum instead would be unsafe. A prefix with one continuation of weight $c$ and another of weight $`-c`$ has zero sum and absolute sum $`2c`$ for $`c\gt0`$.

## A finite support calculation

We need the following symmetric inner approximation, related to the [packing argument](i20-rank-realization-cost.md#convex-approximation-by-actual-representatives). Given a full-dimensional symmetric polytope $K$ in dimension $b$, a spanning list $`S\subseteq K`$, and a support maximizer oracle, choose a maximum absolute determinant basis from $S$. Suppose $K$ lies in $`[-q,q]^b`$ in those basis coordinates with $`q\ge1`$. For $`0\lt\delta\lt1`$ initialize $L$ to the hull of the basis and its negatives.

List the vertices $x$ of the polar $`L^\circ=\{x:x\cdot v\le1\text{ for all }v\in L\}`$ by intersecting $b$ independent tight constraints at a time. If $`\max_{v\in K}x\cdot v\gt1/(1-\delta)`$ for some such vertex, add a maximizer and its negative to $L$ and repeat. Otherwise convexity and polarity give

```math
(1-\delta)K\subseteq L\subseteq K.
```

The initial polar is the cube in dual basis coordinates, so every tested direction has Euclidean length at most $`\sqrt b`$ there. Each new maximizer after initialization therefore has gap more than $`\delta/\sqrt b`$ in its unit direction, over all earlier selections. Mark the maximizers on the sphere of radius $`2q\sqrt b`$ along their support directions. For two successive or nonsuccessive marks $`y,y'`$ from added maximizers with point difference $z$, the support inequalities give

```math
(y-y')\cdot z\gt\|z\|_2^2+q\delta .
```

Hence marks are separated by more than $`2\sqrt{q\delta}`$. Shell packing as in the parent bounds the total retained points including signs and the initial basis by

```math
W(b,q,\delta)=2b+4b(1+2\sqrt{bq/\delta})^{b-1}.
```

Only one mark per added opposite pair is needed. None of the computations require irrational sphere coordinates.

## Two approximations per position

Put $`\delta=\varepsilon/(4N)`$ and $`\lambda=(1-\delta)^2`$.

**First, approximate the dual bodies.** At the terminal cut take the list $`H_N=\{-1,1\}`$. Given $`H_{t+1}`$, form the body

```math
K=\sum_a T_{t,a}^{\mathsf T}\mathrm{conv}(H_{t+1})
```

as a Minkowski sum. A support maximizer is a sum of independent maximizers, so one never enumerates all choices. Use as $S$ the **union** of the individual transformed lists. Each such point belongs to $K$ since all other summands contain zero. The union spans because the next lists span and the only row with all restrictions zero is zero. In a maximum determinant basis from $S$ each member of $S$ has coordinates bounded by one, so $K$ lies in the cube with $q$ equal to the alphabet size at this step.

Let $`H_t`$ be the list obtained by the support calculation, and $`p_t`$ its support function. Then

```math
p_t(x)\le\sum_a p_{t+1}(T_{t,a}x)\le(1-\delta)^{-1}p_t(x).
```

In particular $`p_0(1)\le V`$. All rows in these lists are actual signed sums of suffix evaluations with coefficients in $`\{-1,0,1\}`$. Indeed an individual transformed row restricts to one disjoint first-letter block, and a maximizing sum uses each block once. This observation controls bit lengths.

**Second, obtain the labels.** Let $`R_t=\{x:p_t(x)\le1\}`$. Enumerate its vertices using the list $`H_t`$. Inner approximate $`R_t`$ by the same support calculation using its full vertex set as $S$. Now $`q=1`$ by maximum determinant, independently of the alphabet size. Denote the retained symmetric list by $`U_t`$ and its convex hull gauge by $`\gamma_t`$. Thus

```math
p_t\le\gamma_t\le(1-\delta)^{-1}p_t,\qquad
\sum_a\gamma_{t+1}(\lambda T_{t,a}x)\le\gamma_t(x).
```

The last inequality follows by applying the two bounds above in order. Initial and terminal intervals are kept exactly in this second step. The number of paid labels per cut is at most $`W(r,1,\delta)`$. For rank one only the two interval endpoints are needed.

## A stochastic path with a last sign

At label $`v_i\in U_t`$ use nonnegative transition weights $`k_t(i,a,j)`$ with

```math
\sum_j k_t(i,a,j)v'_j=\lambda T_{t,a}v_i,\qquad
\sum_{a,j}k_t(i,a,j)=1,
```

where $`v'_j\in U_{t+1}`$. For each letter the minimum required weight equals the gauge of the desired vector, zero if the vector vanishes. The sum is at most one. Put unused weight equally on a pair of opposite labels for one chosen letter. This preserves every mean. All these operations use rational convex combinations. One can solve for the gauge by the polar vertices and then use at most $`r+1`$ points for a convex decomposition by affine dependence elimination, as in [the parent bit analysis](i20-rank-search.md#bit-work-and-exact-null-tests).

Begin at the positive endpoint $`1/p_0(1)`$. At the terminal cut the label is a sign $`S=\pm1`$. Write $`R_\pm(w)`$ for the two joint probabilities of word and sign. Inducting on the subnormalized label mean after each word gives

```math
R_+(w)-R_-(w)=M(w)/G,\qquad G=p_0(1)/\lambda^N .
```

Taking absolute sums and using the dual bound and Bernoulli's inequality gives

```math
V\le G\le(1-\delta)^{-2N}V\le(1+\varepsilon)V .
```

For the last inequality use $`(1-\delta)^{2N}\ge1-\varepsilon/2\ge1/(1+\varepsilon)`$.

**Condition locally.** Set $`g_N(+)=1`$, $`g_N(-)=0`$, and $`g_t(i)=\sum_{a,j}k_t(i,a,j)g_{t+1}(j)`$. Output the kernels

```math
\widehat k_t(i,a,j)=k_t(i,a,j)\,\frac{g_{t+1}(j)}{g_t(i)}
\qquad(g_t(i)\gt0).
```

Use any stochastic row if $`g_t(i)=0`$. Such labels are never reached from the initial label whose positive-sign probability is $`(G+1)/(2G)`$, by summing the signed identity. Telescoping along paths proves that the visible law is $`Q(w)=2G R_+(w)/(G+1)`$. The transformation takes place before sampling, so no future feedback is required.

For every word $`Q(w)\ge 2M_+(w)/(G+1)`$. This same lower bound holds for $`M_+(w)/(1+\mu)`$, since $`V\le G`$. Hence the TV between these probability laws is at most

```math
1-\frac{V+1}{G+1}\le\varepsilon.
```

Also for any probability vector $P$,

```math
\frac12\sum_w|M(w)-P(w)|=\mu+1-\sum_w\min(M_+(w),P(w)).
```

The minimum possible error is $`\mu`$, attained by normalized positive part. Taking $`P=Q`$ and using the same overlap lower bound proves the stated additive guarantee. There is no factor of $N$ on the negative mass.

## Complexity and comparison

For fixed $r$, both list bounds are polynomial in $`N,1/\varepsilon`$ and the explicit alphabet sizes. Enumerating bases, polar vertices and convex decompositions uses subsets of fixed cardinality. Backward and forward coordinate reduction use polynomial bit time even if raw dimensions are larger. Original word products have polynomial bit lengths by clearing all original denominators once per layer, as in the parent. A signed sum over suffixes adds only a term logarithmic in the number of suffixes to these bit lengths with the common denominator. Evaluating such sums on the selected prefix columns and moving to the computed basis uses ratios of minors. Consequently the dual lists have polynomial bit length without repeatedly feeding computed polar vertices into the next dual list. The primal lists require only one additional polar calculation per cut. Local gauge and mixture calculations are again ratios of polynomial-bit minors. Finally, the positive-sign weights are sums of path products of rational transition entries. Clearing their denominators jointly at each layer gives a polynomial bit bound, even for near-null weights. No exponentially accurate approximation to a cancellation is requested from an oracle.

- [Habrard, Denis and Esposito, v2, pp. 7–8](https://arxiv.org/pdf/cs/0607085v2#page=7) discuss pruning prefixes with nonpositive continuation mass and normalizing to obtain a law of absolute error $`2\mu`$. This is already optimal for the signed-distance objective. Their prefix evaluations need not have a bounded number of finite labels, and the resulting law need not coincide with normalized positive part. For example the zero-mass prefix in the test below is pruned entirely. Our output also approximates the latter law in TV.
- [Fu, v1, Definition 3.6 and Theorem 3.8](https://arxiv.org/pdf/2609.24235v1#page=13) give a zonotope framework for variation evaluation. The backward sum of linear images has their containment stability, as in [the compatible-fit comparison](i20-rank-realization.md#compact-lists-of-linear-tests-instead). Here the input is one signed model. The second approximation, stochastic mean identities and conditioning produce executable kernels. The proof uses a direct support calculation to keep rational bit lengths explicit.
- The [valid-law compiler](i20-rank-search.md) only visits children of actual positive representatives. It attains a better label exponent by staying on an affine mass-one section. For signed tables that section can be unbounded in absolute suffix norm. Retaining both signs in a full-dimensional norm ball avoids this issue.

Priority and optimality of the label exponent are open. The result concerns finite horizons with a given sequence of rational operators, and does not provide an exact homogeneous positive-part model across horizons.

## Verification

[Exact Python](i20-rank-repair.py) imports the rational linear algebra of [the parent script](i20-rank-search.py). The first controls take a signed density on a uniform sign word of length $n$,

```math
1+(1-\tau)s_1+\kappa\sum_{j=2}^n 2^{1-j}s_j,\qquad
\kappa=1/8,\qquad 0\le\tau\lt\kappa/2^{n-1}.
```

The prefix $`s_1=-1`$ has signed mass $`\tau/2`$. Sign is negative exactly when both first signs are negative, so $`\mu=(\kappa/2-\tau)/4`$. The normalized positive mass of the first negative sign is $`(\kappa/2+\tau)/(4(1+\mu))`$. The runs check the local vector identities, normalization, initial sign probability, variation bounds and this positive prefix. At $`(n,\tau,\varepsilon)=(14,0,1/8)`$ the label bound observed is 60 with certified TV from positive part below $`0.03175`$. At $`(9,2^{-200},1/20)`$ it is 64 with TV below $`0.01270`$. A third input uses scalar letter weights $`2,-1`$ for 64 steps. Its absolute mass is $`3^{64}`$ and two labels suffice. No full table is enumerated.

[Lean](i20-rank-repair.lean) verifies the dominance, signed overlap identity and relative-to-additive conversion (`SignedCompiler.dominate`, `overlap` and `relative`). All three use `propext`, `Classical.choice` and `Quot.sound`. The geometry, compiler correctness and general bit estimates are handwritten, with independent review pending.

```sh
python3.13 -B metrics/information-dec20/i20-rank-repair.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-repair.lean)
```
