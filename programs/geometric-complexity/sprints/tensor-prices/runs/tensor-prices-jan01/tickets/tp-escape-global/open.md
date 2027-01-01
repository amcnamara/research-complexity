# Full separation on an open set with no compulsory label

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author result in the [signed-grid interval model](../tp-escape-plane/limits.md#rules-and-statement). The [original uniform layer](pairs.md) has a polynomial collective cover. Here the separation persists with **arbitrary contamination of a fixed positive size at each dimension**, without requiring an exact count identity on the unknown input.

## Two costs on the same region

Let $`k=3r`$ and work at sufficiently large $r$. Set

```math
 l=\lceil20r^{2/3}\rceil,\qquad |H|=\lfloor 4(r-l)/3\rfloor,\qquad
 E=[k]\setminus H,\qquad N=|E|,\qquad p=l/N.
```

Fix the labels of $H$. The baseline law $P$ selects independent uniform subsets of sizes $`r-l`$ in $H$ and $l$ in $E$. Allow every law

```math
                  (1-\delta)P+\delta Q,\qquad
 0\le\delta\le k^{-3},\qquad Q\text{ any law on the masks}.           \qquad (1)
```

There is one fixed cover for all grid inputs in this region, meaning all encodings of nonzero required arrays admitting such a normalized law, and zero also passes. It uses $`O(k^8)`$ intervals and constant square bases except for one quadratic list. Every test admits every such input at zero allowance. Any nonnegative grid input passing all tests at zero allowance has nonnegative word losses. By contrast, **each nonzero input in the region** costs $`\exp(\Omega(r^{1/3}\log r))`$ under individual soundness, even through the allowed small tolerance.

At fixed dimension (1) contains an open subset of the law simplex and a relatively open set of pair readings by linear projection. One may take $Q$ strictly positive on every mask. The grid test concerns just the integer points. There are full-support examples on the grid, for instance take uniform $Q$ and $`\delta=k^{-3}`$ and clear denominators by $`k^3\binom{|H|}{r-l}\binom Nl\binom kr`$, well inside the given fields. The integers, and not any unspecified neighborhoods of the grid points, are the inputs.

## Collective tests

Use the normalizations of [the original pair tests](pairs.md). At a simultaneously feasible array of positive mass write $u$ for the normalized singleton readings and $Y$ for the pairs, with diagonal $u$. For a mandatory set $U$ write $`c=F_U`$, $`d_j=u_j-\sum_{i\in U}Y_{ij}`$ for $`j\notin U`$, and $`d_j^+=\max(0,d_j)`$. A constant-base test on optional set $D$ and cap $s$ imposes precisely

```math
                    c\ge0,\qquad \sum_{j\in D}d_j^+\le s c.           \qquad (2)
```

The two conditions are necessary by the scalar constraints. For sufficiency set the constant and singleton moments to $c$ and the positive demands on $D$, respectively, all other moments to zero, and restore the input mass. Here we use this direction only on (1), where the original scaled moment box holds. The zero input admits all tests directly.

**At most two high labels.** Use the full interval with cap $k$ and degree-two square bases as in [the profile proof](profile.md#what-one-additional-scalar-test-can-impose). The intended arrays lift via their actual mask moments. At any admitted array a negative word in mode $`(0,1)`$ must have singleton sum strictly below two. All other modes are automatically nonnegative. For every triple in $H$, impose singleton sum at least two via the empty mandatory set and the complementary cap $`r-2`$. This passes on (1) since each baseline high marginal $`\beta=(r-l)/|H|`$ is at least $`3/4`$. Hence at most two high labels occur in a possible violation.

For any mandatory pair from $H$ impose cap one with optional set $E$. At the baseline each demand is $`p(1-2\beta)\le-p/2`$ and at (1) it changes by at most $`3\delta`$. Thus it stays negative. At admitted arrays (2) suffices for all words selecting that pair and any data subset, since pair costs are nonnegative.

**Totals for the remaining tests.** Impose $`u(E)\le l+1`$ and $`u(E)\ge l-1`$ by (2) and its complement with empty mandatory set. For every mandatory singleton $i$ require $`c\ge0`$ and

```math
                  \sum_{j\in E}(u_j-Y_{ij})\ge(l-1)(1-u_i).           \qquad (3)
```

Use the optional set $`H\setminus\{i\}`$ and cap $`r-l+1`$. This gives (3) since all signed demands sum to $`r(1-u_i)`$ and the term at $i$ is zero. At (1) the baseline conditional expectation of the data count on missing $i$ is exactly $l$. For large $r$ the baseline miss probability exceeds $`1/8`$ for all labels. The added law can reduce the unnormalized surplus over $`l-1`$ by at most $`k\delta`$. Thus the tests pass, using nonnegativity of all genuine singleton-conditioned demands. The unconditional bounds are immediate too.

**Upper bounds on data demands.** Use $`U=\varnothing`$ and each $`U=\{i\}`$ with $`i\in H`$. Take $`d_0=\lfloor1/p\rfloor-1`$. For each six-set $`T\subseteq E`$, join it to every cyclic window of length $`d_0-6`$ in $`E\setminus T`$ and impose (2) at cap one. At the baseline the margin is $`c(1-d_0p)\ge cp`$, with $`c\gt1/8`$. On (1) the change in the summed inequality is at most $`(2k+1)\delta`$, so all these tests pass.

On any admitted input (3) or the unconditional lower total gives $`\sum_E d_j^+\ge(l-1)c`$. Averaging windows with $`\alpha=(d_0-6)/(N-6)`$ gives

```math
 \sum_{j\in T}d_j^+\le c\,\frac{1-\alpha(l-1)}{1-\alpha}
       \le c\,\frac{8l+d_0}{N-d_0}
       \le 8.1cp
```

eventually. Indeed $`d_0\ge1/p-2`$, $`d_0/N=O(1/l)`$ and $`d_0/l=o(1)`$. For any $`W\subseteq E`$ of size $`w\ge6`$, averaging over six-subsets yields

```math
                      \sum_{j\in W}d_j^+\le1.35cpw .                 \qquad (4)
```

For smaller sets use nonnegativity to pad to six. This works at $`c=0`$ too.

**Pair coefficients.** Use the same mandatory data pairs $`U=\{i,j\}`$ as in [the pair calculation](pairs.md#lower-bounds-on-every-pair). Write $`b=p(l-1)/(N-1)`$, $`F=1-2p+b`$, $`a=p-2b`$ for baseline quantities, and set

```math
           s=\lfloor l/2\rfloor,\qquad d=\lfloor sF/a\rfloor-1 .
```

For every cyclic window of length $d$ among the other data labels impose cap $s$. Here $`d/N\to1/2`$. At the baseline the surplus $`sF-da`$ is at least $a$, asymptotic to $p$. The change under (1) is at most $`3(s+d)\delta`$, so these tests pass too.

Write $`P_0=u_i+u_j`$, $`y=Y_{ij}`$ at an admitted point. Instead of the exact identity in the pair calculation, (3) and the upper total give

```math
 \begin{aligned}
 \sum_{h\in E\setminus\{i,j\}}(u_h-Y_{ih}-Y_{jh})
  &=\sum_{h\in E}(u_h-Y_{ih})+\sum_{h\in E}(u_h-Y_{jh})-u(E)+2y\\[0pt]
  &\ge(l-1)(2-P_0)-(l+1)+2y\\[0pt]
  &\ge l(1-P_0)-3+2y .
 \end{aligned}
```

Therefore on averaging the windows with $`x=d/(s(N-2))`$,

```math
        y\ge\frac{lx-1}{1-2x}(1-P_0)-\frac{3x}{1-2x}.               \qquad (5)
```

The unrounded $`x_*=F/(a(N-2))`$ differs by less than $`2/(s(N-2))`$. The same rounding identity gives $`(lx-1)/(1-2x)=(1+o(1))p^2`$ and $`x\sim1/l`$. Here $`P_0\le8.1p`$ by the empty-mandatory six-set tests. The additional error in (5) is at most $`6/l`$ eventually. This is why the data count was multiplied by a constant. We have $`lp^2=l^3/N^2\ge8000/9`$. It follows that every distinct data pair has $`y\ge0.96p^2`$ for large $r$.

**All signs.** For zero or one selected high label the mandatory loss $c$ satisfies $`0\le c\le1`$. With fewer than six data labels the bound $`8.1cp`$ suffices. Otherwise (4), (5) and $`t=pw`$ give

```math
       F_{U\cup W}\ge c\left(1-1.35t+0.48(t^2-pt)\right)
              \ge c(1-1.36t+0.48t^2)\ge0 .
```

The cases with two or more high labels were already settled. This proves collective soundness.

The six-set tests as listed use up to $`(1+|H|)N\binom N6=O(k^8)`$ intervals. All other systems are fewer, and the largest ordinary list has $`O(k^2)`$ monomials. No high-degree or nonuniform readout is required for this count.

## The same nonzero points are expensive locally

We spell out the constants to apply [the earlier integer completion](../tp-escape-plane/limits.md#a-dyadic-separating-form) at `66f3a57a3075df36c7b4fb34349ea95e4537115b`. Sample uniform $`\lfloor r^{1/3}\log r\rfloor`$-subsets of $E$. Either the interval count is $`\exp(\Omega(r^{1/3}\log r))`$ already, or as in the earlier proof an accepted interval has

```math
             U\subseteq E,\qquad |U|\le r^{1/3}/1000,\qquad
             |D\cap E|\ge 7N/8 .
```

Larger mandatory sets have exponentially small inclusion probability by the product of sampling fractions. With a smaller mandatory set and a smaller optional data set, the union has size at most $`15N/16`$ on $E$ eventually. Here $`N\ge5r/3`$.

The baseline mandatory mean is below $`1/16`$, and the second factorial moment is below $`1/256`$ for large $r$. Thus $`F_U\le1+1/512`$ there. Summing the demands on $`D\cap E`$ gives at least $`7l/8-l/16`$ at the baseline. Changing the law by (1) alters the loss and the summed demands by at most $`O(k^2\delta)=o(1)`$ in normalized units. On any nonzero required integer input the unscaled mass is at least $`1/\binom r2`$ by the contribution of one positive entry. Thus even using this weak mass bound, the allowed $`3\epsilon`$ at a leaf changes the summed inequality by at most $`2k\cdot3\binom r2/(8r(r-1)(k+1)^2)=o(1)`$. This forces $`s\ge l/2`$. When $`|U|\le1`$ the miss probability is still above $`3/4`$, and the same summed inequality and integrality force $`r-(k-|U|-|D|)\le s`$.

The only room estimate that changes in the [completion and monomial count](../tp-escape-plane/limits.md#a-forbidden-grid-point-for-every-small-surviving-list) is $`|D|\ge35r/24`$ in place of $`7r/4`$. It still exceeds $`5r/4`$, sufficient for the padded choices of $`a\le r/4`$ pairs and the fixed fillers. In the last probability estimate the ratio of optional size to maximal support size remains at least $`7/6`$, a constant greater than one. All small-support logarithmic estimates are unchanged. Thus the same sparse list lower bound holds on each nonzero input above. This lower argument uses the previous dyadic separating form and its published degree premise.

This comparison separates the two notions of soundness on a region that includes full-support arrays. One cover works throughout for the **fixed** choice of $H$. The number of choices of $H$ alone can be exponential, and laws outside the region still have to be covered. No unrestricted upper inference for $B$ or $V$ follows.
