# Keeping the full drop improves the bound by another double logarithm

In the [entropy argument](entropy.md) the tangent estimate keeps only the negative branch's contribution to the gap below the tangent. Keeping the whole gap proves the stronger general estimate

```math
|A|\le\lfloor w^{3/4}\rfloor,\qquad
|B|=O\left(w^{1/4}(1+\ln(1+\ln w))^2\right).
```

Use the same finite hypotheses, global distribution and notation $`k,D,J,b_i,r_i,I(F,G),m(F,G)`$ as there. Below we change the potential and its terminal condition, and use a higher threshold for frequent indices. The first message and common reader are constructed in exactly the same model.

## Full gain

In the dyadic average $f$ keep the smallest scale $`u=1/(64J)`$ and extend through the first scale at least $`D^4`$. There are still $`h=O(J)`$ scales. Write

```math
d_a(r)=f(r)-a f(r/a)
```

for $`0\lt a\le1/2`$, using $`d_0(0)=0`$ at the only zero-probability case needed. Each scale contributes to this average by

```math
\frac{lr}{l+r}-a\frac{l(r/a)}{l+r/a}
=\frac{r(1-a)}{(1+r/l)(1+al/r)} \qquad (r\gt0).
```

[Gain.lean](Gain.lean) verifies the identity and the lower bound on one selected scale. For $`D^{-2}\le a\le 1/2`$ and $`u\le r\le D^2`$ all scales in $`[r,r/a]`$ are present. At least $`\lfloor\log_2(1/a)\rfloor\ge\ln(1/a)/2`$ such scales occur by doubling. Each contributes at least $`r/8`$ before averaging. In particular

```math
d_a(r)\ge\frac{r\ln(1/a)}{16h}. \qquad (7)
```

Use the unchanged potential $`m(F,Z)+\sum_i w_i f(r_i)/b_i\le 2w`$ with this new $f$. Require the following for all $G$ with $`a=\nu(A_G)\le1/2`$.

```math
(1-a)m(F,G)+\sum_{i\in I(F,G)}w_i d_a(r_i)/b_i\le k H(a). \qquad (8)
```

Every charged index satisfies $`U_i\cap F\subseteq A_G`$. For $`a\gt0`$ its conditional arguments at a split are therefore exactly $`r_i/a`$ on the positive branch and zero on the other. For $a=0$ the original argument is zero. All uncharged terms have nonnegative expected drop by concavity. Thus violation of (8) again pays for the split entropy. The [leaf and covering proof](entropy.md#the-first-message) gives the required maximum first length, with a public law satisfying (8) for every class. The inequality still implies $`m(F,G)\le2kH(a)`$.

## The shorter public list

Take $`b_*=1/(500h)`$ in the [public sample argument](entropy.md#public-samples). The same estimate now uses $`O(kJ^2)`$ labels. The choice costing $`\lceil k/D\rceil`$ nonpublic suppliers and estimate (5) are unchanged. For the remaining question set $G$ the case $`a\le D^{-2}`$ still gives $`m(F,G)=O(k/D)`$.

Suppose $`a\gt D^{-2}`$. For $`u\le r_i\le D^2`$ and $`b_i\lt b_*`$, sum (7) and apply (8). The contribution of these terms to $`\sum_{i\in I(F,G)}w_i r_i`$ is at most

```math
\frac{16 h b_* k H(a)}{\ln(1/a)}
\le\frac{48}{500}ka,
```

since $`H(a)\le a(1+\ln(1/a))\le 3a\ln(1/a)`$. The [three other contributions](entropy.md#the-remaining-questions) are at most $`ka/16`$, $`3k/D^6`$ and $`2kD^2 e^{-D}`$. Their sum with the new bound is strictly below $ka$ for sufficiently large $w$, contradicting (1). This proves (6) again. The additional suppliers and greedy witnesses still use $`O(k)`$ bits by the [same union certificates](entropy.md#reporting-the-two-parts-together).

The gain uses the factor $`\ln(1/a)`$ twice in the comparison, once from the number of contributing scales and once in the entropy. They cancel. Two costs remain in this proof. Averaging over $h$ scales sets the threshold at order $`1/J`$ and decreasing the expected missed weight by a factor polynomial in $D$ costs another factor $J$. No necessity of those losses is asserted.
