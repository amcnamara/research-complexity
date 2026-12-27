# A stronger gap from separated negative sets of bounded size

The [first refutation](transfer.md) already gives a power loss. Here the exponent improves to $`\sqrt 2-o(1)`$ in the joint price. Alternatively, choosing a split by the largest **difference** of log sizes gives a ratio of at least $`2^{n^{1/3-o(1)}}`$ between decision size and joint price. These splits may differ.

This argument uses [Sheshadri v2, Theorem 1, p. 5](https://arxiv.org/pdf/2608.07611v2#page=5). Unlike the earlier polynomial graphs with mutually exclusive labels, the random negative input below has genuinely independent **binary coordinates** up to the required order. We check this even after conditioning on a small common set. The polynomial graph refutation does not need this theorem.

## The family

All logs are binary. Let $r$ grow through integers, $`l=\lceil\log r\rceil`$. Choose a prime $`r l^{10}\le q\le 2r l^{10}`$ by Bertrand's postulate. Put

```math
 M=r^2 l^5,\qquad n=q M,\qquad
 B=\lceil 10r\log n\rceil,\qquad
 T=202 B+r,\qquad u=10T,\qquad d=u\lceil\log n\rceil.
```

There are $n$ raw labels. Each label $i$ represents one fixed affine equation $`a_i\cdot z=b_i`$ over $`\mathbb F_q`$ on $u$ field coordinates. Write $`Y_z`$ for the set of labels satisfied at $z$. We choose the equations once so that

1. every set of at most $T$ normal vectors $`a_i`$ is linearly independent,
2. $`|Y_z|\le 2M`$ for every $z$,
3. $`|Y_z\cap Y_w|\lt d`$ for all distinct $z,w$.

Take all normals and offsets independent uniform. For any fixed $T$ positions, a dependence has probability at most $`q^{T-u}`$ by a union bound on coefficient vectors. The total bound $`n^T q^{T-u}`$ tends to zero since $`n\le q^4`$ eventually. Independence for smaller sets follows by extension to $T$ positions.

For fixed $z$, the size has a binomial law of mean $M$. Its chance of exceeding $`2M`$ is at most $`(e/4)^M`$ by the exponential moment at base two. This remains negligible after multiplying by $`q^u`$, since $`u\log q=O(r l^2)`$. For fixed distinct $z,w$, one random equation agrees with both with probability $`q^{-2}`$. Its normal must first annihilate their nonzero difference and then the offset is prescribed. Thus the total failure bound for property 3 is at most

```math
 q^{2u}\binom nd q^{-2d}\le
 q^{2u}\left(\frac{e M}{q d}\right)^d=o(1).
```

Indeed $`d=\Theta(r l^2)`$ and $`M/(q d)=O(l^{-7})`$. Fix a choice satisfying all three conditions. Nonuniformity is used for this choice and for the final level selection.

Use the seed of [the general condition](transfer.md#a-general-condition-on-the-false-inputs),

```math
 F(x)=[|x|\ge d]\,[\forall z,\ x\nsubseteq Y_z].
```

It is increasing. It has polynomial ordinary circuit size by the standard rank criterion for affine consistency over a finite field. The two matrices use the selected rows, with or without the offsets. Absent rows can be zeroed. Rank has polynomial Boolean circuit size here since the dimensions and $q$ are polynomial in $n$. Hence every single-weight clip has polynomial positive size by the two-rail construction in [the first proof](transfer.md#a-concrete-unconditional-family). The only role of ordinary circuit size is to upper-bound the single-weight starting costs.

## The two tests

Let $X$ be a uniformly random $d$-set of labels. Let $Y$ be $`Y_z`$ for a uniform $z$ with the chosen family fixed. They obey

```math
 \Pr[F(X)=0]\le q^u(2M/n)^d=o(1),\qquad F(Y)=0 .
```

For $X$ use property 2 and a union bound. By property 1, $Y$ has $T$-wise independent inclusion bits of common marginal $`1/q`$. Indeed the map to any $T$ specified dot products is onto with equal fibers. Conditional on $`C\subseteq Y`$ for any fixed $`|C|\le r`$, the remaining bits are still $`202B`$-wise independent with the same marginal. This follows by looking at the joint product law on those bits and $C$.

Take $`\delta=2^{-B}`$ and $`\lambda=2^{15}q\log(8r/\delta)`$. For every law on sets $A$ outside $C$ of size at most $r$ satisfying

```math
 \Pr[E\subseteq A]\le\lambda^{-|E|}\quad\text{for all }E ,
```

the conditional probability that $Y$ contains none of the sets of positive mass is below $`\delta`$. This is exactly the cited hitting theorem with width $r$, independence parameter $B$, marginal $`1/q`$, and spread at least $`2^{14}q\log(8r/\delta)`$. The condition $`2^{-B}\le\delta\le1`$ holds with equality on the left. We use the theorem on the conditional law itself.

## Separating them costs more than two to the power of the width

Suppose a positive circuit of at most $`2^r`$ binary gates computes $F$. We give the approximation proof to track the errors and all shared uses. A record is a set of at most $r$ labels. A family of records hits an input if some record is contained in it. Keep only minimal records. Close a family by inserting a record $C$ whenever no subset is present and the family hits $Y$ with probability at least $`1-\delta`$ conditional on $`C\subseteq Y`$. Delete supersets after each insertion. Each step strictly increases the upward hull among the at most $`(n+1)^r`$ possible records. It gains at most $`\delta`$ unconditional probability on $Y$ and never loses a hit.

For a closed minimal family $`\mathcal A`$ we have, for every set $C$,

```math
 W(C)=\sum_{A\in\mathcal A,\ C\subseteq A}
          \lambda^{-|A\setminus C|}\le1.
```

If the family is nonempty take a maximizing $C$. There is at least one member above it. If all extensions are strict, sample one with probability proportional to its summand. For $E$ disjoint from $C$, its probability of being contained in the remainder is $`\lambda^{-|E|}W(C\cup E)/W(C)\le\lambda^{-|E|}`$. The conditional hitting statement therefore forces insertion of $C$, since minimality precludes an existing subset. This contradicts closure. Thus the maximizer itself is a member, of mass one as the sole extension. Compare [the original weighted count](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/separator.md#a-weighted-bound-including-intersections) and its [Lean component](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/Weight.lean).

Start an input gate with its one singleton, zero with no record and one with the empty record. At OR unite the child families. At AND take all unions of a record from each child, discarding unions of size above $r$. Minimize and close after each gate, including the leaves.

On $Y$ only closure can gain a hit. After merging duplicate leaves there are at most $`2^{r+1}`$ nodes for large $r$. Outside the union of the gain events, any hit at a node implies the true gate value one by induction. Thus output hit probability is at most

```math
 2^{r+1}(n+1)^r\delta\lt q^{-r}.
```

But every retained record hits $Y$ with probability at least $`q^{-r}`$, so the output family must be empty.

On $X$ the only possible loss is at an AND. For child families $`\mathcal A,\mathcal B`$, sum first over $`D\in\mathcal B`$ grouped by $`C=A\cap D`$ for fixed $`A\in\mathcal A`$. The sum of $`\lambda^{-|D\setminus C|}`$ in each group is at most one by the bound for the second family. There are at most $`2^r`$ intersections. The bound at the empty set in the first family yields

```math
 \sum_{A,D}\lambda^{-|A\cup D|}\le 2^r.
```

Each discarded union of size $j$ hits $X$ with probability at most $`(d/n)^j`$. Now $`\lambda d/n=O(r l\cdot r l^2/M)=O(l^{-2})`$. Hence loss probability at one product is at most $`2^r(\lambda d/n)^r`$, and even summed over $`2^r`$ products it tends to zero. Outside these losses, every true gate hits by induction. This contradicts emptiness of the output family since $F$ accepts $X$ with probability tending to one. The proof compares the two child families at each **physical** gate once, including when they coincide.

## Two prices from the same hierarchy

Use the root starting at $d$ and ending at $`d+2^\ell-1`$, for $`\ell=\lceil\log(2M-d+1)\rceil`$. It equals $F$ by property 2 and $`\ell=(2+o(1))\log r`$. Here $`n=r^{3+o(1)}`$.

* **Power comparison.** Apply [the level inequality (2)](transfer.md#selecting-a-parent-after-paying-for-the-witness) with floor $`2^{\lceil\log(n+2)\rceil^4}`$. Since $`\log S_0(F)\gt r`$, the exponent is at least $`\sqrt2-o(1)`$. There are parents with $`s+C+1\le k^{1+o(1)}`$, $`S_0(f)\ge k^{\sqrt2-o(1)}`$ and $`n=k^{o(1)}`$. This also suffices for the strengthened [default-rule control](controls.md#a-superpolynomial-contrast-in-the-entire-price).
* **Ratio in the input count.** With the same level maxima, some increment $`\log K_{j+1}-\log K_j`$ is at least $`(r-\log K_0)/\ell=\Omega(r/\log r)`$ by addition. Take that parent and its children in (3). Paying $`s+C+1`$ instead of $`K_j`$ loses only $`O(\log n)`$ in the logarithm. Consequently

```math
 \frac{S_0(f)}{s+C+1}\ \ge\ 2^{\Omega(r/\log r)}
 \ \ge\ 2^{n^{1/3-o(1)}} .
```

The ratio assertion does not specify a power of $`s+C+1`$. The power assertion does not specify where its selected split lies. Neither needs the matching premise or identifies the optimum miss cost of the particular matching seed.
