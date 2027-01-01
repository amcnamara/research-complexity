# Moving the correction directions to one actual row

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · fixed-body lower test.** Use the same [direct model](../../../../MODEL.md), [notation, physical addition and external comparison premise](radial.md#domain-and-premises). Put $`d=\binom k2`$. For every positive shift, both $T$ and the radial table have nonnegative rank at least $`\Omega(d^2\log n)`$. This improves [the cubic count (5)](radial.md#a-face-lower-bound-at-every-positive-shift). With (4) there, the same order is a floor for the freely shifted price $D$.

More is true for **any** representation
```math
               A_M(w_\lambda,l)=u_\lambda^\top f_l
               \quad(u_\lambda,f_l\in\mathbb R_{\ge0}^b,\ M\gt0).     \qquad (18)
```
Take any of the [first two kinds of contact centers](contacts.md#the-centers-and-the-claim), thus any prescribed normalized label form. In every neighborhood of that center there are two rows, with the same singles and the same weak ordering of all pairs, at which two labels of this **same form** win respectively and lose strictly in the other order. At $`b\le n^P`$ for fixed $P$ the following holds for a suitable such pair.

* Each of the two crossed payments has at least $`s=\Omega_P(d^2)`$ contributing indices on which signed changes among the selected factors have full coordinate rank. The two sets are disjoint. The changes preserve the entire table row in the sense of equal convex averages specified below. Within their span no nonzero change is supported inside either set.
* These directions are also feasible, after scaling down, **at every single relative-interior radial row**. At a fixed such row there need be no variation in the one multiplier that the representation actually selects. The assertion concerns differences of possible nonnegative multipliers for that very same row in the same dictionary.

The assertions allow real coefficients of arbitrary size. They retain optimizer changes and signed kernel corrections. This is a polynomial charge and already arises on the [proper family admitting a polynomial upper bound](contacts.md).

## Many contacts with fixed singles

Restrict to mixtures of the two mask layers of the chosen center, with fixed layer masses, all layer weights strictly positive and singles fixed at the center values. Take a sufficiently small closed ball $W$ about those weights relative to these equalities. At every point the unique tight normalized form is the one at the center, since the same masks have positive weight. Thus the zeros of (18) are exactly the winning vertices. On columns winning somewhere in $W$ the unshifted part vanishes throughout $W$.

In one layer we have a group of $`m=\Omega(k)`$ labels with a fixed number $`2\le j\le m-2`$ chosen. For the first kind of center, if the marked group has size at least $k/2$, take it with $j=2$. Otherwise use its complement in the one-hit layer, $j=r-1$. For the second kind take the complement in the zero-hit layer, $j=r$. These choices work for all sufficiently large sizes. Use two group labels $u,v$ for compensation, and put
```math
             m_0=\left\lfloor\frac{\binom{m-2}2-1}{2}\right\rfloor
                              =\Theta(d).
```
Among the other group edges choose a reference $e$, data edges $`i_1,\ldots,i_{m_0}`$ and scale edges $`j_0,\ldots,j_{m_0-1}`$, all distinct. All these entries agree at the center.

For each selected edge $`ab\ne e`$, it is possible to increase it and $uv$ by the same small amount and decrease $au,bv$ by that amount. Indeed take fixed other mask labels avoiding $`a,b,u,v`$, with $j-2$ further labels of this group. On the four masks given by adjoining $`ab,uv,au,bv`$ use the changes $`+,+,-,-`$ respectively. This preserves the singles and all unmentioned pair entries. The changes can be superposed in $W$ by taking one sufficiently small positive scale.

Give the data edges independent increments $`\delta(x_a+1/2)`$ with $`x_a\in\{0,\ldots,n^{m_0}-1\}`$, and scale edges increments $`\delta n^t`$ for $`0\le t\lt m_0`$. Compare the original pair readings by
```math
         (w_{i_a}-w_e)-\sum_{t=0}^{m_0-1} b_t(w_{j_t}-w_e)
          =\delta\left(x_a+1/2-\sum_t b_t n^t\right),
             \qquad 0\le b_t\lt n,\quad b_t\in\mathbb Z .              \qquad (19)
```
These compare two equal-mass sums of pair entries **at the same actual mixture**. The centered integer coefficient norm is at most $`2+2m_0(n-1)\le H_0`$. Thus each such comparison has fixed weak sign throughout a closed winning cell by [the supplied sign property](../om-check-inherit/review.md#the-word-rays-and-their-signs). No extra prices or comparison bodies are used. Distinct arrays give opposite strict signs somewhere. All inequalities in (19) are strict and persist in relative neighborhoods, however unequal the scales.

Choose points of these neighborhoods avoiding all nonidentical vertex ties on $W$. Each yields a different relatively open winning profile, identifying vertices with the same reading throughout $W$. Keep a single weak order of all pair entries by pigeonholing. There are at most $d^d$ weak orders, by assigning consecutive ranks. This leaves
```math
                    N\ge n^{m_0^2}/d^d=n^{\Omega(d^2)}                \qquad (20)
```
profiles. All rank claims are asymptotic. Distinct row zero sets immediately give $`b\ge\log_2 N`$, as well as the same bound for the deficits alone and hence for the lift of $L$.

## Changes on two paid sets

Here are details adapting [the crossed correction argument](../om-kernel/cross.md#a-charge-from-any-collection-of-open-regions) to the selected factors in this neighborhood alone. Put $`H_\lambda=h_L(w_\lambda)`$ and define two spaces of finite real combinations
```math
 \begin{aligned}
 K&=\left\{\sum_\lambda z_\lambda u_\lambda\mid \sum_\lambda z_\lambda\lambda=0\right\},\\[0pt]
 J&=\left\{\sum_\lambda z_\lambda u_\lambda\mid \sum_\lambda z_\lambda\lambda=0,\ \sum_\lambda z_\lambda H_\lambda=0\right\},\qquad \lambda\in W .
 \end{aligned}
```
The condition on mixture weights implies zero sum of the coefficients. All $f_l$ induce the same functional on $K$, of value $`M\sum z_\lambda H_\lambda`$ on the displayed vector. Thus $J$ is its kernel in $K$ and has codimension at most one. Every vector of $J$ is invisible on **every** column.

Take one vertex $l_i$ for each profile in (20), winning at $`\lambda_i`$ and losing strictly at the other chosen points. Among the coordinates in the positive support of $`f_{l_i}`$, choose a subset $B_i$ whose evaluations are a basis of their span on $K$. There is a vector $y_i$ supported there agreeing with $`f_{l_i}`$ on $K$ as a functional. The function
```math
                 \lambda\longmapsto u_\lambda^\top(f_{l_i}-y_i)
```
is affine on $W$, since it respects every finite affine relation among the weights by definition of $K$. It vanishes on an open part of $W$, since winning there gives zero contribution at every index of the original support. It therefore vanishes throughout. In particular the smaller supports preserve the whole profile, even at losses.

Put $`Y=\mathrm{span}\{y_i\}_i`$, so $`Y\perp J`$. Among the positive coordinates of $`u_{\lambda_i}`$ choose $A_i$ giving a basis of their evaluation span on $Y$. We have
```math
                A_i\cap B_i=\varnothing,\qquad
                A_i\cap B_j\ne\varnothing\quad(i\ne j).
```
Otherwise all evaluations from the row support would kill the other $y_j$, despite its strictly positive entry there.

For $`R_b(s)=\sum_{t=0}^s\binom bt`$, take $s$ with $`R_b(s)^2\lt N`$. The matrix
```math
              U_{ij}=\sum_{\substack{Z\subseteq A_i\cap B_j\\ |Z|\le s}} (-1)^{|Z|}
```
has rank at most $`R_b(s)`$ by the two subset indicators. It has diagonal one and vanishes for nonempty intersections of size at most $s$. If no pair had both intersections larger than $s$, multiplying entrywise by the transpose would give the identity of rank $N$, impossible since the two expansions give at most $`R_b(s)^2`$ products. This is the [fooling-set rank inequality, equation (2)](https://arxiv.org/pdf/1208.2920v3#page=1).

On either resulting intersection the coordinate evaluations are independent on $Y$ and on $K$. Passing to $J$ costs at most one rank. Retain $s$ coordinates independent on both $Y$ and $J$. No nonzero vector of $J$ can be supported there because $Y$ projects onto all coordinates of this set and is orthogonal to $J$. The two retained sets are disjoint since $`A_i\cap B_i=\varnothing`$. Every retained coordinate contributes strictly positively in its original crossed payment. Using $`R_b(s)\le(b+1)^s`$ and $`s=\lfloor\log N/(4\log(b+1))\rfloor`$ proves the stated order at polynomial width. The finite inequality itself has no cap on $b$.

## Equal averages and an individual mixture

Splitting a signed combination defining $J$ into positive and negative parts shows that its vectors are scaled differences of convex averages of the **chosen** multipliers with equal mean mixture and equal mean support. The two averages pay the same full table row averaged over their respective distributions. We can even prescribe the mean mixture to be the center $`\lambda_*`$ of $W$ and the mean support to be $`H_*+\delta`$, with the same sufficiently small $`\delta\gt0`$ for all directions.

Indeed the convex hull of the graph of $H$ over $W$ has a nontrivial vertical interval above $`\lambda_*`$. Different profiles give a strict convexity gap somewhere, and that convex combination can be padded to have mean $`\lambda_*`$ since it lies in the relative interior of $W$. Any point strictly inside the resulting vertical interval is interior relative to $`\mathrm{aff}(W)\times\mathbb R`$. A supporting hyperplane there would have to ignore the vertical coordinate, then support $W$ at its center. Thus any pair of equal-mean graph averages can be given a small common positive weight and padded with the same remaining graph average to reach that prescribed point.

The averaged radial entry there is $`A_M(w_*,l)+M\delta`$ for every vertex. With $`t=h/(h+M\delta)`$, multiplying by $t$ gives exactly
```math
          (1-t)h+t A_M(w_*,l)=A_M((1-t)o+t w_*,l).
```
Thus the two averages after rescaling are possible nonnegative coefficients at **one actual row**, arbitrarily close to the contact.

More generally discard any factor never used on the actual rows. Every relative-interior row $w$ of $P$ has a possible coefficient vector positive on every remaining factor. To see this choose finitely many rows $v_i$ whose selected factors jointly use them all. Write $`\xi=w-o`$, $`\xi_i=v_i-o`$ and $`D(\xi)=h_L(o+\xi)-h_L(o)`$ for centered support differences. Since all vertices tie at $o$, the expression for $D$ on displacements is positively homogeneous. For small $`\epsilon\gt0`$ put
```math
 \begin{aligned}
        \eta&=\xi-\epsilon\sum_i\xi_i,\\[0pt]
        t h&= h+M D(\xi)-\epsilon\sum_i(h+M D(\xi_i))-M D(\eta).
 \end{aligned}
```
By continuity $`t\to1`$. Both $`o+\eta`$ and $`o+\eta/t`$ belong to $P$ for sufficiently small $`\epsilon`$ by relative interior and the mass equation. Centering gives the simultaneous identity
```math
             A_M(w)=\epsilon\sum_i A_M(v_i)+t A_M(o+\eta/t).
```
The linear displacement terms match by the first line and the common offsets by the second. The right side supplies the positive coefficients. Hence small changes in both signs of any fixed direction of $J$ are feasible there. This is an assertion about possible multipliers in the given dictionary. It does not force the chosen function to take different values at identical inputs.

The last rescaling uses the common **positive** uniform row of the radial table. It need not hold on the full joint table, whose zero-word columns instead vanish at $o$. The change-of-support argument on the tight family already applies to $T$ alone, so a large hidden dimension here cannot rule out the polynomial payment of the [contact boxes](contacts.md) or settle the full free-shift question.

## Checks and attribution

[interior.py](interior.py) checks 81 distinct strict patterns and 1,458 exact comparisons using four-mask changes on the one-hit layer at $r=4$. [Interior.lean](Interior.lean) checks the positive rescaling, scalar remainder and signed changes. Lean 4.19.0 with trust zero and warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. The [earlier Lean coverage](../om-kernel/cross.md#what-this-tests) concerns the finite rank argument. The new geometry, profile count, spanning and application to actual rows are by hand. I checked the attribution in [Friesen, Hamed, Lee and Theis](https://arxiv.org/pdf/1208.2920v3#page=1) to Dietzfelbinger, Hromkovič and Schnitger, and sampled references and citations for arXiv 1208.2920 and 10.1016/j.ejc.2015.02.016 with the [same graph limitations](incidence.md#checks-and-comparison). Independent review and priority are open.
