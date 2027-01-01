# Many independent subset tests in one neighborhood

**Author result for [slack](../../../../../../OBLIGATIONS.md).** Suppose the width $b$ of the [full mixture table](../../../../MODEL.md) is polynomial in $n$. At **every** pure price, arbitrarily close mixtures must expose at least

```math
              2^{\,n^{2-o(1)}}
```

pairwise disjoint winning faces of the added body $Q$, all inside the pure winning face. This remains true in a region keeping an additional prescribed test word from the construction tight. The proof packs nearly quadratically many independent choices in one mixture. It will be important that the same factors must cover them all. Cell count alone supplies only its logarithm as a lower bound on inequalities.

Use the [direct checks](cube.md#checks-on-the-model) at `54b4f41ec6d4a88aedce4147bbfa309058a097cd`. Fix arbitrary real $Q$ and a nonnegative factorization covering every mixture, word and negative vertex. Arbitrary optimizer changes, tied faces, redundant factors, signed kernel corrections and high width of the underlying spaces are allowed. Our applications only take submatrices. No lower bound is inherited from the full sum.

## An array in the permitted simplex

Fix the pure $r$-mask $A_0$ first. Reserve its labels as a pin and $r-1$ fillers. All test words have $`(s,t)=(0,1)`$, include the pin and omit all fillers. We have $2r$ other labels. Choose integers $`m\le r-2`$, $`d\ge1`$, $`L\ge2`$ with

```math
             2L^d + m((m+1)L)^d\le 2r.                         \qquad (1)
```

Use two disjoint sets of selector labels each indexed by the grid $`\{0,\ldots,L-1\}^d`$. Take all ordered pairs $`e=(u,v)`$ of grid points with $`\|v-u\|^2=R`$ for a most frequent squared distance $R$. Call them slots. There are

```math
             N\ge L^{2d}/(1+d(L-1)^2)                            \qquad (2)
```

slots. The remaining labels are indexed by an integer position $`1\le p\le m`$ and the coordinates of an interpolation point. Slot $e$ uses

```math
           z_p(e)=(p,(m+1-p)u+p v).
```

Each grid coordinate in this expression has at most $`(m+1)L`$ possibilities. Distinct slots share at most one such label because two interpolation values determine the endpoints.

If $`e'=(u',v')\ne e`$ shares a label with $e$, put $`\tau=p/(m+1)`$. Then

```math
 v-u'=(1-\tau)(v-u)+\tau(v'-u').
```

The two displacement vectors differ, since otherwise equality at the interpolation point would give identical endpoints. Thus $`\|v-u'\|^2\lt R`$ by strict convexity, and likewise $`\|v'-u\|^2\lt R`$. Neither crossed pair is a slot. In particular $`u\ne u'`$ and $`v\ne v'`$. This is the induced matching property used below.

For each slot $e$ and $`J\subseteq[m]`$ use the mask $`A(e,J)`$ comprising the left selector $u$, the right selector $v$ and $`z_p(e)`$ for $`p\in J`$. Pad to size $r$ with the first available fillers in a fixed order. At slot $e$ and $`Y\subseteq[m]`$ use word $`x(e,Y)`$ with the pin, the data labels $`z_p(e)`$ for $`p\in Y`$ and the following selectors.

* Include all right selectors other than $v$.
* Include every left selector $`u'\ne u`$ for which $`(u',v)`$ is a slot.

For its **own** mask this word has exactly $`|J\cap Y|`$ hits. For a **different** slot the selector count is one or two. If the right selector agrees the left contributes one. Otherwise the right contributes one. In the only case where an extra data hit is possible the crossed pair is absent, so the left contributes zero and the right one. Thus every other slot has zero loss for every choice of its mask. This also distinguishes test words at different slots by their losses.

Let $`\mathbf J=(J_e)_e`$ vary over all arrays. With $`0\lt\theta\le1`$ put

```math
 \lambda_{\mathbf J}=(1-\theta)\delta_{A_0}
               +\frac{\theta}{N}\sum_e\delta_{A(e,J_e)}.
```

On **every** test word the target loss is precisely

```math
           H_{\mathbf J}(x(e,Y))=\frac{\theta}{N}g(|J_e\cap Y|).       \qquad (3)
```

These are actual distributions on the given masks, with the original zero word as a common winner. The anchor also gives zero loss to every test word. Write $\Delta$ here for the mask simplex. For any fixed $Q$, take $\theta$ small enough that throughout the entire scaled simplex $`(1-\theta)\delta_{A_0}+\theta\Delta`$ only vertices in the anchor winning face can win. Each other vertex has a strict gap at the anchor and the finitely many pure readings are bounded. This works for all smaller positive scales too.

## A counting lemma with one shared name

Take $m$ divisible by three and use the layer $`|J_e|=m/3`$ independently at each slot. Suppose a subfamily of arrays has the following property. At each slot, after projecting to that slot, $b$ rectangles cover its disjoint pairs with all subsets $Y$ while avoiding every singleton intersection. These are allowed to be different rectangles at different slots. Then the fraction of all arrays in this subfamily is at most

```math
          \beta^N,\qquad \beta=b(m+1)(2/3)^m.                         \qquad (4)
```

Indeed, each projected row has $`2^{2m/3}`$ disjoint columns. The [rectangle count](cube.md#which-rows-break-this-completion) gives at most $`b2^m`$ disjoint pairs per projection. And $`\binom{m}{m/3}2^{2m/3}\ge 3^m/(m+1)`$ by taking a largest term in the binomial expansion. Multiply the bounds on the sizes of the projections. No conditional independence of rows inside the subfamily is used. If there are $M$ possible names, each defining such a subfamily, their union costs at most $`M\beta^N`$. It matters that one name works at **all** slots of an array.

Take as a name one point $`q\in Q`$. On all arrays it wins, restricting to the same $q$ removes the negative losses in (3). For each projected row choose one realizing array. Positivity of a row and column factor gives the required rectangles. For a nonvertex use one fixed convex decomposition throughout. Consequently **any fixed point wins at most a fraction $`\beta^N`$**. This argument still works with arbitrary positive weights on the chosen masks, since it uses only zero and strictly positive target losses.

## Optimizer cells and rates

In any simplex of mixtures under consideration, group negative vertices with identical affine readings on its affine hull. At a generic relative interior point exactly one class wins. The closures of the resulting full-dimensional regions cover the simplex by finiteness. A representative vertex of a class wins on its entire closed region. Distinct generic winning classes give disjoint faces of $Q$ since an intersection would contain a common vertex. Cover the arrays by these regions, using the vertex bound above. There are at least $`\beta^{-N}`$ generic winning classes in the scaled simplex.

One can also fix a slot $e$ and a word $`x(e,Y)`$ with nonempty $Y$. Use only masks hitting that word once or twice, including the anchor. Freeze $`J_e`$ to any singleton in $Y$, leaving all other slot choices in the layer. All these distributions are in the scaled simplex on those masks, by the cross-slot check. The same proof gives $`\beta^{-(N-1)}`$ generic winning classes **relative to this tie region**. In both statements, the generic cells covering boundary arrays can lose some of the boundary ties. The representative remains optimal on the closure, which is the direction needed for counting.

For $`b\le n^P`$ with fixed $P$, take $m$ the first multiple of three at least $`8(P+1)\log_2 n`$. Then $`\beta\le 2^{-m/4}`$ eventually. Take

```math
 d=\left\lfloor\sqrt{\frac{\log r}{\log\log r}}\right\rfloor,\qquad
 L=\left\lfloor\frac{(r/m)^{1/d}}{m+1}\right\rfloor
```

for sufficiently large $r$. Then $`L\to\infty`$ and (1) holds, since the second term is at most $r$ and $`2L^d\le2r/m`$. By (2), bounding the floor loss in $L$ by a factor two,

```math
 \begin{aligned}
 \log N&\ge 2\log r-O\big(\log m+d\log(m+1)+\log d+\log L\big),\\[0pt]
 N&\ge r^2\exp\big(-O_P(\sqrt{\log r\log\log r})\big).
 \end{aligned}
```

This proves the claimed exponent. It also shows how much is lost in passing from an order array to independent subset tests. There is no claim of $`\Omega(D\log D)`$ distinct indices here. A polytope with $a$ lifting inequalities can have up to $2^a$ faces, since lifted exposed faces are distinguished by tight sets and different image faces have different inverse images.

## Comparison and checks

The interpolation geometry is a grid version of [Erdős, Frankl and Rödl, 1986, Section 5, Claim 5.2 and the proof of (5)](https://users.renyi.hu/~p_erdos/1986-17.pdf#page=5). They use an equal-norm layer and arithmetic progressions in separate parts. See also the distance bands of [Alon, Moitra and Sudakov, 2013, Section 2.1](https://people.math.ethz.ch/~sudakovb/induced-matchings.pdf#page=4). We need only exclusion of the two crossed edges at each shared intermediate label, and track a growing number of positions directly. The use here is the asymmetric selector choice that forces one or two hits on all wrong slots.

At `8260d9f6d8e0fdb95caf9871c93a1034d85aece1` the [tied-swaps proof, Sections 2 and 5](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-tied-swaps.md) already uses independent slot projections. Its product bits and specially extended facets cannot be assumed in the direct simplex. The [earlier mixture comparison](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) uses one varying subset with fixed frequencies. Here the single-label frequencies may change. The [order comparison](../om-split/orders.md) at `cf47aff1990803018b363831c81ca6c15104c773` uses a different selector system for permutations and a single extra subset. Its support count and the cell bound here have different conclusions.

[Grid.lean](Grid.lean) checks the crossed coordinate, strict squared-norm inequality, two-point uniqueness and summing the slot losses given off-slot hits. Lean 4.19.0, trust zero, reported only `propext`, `Classical.choice` and `Quot.sound`. [Integer replay](grid.py) checks all own and cross hits of three fixtures with 16, 10 and 48 slots, including 43 intersecting pairs of distinct slots. The budget, general embedding, cell geometry and counting are by hand. Priority and independent review are open.

```sh
T=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-overlap
python3 -B "$T/grid.py"
node graph/github_math.cjs "$T/grid.md"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/Grid.lean")
```
