# Keeping a positive form for a zero count

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** This strengthens the one-copy necessity in [the probe argument](probe.md) at `658cdd05704324de0ca5196ceff43f0242de809d` for nonnegative integer coefficients. The point of the extra matrices is to let a single count use labels from **many different copies**. The original obstruction for individual scalar tests would not justify such a step.

## Claim

Use a clean [probe array](probe.md#the-arrays) with [the graph](rank.md#an-interaction-graph-for-all-splits) at `4987c732cfa54e7ef1f02b5c4abd151c565078c3`. Do not mix in the uniform part in this lemma. Put $`t=\lfloor r^{1/7}\rfloor`$, $`\tau=2^{-50}`$ and write $F$ for its normalized loss. A count $`a=\sum_v d_v x_v`$ may use **any** nonnegative integer coefficients, in particular any subset. Call it accurate if

```math
    \sum_{v\in T_{ij}} d_v\equiv u_i u_j\pmod2
    \qquad\text{except on at most }e/65536\text{ edges}.
```

Take any finite list with no accurate count. For all sufficiently large $r$ there is one normalized linear reading $L$ through Boolean degree $`2t+2`$, positive on squares through base degree $`t+1`$, with $`L(F)\le-\tau`$. Moreover, for the vector $v$ of all squarefree monomials of degree through $t$, put

```math
      M=L(vv^\top),\quad A_a=L(a vv^\top),\quad
      G_a=L(g(a)vv^\top), \qquad g(j)=(j-1)(j-2)/2 .
```

There are symmetric matrices $`W_a`$, one for each count, making all four forms

```math
        W_a,\qquad M-W_a,\qquad G_a-W_a,\qquad A_a-(M-W_a)              \qquad (1)
```

positive semidefinite. On actual words one could use $`W_a=\mathbf1_{a=0}vv^\top`$. Here no consistency between different representations of entries of $`W_a`$ is needed. The reading $L$ itself must be common to the whole list.

Set unused labels identically off first. A reading on the active labels extends to the whole space by this substitution, pulling back all the forms in (1) along the same linear map on coefficients. Accuracy is unchanged. All supports below refer to active labels.

## What absence of a reading would imply

Consider the affine space of tuples of the full moment matrix on monomials through $`t+1`$, the matrices (1) and the scalar $`-L(F+\tau)`$ with $`L(1)=1`$. All $`W_a`$ are free symmetric matrices. If this space misses the product of positive cones, its distance to that product is positive. In fact on a sequence at distance tending to zero all moments are bounded. Each diagonal moment $z$ of the full matrix has the same value in the constant row by idempotence. Testing the coordinate and its difference from the constant bounds $z$ between $`-o(1)`$ and $`1+o(1)`$. The off-diagonal moments are bounded by approximate positivity on sums and differences. Every moment occurs. The first two matrices of (1) then bound every $`W_a`$ in the same way. Compactness in this fixed dimension would give a solution.

Strict separation yields a nonnegative linear combination of these tests, constant and strictly negative on the affine space. Indeed the separating functional is nonnegative on the cone, hence a sum of positive matrix pairings and a nonnegative scalar weight. Boundedness above on the affine space forces constancy. Factor its four matrix coefficients for each $a$ into Gram matrices of maps denoted by $`V_a,Q_a,P_a,H_a`$, respectively. Vanishing of the coefficient on $`W_a`$ gives

```math
                 V_a^\top V_a+H_a^\top H_a=P_a^\top P_a+Q_a^\top Q_a .  \qquad (2)
```

Write $`P_a(x)=P_a v(x)`$ and similarly for each map. Evaluating the identity on point readings gives

```math
 \begin{aligned}
    U(x)&=\|Z(x)\|^2+\sum_a U_a(x)=b(F(x)+\tau)+c,\quad b\ge0,\quad c\lt0,\\[0pt]
    U_a(x)&=\|Q_a(x)\|^2+g(a(x))\|P_a(x)\|^2+(a(x)-1)\|H_a(x)\|^2.      \qquad (3)
 \end{aligned}
```

Here $Z$ has degree through $`t+1`$. Every $`U_a`$ is nonnegative. At count zero it equals $`\|V_a\|^2`$ by (2). At positive counts all displayed terms are nonnegative. Thus $`b\gt0`$ and we can rescale to $`b=1`$. Testing at a clean tie gives $`c\ge-\tau`$. In particular $`U(0)\ge1`$ and $`U\le F+\tau`$.

The difficulty is that $`V_a`$ is the vector charged at zero, whereas the large-count estimate can only control $`P_a`$. We need a comparison that holds for many counts simultaneously.

## Large supports and variation

Use $`B=r/(65536 t^2)`$ for the threshold on the number of positive coefficients of a count. The total contribution of $Z$ and the small supports at the empty word is below $`1/32`$. To see this, pool all $r$ groups as in [the interpolation proof](probe.md#the-empty-word-needs-a-hit-term), leaving unused labels off. For each small support take the conditional vector means of $`V_a`$ on $j$ whole groups avoiding its support. For $Z$ take the unconditional means. These are polynomials of degree at most $`t+1`$. Use $`1,2,2048 i^2`$ through $`i=t+1`$. At each of these layers avoidance has probability at least $`1-2048(t+1)^2B/r\ge7/8`$. The sum of squared norms is bounded by $`8/7`$ times $`g(j)+\tau`$, since each term at count zero contributes its squared norm and the terms of (3) are nonnegative. Interpolation gives squared norm at zero below $`(8/7)/64`$. This is [termwise avoidance](local.md#removing-two-kinds-of-products) at `ebce4a91eb796188daf5aa7e129117a5fdd7c80d`.

From now on concatenate vectors only over large supports. Use two kinds of independent trials, each with success probability $p$.

* Use the [ordinary label trials and disjoint triggers](local.md#a-random-word-estimate) there for any list of disjoint probes.
* Separately, take just the $r$ group bits on the pooled cube. Each large support touches at least $`B/16`$ groups since every group has size at most 16.

Let $X$ denote the resulting word. In either case $`\mathbb E_p U(X)\le C(1+rp)^2`$ for an absolute constant $C$. For either trial scheme a large count dominates the number of successes in at least $`B/16`$ independent trials. On counts at least $`Bp/32`$ and $`Bp`$ sufficiently large, (3) charges at least a constant times $`B^2p^2\|P_a(X)\|^2`$.

Take $`D=4t`$ and $`p_D=1/(16D^2)`$. The squared vector norms after substitution have trial degree at most $D$. Since $`Bp_D/(D\log(8r/p_D))`$ tends to infinity, the [rare-event estimate and endpoint comparison](local.md#a-random-word-estimate) apply to each squared norm. At least half its expectation comes from the indicated large counts for $`p_D\le p\le1/2`$. Summing, then extending back to zero, gives

```math
          \max_{0\le p\le1/2}\mathbb E_p\|P(X)\|^2
                 =O(r^2/B^2)=O(t^4).                                   \qquad (4)
```

The polynomial $`\mathbb E_p\|P(X)-P(0)\|^2`$ has the same bound and vanishes at zero. By the rescaled Markov inequality its first and second derivatives at zero are $`O(t^6)`$ and $`O(t^8)`$. Thus over all the [local probes](probe.md#local-tests-force-2) the sum of squared changes from zero is $`O(t^6)=o(r)`$, by the disjoint families in [the trigger argument](local.md#a-single-large-factor-must-pass-most-tests). On the pooled cube write $`x_i`$ for selecting just group $i$ and $`x_{ij}`$ for selecting just $`i,j`$. The squared changes at singles sum to $`O(t^6)`$ and at unordered pairs to $`O(t^8+rt^6)=o(r^2)`$. Indeed the coefficient of $`p^2`$ is the sum at pairs minus $`r-1`$ times the sum at singles.

## A test for missing whole groups

By (2) there are contractions $`C_a,E_a`$ such that $`V_a(x)=C_aP_a(x)+E_aQ_a(x)`$. The map from the stacked pair to $`V_a`$ is well-defined and contractive on its image by (2), and can be extended by zero on the orthogonal complement. Set

```math
        w_a=V_a(0),\qquad v_a=C_aP_a(0),\qquad
        I_a=\{i:a(x_i)\gt0\},\qquad s_a=|I_a|.
```

At each pooled single or pair $x$, the vector $`V(x)`$ agrees with the vector of $`\mathbf1_{a(x)\gt0}v_a`$ up to a squared error bounded by

```math
          2\tau+2\|P(x)-P(0)\|^2.                                      \qquad (5)
```

For a zero count use $`U_a=\|V_a\|^2`$. For a positive count use $`U_a\ge\|Q_a\|^2`$ and the contractions. These words are clean ties.

On the pooled cube write $`X^{i=b}`$ for the random word with group $i$ forced to $b$. Consider the vector polynomials

```math
            D_i(p)=\mathbb E_p[V(X^{i=1})-V(X^{i=0})].
```

Here the subscript $i$ indexes groups. Projection onto the independent centered group bits gives

```math
     p(1-p)\sum_i\|D_i(p)\|^2\le\mathbb E_p\|V(X)\|^2
                      \le \mathbb E_p[U(X)+\|P(X)\|^2].
```

The projection coefficient on a normalized bit is $`\sqrt{p(1-p)}D_i(p)`$ by conditioning. The second inequality uses (2) at positive counts and the exact charge at zero counts. Thus on $`[p_D,1/2]`$ the sum of squared norms on the left after dividing by $`p(1-p)`$ is $`O(r^2+t^6)=O(r^2)`$. The same bound holds down to zero by the endpoint comparison. Applying Markov to any unit projection of the stacked vector of the $`D_i`$ gives

```math
        \sum_i \left\|\sum_{j\ne i}\left[V(x_{ij})-V(x_i)-V(x_j)+V(0)\right]\right\|^2
                 =\sum_i\|D_i'(0)\|^2=O(t^4r^2)=o(r^3).                 \qquad (6)
```

The equality follows by taking one further success among the other bits. This controls the **row sums** of mixed differences even though a crude sum of individual squared changes would be too large.

Replace each single and pair value in (6) by the approximation in (5), retaining $`V(0)`$. In component $a$ the new summand for $`i,j`$ is $`w_a-\mathbf1_{i,j\in I_a}v_a`$, since a count on the union is positive exactly when at least one of the two counts is positive. Therefore

```math
 \sum_{i,a}\|(r-1)w_a-\mathbf1_{i\in I_a}(s_a-1)v_a\|^2
                       \le(36\tau+o(1))r^3 .                            \qquad (7)
```

Indeed the squared norm of a row sum of errors is at most $`3(r-1)`$ times the sum of the three squared errors over its ordered pairs. Each of the three lists costs $`(2\tau+o(1))r^2`$ by (4) and (5). Combining with (6) costs another factor two. In particular

```math
 \begin{aligned}
 \sum_a(1-s_a/r)\|w_a\|^2 &\le36\tau+o(1),\\[0pt]
 \sum_{s_a\ge r/2}\|w_a-[(s_a-1)/(r-1)]v_a\|^2 &\le72\tau+o(1).
 \end{aligned}                                                         \qquad (8)
```

## From missing groups to record parities

Discard the supports with $`s_a\lt r/2`$. Their origin weight is at most $`72\tau+o(1)`$ by (8). The remaining weight is at least $`1/2`$ by (3) and the small-support estimate. Call an edge bad for a count if some local probe there takes a value outside $`\{1,2\}`$.

* If one of the thirteen groups of the edge is missed, charge the edge to a missing group. Each group is used by at most 64 edges. By (8) these failures cost at most $`64r(36\tau+o(1))`$ summed with origin weights.
* Otherwise a failure has a probe of count at least three. It charges $`\|P_a(x)\|^2`$ in (3). Summing over these failures, the cost in $`\|P_a(0)\|^2`$ is at most $`2e\,2^{20}\tau+o(r)`$ by the trigger estimate following (4). For each edge each count is charged just once. To pass to $`\|w_a\|^2`$ double this bound and add $`2e(72\tau+o(1))`$ by (8) and contractivity.

Since $`r/e\le50000`$ eventually, the total weighted failures divided by $e$ are bounded by

```math
        (64\cdot50000\cdot36+4\cdot2^{20}+144)\tau+o(1)\lt1/131072 .
```

Some remaining count is bad on fewer than $`e/65536`$ edges. On each good edge the [local label argument](probe.md#local-tests-force-2) forces its parity to be correct. This contradicts the list hypothesis and proves the claim. The proof is uniform over all finite list sizes and coefficient magnitudes.

## Checks

[Cross.lean](Cross.lean) verifies the scalar identity underlying (7) and, more substantially, the composition of all four positive forms in (1) used [on repeated copies](copies.md). [The exact check](cross.py) tests the biased first-difference projections, the endpoint expansion in (6) and the single and double group table for every touched pattern on four through eight groups. See [the verification limits](copies.md#verification-and-comparisons). The separating argument, derivative estimates and error aggregation are hand proofs.
