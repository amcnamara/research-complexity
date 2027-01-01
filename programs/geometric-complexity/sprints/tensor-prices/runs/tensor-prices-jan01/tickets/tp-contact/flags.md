# Exactly one contact term per pair coordinate

CONTACT · [slack](../../../../../../OBLIGATIONS.md) · [tensor prices](../../../../TRANSFER.md#5-contact-reduction-after-arbitrary-dilation) · author result, 1 January 2027.

Write $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$ and $`d=\binom k2`$. Use every mask law, every word, and all vertices and ties of the designer's one real polytope $Q$. Let $f$ be the fractional rectangle cost on positive contacts, $\eta$ the dominated numerical cost with excess permitted there, and $e$ the least number of nonnegative rank-one terms whose **sum equals** the word losses on contacts. In all three cases off-contact entries are free. Then

```math
 d\ \le\ f(Q)\ \le\ \eta(Q)\ \le\ e(Q).
```

**All three equalities are attainable together.** The construction even has continuous row coefficients on the entire price hull and works simultaneously for every nonnegative affine loss there. Attainability by some finite lift is unconditional. With the retained comparison premise of [V4](../../../../../../LITERATURE.md#virtual-formulations) one such $Q$ has polynomial extension complexity. This rules out a superpolynomial lower bound by **any** law on contacts under that premise. It still leaves room for a lower bound above counting order on the sum with $`\mathrm{xc}(Q)`$.

The [estimate with losers](#adding-back-losers) also gives a polynomial ceiling under V4 for the **exact weighted** self-scaled gauge on all entries after one dilation. The number of terms in that equality may be large.

## One law against arbitrary redesign

Write $w$ for the vector of pair frequencies on the $k$ labels, $P$ for the convex hull of the pure pair vectors and $`M_x(w)`$ for the loss of word $x$. In the [direct model](../../../../../objective-mixtures/MODEL.md) the pure loss at $A$ with $`j=|A\cap V|`$ active labels is $`t(1-s)+(s-t)j+\binom j2`$. It is affine after mixing in pair coordinates since summing incident frequencies gives $r-1$ times the singleton marginal. The sum of all pair frequencies is $`\binom r2`$, so each affine form is the restriction of a linear one.

Take the full exchange list in [KERNEL, exact independence](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/averaging.md#exact-independence-with-larger-intersections-unspecified) at `f95bbff76c505235f8886bafb8b62c089fdaf130`. Here individual words give triangularity, without signed differences. Fix a base mask $B$ with complement $O$, a pair $`R_0\subset B`$ and a pair $`P_0\subset O`$. In each line take all listed masks once, in any order within the line.

| Mask | Mode $st$ | Active labels $V$ |
|---|---|---|
| $B$ | $01$ | $`\varnothing`$ |
| $`(B\setminus\{i\})\cup\{j\}`$, $`i\in B,j\in O`$ | $01$ | $`\{i\}\cup(O\setminus\{j\})`$ |
| $`(B\setminus R)\cup P_0`$, $`R\in\binom B2`$ | $01$ | $R$ |
| $`(B\setminus R_0)\cup Y`$, $`Y\in\binom O2\setminus\{P_0\}`$ | $00$ | $Y$ |

Each displayed word has loss one on its mask and zero on every earlier mask. Indeed mode $01$ vanishes at one and two hits. A different single exchange either leaves $i$ or inserts a label of $`O\setminus\{j\}`$ or both. Before removal of $R$ at least one of its two labels survives. No earlier mask contains both labels of $Y$ at its step. The length is $`1+r|O|+\binom r2+\binom{|O|}2-1=d`$. In particular $P$ has affine dimension $d-1$ by linear independence of these pair vectors.

Choose one vertex $q$ of $Q$ lexicographically maximizing the sequence of readings on the listed masks $`A_1,\dots,A_d`$. For each $i$ take the law on its prefix with weights proportional to $`1,\rho,\ldots,\rho^{i-1}`$. One sufficiently small $`\rho\gt0`$ makes $q$ a winner on **every** prefix. For each competitor and prefix the first nonzero coefficient in the reading difference is positive or the entire polynomial vanishes. There are finitely many tests. The same $q$ is used in every word column. On this square of contacts the diagonal is positive and every entry above it is zero.

This also supplies one law on the sprint's finite table, even with arbitrary new cell vertices. Express each prefix as a convex combination of vertices of the closed optimizer cell of $q$ in the probability simplex. Some constituent retains its positive diagonal entry and all constituents used retain each required zero, by nonnegativity and affinity. Replace the prefix by such a constituent. Use the uniform law on these $d$ diagonal entries. A legal rectangle meets at most one. Every dominated atom has expected ratio to the loss at most $1/d$, even if unbounded off contacts. Summing gives the claimed lower bound with arbitrary nonnegative weights and excess. The other two inequalities follow by taking positive supports and by using unit weights.

## Sharing coefficients across every optimizer

Take a triangulation of $P$ by flags of nonempty faces. For each face $F$ of dimension $i$ choose $i+1$ affinely independent original vertices in it and let $`z_F`$ be their average. This point is in its relative interior since no proper face contains them all. Inductively triangulate each face by coning its already triangulated boundary to this point. The choices agree on intersections. Maximal simplices have one point of each color $`i=0,\ldots,d-1`$, the dimension of its face. Compare the color convention of [FAN, Boolean labels](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-fan-order/order.md) at `73f31f4dfa139370a07ddc454445ca644e714b5d`.

Suppose **each nonempty closed optimizer cell**, mapped to $P$, is contained in some maximal simplex. It can be a proper subset, with new vertices anywhere. For each $q$ with nonempty cell fix such a simplex, writing $`z_{qi}`$ for its point of color $i$. An empty cell can use any simplex. Define $`u_i(w)`$ as the barycentric coefficient of color $i$ in **any** maximal simplex containing $w$. These functions are well defined and continuous. On an intersection only the common vertices can have nonzero coefficients, with the same colors and weights. Use just the following $d$ terms on the whole table.

```math
      A_i(w,x,q)=u_i(w) M_x(z_{qi}),\qquad W(w,x,q)=\sum_{i=0}^{d-1} A_i(w,x,q).
```

They are finite, nonnegative, and rank at most one across the row versus paired column. At every contact $`W=M_x(w)`$ by affinity, including simultaneous ties of arbitrarily many vertices. All off-contact values are defined too. Neither the number of simplices nor the complexity of evaluating these factors is a rank charge. The cost of forcing the containment **is** a lift charge.

## What one body has to refine

In a maximal simplex clear denominators of its center columns by multiplying the column of color $i$ by $i+1$. The resulting square matrix is invertible by affine independence and constant nonzero coordinate sum before clearing. The homogeneous halfspaces of its cone have integer normals given by signed rows of the adjugate with entries bounded by $`H=(d-1)!\,d^{d-1}`$. Intersect this cone with $P$ to recover precisely that simplex. Therefore it suffices that every integer form with coefficients bounded by $H$ have a **fixed weak sign** throughout each optimizer cell. Indeed take a relative interior point of the image cell and a simplex containing it. A facet form positive there stays nonnegative. A form zero there with fixed weak sign vanishes throughout the cell, by extending each segment through the point. This proves containment even if only a lower-dimensional cell occurs.

Unconditionally take the sum of segments from zero to every such normal, embedded with reversed sign in the physical pair slots so the reading is the dot product with $w$. Each summand has affine support on every cell of the sum, by nonnegativity of convexity gaps. This forces the sign and costs at most $`2(2H+1)^d`$ inequalities.

**Polynomial alternative, conditional on V4.** I use the intermediate comparison hypothesis from [SWITCH](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-local/local.md) at `44004eeb7de810d77bfb8cfa4e45a647eddef017` and the [regional review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-local/review.md#exact-geometric-input-and-cost) at `9f1847f9ed55d239d322a771bdcab9d1b8062e2c`, increasing the coefficient bit length as in [the precision test](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-column-precision.md) at `bbe6cf5991541041ed4eeb7924070effb6b6db4c`. The external premise is Black, Hertrich, Kober, Loho and Stargalla, *Two linear programs suffice for polynomial-time optimization*, Hexagon v1, 4 December 2026, EXTERNAL-PREPRINT, [Lemma 4.3](https://hexagonmath.org/pdf/2612.00451v1#page=10), [(27)](https://hexagonmath.org/pdf/2612.00451v1#page=18), [Lemmas 8.1, 8.3 and Proposition 8.5](https://hexagonmath.org/pdf/2612.00451v1#page=19). I checked the source statements and the intermediate signal use. I do not assume that any optimizing function for $P$ is cheap.

Here is the precise input and deduction. For a power of two $`U\ge H`$ with $`\log U=O(d\log d)`$ put $`B_*=2dU`$ and $`C=2(8B_*+1)`$. Retain the unsimplified zero-function graphs. The hypothesis supplies polynomially many homogeneous linear and binary maximum gates in $d,\log U$ in total. At every price some copy with residuals $`R_0=w`$ and $`a_i=\|R_{i-1}\|_\infty`$ has a finite label consisting of $`h\le d`$ nonzero rounds, positive integers $`q_i`$ and integer vectors $`v_i`$ from finite ranges, with

```math
 R_i=q_i R_{i-1}-a_i v_i,\qquad C a_{i+1}\lt a_i\quad(1\le i\le h),\qquad R_h=0.
```

Retain also every $`[Ca_{i+1}-a_i]_+`$ and the norms. Make all signals affine on common cells as in the regional review. Explicitly write each signal as a difference of convex pieces, splitting signs at linear gates and using $`\max(A-B,E-F)=\max(A+F,E+B)-(B+F)`$. Sum all new convex maxima. An epigraph system minimizes the sum of the gate variables subject to the two lower bounds per maximum, with nonnegative coefficients on earlier variables. Exact evaluation minimizes every variable by induction. By linear programming duality its value is a support function with two nonnegative dual variables per maximum and free equations. The projected image is bounded since the support is finite in every direction. Use that image with reversed pair slots for $Q$. With $g$ maxima this costs at most $2g$ inequalities. Vanishing of each convexity gap on a cell makes all original signals affine there.

On each nonempty cell a single label works on an affinely spanning subset, since finitely many proper affine subspaces cannot cover a relative open set. Thus the residual equations, termination and vanishing of the added positive parts hold throughout, now with weak contraction. For any tested form $b$ take the first $i$ with $`b^\top v_i\ne0`$. Throughout the cell

```math
  (q_1\cdots q_i)b^\top w=a_i b^\top v_i+b^\top R_i,\qquad
  |b^\top R_i|\le B_* a_{i+1}\le B_* a_i/C .
```

The integer has magnitude at least one, giving the required weak sign even at vanishing scale. If there is no such index, termination gives zero throughout. This uses one common graph and adds no gate for any individual simplex, word or form. The large bit allowance is needed by this proof. The polynomial bound does not imply counting cost.

## Adding back losers

This part works on any $Q$ admitting a nonnegative contact completion $W$ with $e$ terms. On the finite vertex rows of [Section 1](../../../../TRANSFER.md#1-the-actual-table) take $`0\lt\delta\lt1/2`$. One finite $`L\ge1`$ makes $`|M-W|\le\delta LT`$ everywhere, because the difference vanishes on contacts and $T$ is strictly positive elsewhere. Interpolate all rows on closed cells using common weights. This extends the bound and the same terms to the continuum. In the flag construction $W$ is already affine on each cell. Write $`S_L=M+LT`$ and $`a=\mathrm{xc}(Q)`$. Then

```math
 Y=W+(1-\delta)LT,\qquad
 0\le S_L-Y\le 2\delta LT\le 2\delta S_L,\qquad
 \mathrm{rank}_+(Y)\le e+a .
```

Indeed a fixed preimage per vertex and supporting multipliers of a real lift pay all of $T$ in $a$ terms, with free equations and unbounded fibers allowed. Thus $Y$ is an entrywise relative approximation from below with **all contacts exact**, at any prescribed positive tolerance after dilation. To obtain exact weighted equality, split $`S_L-Y`$ on the finite list $I$ by rows. Divide each piece by $`2\delta`$ to get a dominated atom and give it weight $`2\delta`$. They remain dominated after interpolation. The terms of $Y$ are already dominated. Thus the [Fawzi–Parrilo gauge](https://arxiv.org/pdf/1404.3240#page=6) with equality satisfies

```math
 c(S_L)\le\tau_+(S_L)\le e+a+2\delta |I|,\qquad
 \inf_{L\ge1}\tau_+(S_L)\le e+a.
```

The list is independent of positive dilation. For the polynomial body choose $`\delta\le1/(4|I|)`$ once. Products of the same weighted atoms also bound the gauge on every tensor power by the corresponding power of $`d+a+1/2`$. No vanishing parameter with the power is needed. Neither this argument nor [inequality (1)](../../../../TRANSFER.md#5-contact-reduction-after-arbitrary-dilation) bounds the number of small correction terms. That is the first missing implication for exact nonnegative rank. The [minimal-support criterion](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-supports.md) requires one refit paying every losing column as well. No bound for arbitrary signed objectives or decision problems follows.

## Stress tests from the earlier sprint

First, on the [low moment rank body and all uniform segments](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md) at `73eda8e451684e494278509b412b321342d633b1`, restricting the proposed exact factors to contacts already bounds the price by $`2^b k^{O(1)}`$ at rank cap $b$. This includes arbitrarily small positive mixing weights and boundary segments. Second, on the [deletion body](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-peel.md) at `af28ad3b023e1458a2a48d836fe4fc93dbe14f5e` the analogous bound is $`O(k^5)`$ on all its specified supports. These comparisons take their promised bounds as given. Pure rows at distinct unique winners would be especially weak evidence for a larger price. One constant row factor with a separate loss profile at each such winner pays that entire restriction.

A law outside both promises for large $r$ is uniform on the cyclic intervals of length $r$ on $2r$ labels, leaving $r$ labels unused. The first $r$ consecutive masks are independent by their distinct left endpoints without wraparound. Even with logarithmically many designated exceptions, a positive admissible background would have disagreement zero outside the exceptions by two unused labels. All nonexceptional marginals of the background would then vanish, impossible at mask size $r$. The positive tail would have to carry the whole moment rank. At every used label the intervals passing presence or absence include two differing by $r-1$ exchanges. For unused labels any nonempty test admits disjoint intervals. Hence no first deletion works for $`r\ge4`$. A qualifying alternative support would have unique representation by the deletion argument, ruling out this second representation.

The refinement works here and on both earlier domains together. It can even be **added** to both proposed bodies. Fix a decomposition for each vertex of the Minkowski sum. Every component wins at every contact there because deficits are nonnegative and add. The same simplex assigned to the refinement component works at all those rows, and the lift costs add by taking products. This does not assert coverage by either original body alone. No counting of switch directions or original-vertex assumption enters the argument.

## Checks and attribution

[Contacts.lean](Contacts.lean) verifies the agreement calculation, extension of a weak sign, diagonal exclusion, the fractional bill from normalized usages and the correction estimate. Five axiom reports used only `propext`, `Classical.choice` and `Quot.sound` at trust zero. Geometry, the external premise and assembly are hand arguments. [checks.py](checks.py) verifies 575,631 triangular entries for $`3\le r\le12`$. On four masks with two common labels at $r=3$, sorting their private pair masses gives a permutahedron with 24 orders. The test checks 835,584 entries including 204,800 contacts at ties and other rows. The completion is high on 125,184 losers and low on 125,184. This is a restricted fixture, not a simulation of V4.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-contact
python3 -B "$d/checks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Contacts.lean")
node graph/github_math.cjs "$d/flags.md"
```

The [exposed-list result](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-exposed-list.md) at `2173c2fce101ebd5ab06d2ebff9d8ccc6a3b61b5` pays every loss on a retained list under V4. Here the columns keep even boundary-only vertices and use dimension colors for simultaneous equality at their contacts. The gauge comparison uses the definition from Fawzi and Parrilo, [Mathematical Programming 158 (2016), Section 2](https://doi.org/10.1007/s10107-015-0937-7), and the small-weight distinction from [Section 4](../../../../TRANSFER.md#4-a-numerical-obstruction-at-a-fixed-law). I checked the preprint definition, program and history matches for shared factors, flags and contact prices, and the academic index for both the journal and arXiv identifiers. The local history warned of staleness. The arXiv supplement ran through 29 December 2026, S2AG CS v2 through 10 November with citations from 2020, Crossref to arXiv through July. The two identifiers returned eight S2 citing records, zero S2 reference records and four Crossref matches. The V4 title did not resolve there. Edition and later citation coverage are incomplete. Independent review and priority are open.
