# One common winner can retain exponentially many orders

CONTACT · [slack](../../../../../../OBLIGATIONS.md) · author result following [the contact bound](flags.md) at `15d813443fb857d240d6baa1d1089a1da7453595`.

The polynomial construction there fixes weak signs of all bounded integer forms in each cell. How much of that is actually necessary? Use the same $`k=3r`$, $`d=\binom k2`$, price hull $P$ and [direct table](../../../../TRANSFER.md#1-the-actual-table). A weak sign allows zero together with either sign but forbids opposite strict signs.

* Even fixing the order of each pair of words in mode $01$ differing at **one** active label, within each closed optimizer cell, costs $`\Omega(k^3)`$ lift inequalities. For all integer forms of coefficient bound $`H\ge2`$ the cost is $`\Omega(d^2\log H)`$. Thus the specific comparison construction of the contact bound actually spends at least $`\Omega(d^3\log d)`$ inequalities at its stated $H$. These costs concern the image body, even after refitting its lift.
* Both counts come from full-support laws with fixed singletons. **All** their strict sign lists can coexist under a single unique optimizer after modifying **any** $Q$ at additive cost $`O(d)`$. The modification preserves the entire continuum of demands, even for the exact joint price $B$. It also works at additive cost $`O(d)`$ for $`a+\eta`$ alone, without an exact factorization premise.
* With the conditional polynomial budget from [the contact bound](flags.md#what-one-body-has-to-refine), even $`f=\eta=e=d`$ is consistent with that common optimizer. The contact bill need not increase at all.

This rules out requiring such orders on every low-cost representation. It leaves open a bound on the minimum joint cost, or on $`\min_Q(a+\eta)`$, beyond counting order.

## Inserting a cell at additive cost

Let $K$ be any full-dimensional simplex in $P$ (relative dimension $d-1$), with vertices $`w_i`$ and affine barycentric coordinates $`\lambda_i`$ for $`1\le i\le d`$. Prescribe any nonempty compact subset $U$ of its relative interior. Start with any body $Q$, translating one of its vertices to zero. This preserves deficits. Write $h$ for its support on the actual rows, so $`h\ge0`$. For a sufficiently large finite $L$ choose $`r_i`$ with reading $`-L\lambda_i`$ on this slice. This is possible since the pair frequencies have fixed nonzero sum and appear with reversed sign in the ambient price.

```math
 R=\mathrm{conv}\{r_i\},\qquad Q'=\mathrm{conv}(\{0\}\cup(Q+R)),\qquad
 \phi=-L\min_i\lambda_i,\qquad h'=\max(0,h+\phi).
```

The new zero point is a unique winner throughout $U$, since there $`\min_i\lambda_i`$ has positive minimum and $h$ is bounded. Its entire closed winning cell lies in $K$ because $`0\ge h+\phi\ge-L\lambda_i`$ for every $i$ there. Each other vertex has a fixed decomposition $`q+r_i`$ with $q$ an old vertex. Whenever it wins, $q$ wins on the original body, including at ties with zero.

The lift cost is at most $`a+d+1`$. Introduce $d$ nonnegative weights of sum at most one for the $`r_i`$, using their sum to homogenize the original lift and its affine projection. At zero sum the projected recession cone is zero since the old image is bounded. This allows arbitrary free equations and unbounded fibers.

For contacts, pull the old column factors back through $`(x,q+r_i)\mapsto(x,q)`$ and switch them off at the new zero vertex. On that vertex alone use $d$ terms with rows $`[\lambda_i]_+`$ and columns $`M_x(w_i)`$. Hence $`e(Q')\le e(Q)+d`$ and $`\eta(Q')\le\eta(Q)+d`$ separately. If necessary first interpolate a finite old cover over its cells. If some old vertex wins at the mixture, every vertex of the chosen cell decomposition used with positive mass is also a contact for it by nonnegative affine deficits. This justifies simultaneous interpolation under ties and covers all new cell vertices.

For **exact** joint payment start with width $b$ for $Q$. The following $d+2$ additional row functions suffice.

```math
 \Delta=h'-h-\phi,\qquad s_i=\phi+L\lambda_i,\qquad h'.
```

All are nonnegative. Old paired columns require their old factor columns plus $`\Delta+s_i`$. In particular the zero word at the translated old zero vertex already pays $h$. On the inserted vertex write $`m_i=M_x(w_i)`$ and increase $L$ in advance to dominate every sum $`\sum_i m_i`$. Then

```math
 M_x(w)+h'=
 \sum_i\frac{m_i}{L}(\Delta+h+s_i)
 +\left(1-\sum_i\frac{m_i}{L}\right)h'.
```

Indeed $`\Delta+h+s_i=h'+L\lambda_i`$. This works outside $K$ even with negative barycentric coordinates and pays every loser at its actual value. Thus $`a'+b'\le a+b+2d+3`$. The argument only uses the linearity of word losses and the common zero word.

## Two incompatible order requirements

Take $`m=\lfloor r/4\rfloor`$ and $`1\le l\le m`$ at sufficiently large $r$. Use a common core of $r-3$ labels, a pin $p$, a filler $f_0$, labels $`x_i^s,y_j^t`$ with $`1\le i,j\le m`$ and $`s,t\in\{0,1\}`$, and digits $`c_1,\dots,c_l`$. This fits in $3r$ labels. In addition to the core, each mask takes one triple below, with unnormalized masses as given. The parameters $`z_{ij}`$ vary in $`(0,1)`$.

| Triple | Mass |
|---|---|
| $`\{p,x_i^s,y_j^t\}`$ | $`z_{ij}`$ for $s=t$, otherwise $`1-z_{ij}`$ |
| $`\{f_0,x_i^0,c_u\}`$ | $`2^{-u}`$ |

The total $`Z=2m^2+m(1-2^{-l})`$ and every singleton are independent of the array. The masks have private pairs $`x_i^sy_j^t`$ or $`x_i^0 c_u`$. Their pair vectors are linearly independent, so extend them to a basis by original masks using [the triangular list](flags.md#one-law-against-arbitrary-redesign). Let $K$ be the convex hull of these $d$ masks in pair space. Thus the test is already on a simplex with an inexpensive exact payment. Even before this extension the [earlier deletion rule](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-peel.md) at `af28ad3b023e1458a2a48d836fe4fc93dbe14f5e` applies in one pass by testing presence of a $y$ or a digit.

### Neighboring words

For each pair $i,j$ and each subset $J$ of the digits, take mode $01$ and the active set consisting of $p$, $`y_j^0`$ and exactly the digits outside $J$. Compare with adding $`x_i^0`$. On a mask containing the added label the change at $t$ old hits is $t-1$ by the pure formula. Only the indicated pin triple at $i,j$ and the digit triples at $i$ for digits in $J$ contribute. Thus the difference is

```math
 Z^{-1}\left(z_{ij}-\sum_{u\in J}2^{-u}\right).
```

Set $`z_{ij}=(v_{ij}+1/2)2^{-l}`$ independently with $`0\le v_{ij}\lt2^l`$ integers. The thresholds are every multiple of $`2^{-l}`$ from zero through $`1-2^{-l}`$. The $`2^{lm^2}`$ arrays yield distinct strict sign lists, with absolute differences at least $`2^{-l-1}/Z`$. Taking $l=m$ gives the claimed cubic logarithm.

### Bounded integer forms

For integer $`H\ge2`$ put $`s=\lfloor m^2/2\rfloor`$. Designate $s$ array positions as references and $s$ others as free positions. In reference position $u$ use $`H^{-u}`$. In each free position independently use $`(v+1/2)H^{-s}`$ for $`0\le v\lt H^s`$. At each such position compare its private pair frequency of type $00$ against the sum of reference frequencies of type $00$ multiplied by digits from $0$ to $H-1$. These are integer forms with coefficient bound $H$. By positional notation this gives $`H^{s^2}`$ strict sign lists. Any unused position takes $1/2$.

### The same compact set and fixed marginals

First mix every row of both finite lists with a common small positive fraction of the uniform law on the $d$ defining masks of $K$. All rows now lie in its relative interior. Then mix them with a sufficiently small common positive fraction of the uniform law on **all** masks. By openness within the price hyperplane and finiteness all rows stay in the relative interior and all tested strict signs survive, even retaining half the original margins. Singletons are still identical across the combined list. Take its convex hull for $U$.

If each cell fixes the weak signs in one of these tests, rows from distinct strict lists in that test have disjoint winner sets. Each must have a winning vertex. Different projected vertices require different faces in a lift by exposure, and a lift of $a$ inequalities has at most $2^a$ faces by tight sets. Hence $`a\ge lm^2`$ or $`a\ge s^2\log_2 H`$ respectively. No count of switches along a segment or assumptions on cell vertices enter these bounds. In contrast [inserting the cell](#inserting-a-cell-at-additive-cost) puts **all** these rows at one optimizer with only the stated additive cost.

## No extra contact terms at the minimum

One can keep exactly $d$ contact products. For this step start with a triangulation of $P$ containing $K$ as a maximal simplex. Insert the remaining original vertices successively, coning the visible boundary simplices to the new vertex. Each new vertex is outside the hull so far by extremality. The portions added are the cones over the triangulated facets whose supporting inequalities are strictly violated. They cover the new part by following rays from the new point to their first entry into the old hull and taking closures. The first entry is unique, so their intersections are common faces. This keeps $K$ intact.

Use [Izmestiev, Klee and Novik, Theorem 3.1 and proof](https://arxiv.org/pdf/1512.04384v3#page=8), *Simplicial moves on balanced complexes*, v3, 30 August 2017, [Advances in Mathematics 320 (2017)](https://doi.org/10.1016/j.aim.2017.08.036). Here is the argument with control of coordinates. Give $K$ distinct colors $`0,\ldots,d-1`$ and every other vertex color zero. A face of dimension $t$ is dull if all its colors are less than $t$. Every initial monochromatic edge is dull. Subdivide an inclusion-maximal dull face $F$ stellarly at its mean, with new color $`t=\dim F`$. No new edge is monochromatic. Old vertices on $F$ have smaller colors and vertices in its link have color at least $t+1$ by maximality. No new face is dull. A new face consists of the new point, a proper subface of $F$ and a link face $G$. Its dimension is at most $`\dim(F\cup G)`$. If $G$ is empty the new color suffices. Otherwise some vertex of $G$ has color at least $`\dim(F\cup G)`$ by maximality.

Thus this terminates, never subdividing $K$. Every center added is the mean of **original vertices**, since no new face becomes dull. The resulting proper coloring uses $d$ colors and every maximal simplex has one vertex of each. The same $`H=(d-1)!\,d^{d-1}`$ as in [the comparison proof](flags.md#what-one-body-has-to-refine) suffices since each column denominator is at most $d$ and the original entries are binary. Take the comparison body refining this triangulation. Use the unconditional finite version or, **under the same V4 retained residual hypothesis**, its polynomial version. Now perform the insertion. Inherited cells still lie in their old simplices. The new cell lies in $K$. Hence the same color argument as in [the shared factor proof](flags.md#sharing-coefficients-across-every-optimizer) gives $`f(Q')=\eta(Q')=e(Q')=d`$ despite all the strict order changes inside a single cell.

## Evidence and scope

[Insertion.lean](Insertion.lean) checks inheritance, the new column identity and its remaining coefficient, inclusion at a win, retention of old contacts, toggling and strict separation. Six axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. [insertion.py](insertion.py) with [checks.py](checks.py) checks 131,072 adjacent comparisons over 4,096 arrays with fixed marginals, all sign lists for two free and two reference positions in bases 2, 3, 5 and 7, and 258,336 entry identities in a four-mask example with 237 tie rows, 217 strict new wins and 170 losses. The geometry, bit bounds, application to arbitrary lifts and asymptotics are by hand.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-contact
python3 -B "$d/insertion.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Insertion.lean")
node graph/github_math.cjs "$d/insertion.md"
```

[SWITCH](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch/orders.md) at `abe47e4e2c8e31489bbe56b7d865fbd8af47e959` distinguishes winner lists with zeros at fixed singletons. [GLUE](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/order.md) at `a9297d2078f3a32494de7bfc94935ea366c439b3` charges a common order of individual edges. Here signs of differences of nonzero word losses or general linear readings can vary much more, even on one cell. I checked the primary coloring proof above and compared semantic program and history hits under insertion, refinement and order tests. On the [previous academic snapshots](flags.md#checks-and-attribution), the coloring paper had one Crossref match under arXiv and no resolved S2AG identifier under arXiv or the journal DOI. Citation coverage, priority and independent review remain open.
