# A sufficient rank condition at cubic size

Work in the [same space and laws](union.md#setting). Take $`B=n^3`$ and $n$ sufficiently large. The statements here are sufficient conditions and necessary tests for a proposed obstruction. All decompositions are identities or partitions of events in $`V_t`$. No tape implementation or access to the hidden basis is assumed.

## A moment under just the uniform law

Let $C$ be a nonempty affine cell in $`V_t`$. Write $`Q_C`$ for the uniform conditional law there. On this cell suppose $`g=0`$ off the given union $E$ and $`g\ge1`$ on $E$. Allow $g$ to be a signed linear combination of affine indicators with coefficient absolute sum at most $W$. The ordinary number of hits $h$ always works with $`W=B`$. For an integer $`k\ge1`$ and a real $`L\ge1`$, put

```math
R=T_k(1+1/L),\qquad
A=\max(1,W/L),\qquad \rho_C=\mathbb E_{Q_C} (9g/L)^k.
```

We claim

```math
R\left|D(C\cap E)-Q(C\cap E)\right|
\le (2+2\rho_C)Q(C)+
\delta\left(R+1+2(9A)^k\right).
\qquad (2)
```

Use $`F=T_k(1+1/L-2g/L)`$. On each point of $C$,

```math
|F-R(1-1_E)|\le1+(9g/L)^k.
```

The [interval argument](union.md#overlap-estimate) covers $`0\le g\le L`$ here because the positive values are at least one. Above $L$ use the coefficient absolute sum $`9^k`$ in $`g/L`$ and bound every power by the highest. Products of affine indicators are affine indicators, allowing the zero function. Consequently $`1_C F`$ and $`1_C(9g/L)^k`$ each have discrepancy at most $`\delta(9A)^k`$. This transfers the large-value error to $D$ as well. Summing the two pointwise errors costs $`D(C)+Q(C)+2\rho_C Q(C)+\delta(9A)^k`$. Accounting also for the discrepancy of $`1_C F`$ and of $`R1_C`$ proves (2). No conditioning of $D$ on a very small cell was used.

For example fix

```math
k=\left\lfloor\frac{n}{16p}\right\rfloor,\qquad
L=k^2/64,\qquad W\le 2n^3 .
\qquad (3)
```

Then $`R\ge65`$. For any partition into at most $`2^{n/4}`$ affine cells choose such a score separately on each cell. If $`\rho_C\le1`$ on every cell, summing (2) and dividing by $R$ costs at most $`4/65+o(1)`$ in discrepancy per schedule. Indeed $`\delta\le2^{-n+O(p)}`$ and $`\log_2(9A)\le3p+5`$. The cell count multiplies only the bias error. More generally it suffices that $`\sum_C Q(C)\rho_C\le1`$. Empty or full acceptance within a cell can use $`g=0`$ or $1$. Applying the [fixed-law average](union.md#overlap-estimate) gives one outside word with probability at least $`1/2-4/65-o(1)>1/3`$ whenever each schedule has such a partition. A law with no such outside word must therefore have some event that fails this test, even allowing a different representation on every cell.

## How ranks enter

On one cell first take $`g=h`$. For a consistent set of hits $I$ write $`r_I`$ for the joint rank of the corresponding binary equations on $C$, using $`r_\varnothing=0`$. Define

```math
b(I)=\sum_{i:\ I\cup\{i\}\ \mathrm{consistent}}
2^{-(r_{I\cup\{i\}}-r_I)} .
```

This is the conditional expected number of hits, **including** those already fixed. An exact way of computing the relevant moment as a mathematical quantity is

```math
\mathbb E_{Q_C} h^k =
\sum_{(i_1,\ldots,i_k)\ \mathrm{consistent}}
2^{-r_{\{i_1,\ldots,i_k\}}}.
```

Expanding the power proves the formula. Extending each ordered prefix multiplies its total weight by $`b(I)`$ where $I$ is its set of entries. Thus

```math
b(I)\le L/9 \quad\text{for all consistent } |I|\lt k
\quad\Longrightarrow\quad \rho_C\le1 .
\qquad (4)
```

For example, with no partition, if the equation spaces of any at most $k$ branches are in direct sum and every nonempty branch has rank at least $`2p`$, then $`b(I)\le k+n`$, so (4) holds eventually. More generally a few dependent branches matter only through their total contribution. Under (3) a failing raw moment forces some consistent prefix with $`b(I)>k^2/576`$. This requires many branches with small additional rank. For example let $`s=\lceil\log_2(1152B/k^2)\rceil`$. All terms with rank increment at least $s$ contribute at most $`k^2/1152`$ in total. Thus more than $`k^2/1152`$ distinct branches must be consistent with the prefix and add fewer than $`s=p+2\log_2 p+O(1)`$ bits of rank. The condition counts labels, so repeated tests should be merged first.

## Removing branches of small rank

There is an additional reduction for the **one-sided** inference $`D(E)\le Q(E)+\text{error}`$. It prevents the empty prefix with many very low rank terms from being the only obstruction. Work down a partition of $`V_t`$, splitting along single binary equations. A true branch ends a cell. Delete impossible branches. Whenever a live branch has rank at most $`p-8`$ on the current cell, split it into success or the first failed equation in an independent system on that cell. At a failure restart on that subcell. Stop also when no such branch remains or the depth reaches $`a=\lfloor n/4\rfloor`$ binary splits. Truncate the last split sequence if needed.

Under $Q$ each fresh split is fair, conditionally on the path so far. A selected live branch succeeds with conditional probability at least $`256/n`$ if tested in full. The total $Q$ mass reaching the depth limit without success is at most

```math
(1-256/n)^{\lfloor a/4\rfloor}
+\Pr[\mathrm{Bin}(a,1/2)\le a/4]
\le e^{-16}+o(1).
```

Indeed the first term bounds the chance of at least $`\lfloor a/4\rfloor`$ completed failures in the untruncated partition. With fewer completed failures on a depth-limit path, at most that many of the fair outcomes failed an equation. They count exactly the completed failures. Orient every split with failure on the same side and pad shorter paths with independent fair bits. The binomial tail tends to zero, for instance by Chebyshev's inequality. The $D$ mass of depth-limit cells is at most their $Q$ mass plus $`2^a\delta`$. This last observation also controls absolute discrepancy on any part of those cells by $`e^{-16}+o(1)`$.

Consequently it suffices to impose (4) on the remaining undecided cells with no low rank branch, or the score condition of (2) there. The limiting loss $`4/65+e^{-16}`$ is still below $`1/6`$. In particular arbitrary overlap among branches of rank at most $`p-8`$ alone poses no asymptotic problem. This partition is a probability argument. Its size is exponential and it carries no time bound.

## Pairwise independence does not suffice for the moment estimate

Here is an actual affine example on $`V_t`$ that fails (4) and the raw moment test. Use $n$ separate groups of $`n^2`$ labels. In each group take two independent uniform coordinates $`X,Y`$ in the field of size $`q=2^{3p+3}=8n^3`$, using independent binary coordinates across groups. There is ample dimension in $`V_t`$. All these equations can be extended to binary equations on the entire word space by extending linear forms. For each of $`n^2`$ distinct slopes $z$ in that field the branch equation is $`X=zY`$.

All branches are distinct and have rank $`3p+3`$. Any pair is independent because two distinct slopes within a group force exactly $`X=Y=0`$. The combined rank over the groups is $`2n(3p+3)`$, and the expected count is $`1/8`$. Yet two hits within a group force its $`n^2`$ hits. In particular

```math
b(I)\ge n^2\quad\text{for such a pair},\qquad
\mathbb E_Q (9h/L)^k\ge q^{-2}(9n^2/L)^k\longrightarrow\infty.
```

This defeats a uniform tail estimate even with pairwise independence, small mean and no duplicates. The exceptional mass is small, but substituting the high multiplicity into the polynomial can amplify its contribution.

The union still transfers. In each group replace its hit count by that count minus $`(n^2-1)1_{\{X=Y=0\}}`$. This is exactly the indicator of at least one hit in the group. Sum the corrected indicators to get $g$. Then $`0\le g\le n`$, $`W\le 2n^3`$, and (2) applies eventually with just one cell. Thus even a realizable obstruction to a raw moment need not be an obstruction to the conclusion. The same correction works for a group in which every pair has the same intersection contained in all the branches.

The missing general implication is control of highly dependent families after these reductions. A failure of (4) gives a conditional mean spike. It gives neither its frequency for the full moment nor an excess of donor acceptance over the uniform union. Neither the corrected score nor a suitable partition has been established for every such family.
