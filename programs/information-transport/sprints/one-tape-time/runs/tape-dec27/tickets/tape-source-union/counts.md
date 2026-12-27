# A uniform affine reference can still defeat a proof using only counts

The [first obstruction](moments.md) matches all labeled intersections closely between two laws, neither with uniform affine ranks. Here we keep the uniform law $Q$ on $`V_t`$ exactly. This time the match will be on **moments of the total count only**. The example uses distinct affine branches. These two obstructions test different relaxations.

## Construction on the actual reference space

Use the [interpolation weights](moments.md#construction) with $`a=n/4`$ in place of $n$ in the node set and weights. Thus $`J=\{0,1,16,64,\ldots,16a^2\}`$, $`w_0=1`$, $`w_1\lt-1`$ and $`\sum_{x>0:w_x>0}w_x\le4/15`$. The strict inequality at one follows from $`|w_1|=\prod_{i=1}^a(1-1/(16i^2))^{-1}`$. We retain $`B=n^3`$.

Assign a cell $`C_x`$ to every nonzero node $x$.

* For $`w_x>0`$, let $`q_x`$ be the smallest inverse power of two at least $`w_x/2`$. Then $`w_x/2\le q_x\le w_x`$.
* For $`w_x\lt0`$, let $`q_x=1/(64n)`$.

These cells can be disjoint affine subspaces with $`Q(C_x)=q_x`$. Indeed, order the masses from largest to smallest and take consecutive binary intervals of these lengths from zero. Each begins at a multiple of its own length, so fixing a prefix of independent binary coordinates gives that interval. Their total length is at most $`4/15+(a+1)/(64n)\lt1/3`$. The longest prefix fits in $`V_t`$. The displayed absolute weight formula in the first obstruction gives $`|w_{16i^2}|\ge 2/((16a^2-1)4^a)`$ by the central binomial upper bound $`4^a`$. Let $`C_0`$ be the unused part, which need not be affine.

For node $`x>0`$ use $x$ different fresh bits and for each bit take the two branches intersecting $`C_x`$ with its two values. The number of distinct nonempty flats is

```math
2\sum_{x\in J} x
=2+32a(a+1)(2a+1)/6 \lt n^3.
```

There is room for all the bits by the [dimension bound](union.md#setting). Extend their equations to the whole word space by extending binary functionals. The number of hits $h$ equals $x$ on $`C_x`$ including zero. Thus the union $E$ has $`Q(E)\lt1/3`$.

## Another law with nearly identical normalized moments

Set $`q_0=Q(C_0)`$. Give the cells masses $`q'_x=q_x-w_x/2`$, keeping the uniform conditional law within each. These are nonnegative and sum to one. Call the new law $P$. Then $`P(E)=Q(E)+1/2`$. For all integers $`j\ge0`$,

```math
\left|\mathbb E_P (h/B)^j-\mathbb E_Q (h/B)^j\right|
\le \begin{cases}
0 & j\le a,\\[0pt]
n^{-a-1} & j>a .
\end{cases}
```

The first line follows by interpolation. For the second use $`0\le h/B\le16a^2/B=1/n`$ on both laws. In particular the discrepancy is below $`2^{-n}`$ at every order for $`n\ge64`$. A polynomial in $`h/B`$ approximating this union to error $`1/6`$ even just on the realized count values must therefore have coefficient absolute sum at least $`n^{a+1}/6`$. This conclusion uses the exact uniform reference, with the correct dyadic ranks at every labeled intersection under that reference.

Yet a **single** branch in $`C_1`$ changes probability by $`|w_1|/4>1/4`$. So $P$ violates the earlier affine transfer already on one label. For the genuine donor law the entire union differs from $Q$ by at most $`(a+1)\delta`$, simply by summing discrepancies on the disjoint selector cells. The example proves a loss from compressing labeled tests to normalized moments. It gives no counterexample to the requested donor inference, even though the uniform count law and the branches themselves are realizable.

## Finite check

Run `python3 -B selectors.py` in this directory with assertions enabled. [The exact rational checks](selectors.py) include alignment of the prefixes, both cell laws, their matching moments through $a$, the all-higher-orders estimate and the labeled violation. At $`n=64,128,256`$ the respective numbers of branches are $`47874,366082,2862082`$. The corresponding uniform union probabilities round to $`0.136055,0.137469,0.138173`$. These examples support the preceding hand calculation.
