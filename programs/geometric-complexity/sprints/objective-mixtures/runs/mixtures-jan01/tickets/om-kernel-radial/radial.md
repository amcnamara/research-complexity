# The cost of the normalized word on the centered body

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · 1 January 2027.** Fix exactly the [centered addition (3)](../om-kernel-boundary/center.md#a-fixed-comparison-on-differences) and $`r\ge3`$. With a free common shift the normalized columns and the best joint table on a positive dilation of that addition have the **same price to within one lift of the addition**. With no shift the normalized columns have exactly the price of the whole unshifted word table. With an arbitrary positive shift the different zero sets on a single proper face already force width $`\Omega(r^3)`$. This last estimate is compatible with polynomial width.

## Domain and premises

In the [direct model](../../../../MODEL.md), $`r=\lfloor n/12\rfloor`$, $k=3r$, $`d=\binom k2`$. A row is the pair-frequency vector $w$ of a probability mixture over $r$-subsets $A$ of the labels. Use all these rows, denoting their polytope by $P$. At a pure row the loss at word $`x=(s,t,V)`$, with $`j=|V\cap A|`$, is

```math
 t(1-s)+(s-t)j+\binom j2
     =(s-t+j)(s-t+j-1)/2\ge0 .
```

The factors are consecutive integers. Averaging gives $G_x(w)$, and the known zero word has loss zero throughout. Single frequencies are incident pair sums divided by $r-1$, and total pair mass is $`\binom r2`$. Hence $G_x$ is a linear form in $w$, with homogeneous coefficients as in [the centered proof](../om-kernel-boundary/center.md#a-fixed-comparison-on-differences). Pair words give the coordinates. The pure rows span pair space by the exchanges there. Write $`o=h e`$ for the uniform mixture, $`e=\mathbf1`$, $`h=\binom r2/d`$. It lies in the relative interior of $P$ in its mass hyperplane. Write $`E_x=G_x(o)/h`$, the coefficient sum, positive for every nonzero form. We never need $e$ as an extra test.

For any negative body, the sum support on this family is its support. Fix a lift preimage per sum of a word point and a negative vertex. Supporting multipliers pay their joint deficits by the inequality slacks, even for free equations and unbounded fibers since the image maximum is finite and attained. Thus $`B(n)\le V(C_n)`$, giving no lower transfer to $B$. For the [specified earlier readings](../om-kernel/segment.md#model-and-scope-check), both displays span just the quadratic restrictions by the single and pair slots here, and by the second-part word differences and quadratic extensions there. Linear sections preserve negative readings and the other part costs one more fixed target factor. This comparison is for **one fixed order only**.

For $L$ use the [inheritance review](../om-check-inherit/review.md#checking-the-fixed-auxiliary-body) and [normalized word assertion (8)](../om-kernel-boundary/tests.md#a-common-minimum-on-every-closed-cell) as published at `e9ff5e8c031554319fbde7f3814c1784cfe371fa`. Their external input is V4, Black, Hertrich, Kober, Loho and Stargalla, Hexagon v1, restricted to the supplied zero-function comparison geometry. We use the following consequences only.

* $`a=\mathrm{xc}(L)`$ is polynomial. All vertices tie at $o$, and each wins strictly on some open set in $P$. The deficit $`T_l(w)=h_L(w)-w^\top l`$ in reading coordinates has common width at most $a$ over all $l$, by the same lift argument.
* For each vertex $l$ a normalized form $`c_l=G_{z_l}/E_{z_l}`$ agrees on its entire closed winning cell with the least nonzero-form normalized value $`\phi`$. Labels tied throughout such a cell give identical forms by spanning. No choice of tie representative affects the table.
* For every $x,l$ there are fixed $`\beta_{lxj}\ge0`$, indexed by the vertices $j$ of $L$, such that on **all** actual rows

```math
        G_x-E_xc_l=\sum_j\beta_{lxj}(T_j-T_l).                    \qquad (1)
```

Indeed multiply each nonradial coordinate in [equations (5)–(7)](../om-kernel-boundary/center.md#inheritance-and-the-common-bill) by its nonnegative word entry and sum. This uses the cone identity of that proof, so a negative value of the left side away from the cell poses no problem. Take zero coefficients for the zero forms.

## Equality of orders

Write $`A_M(w,l)=c_l(w)+M T_l(w)`$ and $`S_\gamma(w,x,l)=G_x(w)+\gamma T_l(w)`$. With exact real nonnegative rank and freely chosen common scales, put
```math
 D=\min_{M\ge0}\mathrm{rank}_+ A_M,\qquad
 J=\min_{\gamma\gt0}\mathrm{rank}_+ S_\gamma .
```
The finite widths take integer values. Then
```math
                       D\le J\le D+a .                              \qquad (2)
```
For any $`\gamma\gt0`$, take $`M\ge\max_l\gamma/E_{z_l}`$. The two columns at the **same** vertex suffice,
```math
     A_M(l)= S_\gamma(z_l,l)/E_{z_l}
            +(M-\gamma/E_{z_l})S_\gamma(0,l)/\gamma .
```
Conversely take any $`M\ge0`$ and one positive $`\gamma`$ at least every $`E_x M+\sum_j\beta_{lxj}`$. Equation (1) gives
```math
 S_\gamma(x,l)=E_x A_M(l)+\sum_j\beta_{lxj}T_j
                   +\left(\gamma-E_x M-\sum_j\beta_{lxj}\right)T_l .
```
One copy of the $a$ lift functions suffices for **all** residuals, all words including zero, and every tie or loss. The proof acts on the finished entries and permits arbitrary factorizations, optimizer changes and signed corrections invisible in the entries. It assumes no starting joint table. Including the physical lift on a dilation gives total cost $`a+J`$, so $`B(n)\le D+2a`$. A lower bound on $D$ concerns only dilations of this $L$.

Every deficit and normalized column interpolates on each closed winning cell. Its finitely many vertices therefore suffice as rows, since row factors can be interpolated by the same convex coefficients, with any containing cell chosen on ties. Also
```math
        A_M((1-t)o+t w)=(1-t)h\mathbf1^\top+t A_M(w)
                            \quad(0\le t\le1).                     \qquad (3)
```
Every noncentral point lies on such a segment to the relative boundary of $P$. Thus the boundary rank differs from the full rank by at most one. No positive margin along the segment is required. On a word-tight endpoint each winning normalized column vanishes, hence all those columns decay at the same rate toward that endpoint from $o$.

## Zero and bounded shifts

Let $K$ be the convex hull of the normalized nonzero word forms. Every vertex of $K$ occurs as $c_l$. Indeed, all the forms agree at $o$. For a vertex, a strict separating functional from the other distinct forms can be taken tangent to the mass hyperplane by subtracting its mean. A sufficiently small displacement in that direction from $o$ lies in $P$ and makes that form uniquely least. At this actual row **every** winner has the specified form. Hence
```math
             \mathrm{rank}_+ A_0=\mathrm{rank}_+ G.                      \qquad (4)
```
One inequality is column selection and scaling. For the other every $G_x$ is a nonnegative combination of the columns with total coefficient $E_x$. Compare [the uncentered result, section 5](../om-dual-losers/payment.md#5-why-a-separate-payment-costs-exponentially-much), where boundary-only vertices play a special role. None occur here.

In particular take $r$ variable labels, arbitrary subsets $I,J$ of them, a pure mask given by $I$ padded to size $r$ on separate labels and the $01$ word on $J$. These entries are $`(|I\cap J|-1)(|I\cap J|-2)/2`$. Covering disjoint pairs while avoiding single hits forces at least $`(3/2)^r`$ products by [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543#page=3). This floor for (4) is elementary and requires no robustness hypothesis.

For a second estimate write $`E_*=\max_x E_x`$, $`T_*=\max_{w\in P,l}T_l(w)`$. Suppose for some fixed $`0\lt\eta\lt1`$ that $`M E_*T_*\le 1-\eta`$. Apply the very same combinations to $A_M$ as in (4). The resulting entries are between $G_x$ and $`G_x+1-\eta`$. Restrict to $`4b-1\le r`$ variable positions with $`b=\lfloor(r+1)/4\rfloor`$ and to $b$-subsets on both sides. For the uniform disjoint and single-hit averages $`D_0,D_1`$ the resulting matrix $F$ satisfies
```math
 (1-\eta/2)D_0(F)-D_1(F)\ge \eta/2 .
```
On these two layers each nonnegative summand of $F$ is bounded by two. Applying [Braun, Fiorini, Pokutta and Steurer, Lemma 4, equation (5)](https://arxiv.org/pdf/1204.0957#page=10) to each product with parameter $`\eta/2`$ and summing gives
```math
        \mathrm{rank}_+ A_M\ge \mathrm{rank}_+ F
             \ge(\eta/4) 2^{\eta^2 b/(64\ln 2)-O(\log b)} .
```
This tolerates unequal perturbations. It is a bound on **scaled** deficits. A dilation may leave the stated range.

## A face lower bound at every positive shift

For $`M\gt0`$ the zeros on a row with $`\phi(w)=0`$ are exactly the entire winning set of $L$. We count many disjoint such winning sets. The only comparisons needed are between two equal-size mode $00$ words, each the sum of pairs on its label set. The sign of their difference cannot take both strict values on a single closed winning cell. Indeed the [reviewed sign argument](../om-check-inherit/review.md#the-word-rays-and-their-signs) applies verbatim. The difference annihilates $e$ and its integer norm after deleting the least-coordinate slot is at most $2d$, within the stated bound. Orient it at the interior point of that chart. Each basis direction has nonnegative evaluation and the entire cell has nonnegative coefficients there. This uses only inequalities between the original word readings.

Take $`r\ge6`$, $`m=\lfloor r/2\rfloor`$. Omit one label from all masks. Every row on this face has a zero pair reading, so $`\phi=0`$. Among the remaining labels set aside

* $r$ data labels and a fixed set of $m-1$ filler labels,
* an anchor and $m$ disjoint two-element groups with elements marked zero and one,
* two additional labels for a compensating edge.

The total including the omitted label is $`r+3m+3\le3r`$. Start at the uniform average of all masks on the remaining $3r-1$ labels. On these labels all pair entries are equal. The exchange argument for spanning still applies since $`3r-1\ge r+2`$. Thus a small open neighborhood in the remaining mass hyperplane consists of actual mixtures.

Give each data edge $ij$ an independent integer $`a_{ij}\in\{0,\ldots,2^m-1\}`$. Perturb that edge by $`\delta(a_{ij}+1/2)`$. Perturb the edge from the anchor to the one in group $u$ by $`\delta 2^u`$ for $`0\le u\lt m`$. Subtract the total increment at the compensating edge. For one sufficiently small $`\delta\gt0`$ every row lies in the neighborhood by finiteness. The word on $i,j$ and the fillers compared with the word on the anchor and one element of each group has difference
```math
            \delta\left(a_{ij}+1/2-\sum_{u=0}^{m-1}2^u b_u\right),
```
where $b_u$ is the mark chosen. Distinct arrays have opposite strict signs on some comparison. They therefore have no common winning vertex. This gives at least $`2^{m\binom r2}`$ distinct row zero sets. In width $q$ the positive support of each row is the union of a subset of $q$ fixed supports, proving
```math
              \mathrm{rank}_+ A_M\ge m\binom r2
                      \quad\text{for every } M\gt0.                     \qquad (5)
```
In particular, (4) and (5) give $`D=\Omega(r^3)`$. The support argument for (5) also applies to $T$ alone. It cannot by itself show superpolynomial cost.

## Coverage

[Radial.lean](Radial.lean) checks the projection and reassembly identities and residual signs given (1) and the scale inequalities, interpolation algebra and the opposite-sign contradiction. Lean 4.19.0 with trust zero and warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. The geometry, nonnegative-rank arguments and asymptotics are by hand. External premises are identified above. This compares with [the earlier dilation](../om-kernel-bases/dilation.md), [the marker bound](../om-kernel-bases/marker.md) and [the fixed addition](../om-kernel-boundary/center.md) at the stated pin. The latter needs a supplied joint table. Priority and independent review remain open.
