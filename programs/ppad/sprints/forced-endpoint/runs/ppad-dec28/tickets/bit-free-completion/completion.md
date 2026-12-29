# What a promise-supported dual can certify

**Result for the mass obligation.** For signed sums of printed-bit conjunctions with a free offset, promise-supported duals certify exactly the cost of unrestricted **real** extension. On [seven source-valid descriptions](#seven-descriptions) the exact costs are

```math
\underbrace{3/2}_{\text{real}}
\lt \underbrace{8/5}_{[0,1]}
\lt \underbrace{7/4}_{\text{Boolean}}
\lt \underbrace{2}_{\text{signed flow}}.
```

Even the flow in this example is Boolean. Another restriction gives an unbounded loss from prescribing flow. Neither example quotes the optimum on the entire set of descriptions.

## Finite comparison

Fix one length $N$ and locality $K$. Use the [mutual-edge convention](../../../../../../CONTROL.md) with all wiring and table bits visible. Take $X$ to be the source-valid descriptions at this length, or any stated subset. Write $D$ for the promised rows, $`M=X\setminus D`$ for the mixed rows, and $`D_i`$ for the rows of bit $i$. For a total Boolean completion on all strings, include malformed and invalid-source strings in $X$ and put them in $M$ as additional free rows. Set the prescribed extension to zero there if using this convention. The promise optimization is unchanged.

Define $g$ as the sum of indegree minus outdegree over red vertices. At most one edge enters and at most one leaves each vertex. The known source contributes $`-1`$ to total divergence, which vanishes. Only the other endpoints can contribute the remaining unit, so $`g|_D=b`$ for the common bit $b$.

Let $A$ have one column for each nonempty conjunction of distinct printed coordinates with either polarity, of any width. Each entry indicates whether the row satisfies the conjunction. This redundant dictionary includes all point indicators. Price every coefficient by its absolute value, with a free constant. Allow arbitrary real precision and cancellation. No helper variables, preprocessing, randomness, or separate payment for width, support or storage. The list is chosen once per length, before the row, with zero error. For $`Y\subseteq X`$ write

```math
\begin{aligned}
L_Y(f)&=\min_{c,a^+,a^-}\ \sum_j(a_j^++a_j^-)
\quad \text{subject to } c\mathbf1+A_Y(a^+-a^-)=f,\quad a^+,a^-\ge0,\quad c\in\mathbb R,\\[0pt]
&=\max_{y\in Q_Y}\langle y,f\rangle,\qquad
Q_Y=\{y\in\mathbb R^Y:\ \mathbf1^\top y=0,\ \|A_Y^\top y\|_\infty\le1\}.
\end{aligned}
\qquad (1)
```

Multiply the residual $`f-c\mathbf1-A_Y(a^+-a^-)`$ by $y$ and minimize the resulting Lagrangian. The free constant requires balance. The two coefficient signs require the two column inequalities. Point indicators give primal feasibility and bound each dual coordinate by one. Both optima are attained by finite LP duality, with zero available in the dual.

The promise primal is $`F=L_D(b)`$. Its dual consists exactly of the vectors of $`Q_X`$ vanishing on $M$, by extension by zero. The fixed primal is $`G=L_X(g)`$ and uses all of $`Q_X`$. Hence

```math
 F=\min_{z\in\mathbb R^M}L_X(b,z)\le G,
 \qquad F=G\iff
 \text{some optimal dual for }g\text{ vanishes on }M.
 \qquad (2)
```

Evaluate one promise representation on the omitted rows for the first equality. For the equivalence, extend an optimal promise dual by zero or restrict the specified optimum. Simply deleting coordinates of a proposed witness can violate balance or a column inequality. One must check feasibility again.

**Two-sided normalization.** A bound $`F\ge t`$ for $`t\gt0`$ is equivalent to signed weights on $`D_1,D_0`$, each of total one, whose difference on every conjunction has absolute value at most $`1/t`$. Divide a maximizing dual on the red side and its negative on the blue side by the positive objective, or multiply the signed difference by $t$. Individual weights may have either sign. Requiring probability measures is sufficient and is exactly the dual test for the relaxed primal requiring values at least one on red and at most zero on blue, by the same Lagrangian with one-sided multipliers. A positive bound needs both sides.

**Free Boolean outputs.** The minimum over Boolean completions is

```math
 B=\min_{z\in\{0,1\}^M}\max_{y\in Q_X}
 \left(\langle b,y_D\rangle+\langle z,y_M\rangle\right).
 \qquad (3)
```

This is a finite family of LPs. A witness may depend on the entire completion. If one single dual must work against all Boolean completions, the best guarantee is

```math
 H=\max_{y\in Q_X}\left(\langle b,y_D\rangle+
 \sum_{x\in M}\min(0,y_x)\right)
 =\min_{z\in[0,1]^M} L_X(b,z).
 \qquad (4)
```

Minimizing over each bit gives the first expression. The same minimum holds over the box, so bilinear minimax on compact convex sets gives the second. Equivalently minimize the Lagrangian of (1) also over the box. Thus $`F\le H\le B`$. In general $g$ need not be Boolean, so one cannot infer $`B\le G`$ just by inclusion of completions.

## Two mixed rows can pay for the entire excess

Take vertices $`(c,t,w)`$ with colour $c$, tag $t$, and a nonempty suffix $w$ with $`q=2^{m-2}`$ possibilities. For tag zero set $P$ constantly to the source and $S$ constantly to $`(b,0,10\cdots0)`$. Only the edge from zero is mutual. For tag one preserve tag and suffix. In colour order $`0,1`$ let the new colour tables be $`S=(u,1-v)`$ and $`P=(v,1-u)`$. These rules need at most two inputs per output with fixed wiring. Take all eight settings of $`b,u,v`$. Each parameter appears as a literal in the tables.

In each pair the forward crossing is present exactly for $`u=1`$ and the reverse crossing exactly for $`v=1`$. Equal controls give loops or two-cycles. Unequal controls give both endpoint colours. Thus $`D=\{u=v\}`$ and $`g=b+q(u-v)`$. One printed bit suffices for a Boolean completion. The difference of two promised point masses of opposite answers gives the matching lower bound. But the difference of the mixed point masses at $`(1,1,0)`$ and $`(0,0,1)`$ gives $`1+2q`$, attained by the displayed formula. Each point difference is balanced with magnitude at most one on every column. Consequently $`F=H=B=1`$ and $`G=1+2q`$ on this family.

## Seven descriptions

Use the following row order. Split the six-bit index into three consecutive pairs.

| Row | Index | Promise | Flow |
|---|---|---|---|
| $`R_1`$ | `110011` | red | 1 |
| $`R_2`$ | `111100` | red | 1 |
| $`R_3`$ | `001111` | red | 1 |
| $p$ | `101010` | blue | 0 |
| $q$ | `010101` | blue | 0 |
| $U$ | `110000` | mixed | 1 |
| $W$ | `111111` | mixed | 0 |

**Realization.** Use eight vertex bits $`(c,t,a)`$ with six-bit suffix $a$, fixed full tables and $`K=8`$. Let $`v_a=(0,1,a)`$, $`r_a=(1,1,a)`$, and $`f(a)`$ indicate the three red indices. Write $z$ for the selected index, and use the row letters also for their indices. Set all unspecified proposals to the source $s$. Set

```math
\begin{aligned}
 S(s)&=v_z,& S(v_a)&=(f(a),0,z) \quad(a\ne0),&
 P(c,0,a)&=v_a \quad(a\ne0),\\[0pt]
 S(v_0)&=S(r_0)=r_z,& P(r_U)&=v_0,& P(r_W)&=r_0 .
\end{aligned}
```

All indices used are nonzero. Only $`v_z`$ continues the source path by mutuality. There is one extra edge $`v_0\to r_U`$ on $U$ or $`r_0\to r_W`$ on $W$. No other edge can be mutual since $`P(s)=s`$ and the source leaves. This proves the table. Every printed bit is constant or one index bit, and all six appear. Hence the priced columns on this restriction are exactly the six-bit subcubes up to duplicates, constants and zero.

**Primal certificates.** Let $T$ sum the three indicators of a block equal to `11`. Let $`V_1,V_2`$ require all odd or all even positions to be one respectively, and let $`V=V_1+V_2`$. Let $J$ sum the conjunctions with patterns `1**0*0` and `*10*0*`, where `*` is free. Their supports are $`\{p,U\}`$ and $`\{q,U\}`$. Let $`\delta_x`$ denote an index singleton. The following expressions agree on $D$.

| Values on $`(U,W)`$ | Expression | Cost |
|---|---|---|
| $`(1/2,3/2)`$ | $`T/2`$ | $`3/2`$ |
| $`(3/5,1)`$ | $`(1+2T-V)/5`$ | $`8/5`$ |
| $`(0,0)`$ | $`1-(V+J)/2`$ | $2$ |
| $`(0,1)`$ | $`1/2+T/4-V/8-3J/8`$ | $`7/4`$ |
| $`(1,0)`$ | $`1-V_1-\delta_q`$ | $2$ |
| $`(1,1)`$ | $`1-\delta_p-\delta_q`$ | $2$ |

**Dual certificates.** With mixed outputs $`(u,w)`$ the following vectors have total zero.

| Vector in row order | Objective |
|---|---|
| $`(2,2,2,-3,-3,0,0)/4`$ | $`3/2`$ |
| $`(3,3,3,-4,-4,0,-1)/5`$ | $`(9-w)/5`$ |
| $`(3,3,2,-3,-3,-1,-1)/4`$ | $`2-(u+w)/4`$ |
| $`(0,0,1,-1,-1,1,0)`$ | $`1+u`$ |

To check the column bounds by hand, a cube containing both blue rows, all three red rows, or both $`R_3,U`$ contains every row. Any pair of red rows forces $W$, and the first pair also forces $U$. These facts give the positive bounds directly. For the negative bounds, at most one blue row occurs in a proper cube. Only the third vector could then give a sum below $`-1`$, requiring one blue row and both mixed rows. Their common fixed bit forces inclusion of both $`R_1,R_2`$. This proves feasibility. The first vector certifies $F$, the second certifies $H$ even at the worst point of the box, and the last two certify all four Boolean entries. Flow chooses $`(1,0)`$. The strict chain follows.

## Evidence and scope

Run `python3 -B examples.py` here. The [replay](examples.py) inspects every vertex on the seven graphs, compares columns, verifies all $`3^6`$ masks against all four exact duals, checks primal values and costs, and tests the crossing construction at $`q=2,4,16`$. These are hand proofs with finite exact checks. Independent review and priority are open.

The dictionary and unit subcube test have prior uses. Compare [Liu, v1, 6 August 2026, Section 1 and Theorem 2.5](https://arxiv.org/pdf/2608.06256v1#page=6) on total functions and approximate generalized weight. Here the free offset imposes balance and off-promise quantifiers split the costs. The [reviewed switched chain](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) prices refinements of individual violations in an identity on the whole cube. Its normalization against the constant one cannot serve directly in (1). Neither comparison is a proof input. No polynomial simulation of unrestricted shared gates by these sums follows.
