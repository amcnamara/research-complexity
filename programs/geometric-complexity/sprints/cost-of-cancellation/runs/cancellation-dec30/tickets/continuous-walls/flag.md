# A cubic requirement on disjoint changes of tight sets

Use the real [contact model](contact.md). All bounds are for an arbitrary positive lift with $b$ inequalities, or $b$ physical factors of a single all-column table. In the latter case use its outer lift, with exactly those $b$ inequalities. No cost for a negative term is required. The contrast can be fixed or arbitrarily small, provided every entry of the weight matrix can vary independently in an open interval.

## One flag, with the lift chosen afterwards

Order all payload labels at each selector, ending in two labels on opposite sides. Choose the orders before the lift. Start from the whole price cone. At the first selector separate labels in order, as singleton blocks preceding the remaining block, until every label is separate. Repeat for the second selector and so on. Internal payments remain free in the unsplit blocks. Each split, including the final split of the last edge, adds one independent equality. There are $t(m-1)$ steps. Fix **any** compatible sequence of patches in (3), allowing the designer to choose it.

At a step from $F$ to $G$ with patches $f\subset g$, write $R=I_f\setminus I_g$. Let $S$ be the new prefix and $`L=L_{i,S}`$ the corresponding comparison. By (2) choose any lifted direction $`d\in\mathrm{dir}\,\widetilde g`$ projecting to $L$. In the table model one may take a difference of the original columns at a single translation maximizing a price exposing $g$. Use empty payload minus prefix, with selector $i$ in both. Choose these columns once for the step, independently of the price variations below.

For a matrix $Y$ define a tangent $u_F(Y)$ with zero change of scale, weight change $Y$, and changes of totals calculated at every selector by paying the later block across blocks and splitting changes equally inside each block. It lies in $W_F$. Before the step choose any representations (4) of the tangents to be tested. These can be signed finite differences of actual optimal dual multipliers, or of the supplied row factors. New representations at every step are allowed. Then

```math
 \sum_{\ell\in R} c_\ell(u_F(Y))\,a_\ell(d)
  = L(u_F(Y))=\tfrac12\sum_{e\in H}Y_e ,                             \qquad (5)
```

where $H$ consists of the edges joining the label now separated to the remaining block. Indeed the rows still tight annihilate $d$, and every other edge has zero change in the cut loss. This also proves (5) if the prefix is a redundant cut. No constraint is imposed on the behavior of dual multipliers outside their own price samples.

Count a response of a row to a direction at this step only if its **product** on the left of (5) is nonzero. On the matrix units at least $`|H|`$ responses are necessary. Each payload edge is separated once per selector, so there are at least

```math
 tpq                                                                    \qquad (6)
```

responses. The sets $R$ at different steps are pairwise disjoint. Thus even if a dual coordinate changes at many different patches, a physical row pays responses **at only one step** in (6). Its only remaining reuse here is across the weight directions within that step. If at most $k$ such directions use each released row, $bk\ge tpq$.

## An arbitrary common choice of coordinates

For balanced sizes $p,q,t=\Theta(n)$, the orders can be chosen so that **every** common real basis of weight changes, even one chosen after the lift and all patches, requires $\Omega(tpq)$ responses. Moreover, if $b=O(D\log D)$ then at least $\Omega(D)$ **different** released physical rows each respond to $\Omega(n/\log n)$ directions at their own step. This also holds with the cheapest choices of the representations for those directions and of $d$ for each step. A full-rank list in place of a basis is allowed.

Here is a construction by counting. Keep $q_0=\min(q,\lfloor t/1024\rfloor)$ right labels including one reserved last right label, and reserve a last left label. We work at sufficiently large sizes. At each selector first separate the other $q-q_0$ right labels. Uniformly permute the remaining nonreserved labels, independently across selectors, and end in the two reserved labels. For each nonreserved left label $a$, form the $t$ by $q_0$ matrix with row $`M_{ia}`$ indicating the kept right labels later than $a$ at selector $i$.

There are orders for which, at every such $a$ and every nonzero real $`y\in\mathbb R^{q_0}`$,

```math
 \#\{i:M_{ia}y\ne0\}\ge t/32.                                        \qquad (7)
```

To see this, one random row misses any given proper subspace with probability at least $1/4$. Test a nonzero perpendicular vector. If only the reserved coordinate is nonzero the dot product never vanishes. Otherwise give nonreserved labels independent uniform priorities. Given priority $x$ of $a$ and the other right comparisons except one nonzero coordinate, the dot product is nonzero with probability at least $\min(x,1-x)$. Integrate in $x$.

If (7) fails, choose at most $q_0-1$ rows spanning all rows in the offending hyperplane. For any fixed choice of those indices condition on their rows. Among the remaining $N\ge t-q_0$ independent rows let $Z$ count misses of their span. Then

```math
 \Pr[Z\le t/32]\le e^{t/32}\mathbb E e^{-Z}
 \le\exp\big(t/32-(1-e^{-1})N/4\big)\le e^{-t/9}.
```

The number of index choices is at most $`(\mathrm e t/q_0)^{q_0}\le e^{t/100}`$. A union bound also over the $p-1$ labels proves existence. This does not require the orders at different left labels within one selector to be independent.

Fix such orders and any common basis. At each nonreserved left label select $q_0$ basis elements whose restrictions to that label and the kept right labels form a basis. Each restriction is nonzero, so by (7) there are at least $tq_0/32$ nonzero right sides in (5) on just these tests over the $t$ selectors. At least $t/64$ steps for this label have at least $q_0/64$ such directions, since at most $q_0$ were selected. Over all these labels there are $s\ge(p-1)t/64$ steps. At least half have $`|R|\le2b/s`$ by disjointness. At each of those steps some row responds to at least $sq_0/(128b)$ selected directions. This gives the claimed number of distinct rows and load at counting size. In general it yields

```math
 bk=\Omega(tpq)
 \quad\text{if each row serves at most } k
 \text{ directions in some common basis}.                            \qquad (8)
```

This forces a gain over $D\log D$ for $k=o(n/\log n)$ and the stretch rate for polylogarithmic $k$. There is no unconditional bound on $k$ in this argument. The basis is common to the weight matrix, while the compensation in the totals is the fixed half rule on each current contact. If one changes basis separately at each step, the single functional on the right of (5) can always be made one-sparse. The chosen orders need no extra scale compared with the original test. The tangents can be sampled in an arbitrarily small relatively open patch by using small enough steps.

[The previous direction count](../dense-mixtures/directions.md) at `663628d156324a360a8616f0441af114a80999f9` uses repeated binary choices and arbitrary dual bases on the right part. Here the same physical row **cannot** pay at two different splits of the flag, the matrix basis may mix all entries, and the necessary product uses the actual newly tied direction. Neither incidence result alone precludes large within-step reuse.
