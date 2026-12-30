# A dimension charge from a small set of tied columns

Use [scores (1) and columns (2)](variation.md). This result charges a physical lift of the positive term, with an **arbitrary** negative polytope $Q$. It also has a version for common nonnegative factors. A single matrix arbitrarily close to the all-ones matrix suffices.

## Two interleavings

Write $m=p+q$. Mark $h$ labels in each payload part, with $1\le h\lt\min(p,q)$. At each selector use the following orders, always paying the later endpoint.

* Interleave the $p-h$ ordinary left labels with the $h$ right markers.
* Then interleave the $q-h$ ordinary right labels with the $h$ left markers.

Keep the markers in a fixed order in each phase. Choose a gap for each ordinary label independently and use label order within gaps. Let $A$ index a tuple of these orders, one per selector. There are $`N=(h+1)^{t(m-2h)}`$ tuples. At each marker require distinct subset sums of weights from the opposite ordinary labels of its own phase. This holds on a dense open subset of every open box of positive weights. It even holds for

```math
 X_{aj}=1+\eta(2^{-a}+2^{-j}),\qquad 0\lt\eta\le1,\quad a,j\ge1.
```

At one marker, unequal cardinalities are separated since the varying binary fractions sum to less than one and the common base is at least one. Equal cardinalities are separated by finite binary expansion. Perturbing just the $h(m-2h)$ marker to ordinary edges in the respective phases also suffices.

For each $A$ take any one maximizing $z_A\in Q$ at its price. For each selector $i$ and each marker $v$ take **two** columns with translation $z_A$, with selector $i$ alone active and prefixes just before and through $v$. In a lift with $r$ inequalities projecting by $\pi$ to an outer set containing the sum with exact tested supports, take a feasible preimage of each column point, fixed throughout. This includes lifts of the sum itself. Write $`l^A_{iv}`$ for the second preimage minus the first. Use the linear part of $\pi$ on differences. Let $L$ be the span of these differences over all $A,i,v$ and $a_0=\dim(L\cap\ker\pi)$.

**Dimension bound.** For every such choice,

```math
 (h+1)^{t(m-2h)}
 \le \sum_{k=0}^{\dim L-2th}\binom rk
 \le \sum_{k=0}^{a_0+h(m-2h)}\binom rk .                           \qquad (12)
```

Equations are free. Auxiliary directions outside this particular span receive no charge. No uniformity, precision or bounded-fiber assumption is used.

## Proof

For fixed $A$ the $2th$ projected differences are independent, as seen on the selector to marker coordinates. For fixed $(i,v)$ the only coordinates varying with $A$ are the products of $v$ with ordinary labels of its own phase. The union of these coordinates has size $h(m-2h)$, **without** a factor $t$. Thus $\dim\pi L\le2th+h(m-2h)$.

Choose any optimal dual multipliers for price $A$. The lift inequality normals with positive multipliers annihilate the $2th$ differences for $A$, since all the corresponding columns are optimal. Equations annihilate $L$. On restriction to $L$, choose a basis among the positive-multiplier normals. Record just their indices. At most $\dim L-2th$ indices are needed.

The record identifies $A$. Indeed, take any $B\ne A$ and a selector and marker for which the set of preceding ordinary labels in that phase changes. At price $A$, the change of slack on the two **fixed** columns from $B$ equals

```math
 \sum_{u\ \mathrm{before}\ v\ \mathrm{in}\ A_i} X_{uv}
 -\sum_{u\ \mathrm{before}\ v\ \mathrm{in}\ B_i} X_{uv},               \qquad (13)
```

using unordered edge weights with nonedges zero. The earlier phase cancels and the remaining difference is nonzero by the subset condition. The deficit of $z_B$ cancels exactly, regardless of its size. Hence some recorded normal at $A$ does not annihilate $`l^B_{iv}`$, whereas every normal recorded at $B$ does. This proves the first inequality by counting records. Rank-nullity gives the second.

For a common factorization of (2), let $L$ instead be the span of the corresponding differences of column factors. Restrict the coordinate forms in the support of the row at $A$ to $L$. These annihilate all its own differences by nonnegativity and detect another tuple by (13). The $2th$ differences for fixed $A$ are still independent. Evaluate them on the difference of two row factors whose orders differ by moving one ordinary label across just one marker at one selector, leaving the other marker comparisons unchanged. This tests just the desired coordinate with a nonzero weight. Such **test rows** can be chosen independently of $A$. Thus the first inequality holds for factors too.

## Size and limits

Let $t=n/2+O(1)$, $p,q=\Theta(n)$ and $h=\lfloor n/\log n\rfloor$. Then $\dim\pi L=o(D)$ while $\log N=(1/4-o(1))n^2\log n$. The consequences include

* $a_0\ge(1/4-o(1))n^2$ whenever $r=O(n^3)$.
* $`r\ge n^{2+1/(4c)-o(1)}`$ whenever $a_0\le c n^2$ for fixed $c\gt0$.
* $a_0=\Omega(D\log D)$ whenever $r=O(D\log D)$. In particular $a_0=o(D\log D)$ forces $r=\omega(D\log D)$.

Indeed put $k=a_0+h(m-2h)$ and use $(\mathrm e r/k)^k$ for the binomial sum if $k\le r$, with the bound increasing in $k$ up to $r$. For the first two claims substitute any fixed upper coefficient of $n^2$ in $k$. For the third use $r\ge\log_2 N$ and $x\log(\mathrm e/x)\to0$ as $x\downarrow0$. The same argument works with $\dim L-2th$ in factor space. With **one** marker per part instead, $a_0=O(n)$ already forces $\log r=\Omega(n)$. Counting the same $N$ faces using all $D$ projected dimensions in place of $h(m-2h)$ would permit zero hidden dimensions at cubic cost.

A one-phase variant interleaves **all** $p$ left labels with $h\le q$ right markers and appends the remaining right labels. Replace $m-2h$ by $p$ and $2th$ by $th$ throughout (12). Now $`X_{aj}=1+\eta 2^{-a}`$ works. At balanced sizes this still forces order $D\log D$ dimensions in $L$ at counting width. [The histogram construction](histogram.md) attains that order for the full one-sided family with arbitrary fractional assignments. Thus requiring many independent directions in this small projected span alone is compatible with cheap aggregation.

At exactly uniform weights, exchange two ordinary labels across one marker, one in each direction. Every marker has the same preceding count and every value (13) vanishes. The words can still have different slacks, but the **changes** in slack no longer separate these orders. The [uniform counting lower bound](uniform.md) uses all winners and survives. This example isolates what distinct weights buy in (12). It does not give a small hidden dimension in the uniform case.
