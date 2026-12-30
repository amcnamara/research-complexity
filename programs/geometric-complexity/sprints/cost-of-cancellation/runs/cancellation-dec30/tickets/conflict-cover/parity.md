# All translates can be cheap on the conflict rows

**Adverse example.** Use the bounded-degree graphs and truth-table rows from [Göös, Jain and Watson, §§4.2–4.4 and §5](https://arxiv.org/pdf/1604.07062#page=9) inside the [fixed conflict face](flats.md). One negative polytope with a linear lift makes the summed numerical table on **every combination of these rows** have nonnegative rank at most $d+1$, where $d$ is the projected dimension. This includes **every** target point added to **every** negative point, including ones that never win on the tests. The proof uses only a box and a two-state parity path for the control. On these same tests, keeping the entire ambient winning face can instead force exponential positive cost for this supplied negative term.

The conclusion concerns the specific published high-rank subsystem, including its row subfamilies. Equation (2) of that paper also allows arbitrary unsatisfiable truth tables. The construction below uses the structured witnesses of §4.2, which already carry the lower bound. It makes no claim about the larger row set, the adaptive pivot tests for nonzero $U$, or the different S1 instance.

## The local rows

Take a connected loopless graph $`G=(V,E)`$ with at least two vertices and bounded degree. Write $`m=|V|`$. Each edge has a three-bit label $`x_e`$. The graph $H$ has one clique per vertex $v$ with a node for every assignment of labels to the incident edges. Join inconsistent local assignments on shared edges. Thus $`r=\sum_v 8^{\deg v}`$. A full independent set specifies one global assignment.

A row is indexed by any odd parity string $p$ on $V$ and two bits $`a_{e2},a_{e3}`$ per edge. It marks a local assignment at $v$ by a one exactly when, over the binary field,

```math
 \sum_{e\ni v} (x_{e1}+a_{e2}x_{e2}+a_{e3}x_{e3})=p_v. \qquad (4)
```

This is the paper's gadget with $`a_{ej}=y_{ej}`$ for $`j=2,3`$ and $`p_v`$ the prescribed odd labeling plus the incident sum of $`y_{e1}`$. Summing the left sides gives zero so not every test can pass. Conversely, with the last two bits on each edge **arbitrary**, one may meet every equation except one prescribed vertex. The required first-bit incidence sums then have even parity. On a connected graph the incidence columns span that space, since sums along paths give every pair of unit vectors added together. This also realizes every odd $p$ from the original labeling. Hence the true support is $B=m-1$. Each truth table has exactly half ones by flipping one first bit.

Take $N$ independent choices of row in the slots of $P$ from [the fixed construction](flats.md), with $d=Nr$. Call their concatenation $w$. The projected support is $B$. In the ambient correlation coordinates the price

```math
 f_w=(n^2+1)u+\pi^\top w
```

also has support $B$. A word with a conflict loses strictly to zero. In the projected argument take $`f_w=w`$ and $`\pi`$ the identity. Below $x$ in an inner product with $`f_w`$ denotes a point in the corresponding target hull, and $`X=\pi x`$ always belongs to the unit box.

## First test with a cube

All menus have weight $`\ell=d/2`$. Take the image of the binary cube hull with generator $`2e_j-\mathbf1/\ell`$ at coordinate $j$, in the slot dictionary. Its reading at $w$ is $`2w_j-1`$. Thus each menu selects a unique corner $`q_w`$ and different menus select different corners, even though the cube needs just $2d$ inequalities. In the ambient case embed this image by $`\pi^\top`$ so it lies entirely in the zero-price space of $u$.

Even testing **all pairs** of target points and winning corners from any of the menus costs at most $2d+1$ factors. Indeed at column $`x+q_z`$ for another menu $z$, the summed slack equals

```math
 B-f_z\cdot x+
 \sum_j\big((1-w_j)z_j(1+X_j)+w_j(1-z_j)(1-X_j)\big).
```

The cube deficit is Hamming distance. Each of the displayed terms separates row and column and is nonnegative. A corner indexed by an arbitrary string need not have $`B-f_z\cdot x\ge0`$. The next construction handles all negative points.

## Encoding one parity string and four free signs per edge

Use a separate copy in each slot. For any truth-table vector, take the following linear readings.

1. At every vertex read the all-zero entry minus the entry with one designated incident first bit flipped. This gives $`s_v=(-1)^{p_v}`$ on (4).
2. For each edge choose one endpoint $`v=v(e)`$ once. For $`j=2,3`$ read the entry with only bit $`x_{ej}`$ set minus the entry obtained by the same designated first-bit flip. This gives $`s_{ej}=(-1)^{p_v+a_{ej}}`$.

Use a configuration $z$ containing an arbitrary odd string $`p'`$ and **unconstrained** bit pairs $`(b_{ej},c_{ej})`$. Its point $`q_z`$ has the following score in a slot, summed over slots for the complete point, where $`K=\max_v 8^{\deg v}`$.

```math
 K\left(\sum_v(-1)^{p'_v}s_v+
 \sum_{e,\ j=2,3}
 \left((-1)^{b_{ej}}s_{v(e)}+(-1)^{c_{ej}}s_{ej}\right)\right). \qquad (5)
```

These are linear forms on prices, defining the points in the slot coordinates. Use the same embedding as for the cube. Take the convex hull $A$ over configurations. The odd strings have a lift by one unit flow through $m$ levels of bit choices between two parity states, from even to odd. Each level has at most four arcs with nonnegativity constraints. Flow conservation is free. Path decomposition proves exactness. Each free bit needs two inequalities. The readout of (5) is affine in these bits, so the cost is at most $`N(4m+8|E|)`$ inequalities with linear auxiliary dimension and sparse integral data. No table over configurations needs to be printed.

All signs can agree at once, uniquely, using $`p'=p`$, $`b_{ej}=p_{v(e)}`$ and $`c_{ej}=p_{v(e)}+a_{ej}`$ modulo two. Let $`D_v`$ be the mismatch indicator for $`p'_v`$ and $`D_e`$ the number of the four edge sign mismatches. The support deficit is $2K$ times the total mismatches. **Every** configuration decodes another valid menu $`z^*`$ via $`p'`$ and $`a'_{ej}=b_{ej}+c_{ej}`$ modulo two. In particular, if a decoded edge bit is wrong, $`D_e\ge1`$ even at the endpoint not used for reading.

## One factorization for every column

For each slot and vertex let $`X_v`$, $`w_v`$, $`z^*_v`$ denote the clique restrictions in that slot. The summed slack of the true Minkowski sum on $`x+q_z`$ is exactly

```math
 B-f_{z^*}\cdot x+
 \sum_{\mathrm{slots}}\sum_{v\in V}
 \left[K\left(2D_v+\sum_{e\ni v}D_e\right)
       +(z^*_v-w_v)\cdot X_v\right]. \qquad (6)
```

Each edge appears twice. The first term is nonnegative and column-only. In each bracket the last term is at least $-K$, and if the mismatch charge vanishes the truth tables coincide. This proves nonnegativity even for malformed ambient payloads.

For a fixed slot and vertex the row dependence of the bracket uses only $`p_v`$ and the incident $`a_{ej}`$, **and** the parity signs at the chosen endpoints of incident edges via $`D_e`$. To avoid charging any hidden bits, split the bracket by the complete local input. There are at most $`2^{1+3\deg v}`$ possibilities. The following refinement achieves the claimed $d+1$. Replace the charge $`D_e`$ at both endpoints by $`D'_e`$, the number of wrong decoded edge bits, and give the surplus $`2(D_e-D'_e)`$ to the reading endpoint. This preserves the sum and nonnegativity since $`D_e\ge D'_e`$. At the reading endpoint both charges are determined by its own $`p_v`$ and the incident $`a_{ej}`$. At the other endpoint only $`D'_e`$ is needed. The new bracket therefore takes at most $`2^{1+2\deg v}\le 8^{\deg v}`$ different row functions of the column. One indicator times the corresponding nonnegative function per possibility suffices. Summing proves the bound.

For any point of $A$, fix a convex decomposition into configurations once and average the column factors. For duplicate sums fix one decomposition once. This gives one column across all rows with no optimizer assumption. It also yields a common outer lift. Use a nonnegative variable per factor, equate the row evaluations to the slacks of a variable output, and keep a basis of those equations. Every sum has a fixed feasible lift, and support at each tested price agrees by containment and nonnegativity. To make the image bounded, intersect with a sufficiently large box at cost $2D$ in ambient dimension $D$, or $2d$ after projection. The test coefficients are integral of polynomial magnitude. A basis of the original equations uses at most the number of variables plus one, with polynomial bit size. No uniform generation of a basis is assumed.

For any preselected list of splits or graphs use the sum of their controls and keep one decomposition per column. Use (6) for the assigned family of a row, plus the other summands' ordinary support slacks. Each summand's ordinary factors are used once with row multipliers zero on its own family. This costs $`O(\sum_s d_s)`$ factors, plus one ambient box if needed, also for overlapping splits. This accounting is the same as [paired-slack, several absolute values](../paired-slack/cone.md#using-several-absolute-values) at `38a04aaa192211b9f34e02caa11ada000835d92c`. Extra common additions of lift size $a$ cost at most $a$ more factors. No support is claimed away from the specified tests. A single family with $g=1$, $`t=\Theta(n)`$ and $`r=\Theta(n)`$ costs $`O(D)`$ here.

## What the ambient ties still force

For any menu fix one payload block and one selector. At every edge read its last two bits from the local assignment at one designated endpoint in that block, by summing the corresponding marked node indicators. The result on a winning word is binary since each clique has at most one choice. Missing entries give zero. Each product of two read bits is a linear combination of the original pair and single coordinates by expansion and binary idempotence. The resulting map $`\tau`$ sends the whole ambient target face onto $`C_{2|E|}`$. Indeed every binary word of these bits extends to a full assignment winning the chosen slot by the incidence argument after (4), and all other winning words map inside the same hull.

For the supplied control the negative maximizer is a point. Thus every true ambient sum face at these prices projects onto a translate of $`C_{2|E|}`$. By [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543#page=3), any lift retaining even one such **whole** face needs at least $`(3/2)^{2|E|}`$ inequalities. This is exponential in $n$ when $g=1$, $`t=\Theta(n)`$ and $`|E|=\Theta(n)`$, possible with the bounded-degree routing graphs of [the first note](flats.md). In particular the cheap outer lift must introduce extra winners in this regime.

For an arbitrary redesigned pair use the same $`\tau`$ on both faces. The resulting identity has target $`C_{2|E|}`$, with no additional inequalities. Thus at **every** such ambient price the negative face has a further restriction obeying [the parallel-cover lower bound](flats.md) with length $`2|E|`$ if $b$ is polynomial in that length. This does not add separate lift sizes across prices. Agreement of support on an open neighborhood would fix the entire sum face by directional derivatives. The numerical table at the centers alone cannot do this.

## Verification and attribution

The local inputs are the published gadget and row reduction. The parity flow is standard. The direct charge to local mismatches, the distinction between all winning corners and all translates, and the restored correlation image are author deductions. The general sandwich implication is standard, see [Braun, Fiorini, Pokutta and Steurer, Theorem 1](https://arxiv.org/pdf/1204.0957#page=7). Priority remains open.

Run `python3 -B checks.py` here. The path matching control checks 4,960 normalized entries, 452 loose menus, 864 tied optimal pieces and 400 menus with corrected pivots. The single-edge parity control checks 20,736 summed entries including 128 zeros, 131,072 local subset charges and 248 pairs with nonwinning negative configuration. The subset checks use both the original and redistributed incident charges. [Parity.lean](Parity.lean) checks the sign cost, decoded-bit inequality, local budget and sum identity using the [same Lean command](flats.md#checks) with the filename changed. The first two require no axioms and the last two list only `propext`, `Classical.choice` and `Quot.sound`. The global argument, redistribution, rank accounting and face projection remain human proofs.
