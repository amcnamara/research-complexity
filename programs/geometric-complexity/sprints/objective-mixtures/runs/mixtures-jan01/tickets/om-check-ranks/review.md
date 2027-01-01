# One mixture forces both kernel ranks

**Confirmed** for the three structural claims in [DENSE, prefixes.md](https://github.com/amcnamara/research-complexity/blob/970d0b8a35dfe9700deed75fd89fa1f16310a894/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense/prefixes.md) at `970d0b8a35dfe9700deed75fd89fa1f16310a894`. For polynomial joint width $b$ the same mixture satisfies both columns of the table.

| Width of a fixed negative representation | $`\dim\mathrm{pr}_I H`$ for every representative | $`\dim(H\cap M_F)`$ on the winning list |
|---|---|---|
| $`a=O(D\log D)`$ | $`\Omega(D\log D)`$ | $`\Omega(D\log D)`$ |
| $`a=n^{O(1)}`$ | $`\Omega(D)`$ | $`\Omega(D)`$ |

One mixture works for **two** representations of the same negative table fixed in advance, each at its own applicable rate. Constants can depend on the fixed width budgets. These are asymptotic statements. The second rank is measured in the original kernel at the first mixture. I verify it by placing the next test on the same layer of masks.

## Scope and adverse test

Use $`r=\lfloor n/12\rfloor\ge5`$, $`k=3r`$ and $`D=n(n+1)/2`$. The masks are all subsets of size $r$ in $`[k]`$. For every probability mixture on them, every word $`V\subseteq[k]`$ and every member $z$ of one finite nonempty list $Z$, assume

```math
\begin{aligned}
\mathbb E_\lambda g(|A\cap V|)+T_\lambda(z)&=c_\lambda^\top f(V,z),&
g(u)&=(u-1)(u-2)/2,\\[0pt]
T_\lambda(z)&=d_\lambda^\top j(z),&
\min_z T_\lambda(z)&=0 .
\end{aligned}
```

The joint factors have length $b$ and the negative factors have length $a$. All factors are nonnegative real vectors. The columns are fixed and every tie and loss is included. Negative differences are affine in the mixture and at most quadratic in mask bits on the layer. No continuity of representative choices or affinity of individual losses is required.

Let $U$ be the real space of functions of degree at most two on the layer. Write $M$ for the span of changes of $j$ columns and $`M_F`$ for that span on the list $F$ of winners at the mixture under discussion. Pure rows give a well-defined map $`P:M\to U`$ taking a change to its list of pure loss differences. Set $`H=\ker P`$. By affinity and linearity every valid representative $d$ at a mixture satisfies

```math
d^\top x=\mathbb E_\lambda(Px)(A)\quad(x\in M).
```

If $I$ is its positive support then each of these coordinates vanishes on every winner by nonnegativity. Thus

```math
M_F\subseteq\ker\mathrm{pr}_I,\qquad
\dim\mathrm{pr}_I H+\dim(H\cap M_F)\le\dim H. \qquad (1)
```

**Exposure.** In this session I reviewed mixed cuts, examples with fixed prices, the signed rank bound, bounded membership patterns and the binary comparison. I knew the model, restriction and pivot arguments, the binary quotient proof and some order and winner-count bounds. I had seen directory names and could have had incidental exposure. I froze this test before receiving the revision. All 23 hashes in the review pin matched. This verdict covers only the simultaneous rank statements.

My first objection was that (1) allows a large first rank on small winning lists and a large second rank on other lists. Even if a mixture with both ranks exists separately for two descriptions, the sets of such mixtures could be disjoint. The fixture below realizes that concern with exponential joint width. The proof needs a bound on the number of exceptional arrays, including any array admitting even one bad representative.

## Rank on tied words

Use the [checked signed rank estimate](https://github.com/amcnamara/research-complexity/blob/5484d957c6d4140c94ab82b02f382b3b2cc972ec/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-rank/review.md) with the allowance

```math
E=1+\left\lceil 2^{146}\log_2^8(2b)(\log_2\log_2(4b))^2\right\rceil .
```

Consider the word cubes used below. They have $`1\le u\le r`$ independent bits, a pin equal to one, a complementary spare pair and at least $`r+2`$ fixed zeros. Other labels can be fixed ones or repeated complements of an independent bit. A mask is tight if it hits each word once or twice. For a mixture supported on tight masks let $F$ denote its full winning list. Let $W$ be the subspace of $U$ vanishing on all tight masks of this cube. Then

```math
\dim W-\dim(W\cap P M_F)\le E . \qquad (2)
```

Here are the details that matter for repeated labels and restriction to a face.

* Swapping two fixed zeros in a reading from $W$ gives an affine difference on remaining masks of size $`r-1`$. It vanishes on the pin plus zeros, including after replacing one of these zeros by any nonpin nonfiller. All coefficients other than the pin's are therefore equal. The complementary spare pair with zeros gives zero without the pin. Hence the difference vanishes everywhere. There are enough fixed zeros even after excluding the two swapped labels.
* Average over these filler permutations. The inclusion probabilities for one and two fillers have degrees one and two in the required filler count, which is affine in the other membership bits. The result has coefficients $`c,-l_i,B_{ij}`$ for constant, singles and pairs on nonfillers. Use $`B_{ii}=l_i`$. Testing a fixed one $p$ alone and with another label gives $`l_p=c`$ and $`B_{pi}=l_i`$. An opposite pair $`i,\bar i`$ alone, with a pin and with another label $j$ gives $`l_i+l_{\bar i}=c`$, $`B_{i\bar i}=0`$ and $`B_{ij}+B_{\bar i j}=l_j`$. These identities include the two endpoints by the diagonal convention. Labels sharing an opposite have identical singles and entire rows, including mutual terms. Thus evaluations on subsets of the independent positions padded with zeros determine the full reading and $`\dim W\le 1+\binom{u+1}2`$.
* Take a strictly positive average of all tight masks sufficiently close to the original mixture to keep its strict losers out. Such weights exist by finiteness and affinity of the differences. Avoid each proper affine tie section. Differences on the resulting nonempty winner list $`F'\subseteq F`$ vanish on all tight masks separately. Perturb toward each padded subset mask by one common positive fraction $`\epsilon`$. Choose it small enough that every outside loser stays above a fixed member of $`F'`$ at all these endpoints and hence on their hull. Keep every member of $`F'`$, including those that now lose. The minimum remains zero. The target losses are the entire subset table with scale $`\epsilon`$, and the negative differences divided by $`\epsilon`$ are precisely the padded quadratics. The same joint columns work on the whole hull.

For a padded difference with coefficients $`c,-l_i,B_{ij}`$ use the signed coordinates $`c-2l_i-2l_j+4B_{ij}`$ for $`0\le i\lt j\le u`$ with $`l_0=B_{0j}=0`$. The signed rank is at least $`\binom{u+1}2-(E-1)`$ after a linear map on $`P M_{F'}\subseteq W\cap P M_F`$. This yields (2), with the extra one accounting for the constant. Each cube may use a different refinement. No common refined optimizer has been assumed.

## Ordered gaps on one mask layer

Write $q$ for the number of buckets to keep $k$ for the physical label count. Use $m$ item labels $`X_j`$, $m$ selectors $`A_i`$ and $`q-1`$ gaps $`Y_l`$. Reserve a pin and a complementary spare pair. The first test uses $`m=\lfloor r/4\rfloor`$ and $`q=\lfloor\sqrt m\rfloor\ge2`$ for large $n$. The $`2m+q+2`$ labels fit with at least $`r+2`$ zeros left. Allow arbitrary arrays $`\pi_i(j)\in[q]`$. Put $`p=m(q-1)`$. For each array use the $p$ distinct masks

```math
B_{jl}=\{X_j,Y_l\}\cup\{A_i:\pi_i(j)\gt l\},
\qquad 1\le j\le m,\quad 1\le l\lt q,
```

padded to size $r$ by a fixed order of unused labels. This is possible since $`m+2\le r`$. Use lower-case $`x_j,y_l,a_i`$ for membership of items, gaps and selectors in a variable mask. The fixed span $G$ of the products $`x_j y_l`$ has dimension $p$ because the array masks evaluate them as the identity matrix.

For selector $i$ and bucket $s$ let the selector have free word bit $z$ and all other selectors be off. Gaps before $s$ have bit $`1-z`$, the rest one. Items in earlier buckets are on, later ones off and those in bucket $s$ free. Keep the pin on and the spare pair complementary. On $`B_{jl}`$ the gap and selector contribute

```math
1+z\left(\mathbf1_{l\lt\pi_i(j)}-\mathbf1_{l\lt s}\right).
```

A drop to zero requires an earlier item, which adds one. A rise to two requires a later item, which adds zero. Thus every defining mask is tight. For an item in bucket $s$, take the four-word mixed difference in its free bit and $z$. Since $g$ has second difference one, the resulting vector in $W$ is

```math
v_{jis}=x_j\left(a_i-\sum_{l\lt s}y_l\right). \qquad (3)
```

This identity holds on the entire original layer. Fixed bits do not affect the mixed difference. In particular changing the bucket changes only the gap part in $G$.

## One coordinate record, including on a preceding face

The following version of the [binary quotient argument](https://github.com/amcnamara/research-complexity/blob/ef6942fd015c6268a71a5a694739e55cc8d2c0f8/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-binary/review.md#an-independent-count-using-one-set-of-indices) works twice. Take a subspace $`S\subseteq M`$ fixed across the arrays being compared. Initially $`S=M`$. Let $`\mu`$ be a positive average of the array masks. Assume the actual row $`\lambda`$ is supported on masks tight for every probe of its array, its winners satisfy $`M_F\subseteq S`$ and for some $`t\gt0`$

```math
d^\top x=t\,\mathbb E_\mu(Px)(A)\quad(x\in S)
\qquad (4)
```

for every representative at that row. Initially $`\lambda=\mu`$ and $`t=1`$. Write $`H_S=H\cap S`$. Before any array is chosen set

```math
S_G=\{x\in S:Px\in G\},\qquad
R_K=P(S\cap\ker\mathrm{pr}_K)\quad(K\subseteq[a]).
```

Here $`K\subseteq[a]`$ is a set of coordinate indices. For each $K$ with $`R_K\cap G\ne\{0\}`$ fix one nonzero reading there. At least one defining mask of any array detects it by the identity matrix above. Avoid the weights making its average zero. These exceptions form only finitely many proper affine sections of the weight simplex. This choice can be made simultaneously for two fixed representations.

Suppose some representative with support $I$ has $`\dim\mathrm{pr}_I H_S\le h`$. Record just a subset $`K\subseteq I`$ indexing a basis of its coordinate functionals on $`S_G`$. The record has at most $`h+p`$ entries since $`S_G/H_S`$ has dimension at most $p$. It satisfies

```math
P M_F\subseteq R_K,\qquad R_K\cap G=\{0\}.
\qquad (5)
```

Indeed the coordinates in $K$ vanish on all winners. For the second assertion any member of the intersection lifts to $`S_G`$ with zero coordinates on $K$, hence zero on all of $I$ by the basis property. By (4) it has zero average at $`\mu`$. If the intersection were nonzero this would contradict the test set aside for that $K$.

Now compare two arrays with the same record, possibly with different supports, weights and winner lists. In $`U/R_K`$ the entire gap span survives by (5). For a fixed selector, (2) and (5) place the vectors (3) for each bucket in a subspace of dimension at most $E$. The two arrays together use at most $`2q`$ such subspaces. At each changed item the difference of the two vectors (3) is a nonzero signed interval of gap terms for that item. These are independent since distinct items use disjoint members of the gap basis. Thus there are at most $`2qE`$ changes per selector.

Call an array bad if **any** allowed generic choice admits **even one** such representative. Choose one record for each bad array. With $`L=\min(m,2qE)`$, set

```math
N(a,h)=\sum_{j=0}^{\min(a,h)}\binom aj,\qquad
V=\sum_{j=0}^L\binom mj(q-1)^j.
```

There are at most $`N(a,h+p)`$ records. Comparison with one array per record leaves at most $V$ choices per selector. The number of bad arrays is at most $`N(a,h+p)V^m`$. This count uses no common basis or continuity of the representatives.

## Why the exceptional fraction tends to zero

At both applications $`m=\Theta(n)`$, $`q=\lfloor\sqrt m\rfloor`$, $`p=O(m^{3/2})`$ and $`E=O(\log^8 n\,(\log\log n)^2)`$ for polynomial $b$. Use binary logarithms and write $`B=m^2\log_2 m`$. The total number of arrays has logarithm $`m^2\log_2 q=(1/2+o(1))B`$. Since $`L=o(m)`$ and $`V\le2^m q^L`$, the ball contribution $`m\log_2 V`$ is $`o(B)`$.

* If $`a\le C B`$ for a fixed $`C\ge1`$, take $`h=\lfloor c B\rfloor`$ with $`0\lt 2c\lt C`$. Eventually $`s=h+p\le2cB`$. For $`s\ge a`$ we have $`\log_2 N(a,s)\le2cB`$. Otherwise weighting the binomial expansion by $`s/a`$ gives $`N(a,s)\le(\exp(1)a/s)^s`$. Monotonicity up to $`CB`$ gives $`\log_2 N(a,s)\le 2cB\log_2(\exp(1)C/(2c))`$. Both bounds are below $`B/4`$ for sufficiently small fixed $c$.
* If $`\log_2(a+1)\le C\log_2 m`$, take $`h=\lfloor c m^2\rfloor`$. Padding increasing index lists with zeros gives $`N(a,h+p)\le(a+1)^{h+p}`$. Its logarithm is below $`B/4`$ for small enough fixed $c$ because $`p=o(m^2)`$.

Thus each representation excludes a vanishing fraction of the arrays. The union of two exceptional families still has vanishing fraction. Choose an array outside both and weights avoiding both finite lists of sections. Every representative then has projected rank greater than its own threshold. Since $`m^2=\Theta(D)`$ and $`B=\Theta(D\log D)`$, the two threshold scales give the stated orders. At the first application this gives the claimed first rank at one common mixture $`\lambda_0`$.

## Retaining rank at that very mixture

Fix the first array, $`\lambda_0`$ and the entire list $`F_0`$ of its winners. For each representation take $`S=M_{F_0}`$. Repeat the count using $`m'=\lfloor m/4\rfloor`$ items and $`q'=\lfloor\sqrt{m'}\rfloor`$ buckets. Use **only old item labels** for the new items, selectors and gaps. This fits since $`2m'+q'-1\le m`$. Keep the external pin and spare pair, turn on every old gap, and turn off every old selector. Leave unused old items at zero. Pad new masks to the original size $r$ using the old fillers.

Every old mask now hits one old gap and possibly its item. Thus all old masks remain tight throughout every new probe. The new masks are tight by the same hit calculation, as they omit the old gaps and selectors. The new probes still have the fixed zeros and pin required in (2). All their words and mixtures belong to the original table.

For a positive average $`\mu`$ of new masks take $`\lambda=(1-t)\lambda_0+t\mu`$ with $`0\lt t\le1`$ sufficiently small. Strict gaps to a fixed winner in $`F_0`$ keep every previous loser out, hence $`M_F\subseteq S`$. Every difference in $S$ pairs to zero at $`\lambda_0`$, proving (4) exactly on $S$. This checks all hypotheses of the second count **before** any representative is selected.

The second count forces large $`\dim\mathrm{pr}_{I'}(H\cap M_{F_0})`$ at such a perturbed row, since $`m'=\Theta(n)`$. This is bounded above by $`\dim(H\cap M_{F_0})`$. The latter rank belongs to $`\lambda_0`$ and is independent of the perturbed row. The original projected rank at $`\lambda_0`$ already holds for every original representative. This proves simultaneity. The two ranks add within (1) for each representation separately. No ranks from different representations or unrelated mixtures have been added.

## Cross-check against the pinned proof

The argument using two recorded sets in the pinned proof also works. Its auxiliary cube has all items, gaps and selectors free plus a spare bit, within the same label budget. Mixed differences put all item-gap and item-selector monomials in $W$. Testing a single item with a single gap or selector and zero padding distinguishes these coordinates. Hence (2) permits a fixed lift of their span into $M$ with a reading error of rank at most $E$ by splitting off a complement to the intersection with $`PM`$.

Genericity on the finite list of possible active coordinate spans places every defining mask evaluation in the active span on $M$. Subtracting a fixed basis of restrictions to $H$ preserves the combinations killing $H$. The corrected rows still kill $`M_F`$. On the gap part they therefore have rank at least $`p-E`$ after composition with that lift. The second record of $`p-E`$ rows loses at most $E$ dimensions on all changed items together, giving the pin's radius $`(2q+1)E`$. Its choice $`q=\lfloor m/(\log_2 m)^{12}\rfloor`$ also gives radius $`o(m)`$ and $`p\log(a+1)=o(B)`$ for polynomial $a$. My check uses fewer buckets and avoids this auxiliary lift.

For the pin's second application on a subset cube, injectivity of the padded evaluations on $W$ is essential. The filler and opposite-label argument above gives exactly that injectivity. After refining to $`F'\subseteq F_0`$, the negative row factors rescale by $`1/\epsilon`$ and the columns restrict unchanged. On $`M_{F'}`$ the kernel after padding is therefore $`H\cap M_{F'}`$. The same-layer verification above bypasses this change of domain.

## Adverse example and finite checks

Here is a control outside the width assumption. For the first $r$ labels let $`p_i=\Pr_\lambda(i\in A)`$ and use the ordered loss list

```math
(0,0,1,1,p_1,p_1,p_2,\ldots,p_r).
```

The first zero is the reference column. For the joint table take one coordinate per pure mask with its joint loss in the column and use the mixture weights for the row. This gives $`b=\binom{3r}r`$, exponential in $r$. For the negative table use the following two descriptions.

1. Both zero columns are zero vectors. Give the next four columns separate unit vectors.
2. The second zero column has its own unit vector. The two columns with cost one share a unit vector. The two copies with cost $`p_1`$ have separate unit vectors.

Use fresh unit vectors for all remaining columns. In each description duplicate each of the first four coordinate functions. A positive coefficient can split arbitrarily across its two copies. Its sum is fixed by the entries. The pure readings $`1,p_1,\ldots,p_r`$ are independent since each trace on the first $r$ labels is possible. In the first kernel we have the contrasts of the two constant columns and the two copies with cost $`p_1`$. In the second we have the second zero column and the latter contrast. These pairs span their respective kernels. Writing $`u=\mathbf1_{p_1\gt0}`$, the ordered pairs of projected and retained ranks for **every** representative are

```math
(1+u,1-u),\qquad (u,2-u).
```

Each description admits both ranks positive, on disjoint sets of mixtures. Separate existence or counts of winning lists alone would leave this possibility open. In the reviewed setting (2) and the count exclude it.

[Independent Python checks](rank_tests.py) use integer row operations for rational ranks.

* At $`r=5`$ the test covers all 3,003 pure masks, 32 winning lists and 1,920 support choices across the two descriptions. The lists giving both ranks positive number 16 in each, with empty intersection. With the first column zero, the active rank is the rank of the pure rows stacked with the active coordinate rows minus the pure rank. The retained rank is the column rank minus the pure rank after both are restricted to winners.
* At $`r=32`$ an eight-item outer array accommodates three inner items, three selectors and two gaps. Varying one selector through all 27 maps gave 74,880 tight entries on old and new masks, 16,281 mixed differences and 162 checks of the dual gap coordinates. This tests the placement with small integer sizes chosen to fit exactly.
* At $`r=5`$ the fixed-layer check uses 26 layouts with two to four independent bits, up to three repeated complements, one to three fixed ones and at least seven fixed zeros. Across 28,935 tight masks the nullity for each layout with $u$ bits was $`1+\binom{u+1}2`$. After appending padded empty, singleton and pair tests it was zero. Pair monomials suffice because summing incident pairs gives $`r-1`$ times the corresponding bit and the sum of all bits is $r$. The zero final nullity also verifies independence on these fixtures.

The pinned Python replay gave 81,612 tight tests, 1,564 prefix differences on 22,720 entries, 10,721 pairs of maps, 64,326 projections, 175 signed corrections and 491 ball bounds. These finite tests check identities and edge cases.

[FaceRanks.lean](FaceRanks.lean) checks separation given the record and genericity hypotheses, both inequalities for nested ranks, the dimension bound for sums of bucket spaces and the distance bound given membership and independence. The pinned [Prefixes.lean](https://github.com/amcnamara/research-complexity/blob/970d0b8a35dfe9700deed75fd89fa1f16310a894/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense/Prefixes.lean) checks the hit and prefix identities, independence on changed items, restriction rank and distance arithmetic. The nine declarations reported only subsets of `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0. The application of the signed estimate, cube construction, finite avoidance, record selection, count, common choice and limits are by hand.

Run from the checkout root with the local mathlib build available.

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets
python3 -B "$d/om-check-ranks/rank_tests.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/om-check-ranks/FaceRanks.lean"
)
rev=970d0b8a35dfe9700deed75fd89fa1f16310a894
python3 -B - "$rev:$d/om-dense/" <<'PY'
import subprocess, sys, types
for name in ('slices', 'signs', 'prefixes'):
    path = sys.argv[1]+name+'.py'
    code = subprocess.check_output(['git', 'show', path])
    mod = sys.modules[name] = types.ModuleType(name)
    if name == 'prefixes':
        mod.__name__ = '__main__'
    exec(compile(code, path, 'exec'), vars(mod))
PY
git show "$rev:$d/om-dense/Prefixes.lean" | (
 cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
)
```

## Related results and limits

The earlier [binary test](https://github.com/amcnamara/research-complexity/blob/ef6942fd015c6268a71a5a694739e55cc8d2c0f8/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-binary/review.md) gives a count on the scale of $`m^2`$ bits. Here the ordered choices give $`\Theta(m^2\log m)`$ bits and a subleading cost for the gap coordinates. [GLUE's ordered gaps](https://github.com/amcnamara/research-complexity/blob/0a8d48db7c1d276ec9bdf208c3f3ddba938a7626/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue/blocks.md) count incomparable winning lists. [The pivot argument](https://github.com/amcnamara/research-complexity/blob/0602f85fa20d052e5924c2fafa15d25c39c21949/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-pivots.md) is the precedent for the two recorded bases. The [earlier price rank bound](https://github.com/amcnamara/research-complexity/blob/8197af90b81df16a067eb2e93fff9263e02e1c46/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-micro/ranks.md) uses a different family with both endpoints available. The present result locates two large ranks within one kernel at one mixture in the stated family.

[Fiorini, Kaibel, Pashkovich and Theis, Proposition 5.2, arXiv v2, page 17](https://arxiv.org/pdf/1111.0444v2#page=17) lower bound the rectangle covering number for a full-dimensional polytope by the binary logarithm of the face count. This gives no location of the two ranks. [Braun and Pokutta, ECCC TR13-056 revision 5, Theorem 4.4, page 14](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) supplies the shifted nonnegative rank bound used in the earlier signed estimate.

I compared program, historical and semantic matches for hidden ranks, active supports, threshold arrays and winning lists. The historical index warned of staleness. I sampled reference and citation links in the academic graph for `arXiv:1111.0444`, its [journal article](https://doi.org/10.1016/j.disc.2012.09.015) and the [common information article](https://doi.org/10.1007/s00453-016-0132-0). Coverage included the CS S2AG snapshot of 10 November 2026, arXiv 316 through 29 December 2026, July 2026 Crossref links and selected updates. Links were incomplete and `10.1109/FOCS.2013.79` did not resolve locally. The theorem numbers refer only to the linked editions. Priority remains open.

The argument uses exact identities at every mixture. The weights select witnesses and there is no sampling error. Rows may be chosen anew at each mixture, with no regularity or magnitude bound. A further cost across winning lists would require control of how the same directions can be reused. This review makes no such inference and gives no unrestricted projection bound.
