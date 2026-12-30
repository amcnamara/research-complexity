# What a replacement must pay on the one-selector face

**Author result for [slack](../../../../../../OBLIGATIONS.md) · 30 December 2026.** For the fixed block body, any replacement costs at least $`4pm^2`$ inequalities before imposing stability. For the one-bit construction this is exact on the one-selector face. A stable affine payment on the full body costs at most the minimum ordinary size plus $`4pm^2+O((p+m)^2)`$. The lower bound uses valid inequalities of the **projected** body. No old variables, equations, preimages or prices on the old slacks are retained.

## 1. Experiment and conclusions

Use the [common display and losses](../../../../SPRINT.md#the-common-experiment). Write $`d=m^2`$, $`D=(p+2m)(p+2m+1)/2`$, $`X_{ja}=s_j X_a`$, $`Y_{jb}=s_j Y_b`$ and $`Z_{ab}=X_aY_b`$ for coordinate names, with products interpreted literally only at binary atoms. Denote the linearized square by $`H=1-\sum_j s_j+2\sum_{i\lt j}s_i s_j`$. For each test the loss $L$ adds to $H$ all prescribed bit mismatch masses. The vector of perturbations reads

```math
 A_{ab}=Z_{ab}-\sum_{j:B_j=X}q_{ja}Y_{jb}
              -\sum_{j:B_j=Y}q_{jb}X_{ja}.
```

For $`p=2,m=1`$ and choices $`X=0,Y=1`$ in that order, all winners have $`Z= X_{21}`$. In fact give the first label weight $u$, its free bit mass $v$ and the second label's free bit mass $w$. Then $`0\le v\le u,\ 0\le w\le1-u`$, the bank singles are $`w,v+1-u`$, the selector pair is zero, and the four selector-bank entries in label order are $`0,v,w,1-u`$. These are exactly the mixtures with masses $`u-v,v,1-u-w,w`$ on the four atoms. Their mixed entries are $`0,0,0,1`$. Changing just the second atom's mixed entry to one leaves zero loss but violates the identity.

Let $`k\mid m`$ and fix the [block body](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-190002-available-slots.md#a-genuine-lift-with-the-required-ties) at `906ca09701e3abdc9e94008b06079043e27dddc1`. Write $`K_k`$ for the convex hull of two pieces.

* The guard $G$ has the displayed unit cube bounds, $`H\ge1`$ and $`X_{ja},Y_{ja}\le s_j`$.
* In $`M_k`$, selector weights are nonnegative with sum one and selector pairs vanish. At each label take a nonnegative joint mass table of total $`s_j`$ for each pair of opposite $k$-bit blocks. Copies of a block at that label have identical full pattern marginals. Read the selector-bank entries as first moments at that label, and the bank singles and mixed entries as sums of the corresponding moments over labels.

Thus $`M_k=K_k\cap\{H=0\}`$. The guard loses strictly. In $`M_k`$ zero loss forces each specified bank at every positive label almost surely. All mixed entries there follow from the free means, realized for instance by independent free bits in each label. This gives the complete required face. Taking bit marginals gives $`M_k\subseteq M_1`$, so $`P\subseteq K_k\subseteq K_1`$ for the sprint projection $P$.

For any such polytope $K$ let $`c_\gamma(K)`$ count the fewest real inequalities in a single lift with affine output, equations free, possibly unbounded fibers. For each test require a common affine family

```math
 L+\langle\theta,A\rangle=\sum_i(w_i+\langle\theta,v_i\rangle) F_i
 \qquad (1)
```

on **every feasible lifted point**, nonnegative multipliers on an open box about zero, with $`F_i`$ actual inequality slacks. For the stability condition choose one preimage per one-selector atom before testing. At every test and every label $j$ require $`\sum_i\|v_i\|_2\|F_i(j,\cdot,\cdot)\|_{L^2}\le\gamma d`$ under independent uniform bank words. There is no random choice or approximation in (1).

For any polytope $`P\subseteq K\subseteq K_1`$ and $`\gamma\ge1`$,

```math
 4pd\le \mathrm{xc}(K)\le c_\gamma(K)
 \le \mathrm{xc}(K)+4pd+O((p+m)^2).
 \qquad (2)
```

In particular at $`p=m`$ the stable total is $`\Theta(\mathrm{xc}(K))`$ and at least order $`D^{3/2}`$. On the active piece alone $`\mathrm{xc}(M_1)=c_\gamma(M_1)=4pd`$. The full $`K_1`$ costs between $`4pd`$ and $`4pd+O((p+m)^2)`$ even with stability.

Without a norm constraint, (1) by itself costs exactly ordinary extension complexity for **any** admissible outer polytope. Indeed $A$ vanishes on its complete winning face. Finitely many vertices give a common $`\epsilon\gt0`$ preserving the face for each $`L\pm\epsilon A_{ab}`$. Take LP dual certificates for those losses in the chosen lift. Each is a nonnegative slack combination modulo equations with no additive constant since the minimum is zero. Give the two certificates for coordinate $`ab`$ weights $`1/(2d)\pm\theta_{ab}/(2\epsilon)`$. The combined weights sum to one, are positive inside $`\|\theta\|_\infty\lt\epsilon/d`$ and give (1). No bound on the resulting norms follows.

## 2. Exact rectangle count after projection

Restrict a proposed lift by the free equation $`H=0`$. Its image contains every one-selector atom $`c(j,x,y)`$ and lies inside $`M_1`$. On $`M_1`$ write $`z_{jab}`$ for the label's contribution to $`Z_{ab}`$. In order $`11,00,10,01`$ the four cell masses are

```math
 z_{jab},\quad s_j-X_{ja}-Y_{jb}+z_{jab},\quad
 X_{ja}-z_{jab},\quad Y_{jb}-z_{jab}.
```

Fix $`(a,b)`$, a parity bit $e$ and a binary mask $`u\in\{0,1\}^p`$. Sum over labels the mass of cell $`(u_j,u_j\mathbin{\mathrm{xor}}e)`$. This is a **visible affine inequality** with nonnegative slack. Every coefficient on $`z_{jab}`$ is the same $`(-1)^e`$, so the entire hidden allocation disappears. These auxiliary rows are used to lower-bound the cost of lifting the specified body. The payment tests in (1) are unchanged.

The resulting matrix on atom columns has entry one exactly when $`(x_a,y_b)=(u_j,u_j\mathbin{\mathrm{xor}}e)`$. Every row is tight somewhere. With one feasible lift per column, LP duality as above covers the ones by at most one all-one rectangle per inequality. Indeed each multiplier times its slack column contributes the product of two nonnegative functions and cannot be positive on a zero. This works for any new section.

Set $`W=2^p`$ and $`Z=4^m`$ in this count only. There are $`2dW`$ rows and $`pZ`$ columns with one quarter of all entries positive. In a nonempty all-one rectangle let $r,s$ be the numbers of distinct left and right positions used by its rows, and $t$ the number of labels in its columns.

* At each represented label all $`r+s`$ bits are fixed. Every row involving a position forces its value on all columns there. Hence the rectangle contains at most $`tZ/2^{r+s}`$ columns.
* For each pair the parity is forced by any one column and all $t$ represented mask bits are fixed. This gives at most $`rsW/2^t`$ rows.

Since $`2a\le2^a`$ for nonnegative integers $a$, the area is at most $`WZ/8`$. Division gives $`4pd`$ rectangles. The matching formulation of $`M_1`$ uses just the four cell nonnegativities per pair per label and the mass and marginal equations. Weights are sums of cells.

## 3. A simultaneous stable replacement

Take any minimum lift of $K$ and impose equality of its output with that of a separate $`K_1`$ lift. Every original feasible point still has an extension by containment. Use the convex combination of $G$ and $`M_1`$ with nonnegative weights and their bounded descriptions scaled accordingly. This costs $`4pd`$ cell inequalities plus the guard and mixing bounds in (2). Use zero multipliers on the first lift.

On $`M_1`$, for label $j$ fixing $X$, give cell $`(u,v)`$ at $`(a,b)`$ the multiplier

```math
 [u\ne q_{ja}]\left(1/m+\theta_{ab}(1-2q_{ja})v\right).
```

For a fixed $Y$ swap the roles of the bits and use $`q_{jb}`$. The $m$ opposite positions per fixed bit split its loss equally, and the varying terms give precisely its corrected mixed readings by the marginal equations. This uses the [paid-cells rule, Section 3](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-191502-paid-cells.md#3-one-affine-family-of-actual-payments) at `00e4f45e80b0b3a2ce6fb05445173586aa57780b` directly on the unsplit cells.

For guard weight $`\lambda`$ use the slack of the scaled $`H\ge1`$, leaving $`\lambda`$, and pay all mismatches by the guard bounds. Divide $`\lambda`$ among $`N=d(p+1)`$ raw terms of $A$, counting zero coefficients too. For an entry $`0\le y\le\lambda`$ and coefficient $`c\in\{-1,0,1\}`$ use

```math
 \lambda/N+c\theta_{ab}y=(1/N+c\theta_{ab})y+(\lambda-y)/N .
```

Add multipliers on repeated bounds. For $`\|\theta\|_\infty\lt1/(2N)`$ the guard pays at least $`\lambda/2`$ and every mismatch cell has strictly positive multiplier. Thus the minimum stays zero with all original ties. The identity holds also for fractional points with no joint distribution across block pairs.

At an atom $H$ forces zero guard weight and the deterministic marginals fix the entire second lift. For each pair in its label a single cell has nonzero slope, a signed coordinate unit. The cell's indicator has $`L^2`$ norm $`1/2`$. All other labels and the guard contribute zero to this norm at this label. The budget is $`d/2`$ for **every** choice of preimages. Responsive cells pay mean $`d/(4m)=m/4`$ at the center, half the mean loss, since the mismatch and the other bit being one are independent. This proves (2) and the bounds on $`M_1,K_1`$.

## 4. Boundaries and verification

An admissible outer polytope can violate the projected rows. With the first selector alone, set both banks and their active selector readings to $`1/2`$, the inactive products and selector pairs to zero and one mixed entry to one. Take the convex hull with $P$. This point loses by $`m/2`$ at every test, yet violates the corresponding $`10`$ bound. Thus Section 2 needs additional geometry. Under cancellation an optimizing translate can depend on the row, losing the fixed column as well. There is no graph or unrestricted positive cost consequence here.

The [equal-count example, (18)–(20)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-remainder/lifts.md) at `98948fca54c44492611951aa68aab0071368596e` replaces two binary bounds and two mass bounds by four joint masses per index. For each product point with $`0\le l\le1`$ and masses $`P_0+P_1=1`$, the split $`(P_t(1-l),P_t l)`$ works. Conversely summation recovers the product bounds. Optimal multipliers on those two descriptions need not have the same common remainder. Applying either representation here could change the multipliers, but every tight row in Section 2 still has exactly the same numerical values at the fixed visible atoms. The count survives arbitrary replacements. It does not say $`4pd`$ *extra* inequalities are needed above the minimum ordinary size.

The method uses the classical rectangle bound of Fiorini, Kaibel, Pashkovich and Theis [Section 2, (3)](https://arxiv.org/pdf/1111.0444#page=10) and the four McCormick inequalities as in Gupte et al. [v3, (2)](https://arxiv.org/pdf/1702.04813v3#page=2). The calculation here combines one parity across labels with independent value choices and charges both the mask and the positions in one rectangle. I checked the [parent comparison](../../../../../cost-of-cancellation/PRIOR-ART.md), local lexical and semantic history and primary preprints. The academic graph covered arXiv 316 through 29 December 2026, S2AG CS on 10 November and July 2026 Crossref links. Searches included McCormick, mixed products and rectangle covering. Citation checks used both preprints and DOIs [10.1016/j.disc.2012.09.015](https://doi.org/10.1016/j.disc.2012.09.015) and [10.1016/j.disopt.2020.100569](https://doi.org/10.1016/j.disopt.2020.100569). S2AG had 20 and 15 incoming matches and no outgoing matches for these seeds. Coverage is partial, journal equivalence and priority open.

[Exact checks](cells.py) enumerate 9,636 maximal rectangles across five sizes, 165 winning mixtures in eighths and 1,024 payment tests with inconsistent cycle parities and a positive fractional guard. [Lean](Cells.lean) checks the area arithmetic given the two cardinality estimates and the summation given a cover. Axioms were `propext`, `Quot.sound` and for the sum `Classical.choice`. The geometry, rectangle hypotheses, duality and general affine construction are hand proofs. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment
python3 -B "$d/cells.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cells.lean")
node graph/github_math.cjs "$d/cells.md"
```
