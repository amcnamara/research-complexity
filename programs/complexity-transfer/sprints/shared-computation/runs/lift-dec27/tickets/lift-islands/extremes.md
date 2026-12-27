# The cheapest placement and the limits of the separator test

**Candidate.** In the [full mixed model](placement.md) put $`s=N-t`$, the number of sites with the complemented product. The lower envelope over placements with this budget has order

```math
\min_{|T|=t}\log_2\chi_K(T) =\Theta\left(\log(n+1)+\frac{N}{s+n}\right), \qquad N=n(n+1)/2. \qquad (1)
```

The constants are absolute. The cheap placements work over all fields at once. Together with [the maximum](placement.md#an-explicit-placement-bound), this gives both extrema. For example, a polynomial placement is possible at a given sequence of budgets exactly when $`s=\Omega(N/\log(n+1))`$. Even the cheapest placement has logarithm of order $n$ exactly when $`s=O(n)`$.

## A local lower bound against arbitrary deletions

There is an absolute $`\alpha>0`$ such that a translated subpyramid of side $h$ with at most $`\alpha h`$ non-XOR sites forces $`\log_2\chi_K(T)=\Omega(h)`$, simultaneously for all fields.

First consider this subpyramid alone. By the [dependent deletion bound](holes.md), there are constants $`\eta\in(0,1)`$ and $`a,b>0`$ with the following property at all large $h$. If any prescribed set $A$ is missing from the XOR set with probability at most $`\eta^{|A|}`$ then failure of the simultaneous lower bound $`2^{ah}`$ has probability at most $`\exp(-bh)`$. Fix a desired pattern of $`r\le\alpha h`$ holes. In a new auxiliary experiment delete each of those $r$ sites independently with probability $`\eta`$ and no other sites. The prescribed-set hypothesis holds. The exact pattern has probability

```math
\eta^r\ge\exp(-\alpha h\log(1/\eta))>\exp(-bh)
```

if $`\alpha`$ is sufficiently small. Thus that pattern must satisfy the bound. This argument does not condition the hypothesis on the pattern.

To transfer from the translated subpyramid use a path of fixed ones from the physical apex ending just above the translated apex, unless the two apices coincide. Set everything else outside the subpyramid to zero. The final path site can fail only when the translated apex is zero, so its fixed label reports the translated apex condition. Subpyramid labels are unchanged, including those on the last retained row. Restriction uses separate maps and cannot increase the field cost.

For (1) take $`h=\lfloor cN/(s+n)\rfloor`$ with $`0\lt c\le\min(1/2,\alpha/4)`$. If this is bounded the compulsory sink count suffices. Otherwise $`h\le n/2`$ and at least $`N/4`$ positions of a subpyramid apex are available. Each particular missing site belongs to at most $`h(h+1)/2\le h^2`$ of the translated triangles, by its possible relative positions. The average number of missing sites in a translate is at most $`4s h^2/N\le\alpha h`$. Apply the local lower bound to a translate attaining at most this average, and combine with the universal $`\Omega(\log(n+1))`$ lower bound.

## Spacing the missing sites

Take $`k=\min(n+1,\lfloor N/(s+1)\rfloor+1)`$. Some residue of the row number modulo $k$ has at most $s$ sites. If $`k=n+1`$ take the empty residue. Otherwise the smallest class has size at most $`\lfloor N/k\rfloor\le s`$. Put the complemented product at every site in that class, filling the rest of its budget anywhere. Every directed XOR path has fewer than $k$ vertices. Apply [the scan bound (2)](placement.md#an-explicit-placement-bound) with no extra scanned sites. This gives logarithm $`O(\log(n+1)+k)`$. For $`s\le n`$ use $`k\le n+1`$, and for $`s\ge n`$ use $`k\le1+N/(s+1)`$, proving (1).

Spacing is enough even when the XOR sites occupy almost the entire pyramid. As a different example, taking only alternate rows as XOR sites gives $`\Theta(N)`$ such sites and $`\Theta(N)`$ exact terms by the same scan and the sink bound. Concentrating the **same count** at the apex instead gives an exponential cost.

## A large middle cut is necessary for exponential cost but does not suffice

By [the separator recursion](critical.md#a-separator-test-for-each-placement), logarithm $`\Omega(n)`$ forces a reachable XOR region with $`\Omega(n)`$ vertex-disjoint directed paths through a middle interval of length $`\Omega(n)`$. Indeed a branch must pay $`\Omega(n)`$ in cut sizes. Each size is at most $`L+1`$ since the current root can reach at most that many positions in a row. Once $`L\le\epsilon n`$, the remaining total is $`O(\epsilon n+1)`$ by geometric shrinkage. Before then there are only $`O_\epsilon(1)`$ cuts. For sufficiently small fixed $`\epsilon`$ one of these cuts must have linear size. The assertion concerns paths in one cone, with a possible non-XOR starting root before the interval.

Here is a converse test. In ordinary row coordinates $`(i,j)`$ put $`m=\lfloor n/12\rfloor`$. Take the diagonal $`(i,i)`$ for $`0\le i\le 2m`$, and from each even $i$ on it take all $`(i,j)`$ with $`i\lt j\lt n`$. These are exactly the XOR sites. This connected set has size $`\Theta(N)`$. From the apex all its vertices are reachable. In the middle third of the full height it consists of $`m+1`$ disjoint vertical paths, so even a minimum cut there has linear size.

The cost is polynomial. In each forced cone read the children of the root and either answer or move to a one in the XOR set. On the diagonal find a one followed by zero along the remaining diagonal, with a virtual zero after its end. Given a one endpoint and a later zero endpoint, read the middle pair and retain a shorter interval with those endpoint values. This needs only $`O(\log n)`$ pair reads without a monotonicity assumption. At the resulting one, inspect its other child if present. If that child is one, continue on its vertical path. Off the diagonal each site has at most the same-column successor, since the next column is odd and off the diagonal. A second bisection with a virtual zero after the last row finds the answer. Starting off the diagonal requires only this last search. Thus even one large connected component with such a cut need not have large field cost.

## Robustness under edits after sampling

The [rooted comparison (1)](placement.md#a-criterion-up-to-a-polynomial-factor) gives $`\chi_K(U)\le(2N+4)\chi_K(V)`$ for $`U\subseteq V`$. Indeed the rooted optima are monotone by restriction. It is helpful to apply this inequality to a **random** subset or superset.

* At any fixed $`p>p_c`$, with probability $`1-\exp(-\Omega_p(n))`$ the exponential lower bound persists after deleting any sufficiently small constant times $n$ XOR sites and adding arbitrarily many. Choose $`p_c\lt p_-\lt p`$ and thin the sample $T$ independently to $U$ with retention $`p_-/p`$. By [the supercritical bound](blocks.md) the probability that $U$ fails a simultaneous $`2^{an}`$ lower bound is at most $`\exp(-bn)`$ for some $`a,b>0`$. If $T$ permits a changed placement $V$ with $`|T\setminus V|\le\epsilon n`$ and cost below $`2^{an/2}`$ in some field, fix one such $V$ **before thinning**. Conditionally $`U\subseteq V`$ with probability at least $`(1-p_-/p)^{\epsilon n}`$. Then the rooted comparison makes $U$ fail for large $n$. Divide by this lower bound and take $`\epsilon`$ small.
* At fixed $`p\lt p_c`$, with any prescribed inverse polynomial error the polynomial upper bound persists after adding $`O(\log n)`$ XOR sites and deleting arbitrarily many. Enlarge $T$ independently to density $`p_+`$ with $`p\lt p_+\lt p_c`$. A proposed changed placement with at most $`A\log(2n)`$ additions is contained in the enlarged set with conditional probability at least $`((p_+-p)/(1-p))^{A\log(2n)}`$. Choose the inverse polynomial error in [the upper bound](blocks.md) small enough to absorb this loss and allow the factor $`2N+4`$ in the cost. As before one may select a violating placement given $T$ before the additional independent choices.

These arguments apply to adversarial edits depending on the sample. At criticality the upper bound is already uniform over subsets by the [same cone argument](critical.md#conclusion-and-scope).

## Checks

[Lean](Extremes.lean) checks double counting, the number of translates, spacing and the absence of an off-diagonal edge in the comb. [Replay](extremes.py) tests 324 translation counts, 171,800 spacing budgets through side 100, 169 comb placements and 16,383 binary strings for bisection. The use of the probabilistic bound for a prescribed pattern, the asymptotic extrema and the coupling arguments are hand proofs.
