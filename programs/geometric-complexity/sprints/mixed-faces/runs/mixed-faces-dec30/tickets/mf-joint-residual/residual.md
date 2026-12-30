# What remains after reserving all bit cells

**PAYMENT · [Slack](../../../../../../OBLIGATIONS.md) · Author result.** Use the active body $`M_k`$ of [Cells, Section 1](../mf-payment/cells.md#1-experiment-and-conclusions) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. Write $`p=m`$, $`k\mid m`$, $`r=m/k`$, $`d=m^2`$. The bounds below also hold at other positive $p$. Let $S$ be its entire facet by vertex slack matrix. Use $`q=\mathrm{xc}(M_k)`$. Let $C$ consist of the $`4pd`$ actual cell rows. Define

```math
 R=\min_{B\ge0,\ BC\le S}\mathrm{rank}_+(S-BC),
 \qquad q_C=4pd+R .
```

By [Exchange, Section 1](../mf-excess/exchange.md#1-an-exact-subtraction-at-the-ordinary-minimum) at `e2c927a31959d4b717d06ee3bd118a69e2f1e19b` this is the minimum cost of a lift reserving those rows on one section over all vertices. All its other rows, coefficients, equations and lifts may change. For $`k\ge2`$,

```math
 R\ge4p(m-r)(m-1).                                                        \qquad (1)
```

Moreover for $`k\ge3`$ the same residual factors alone reproduce both parities of every mask on a face with $`m-2r`$ free left and $`m-2`$ free right positions, **as exact values on all vertices of the face**. The larger count in (1) uses a support cover. Both conclusions already follow when the reserved rows agree with the cells on binary atoms only, with the exact-value statement additionally requiring the reserved rows that vanish on the frozen atoms to vanish on the entire frozen face.

At $`k=2`$, the ordinary minimum, a common list sufficient for both parities and the minimum with actual affine payments at $`\gamma=1`$ all equal $`4pd`$. Yet (1) forces

```math
 q_C-\mathrm{xc}(M_2)\ge 2pm(m-1).
```

Thus prescribing the actual cells can change the answer at cubic scale. At $`k=1`$ the ordinary minimum has the cells themselves and $`R=0`$. For growing $k$, (1) forces $`(4-o(1))pd`$ residual factors. A comparison with the ordinary minimum there requires additional information since $`q/(pd)\to\infty`$ by [Blocks](../mf-payment/blocks.md) at `b208774fd70b0256e169c37a3b123368d24e4d56`.

## 1. Rows which cannot use a prescribed cell

Every point of $`M_k`$ is a convex combination of points supported on individual labels, by dividing each positive label's tables by its weight. Each vertex therefore has a single label. At a vertex with label $j$ the cell rows for other labels vanish, and the four for $j$ at position $`(a,c)`$ have values

```math
 Z_{ac},\quad X_{ja}-Z_{ac},\quad Y_{jc}-Z_{ac},\quad
 1-X_{ja}-Y_{jc}+Z_{ac}
```

in the order $`11,10,01,00`$. This specifies $C$ even at a fractional vertex. Binary points on individual labels are vertices by the cube bounds.

Fix **one** factorization $`S=BC+DU`$ with all matrices nonnegative, and call the rows of $U$ residual factors. By LP duality any tight valid affine slack on the body has its values on the vertices represented by a nonnegative combination of these two lists. This uses the affine hull and all facets. No uniqueness of dual coefficients is assumed.

Consider two bits in one left block, read as literals $`u,b`$, and two distinct right positions read as literals $`v,h`$. Define

```math
 \begin{aligned}
 f(u,b,v,h)&=uv+(1-u)h+b(1-v)-bh,\\[0pt]
 g(u,b,v,h)&=f(u,b,v,h)+1-u-v+b+h.
 \end{aligned}                                                          \qquad (2)
```

For $`(b,h)=00,01,10,11`$ the first reading is respectively $`uv,1-u+uv,1-v+uv,(1-u)(1-v)`$. The second is nonnegative, and at $`b=h=0`$ equals $`(1-u)(1-v)`$. These are valid readings at a label even if the right bits belong to different blocks. In that case condition both tables on the **same full left pattern**, then take the product of the right conditional distributions and average with the common left marginal. Zero-mass patterns may be omitted. This preserves all terms needed in (2). If the right block is the same, use the given joint table. This proof needs no global word distribution.

A visible slack assembled using $f$ at a label $j$ has a zero on some binary atom at $j$ inside **every** prescribed bit cell of that label. Fixing any one left and one right bit leaves one of the two literals free on each side. Vary those two. The mixed difference is $`\pm1`$ so the four values cannot all equal one. Bits outside the test can be assigned as required. Nonnegativity forces **every** coefficient of the prescribed cells at $j$ to vanish in this representation. This argument uses the whole body, before any bits are frozen.

The first reading is a four-cycle inequality as in [Gupte et al., v3, (8)](https://arxiv.org/pdf/1702.04813v3#page=4), also used in [Cycles](../mf-excess/cycles.md) at `057c6a326f90139cc025bcdd27fe6a1e07042d96`. We use a different second reading and two extensions of each mask.

## 2. One fixed left position per block

Choose one anchor bit in every left block and one right anchor overall. Freeze all these bits to one by taking a face. Write $`b,h`$ for **deviations** from one at the applicable left and right anchors. Take any free pair $`(a,c)`$, parity $e$ and mask $`\nu\in\{0,1\}^p`$. We want the row selecting cell $`(\nu_j,\nu_j\oplus e)`$ at every label $j$ on the face.

For $`t=0,1`$ use $`u=[x_a=t]`$, $`v=[y_c=t\oplus e]`$. Use the anchor of the block of $a$. Form one slack for each $t$, taking $f$ at labels with $`\nu_j=t`$ and $g$ elsewhere. Each slack is visible because $`g-f`$ uses only a constant and singles, so all mixed coefficients are independent of the label. Constants scale by label mass and singles use the selector-bank coordinates. Both slacks are tight, and both restrict to the desired mask.

At a frozen atom with mask value one, the extension with $`t=\nu_j`$ must give value one using $U$ alone, by Section 1. At a frozen atom with mask value zero both extensions give zero from $U$. For each residual factor take the set of mask rows for which **either** extension uses that factor positively, times its fixed positive atom support on the face. This is a rectangle of ones, and these rectangles cover all the ones. There is only one rectangle per residual factor, including across the two parities. This support argument does not assert that adding the two certificates preserves the values.

Let $`L=m-r`$ and $`N=m-1`$. There are $`2LN2^p`$ rows, $`p2^{L+N}`$ columns, and a quarter of the entries are one. In a nonempty rectangle using $i$ left positions, $s$ right positions and $l$ labels, each label fixes $`i+s`$ bits, and each pair has at most one parity and fixes $l$ mask bits. Its area is at most

```math
 l2^{L+N-i-s}\, is2^{p-l}\le 2^{p+L+N}/8
```

by $`2a\le2^a`$ for positive integers. Division proves (1). With all positions free the same count gives $`4pd`$ for the isolated two-parity matrix, attained using $C$, and gives $`2pd`$ for one parity, attained using just that parity's cells. Here the restricted two-parity count has to be paid **again** beyond the prescribed cells.

## 3. Exact values with two fixed left positions per block

Take two left anchors per block and two right anchors overall, indexed by $`t=0,1`$. Freeze them as before. Set $`u_t=[x_a=t]`$, $`v_t=[y_c=t\oplus e]`$ and denote the deviations by $`b_t,h_t`$. Write

```math
 f_t=f(u_t,b_t,v_t,h_t),\qquad
 J_t=f_t-u_tv_t+b_t=(1-u_t)h_t+b_t(1-v_t)+b_t(1-h_t).
```

At label $j$ take $`f_t+J_{1-t}`$ for $`t=\nu_j`$. Both choices are nonnegative by gluing and cell nonnegativity. Their difference in order zero minus one is $`u_0+v_0-1+b_1-b_0`$. Thus the joint slack is visible. It is tight and restricts to the desired mask, including on fractional points by taking expectations.

Fix this label. Every cell supported anywhere on the face can be made positive at a zero of this reading on an atom. Keep the other orientation's two anchors frozen, making $`J_{1-t}=0`$. This is compatible with the cell since its prescribed anchor values, if any, are the frozen ones. The variables in $`f_t`$ then have at most one bit fixed on each bank, so Section 1 gives the required zero. All the cell coefficients for cells meeting the face vanish. Every other prescribed cell vanishes throughout the face. The residual representation therefore gives the exact mask on all its vertices, with **one common list** $U$.

## 4. Payments and verification

For $`k=2`$ the pattern tables have $`16pr^2=4pd`$ inequalities and directly generate both parities everywhere by summation. They attain the ordinary lower bound. For a test prescribing one side per label, give each cell on a mismatching fixed bit the intercept $`1/m`$ and the signed unit slope times the opposite bit, with sign one for a prescribed zero and minus one otherwise. Sum the coefficients on each pattern. Marginal summation gives the loss and every corrected product on the entire feasible lift. The common box $`\|\theta\|_\infty\lt1/(2m)`$ suffices. Each pattern with $h$ nonzero slopes costs $`\sqrt h/4\le h/4`$ in its label's norm on uniform atoms. Each of four positions charges four patterns, so this costs at most four per table, hence at most $d$ per label. This is the [table control](../mf-excess/cycles.md) with all preimages fixed before testing. Actual payments may use any suitable slacks. The common list can consist of the pattern rows. Requiring the prescribed cells is strictly stronger in this example.

[Residual.lean](Residual.lean) proves the score identities, the zero witness, the shared mixed coefficients, support pooling and the scalar zero implication. The first five print no axioms and the last uses `propext`, `Classical.choice` and `Quot.sound`. [residual.py](residual.py) checks 64 cell witnesses for the two-anchor construction and 43,344 closed positive rectangles at the listed sizes. It also checks 256 conditional tables and 128 readings on eight fractionally correlated vertices per label. In that example take two blocks of size three per side and only one free bit per block. At the four crossings couple fair bits by equality or reversal, with odd reversal parity. These points are vertices since the supporting zero cells force those relations and hence force every mean to equal its own complement around the cycle, determining the entire display with the other bits fixed. The gluing, extension, rank and payment arguments are hand proofs.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-joint-residual
python3 -B "$d"/residual.py
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Residual.lean")
node graph/github_math.cjs "$d"/residual.md
```
