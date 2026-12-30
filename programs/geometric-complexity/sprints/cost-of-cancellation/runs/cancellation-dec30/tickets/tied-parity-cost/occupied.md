# What remains after charging the lost dimensions

**Author bound.** Keep a whole projected parity tie in the layout of [expanded-probes](../expanded-probes/parity.md) at `578aa0872bdc7be8192688ebf1387a80a2811c2f`. The cost below counts inequalities on the **positive** side, even when the negative side has a much higher polynomial budget.

For a nonempty polytope $S$ define

```math
 b_S(c)=\min\{\mathrm{xc}(C):S+B=C,\ \mathrm{xc}(B)\le c\}.
```

All lifts here are ordinary real polyhedra, with arbitrary affine output maps, unbounded fibers allowed, free equations and only inequalities counted. Polytopes may be points. The identity in this definition is exact at all prices. The notation $`F_S(v)`$ includes **all** maximizers, even when the price is zero.

## The common layout

Use the binary moment hull $`C_n`$ in $`D=n(n+1)/2`$ singles and unordered products. Fix a connected simple graph $G$ on $`k\ge2`$ vertices of maximum degree $`\Delta`$. A label at vertex $a$ specifies a triple of bits on every incident edge. There is a clique on the labels at $a$, and labels at different vertices conflict if they disagree on a common edge. Write $`K(G)`$ for this graph and $`r=\sum_a 8^{\deg a}`$ for its order. Use $`g\ge1`$ disjoint copies of this dictionary and $`t\ge1`$ selectors with $`gr+t\le n`$. The primary price $u$ is minus one on conflicts, pairs of labels in different copies and selector pairs, zero elsewhere. The coordinate projection $`\pi`$ retains the $d=N r$ products between labels and selectors in $N=gt$ slots. In particular $u$ vanishes on those coordinates.

The target $`P=\pi F_{C_n}(u)`$ is the hull of independent sets of $`K(G)`$ placed in a single slot with all others zero. It includes zero. Indeed zero penalty permits at most one selector and one copy. Every independent set extends to some consistent edge labeling, by assigning the edges on which no chosen label gives a value. It can be realized with the indicated selector.

In each slot fix bits $`b_a`$ of odd sum and two bits $`\gamma_e`$ per edge, shared at both ends. A menu $w$ marks a label $`\alpha`$ at $a$ by one exactly if

```math
 \sum_{e\ni a}(\alpha_{e1}+\gamma_{e1}\alpha_{e2}+\gamma_{e2}\alpha_{e3})
   = b_a\pmod 2 .
```

The choices are independent across slots. This is the [Göös–Jain–Watson gadget](https://arxiv.org/pdf/1604.07062v1#page=9), with the first price bits incorporated in the charges. Summing the equations gives a contradiction. After toggling any one charge the incidence equations have an even right hand side, hence a solution by paths joining pairs of odd vertices. The last two bits on each edge can be freely prescribed before solving for the first. Consequently every menu has support $h=k-1$ on $P$. At

```math
 v=L u+\pi^\top w,\qquad L\ge n^2+1 ,
```

a word of positive penalty loses strictly even to zero. Thus $`\pi F_{C_n}(v)=F_P(w)=T_w`$. Winners occupy one slot. They contain a marked label at $k-1$ vertices and may have an unmarked label at the remaining vertex. A partial winner extends to a full one since a completion cannot satisfy the missing equation.

Choose a rooted spanning tree in $G$. The reference menu $`w_0`$ has all coefficients $`\gamma`$ zero and a one only at the root among charges, in every slot. Write $`T=T_{w_0}`$ and let $F$ be its fully occupied face, maximizing the sum of all coordinates at value $k$. A label coordinate is called unmarked if its $`w_0`$ entry is zero.

### All menus are images of the same reference

For each slot put $`\delta_e=0`$ off the tree. On a tree edge let $`\delta_e`$ be the parity of the new charges in the subtree below that edge. The incidence sums of $`\delta`$ change precisely the reference charges to the new ones, including at the root by odd total parity. The involution

```math
 (x_1,x_2,x_3)\longmapsto
 (x_1+\delta_e+\gamma_{e1}x_2+\gamma_{e2}x_3,\ x_2,\ x_3)
 \pmod 2
```

applied at both ends gives a permutation $`\Phi_w`$ of retained coordinates. It preserves $P$ and sends $`w_0`$ to $w$, hence sends $T$ to $`T_w`$ and $F$ to its fully occupied face. These are permutations of the **projected** dictionary. Different selectors can permute the same payload labels differently. No ambient permutation of the original words is presumed.

## What any one projected tie costs

Let $`R,Q`$ have lifts of sizes $`b,c`$. Assume just

```math
 \pi F_R(v)=T_w+\pi F_Q(v),\qquad \dim\pi R=d .
```

The dimension hypothesis follows from $`C_n+Q\subseteq R`$ since $`\pi C_n`$ contains zero and every unit vector. It holds also in the corresponding projected primary problem with $P$ in place of $`C_n`$ and $`\pi`$ the identity. A global exact pair implies the face identity by nonnegative additivity of support deficits. Then with $`f=\dim F`$ we have

```math
 \boxed{b\ \ge\ b_F(c)+d-f},\qquad
 d-f\ \ge\ 1+N(k-1+7|E(G)|).                              \qquad (1)
```

For the second inequality, in each slot the sums in its $k$ cliques are equal. The sums at designated roots over all slots total one. On each edge, for each of seven of the eight possible triples, the two endpoint marginals agree. These equations have independent rows. In a linear dependence, vary the triple of just one incidence in the coordinate label at one vertex, from the omitted value to any of the seven others. The difference of the two column coefficients detects just that edge equation. Then the clique-total equations are independent by the nonroot columns followed by a root column. This is $`\Omega_\Delta(d)`$ at bounded degree.

For the first inequality, pull the face at $v$ back to the original positive lift. Within its output project by $`\Phi_w^{-1}\pi`$ and expose full occupation in both terms using their **own** support values. The new positive image is $F+A$ where $A$ is an image of a face of the negative term. Its negative lift costs at most $c$. Put $`U=\mathrm{span}(F-F)`$. Choose a functional on the quotient by $U$ exposing a single point of the quotient image of $A$. Such a functional exists by separating a vertex, including the singleton case. Pull it back and expose again. All of $F$ survives, and the directions of the new negative face lie in $U$. Consequently the final positive image has dimension exactly $f$. This step prevents an added term from filling the lost dimensions. All restrictions used equations on the same lifts. Neither the selections of the quotient vertex nor the free equations need be uniform.

In the original positive lift the last restricted set is a nonempty face. Its affine dimension drops by at least $d-f$, since the projection of the original direction space has dimension $d$ and the projection of the remaining space has dimension $f$. Take a relative interior point. The inequalities tight there, together with the original equations, cut out the affine hull of this face. Indeed all other inequalities are strict in a sufficiently small relative ball, and a line segment through the point in the polyhedron stays in the face. At least $d-f$ original inequalities can therefore be replaced by equations. The remaining lift still realizes a sum of $F$ with a negative term of cost at most $c$. This proves (1) without multiplying an inequality by the number of prices that expose it. Without the dimension premise the proof gives $`\dim\pi R-f`$ in place of $d-f$.

The same argument for a full exact pair $`P+Q'=R'`$ on the projected dictionary applies unchanged. For an exact ambient pair, before projection, one may instead use the full direction space of an exposed target face and its ambient codimension. That gives a separate bound involving the virtual cost of that larger face. An observed projected tie alone does not justify replacing $d$ by $D$ in (1).

## Paying for the optional losing label

In the other direction, suppose an exact pair $F+B=C$ is supplied with negative and positive costs $`c,b`$. Let $I$ be the unmarked coordinates. On any polytope $X$ nonnegative there, write $`D_I X`$ for the set obtained by independently replacing each such coordinate $`x_j`$ by any value in $`[0,x_j]`$. Keep all other coordinates. This is a linear lift with $`2|I|`$ more inequalities. For a price $z$, write $`z^+`$ for clipping to zero only the negative entries in $I$. Then

```math
 h_{D_I X}(z)=h_X(z^+),\qquad D_I F=T.
```

For the second identity each generating word in $F$ has exactly one unmarked entry equal to one. Its segment of replacements joins two genuine winners. Maximizing at $`z^+`$ uses a generating word and gives a point of this segment attaining that value at $z$. Conversely every winner has a full completion. Thus equality holds for the entire hull.

Translate $`B,C`$ together to make both nonnegative in $I$, possible by boundedness. Clipping the two translated polytopes yields an exact pair for $T$ since the support of the common translation at $`z^+`$ cancels. Hence

```math
 b_T(c+2|I|)\ \le\ b_F(c)+2|I|,\qquad
 b_T(c)\ \ge\ b_F(c)+\dim T-f .                         \qquad (2)
```

The latter follows from the same quotient argument within $T+B=C$. This step is useful even when the negative budget is much larger than the positive budget. No copy of the negative lift enters the positive cost.

The [simultaneous transfer](transport.md) uses this pair once for **all** menus. The fully occupied face still contains the competing choice of a slot and of the violated equation. Bound (1) leaves open how expensive this one object is after redesign.

### Scope of the counting argument

The receipt of a face as a sum uses [Hertrich and Loho, v4, Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=14). Charging codimension is elementary. Compare also [the comparison-graph reservation argument](../full-reading/projection.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c` for a different cost. Here the quotient restriction is chosen after both formulations, and the count is of the original positive inequalities. These are author deductions with priority open.
