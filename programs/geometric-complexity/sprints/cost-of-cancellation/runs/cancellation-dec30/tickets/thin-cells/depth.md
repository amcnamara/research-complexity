# A ternary terminal test for the finite depth restriction

BITS · [Signed work](../../../../../../OBLIGATIONS.md) · Author candidate · No depth premise in the [work count](groups.md)

## Model and price

Use the [integer depth report](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-192116-depth.md) at `720ed8d2bb853df6ec8e6e18545bbf2205740073`. On the integer cube of radius $W$ suppose

```math
|h_{C_n}(w)-G(w)+f(w)|\le 1 .
```

The positive term $G$ maximizes $`c(z)+v(z)\cdot w`$ over one polyhedron with $b$ inequalities and free equations. The maps $`c,v`$ are affine and all tested maxima finite and attained. The signed real affine and finite maximum circuit $f$ has depth $d$ in maxima, counting paths from inputs or constants. An integer $`B\ge1`$ bounds the sum of $`\binom{s}{2}`$ over physical maxima of $s$ input slots, including repeats. There is unrestricted signed reuse. Write

```math
K=4B+1,\quad \ell=\lceil\log_2(4nB+1)\rceil,\quad m=n-d\ell\ge1,\quad
J=1+16(n+1)^2(nK)^2 .
```

| Sufficient input radius | Conclusion | Source of terminal step |
|---|---|---|
| $`3T J^d`$, $`T=16(n^2+1)(2+4n+2n^2)4^n`$ | $`b+2\ge(3/2)^m`$ | Original explicit finite inequality |
| $`5J^d`$ | Impossible if $`G=0`$ | One scalar axis |
| $`J^d`$ | $`b+1\ge 2^{\Omega(m)}`$ as $`m\to\infty`$ | Ternary test below, different exponent |

In the third row the terminal radius is **one**. For $`q=\lfloor(m+18)/72\rfloor\ge1`$ we get

```math
3\le22(b+1)\,2^{-q/(64\ln 2)+O(\log(q+1))}. \qquad (1)
```

This replaces the growing terminal scale of the [earlier corruption argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-193616-matching-sections.md) at `3209fe62638f13a3b5c60df5588f16f8cdaa650b` for the ordinary polyhedral envelope. It does not recover the exact exponential base in the first row, or assert the same result for the more general blocks of that report.

## Price of the common restriction

Here is the layer argument with the [height correction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md#repair-for-paths-that-skip-gates) as at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. The review there concerns the exact real setting.

At current size $s$ keep $`j=s-\ell`$ bits $x$ and write the rest as a binary register $y$. Let $`\pi`$ keep the first $j$ singles and their pairs. For $`a\in\{0,\ldots,K-1\}^j`$ expand the negative square of $`a\cdot x-\sum_{i=0}^{\ell-1}2^i y_i`$ in bit coordinates as price $`u_a`$. Since $`j(K-1)\lt 2^\ell`$ every $x$ has exactly one zero-loss completion. All others have strictly negative loss. For next radius $R$ use $`M=8R(n+1)^2`$ and substitute $`M u_a+\pi^\top p`$ for $p$ in that box. It preserves the support of the retained bits with all maximizing completions. The magnitude of $`u_a`$ is at most $`2(nK)^2`$, so incoming radius $`JR`$ suffices.

At each maximum with no maximum ancestor consider every pairwise affine difference with slope $v$ and bias $c$. If $`V=\|\pi v\|_\infty=0`$ it is constant after substitution. Otherwise $`v\cdot u_a+c/M`$ has a quadratic coefficient of magnitude at least $`V/2`$ along an axis or sum of two axes. Use a singleton of magnitude at least $`V/2`$ if available, else a pair of magnitude $V$ whose doubled contribution dominates the two smaller singles. At most two points on each parallel grid line have absolute value at most $`V/8`$. Three would give successive secants of magnitude at most $`V/4`$, hence second divided difference at most $`V/4`$. There are at most $`2K^{j-1}`$ lines by their initial points. All bad choices together number at most $`4BK^{j-1}\lt K^j`$. Outside them the variable term is bounded by $`R(n+1)^2V=MV/8`$ and cannot flip a visible comparison. Constant ties can use either slot.

Replace first maxima by affine copies. If an original node has height $h$ in maxima, every surviving path ending there now uses at most $`\max(0,h-1)`$ maxima. Induct over nodes. For an affine node or replaced maximum use monotonicity. A retained maximum has $`h\ge2`$ and its predecessors have height at most $`h-1`$. This handles raw skip wires. For example a second maximum can still have a direct input path which lost no comparison. No new slots or witnesses appear. Substituting into the positive envelope only changes its affine maps.

Iterating gives one envelope $H$ on $m$ bits, absorbing the remaining affine term. The incoming magnitude budget is the terminal radius times $`J^d`$. The integer chart consists of offsets and coordinate inclusions, with $`O(d n^2)`$ entries across stages, and $`O(1+\log R_{\rm end}+d\log(2nB))`$ magnitude bits per composite price. Finding these choices efficiently is not a premise. For polynomial $`b,B`$ the new radius uses $`O(1+d\log n)`$ bits per coordinate. Testing putative depths up to $`\lfloor n/(2\ell)\rfloor`$ still uses $`O(n)`$ bits in the worst case. A fixed polynomial radius does not pay this price for all such $d$.

**First row check.** The historical tests use singles $`2T(2x_i-1)`$ with zero pair prices and perturb one coordinate by $`\pm T`$. At the center and all those tests the same word $x$ wins. An optimizing affine term at the center thus has slope within $`2/T`$ per coordinate of the binary feature vector and intercept of magnitude at most $`1+4m`$. The row with unit singles on $`A\ne\varnothing`$, pairs $`-2`$ in $A$ and zeros elsewhere has norm $`|A|^2`$ in the sum norm. Its maximum is one. Scaling by $T$ and dividing slacks by $T$ gives error at most $`E/T`$ from $`(1-|A\cap X|)^2`$, where $`E=2+4n+2n^2`$ and $X$ is the support of $x$. Affine Farkas plus an empty row gives at most $`b+2`$ nonnegative terms. If their number $r$ is below $`(3/2)^m`$, assign each disjoint pair to a term contributing at least $`1/(2r)`$. Cross multiplication forces each cell of the resulting rectangle to be at least $`1/(4r^2(n^2+1))\gt E/T`$, excluding singleton intersections. The valid-set bound in [Kaibel and Weltge, Theorem 1 proof](https://arxiv.org/pdf/1307.3543v6#page=3) allows at most $`2^m`$ of the $`3^m`$ disjoint pairs per rectangle. This recovers the first row.

**Second row.** If $`G=0`$, the residual approximation is affine. At a single coordinate $`-5,0,5`$ the second difference of the support is five, larger than four. On that line alone the affine function $`1+w/2`$ achieves unit error all the way from $`-4`$ to $4$.

## Ternary probes for an arbitrary positive envelope

Assume now that $H$ is within one of $`h_{C_m}`$ at all prices in $`\{-1,0,1\}^{m(m+1)/2}`$. Put $`l=4q-1`$ and $`N=6l`$. Use $N$ data labels in $l$ groups of six, and two banks of $N$ anchor labels apiece. This fits because $`3N\le m`$. Set unused prices to zero. Price each anchor single and each pair of anchors at one in every probe.

**Row price.** The common baseline $u$ also puts $`+1`$ on all data pairs with the first bank and $`-1`$ on all data pairs with the second bank. All remaining entries are zero. For each $q$-subset $A$ of the groups set $`w_A=u+o_A`$. The observation $`o_A`$ prices all internal pairs of each group in $A$ and three fixed singles there at one, with every pair between distinct groups in $A$ priced at minus one. No other entries change.

At every probe below all anchors must be present. Omitting $`h\gt 0`$ costs $`h(2N-(h-1)/2)\gt hN`$ in anchor singles and pairs, while saving at most $`hN`$ against the data. Write $U$ for the all-anchor score without data. With all anchors present $u$ has score $U$ on every data word.

For the row, fix the other data and let $a$ be the number of selected labels in other live groups. With $j$ selected in one live group the best local contribution is

```math
\binom j2+\min(j,3)-aj .
```

The successive differences are nondecreasing. A maximum is attained at zero or six, including any tied endpoint. Passing through the groups replaces each by an endpoint without decreasing the score. With $t$ full live groups the gain is $`18t-36\binom t2=18(2t-t^2)`$, so the row optimum is $`U+18`$.

**One feasible column for all rows.** For any $q$-subset $X$, let $`p_X`$ denote the binary correlation vector with all anchors and exactly the data groups in $X$ present. Take $`z_X`$ from $u$ by retaining only the positive bank edges for data in $X$, and only the negative bank edges for other data. Write $`a_X=u-z_X`$. At $`z_X`$ each data bit has field $`+N`$ or $`-N`$ favoring $`p_X`$. Fix one optimizer of the envelope at $`z_X`$ and write its affine contribution as $`L_X`$.

For every $A$, the word $`p_X`$ wins, possibly tied, at each of

```math
z_X,\qquad z_X+a_X=u,\qquad z_X+o_A,\qquad z_X-a_X-o_A .
```

Indeed at the third price, deviating in one bit gains at most $N$ in incident observation entries, counting the single, and loses $N$ in field. Charge one flip at a time. At the fourth price the fields have doubled and the observation changed sign. The supports of the changing price entries are disjoint, so **every probe stays ternary**. The last price is essential. Doubling an arbitrary exposed price and subtracting a row need not remain in this cube.

Let $`e(v)=L_X(v)-v\cdot p_X`$. At these four tests $`e\le1`$, and $`e(z_X)\ge-1`$ by optimality upstairs. Affinity gives

```math
\begin{aligned}
e(w_A)&= e(u)+e(z_X+o_A)-e(z_X)\le3,\\[0pt]
e(w_A)&=2e(z_X)-e(z_X-a_X-o_A)\ge-3 .
\end{aligned}
```

Thus the nonnegative slacks $`S_{A,X}=H(w_A)-L_X(w_A)`$ obey

```math
\left|S_{A,X}-18(1-|A\cap X|)^2\right|\le4 .
```

These are affine valid slacks on one indexing polyhedron, evaluated at fixed feasible columns. The affine Farkas lemma gives at most $`b+1`$ nonnegative rank-one terms, including a possible row constant, with equations vanishing on all columns. No compactness or exact optimizing binary decoder for $H$ is needed.

**External input.** Use [Braun, Fiorini, Pokutta and Steurer, arXiv v3, Lemma 4, equation (5)](https://arxiv.org/pdf/1204.0957v3#page=10) with parameter $`1/2`$. In their normalization, for each nonnegative product $Y$ on the two subset families,

```math
\tfrac12\mathbb E_0Y-\mathbb E_1Y
\le\|Y\|_{\infty,0\cup1}\,2^{-q/(64\ln2)+O(\log(q+1))},
```

where the subscripts refer to uniform averages on disjoint and singly intersecting pairs of $q$-subsets of $`4q-1`$ elements. Extend factors by zero off that cardinality. Each term is at most 22 on the two classes. The left side summed over terms is at least $`14/2-4=3`$, proving (1). The fixed-shift theorem alone would require exact levels. The entrywise errors here can vary.

The ternary conclusion uses the external inequality as published mathematical input, without a new audit. The common envelope and the ability to change all individual pair prices are indispensable to this proof. A different optimizing column at every row would not define this factorization. An arbitrary lift of the negative term need not have shallow support circuitry. No lower bound against two arbitrary lifts follows.
