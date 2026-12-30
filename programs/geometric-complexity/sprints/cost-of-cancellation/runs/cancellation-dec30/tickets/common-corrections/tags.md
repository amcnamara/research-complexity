# Dense active slots can cancel identically

**Adverse test for a supplied graph.** In the [signed split](split.md) let $`1\le d\le p-1`$. On top of any supplied graph add $`2Nd`$ physical maxima, preserving the function everywhere. For **every** fraction $\eta$ of retained arrays, every reference among them and any compatible continuations, the added gates alone give at least

```math
Nd-p\log(1/\eta)                                                            \qquad (1)
```

independent active slot forms on the joint column space $U$. Each of these forms is nonzero on the same-cell changes of **every** group with variable cells. Their whole signed contribution to the price readings vanishes identically on $U$. Consequently for every common section the observed joint correction rank on this graph is at least (1) minus $h$. This works with arbitrary fixed prefix orders.

## A pair of opposite comparisons

Write $`Y_s`$ for the price coordinate of the selector-target pair of variable cell $s$. For a cell $a$ let $`B_a(l)`$ be the sum of the first $l$ mixed pair prices at its target in its own order. Use centered prices $`y=w-w_0 w_{12}/(w_0)_{12}`$ in both expressions, with the selector-pair gauge of [the control](private.md#the-face-in-all-coordinates). For $`1\le l\le d`$ put

```math
v_{al}=-Y_a-\tfrac12(B_a(l)+B_a(l+1)),\qquad e_{al}=[v_{al}]_+-[-v_{al}]_+-v_{al}.
```

Both new gates tie at the primary price because the centered prices vanish there. The secondary test leaves this gauge unchanged. At its open patch the first comparison is positive precisely when $`\lambda_a\gt l`$, strictly in either case because mixed weights are positive.

For clarity, the actual input to the old graph is the **uncentered** price vector with the following additions on the cell coordinates only. Use the invertible symmetric matrix $`C=3I-2{\bf1}{\bf1}^{\top}`$, with entries one on the diagonal and minus two off it. Its eigenvalues on the constant line and its complement are $`3-2N`$ and three. Add to coordinate $s$ the sum $`\sum_{a,l} C_{as}e_{al}`$. Every summand is zero. Hence the graph and its incident gradients in the original price coordinates are unchanged.

On the through-minus-before column for cell $s$ at array $\nu$, the old graph sends unit difference to its input $s$ and zero difference to the other variable cell inputs. These are actual pair gradients, irrespective of internal signs. The two new gates for $a,l$ therefore receive $`c=C_{as}`$ and $-c$. Their passed coefficients are

```math
u=c\,{\bf1}_{\nu_a\gt l},\qquad v=-c\,{\bf1}_{\nu_a\le l},\qquad u-v=c.
```

For a dummy column both are zero. At a reference $\lambda$ the two active slots read $`c-u,v`$ if $`\lambda_a\gt l`$, and $`u,-c-v`$ otherwise. In either case the readings sum to zero and the two forward absolute gaps agree on the whole reference patch. This proves net cancellation, including the incoming parts. Up to row sign one active form per pair reads

```math
C_{as}({\bf1}_{\nu_a\gt l}-{\bf1}_{\lambda_a\gt l}).
```

Whenever this is nonzero somewhere, varying the array at any fixed column index $s$ witnesses a nonzero value on a same-cell change in its group. The variation can be in **other** lengths. This is precisely the support on $`E_i`$ of the split.

## Rank and deletion

For each array separately mix its $N$ through columns by $`C^{-1}`$. This preserves rank and separates the cells into disjoint row blocks. If cell $a$ uses $`n_a`$ distinct lengths, the threshold strings through $d$ have at least $`d+1-(p-n_a)`$ distinct values. These are prefixes of ones. After subtracting the reference string, the rank is the number of distinct strings minus one, by disjoint increments between successive strings. Thus the active rank is at least $`Nd-\sum_a(p-n_a)`$. Since $`\eta p^N\le\prod_a n_a`$ and $`1-x\le-\log x`$, the missing lengths sum to at most $`p\log(1/\eta)`$. This proves (1). All active forms annihilate the reference's $`N+z`$ independent columns in $U$, while $`\dim U\le N+z+h+r`$ by [the joint calculation](split.md#1-fixed-data). This gives the claimed section-independent lower bound.

For $`d=\lceil\log b\rceil`$ the added cost is of counting order. Taking $d=p-1$ on [the shared control](shared.md) forces $`\Omega(b^3/\log b)`$ rank. The extra $`O(b^3/\log b)`$ gates are a vanishing fraction of even the separate free-side copies already in that graph. Erasing these identities restores its $`\Theta(D\log D)`$ optimum. In the [other deletion](shared.md#5-deletion-and-size), replacing whole branches instead raises the optimum. Neither direction gives a monotonicity theorem under redesign. The threshold identities provide no extra net readings in (3) of the split. Requiring many independent active rows even after setting aside blocks of zero net contribution is stronger than just observing many independent dense active rows.

[Tags.lean](Tags.lean) checks the identity, both signed cancellations and injectivity of the dense transformation given its scalar nondegeneracy, with `propext`, `Classical.choice` and `Quot.sound` only. [tags.py](tags.py) checks both threshold budgets on every nonempty subset of the two-cell, three-level table. All 4,608 reference cases and 138,240 opposite-slot balances pass. The continuum, section and counting arguments are by hand.
