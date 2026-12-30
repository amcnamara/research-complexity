# Identical projected polytopes and counts, opposite sensitivity to subtraction

The distinction in [the construction](construction.md) persists for **every choice of optimal multipliers in a specified lift**. Here are two lifts with the same visible outer polytope, the same addition, and exactly the same number of displayed inequalities. The first admits complete subtraction of the extra payment in one table. In the second, every choice of price multipliers has [the large remainder (14)](obstruction.md) even allowing new simultaneous nonnegative columns within every class.

Normalize each nonzero old column function to have supremum $1/2$. Take $B$ twice an upper bound on the old table entries, with $B\ge1$. Then $0\le f_i\le B$. Keep $M=64KB$ with $K\ge8s$. Use a plain older table (2) with addition $Q_0$ and price domain $\mathcal W$. In the completion application use the full larger table after the selector reset. Denote the ambient dimension by $D'$.

## A product with independent payments

Let the base system have variables $x,l$, the free equations

```math
            w\cdot x+f(w)^\top l=P+h_{Q_0}(w),\qquad w\in\mathcal W,    \qquad (16)
```

and the bounds $0\le l_i\le1$. Take a finite basis of augmented equations. Also put $x$ in an axis-parallel box containing all original sums in its **strict interior**. There is such a box by compactness. This gives an outer polytope $T_0$ on $x$ with the tested supports, since $l=g(x)$ works at each actual sum $x$ and each upper bound is attained at a winning sum. Keep the mass lift (10) of $H$ independent and output

```math
                    x+M\sum_{jt}a_{jt}p_{jt}.                          \qquad (17)
```

The outer polytope is $T_0+MH$, the addition $Q_0+MH$, and the positive lift has

```math
                        2D'+2r+2G                                    \qquad (18)
```

inequalities. Use the old row coefficients on the lower bounds of $l$, zero on their upper bounds and the box, and exact gate slacks scaled by $M$ on the mass variables. These are optimal dual certificates by (16) and (10). At any fixed translation, take one common decomposition over the words. The coefficients of the mass variables in each column are then identical across words. They remove the entire extra deficit. Use one such translation across all prices, with priority at collisions, to get mean remainder at most $B/2$.

## Replacing the terminal bounds

Keep (16), the box, the gate equations and the output. Delete the $2r$ bounds on $l$ and the $2r$ nonnegativities on the terminal masses. For the terminal attached to $i$, with masses $`P_{it}`$, put

```math
      P_{it}=u_{it0}+u_{it1},\qquad l_i=\sum_t u_{it1},\qquad\space
      u_{it0},u_{it1}\ge0.                                           \qquad (19)
```

These $4r$ inequalities restore exactly (18). Since $`\sum_t P_{it}=1`$, (19) implies all deleted bounds. Conversely use $`u_{it0}=P_{it}(1-l_i)`$ and $`u_{it1}=P_{it}l_i`$ at any product point. The two lifted sets have identical projections even onto $(x,l,p)$. All presentations of every actual sum are feasible. No condition is imposed on uniqueness or dimension of the fibers. Extra unused free directions would change none of these arguments.

## All optimal multipliers in the second lift

Fix a tested price $w$ and any optimal dual. The multipliers on the box of $x$ vanish because a winning actual sum has $x$ strictly inside that box. After eliminating $l$ and the terminal masses by (19), the nonnegative reduced costs have the form

```math
 \begin{aligned}
      M\widehat d_{jt} &\quad\text{on nonterminal masses},\\[0pt]
      M\widehat D_{it},\quad M\widehat D_{it}+\widehat f_i &\quad\text{on }u_{it0},u_{it1},                \qquad (20)\space
 \end{aligned}
```

where the hat on $d,D$ denotes gate slacks evaluated on **some** vector $\widehat y$ and the true price $w$. To see the form, combine (16) with signed coefficients. Stationarity on $x$ requires their combination of prices to equal $w$ and their combination of old rows gives $\widehat f$. Multiply the gate mass equations by free potentials $M\widehat y_j$. Subtracting the objective (17) gives exactly the gate forms in (20). The extra $\widehat f_i$ enters only the second coefficient in each pair by (19).

Take one actual winning base sum, so $l_i\le1/2$. At each gate assign all its mass to a true maximizing input, choosing either at each tie. Every chosen input has positive mass. This produces a winning preimage by (10) and (19). In particular the first variable $`u_{it0}`$ is positive at each chosen terminal input. Complementary slackness with the given optimal dual forces every chosen $\widehat d$ and $\widehat D$ to vanish. Induction over the gates now gives $\widehat y=y$ at the exact evaluations. This argument needs just one maximizing input per gate and works for every assignment at ties. The other input slacks then agree as well. At a chosen terminal input the second coefficient is $\widehat f_i$, so $\widehat f_i\ge0$.

Evaluate this same dual on each feasible presentation of an actual word sum with $l=g(c+z_0)$ using (19). Subtracting the exact gate contribution leaves
```math
                  \widehat f^\top g(c+z_0)=L_w(c)+h_{Q_0}(w)-w\cdot z_0 .
```
The right side is at most $B/2$. Since the supremum of each $g_i$ is $1/2$, $0\le\widehat f_i\le B$ for every choice of dual. This uses losing columns even when the dual optimum itself has many presentations.

Consequently the proof of (14) applies to these actual optimal price rows with the same constants. The arbitrarily chosen $\widehat f_i$ at the biased readings enter the small space in that argument. The other ones need only the upper bound just proved. Changing preimages, taking arbitrary optimal multipliers, or even solving (3) again on each class cannot undo the effect. Replacing (19) by the original product removes it at no increase in the number of inequalities.

The comparison is between **presentations** of fixed outer and added polytopes. Neither presentation is asserted to realize minimum extension complexity. Any deduction about unrestricted width must be able to choose between them.
