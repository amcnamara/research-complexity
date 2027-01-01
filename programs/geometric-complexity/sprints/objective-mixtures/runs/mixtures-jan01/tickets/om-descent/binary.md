# One gap forces exponential cost with few invisible directions

**DESCENT · [Faces](../../../../../../OBLIGATIONS.md) · Author argument.** Use the [direct model](../../../../MODEL.md) with $`r=\lfloor n/12\rfloor\ge 5`$. For polynomial joint width, if every row of the negative table has a certificate of active invisible rank $`O(n)`$ in a given factorization, that factorization has width **at least $`2^{\Omega(n)}`$**. In particular this holds for direct inequalities in reading space. This also applies with unrestricted hidden dimension in the lift if the active invisible rank stays small. It is a restriction on how the negative table is represented. It does not rule out polynomial width in the unrestricted benchmark.

The [supervisor's two bases](../../reports/2027-01-01-pivots.md) at `0602f85fa20d052e5924c2fafa15d25c39c21949` give an exponent of order $`n/(\log^8 n\,\log^2\log n)`$ in this regime. The improvement uses just **one** gap label. Descend twice from the same mixture, once at the all-off end of one block and once at the all-on end of the other. The difference of the two item changes is independent of the binary array and of the selector. Consequently a single list of at most $`r-2`$ visible indices suffices to test all selectors despite the rank deficit. The two blocks adapt [GLUE's order test](../om-glue/blocks.md) at `0a8d48db7c1d276ec9bdf208c3f3ddba938a7626`.

## Two factorizations and a finite bound

Take any joint width $b$ on the whole simplex, every word and all vertices. Separately fix any nonnegative factorization of the actual negative deficits,

```math
T_\lambda(z)=d_\lambda^\top j(z),\qquad j(z),d_\lambda\in\mathbb R^a_{\ge0}.
```

The column map $j$ is fixed. A certificate at $`\lambda`$ is any valid nonnegative row vector for this map. The columns $z$ may even be an abstract finite nonempty list with minimum loss zero at each mixture and pairwise differences affine in the mixture and quadratic on the mask slice. Let $U$ be the space of those quadratics as functions on the slice. On

```math
M=\mathrm{span}\{j(z)-j(z')\}
```

let $`P:M\to U`$ take a difference to the corresponding pure loss differences. This is well defined by the pure certificates. Its expectation at any mixture is pairing with **any** certificate there. Define $`H=\ker P`$. For the positive support $J$ of a certificate define its active invisible rank by

```math
h(J)=\dim \mathrm{pr}_J H .
```

Any real lift of the added polytope with $a$ inequalities gives such a factorization by taking inequality slacks at one fixed preimage per vertex and dual multipliers for each supporting objective. Equation terms vanish. Finite attained support suffices, including unbounded fibers. If the slacks are affine functions of the pure readings then $`H=0`$. Direct inequalities in an ambient space with extra unpriced dimensions need not have this property.

Put $`m=t=r-2`$, and let $e$ be the following integer, using binary logarithms,

```math
e=1+\left\lceil 2^{146}\log_2^8(2b)\big(\log_2\log_2(4b)\big)^2\right\rceil,\qquad N(a,h)=\sum_{j=0}^{\min(a,h)}\binom aj .
```

If every mixture admits a certificate with $`h(J)\le h`$, then

```math
\boxed{\displaystyle N(a,h)\,N(a,m)\,N(m,6e)^t\ \ge\ 2^{mt}.} \qquad (1)
```

Only mixtures of $m$ particular masks per binary array will be needed for the hypothesis on $`h(J)`$. The **joint** dictionary must cover all the subsequent mixtures. A polynomial bound on $b$ gives $`e=o(m)`$, hence $`\log_2 N(m,6e)=o(m)`$ by the binomial bound. Therefore

```math
(h+m)\log_2(a+1)\ \ge\ (1-o(1))\,mt . \qquad (2)
```

This gives the exponential conclusion for $`h=O(n)`$ and also for the stronger assumption $`\dim H=O(n)`$. More generally it holds whenever $`e=o(m)`$, including $`\log_2(2b)=o(n^{1/8}/(\log n)^{1/4})`$. For polynomial $`a,b`$, at some mixture every certificate has $`h(J)=\Omega(n^2/\log n)`$. No inference adds these ranks at different mixtures.

## Binary arrays and the two restrictions

Write $`E_u`$ for mask membership at label $u$ and $`E_{uv}=E_u E_v`$ for distinct labels. Use $m$ item labels $`X_j`$, $t$ selector labels $`A_i`$, one gap $Y$, two spares, and $`r+1`$ zero fillers. For every $m$ by $t$ binary array $S$ take $m$ masks. Mask $`B_j`$ contains $`X_j,Y`$, those $`A_i`$ for which $`S_{ji}=1`$, and enough fillers to reach size $r$. Use the initial fillers. Padding is possible since $`t=r-2`$. Let $`\lambda`$ be a generic strictly positive mixture on this list and $F$ the full list of its winning negative columns. Write

```math
M_F=\mathrm{span}\{j(z)-j(z'):z,z'\in F\}.
```

Here and below use $`j(z)`$ only for the column map, and the integer $j$ alone for an item index.

For each selector $i$, turn on only $`A_i`$ among selectors. Use mode $`(0,1)`$ and two spares with the values $`w,1-w`$ of a separate bit and its complement. For $`s=0,1`$ write $`C_i^s=\{j:S_{ji}=s\}`$. Use these two cubes of words.

| $s$ | $Y$ | Items outside $`C_i^s`$ | Items inside $`C_i^s`$ | Base values inside |
|---|---|---|---|---|
| $0$ | $1$ | $0$ | free | all zero |
| $1$ | $0$ | $1$ | free | all one |

On the matching block, $`B_j`$ hits $`1+X_j`$ positions. Else it hits two for $`s=0`$ and one for $`s=1`$. Thus every $`B_j`$ is tight on each entire cube. At its base, take the loss change going from item value zero to one, fixing the other items and $`w=0`$. This is a difference of words, with the indicated direction even at an all-one base. In $U$ the two changes are

```math
\begin{aligned} v_{ji}^0&=-E_{X_j}+E_{X_j A_i}+E_{X_jY}+E_{X_j\bar w},\\[0pt] v_{ji}^1&=-E_{X_j}+E_{X_j A_i}+\sum_{l\ne j} E_{X_j X_l}+E_{X_j\bar w},\\[0pt] D_j&=v_{ji}^0-v_{ji}^1=E_{X_jY}-\sum_{l\ne j} E_{X_jX_l}. \end{aligned} \qquad (3)
```

Here $`\bar w`$ denotes the spare label valued one. Both formulas define fixed vectors for every item, though only **one** of them is supplied by its own block in a given array. The term for the spare cancels. Crucially, evaluation at $`B_l`$ sends $`D_j`$ to $`\mathbf1_{j=l}`$ for every array.

### Actual column changes in the two cubes

We use the following consequence of the [independently checked signed-rank theorem](../om-check-rank/review.md) at `5484d957c6d4140c94ab82b02f382b3b2cc972ec`. For any of these cubes let $W$ consist of the pure quadratics vanishing at every mask tight on that entire cube. Then

```math
\mathrm{codim}_W(W\cap PM_F)\le e. \qquad (4)
```

Here are the details to verify the column and scale hypotheses. Each cube has a pin, the complementary pair and at least $`r+2`$ constant zeros including inactive selectors. Its $`d=|C_i^s|+1\le r`$ independent bits are the free items and $w$. Evaluation on all subsets of their positive labels, padded by constant zeros, identifies $W$ with the quadratics on these $d$ bits.

Indeed, as in [DENSE's filler argument](../om-dense/slices.md#putting-the-cube-inside-one-negative-face) at `a4924be07c4d0befe6fe2b622407ff9c2311602f`, exchanging two constant zeros changes the reading by an affine function on the remaining $`r-1`$ labels selected. It vanishes on pin plus zeros and on replacing one of these zeros with any nonpin label. Swaps show that all coefficients but the pin's are equal. The complementary pair with zero padding gives another zero without the pin, proving the exchange always vanishes. Average over paddings. The inclusion probabilities for one and two fillers are affine and quadratic respectively in the needed number, hence the reading on nonfillers is $`c-\sum l_u E_u+\sum_{u\lt v}B_{uv}E_{uv}`$. Tight singles and pairs containing any constant one $p$ give $`l_p=c`$ and $`B_{pu}=l_u`$. The complementary pair alone, with the pin, and with a third label gives $`l_w+l_{\bar w}=c`$, $`B_{w\bar w}=0`$, and $`B_{wu}+B_{\bar w u}=l_u`$ for other labels. Thus the restriction determines the reading. The word losses $`g(|J\cap Z|)`$ on these padded subsets $J$, with $Z$ all supports of the free bits, span the quadratics by taking $Z$ of size at most two.

Refine $`\lambda`$ to a generic positive average over all masks tight on this cube, keeping it close enough that no loser enters. On the remaining nonempty list $`F'\subseteq F`$ the pairwise differences vanish on all the tight masks separately, by avoiding finitely many proper tie hyperplanes. Perturb toward every padded subset test with one common sufficiently small positive fraction $`\epsilon`$. By finiteness the entire hull of these perturbed tests still has all minimizers in $`F'`$. Keep **all** its members as columns, including losers at individual perturbed tests. The word losses are $`\epsilon g(|J\cap Z|)`$ and differences on $`F'`$ are scaled by the same $`\epsilon`$. This is precisely the table required by the review. Its signed rank is at least $`\binom{d+1}2-(e-1)`$, so the full space of dimension $`1+\binom{d+1}2`$ misses at most $e$ dimensions. Since $`PM_{F'}\subseteq W\cap PM_F`$, (4) follows. The different refinements can use different scales and different sublists, all inside the same $F$.

We also have

```math
\mathrm{codim}_{\mathrm{span}\{D_j\}}\big(\mathrm{span}\{D_j\}\cap PM\big)\le e . \qquad (5)
```

Use another cube with the $m$ items, $Y$ and $w$ free, $`1-w`$ at the other spare, one selector as pin and the rest zero. This gives $`m+2=r`$ bits. Start at a padded pin and apply (4) with its own winner list. All pair monomials on the items and $Y$ are in that cube's $W$ by taking four-word mixed differences. This proves (5).

## Two index sets suffice

Use the two bases from the [supervisor's argument](../../reports/2027-01-01-pivots.md#recording-only-a-hidden-basis-and-a-visible-basis). Choose the generic mixture on the $`B_j`$ so that **whenever** its evaluation on $`PM`$ pulls back into the span on $M$ of a subset of coordinates, all the $`B_j`$ evaluations do. A subset missing a required evaluation gives at most a proper affine subspace of the weight simplex, and there are finitely many subsets. Choose any certificate of active invisible rank at most $h$ there. Its active coordinates $J$ vanish on $`M_F`$ by nonnegativity. On $M$ they span the pulled-back evaluations of all $`B_j`$, by genericity.

Record a set $`I\subseteq J`$ giving a basis on $H$, of size at most $h$. Subtract from each coordinate in $J$ its unique combination of $I$ agreeing on $H$. The resulting functional on $M$ descends to $`PM`$. Extend it to $`f_l`$ on $U$ by a projection onto $`PM`$ fixed before considering any arrays. Thus $`f_l`$ depends only on $I$ and the index $l$. Every such $`f_l`$ vanishes on $`PM_F`$. The corrected functionals still span all $`B_j`$ evaluations on $`PM`$, since a combination vanishing on $H$ subtracts zero by independence on $H$. This uses arbitrary signs in the linear algebra. Only the original active support used nonnegativity.

Consider the matrix with rows $`(f_l(D_j))_{j=1}^m`$ for $`l\in J`$. Its rank is at least $`m-e`$, by (5) and the identity matrix of $`B_l`$ evaluations on these vectors. Record a subset $L$ of at most $m$ indices giving a row basis. Suppose two arrays $`S,S'`$ share the records $`I,L`$. They have the very same corrected functionals on $L$ and hence the same matrix

```math
C=(f_l(D_j))_{l\in L,\,1\le j\le m},\qquad \mathrm{rank}\, C\ge m-e.
```

Fix a selector $i$ and a direction of change, say $`R=\{j:S_{ji}=0,\ S'_{ji}=1\}`$. By (4) in the first array the columns $`(f_l(v_{ji}^0))_{l\in L}`$ for $`j\in R`$ span at most $e$ dimensions. Indeed all those changes belong to its same $W$, and all functionals vanish on the intersection in (4). For the second array, (4) gives the same bound for $`v_{ji}^1`$. The difference of these two matrices is the restriction of $C$ to $R$. Hence

```math
|R|-e\ \le\ \mathrm{rank}\, C_{:,R}\ \le\ 2e. \qquad (6)
```

The lower bound follows by deleting $`m-|R|`$ columns. Reverse the arrays to bound the other direction of change too. They differ in at most $`6e`$ bits at **each** selector. In any nonempty class with the same two records, comparison with a single representative bounds its size by $`N(m,6e)^t`$. Counting choices of the records proves (1).

## Facets on each surviving cube

The argument also applies to a table on the full subset cube of $d$ bits satisfying the [entry hypotheses](descent.md#what-constitutes-a-restriction). Divide by the common positive scale and use only masks of size $`r'=\lfloor d/3\rfloor`$ on the first $`3r'`$ bits. Keep all the old negative columns. Take the convex hull of their scaled pure loss lists on the cube, subtracting one fixed reference list. Each negative deficit is the value of the mixture on the corresponding point minus its minimum over this hull. Its facet slacks in its affine hull therefore supply a negative factorization. They are affine in the **full** readings. To ensure zero invisible rank for the **slice**, take the image onto the selected slice first and use that image's facets. This already gives $`2^{\Omega(d)}`$ facets in the slice image for $`b=d^{O(1)}`$.

For the full reading hull itself one must check the change of kernel. Instead run (1) directly on subsets, with $`m=t=\lfloor(d-3)/2\rfloor`$ and no fillers in the masks $`B_j`$. All displayed masks are available. Unused positions in the words remain zero. In (4) a label constantly zero can be removed from any mask. Its marginal change is affine on the others and vanishes on the pin, the pin with any one further label and the complementary pair without the pin, so it is identically zero. The remaining proof is unchanged, including (5) with $`m+2`$ free bits. Thus the full reading hull also needs $`2^{\Omega(d)}`$ facets, using its own facet slacks with $`H=0`$. The corresponding original negative face can have more coordinates than the reading hull. A bound on the hull's facets alone does not imply that many facets before projection.

For the direct model use the original $r$-slice argument itself to give $`2^{\Omega(n)}`$ intrinsic facets in the image on all pure readings for polynomial $b$. [DENSE's independent comparisons](../om-dense/signs.md) at `d160d8b453947997bafb1506471804a7badf7895` give a superpolynomial facet bound with a polylogarithmic loss in the exponent in this regime. Equation (2) removes that loss. The argument does not use the independent-comparison estimate.

## Scope

* With an arbitrary joint dictionary, one can apply the same proof directly to its columns, using $P$ for differences of **joint** losses and $M$ for the full space of joint column changes. Then $`e=0`$ works in (1). Indeed at each mixture all the displayed word differences are available exactly, at any one winning negative vertex. For (5) take mixed word differences at a fixed vertex. No rank theorem or restriction on $b$ is needed for this version, with $`a=b`$. The invisible space can differ from that of the negative factorization.
* GLUE proves a stronger count of distinct winner lists with many gaps, without limiting the invisible rank. Here only a binary choice is made at each item and selector. The change in (3) keeps the number of visible pivots linear, which matters in (2). The [SWITCH control](../om-switch/control.md) at `df6e7ee6b5e9cfcda98254dabf6634ff8b07ec04` realizes full spaces on a different list of signed matches using hidden variables. This argument imposes no general upper bound on their use. No claim is made that one of the displayed restrictions has a common negative winner.
* No decomposition, width cap, precision, unique optimizer, specified correction or fixed support across rows enters (1). The cost estimate (2) still allows an economical lift with large active invisible ranks on the required mixtures. A further step would have to charge reuse of the **first** recorded set after changing the restriction. Successive large visible ranks alone do not supply that charge. There is no gain above the counting order for the unrestricted minimum from this argument.

The rank input is independently checked at the cited revision. The other steps above are author arguments. Priority and independent review of (1) remain open.
