# Full-grid reset and the cubic cap

**TRANSFER · author result on the faces obligation.** Fix the [single-pair test (1)](slices.md) and the entire grid $`a\in\{0,\ldots,u^4-1\}^u`$. Use all $`\tau\ge\|z\|_1`$, all retained directions $v$ and any real price $t$ on any one register-retained pair inside the primary face. Suppose a fixed input pair of costs $`N_+,N_-`$ passes at just the [canonical prices](reset.md#canonical-prices-and-a-bounded-linear-system) for each such $a$, including the origin. Its negative optimizers can be arbitrary at every price. No bound on the original active counts is assumed.

There is one new pair passing all these tests. Using the [provisional nested address result of CONSTRUCT](https://github.com/amcnamara/research-complexity/blob/52d3832efddadcbab801a26b948cb0cea38712a3/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-address/proof.md), the costs for all sufficiently large sizes are

```math
 \begin{aligned}\space
   \text{printed per side}&\le N_\pm+O(u^{5/2}/\log u),\\[0pt]
   \text{active at any primary, both sides together}&=O(u^2/\log u).\space
 \end{aligned}                                                   \qquad (16)
```

The [reviewed one-stage input](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md) alone gives these overhead and active bounds with one extra factor $`\log\log u`$. The new deductions here are author proofs in both cases. The rate concerns the entire optimizing preimages of the two particular resulting lifts. An input with $`N_++N_-=o(u^3)`$ would give the low active count **inside** the same cubic cap. We give the precise budget condition below. No input of this price is asserted to exist.

The Boolean [reset proof](reset.md) used a linear reward selecting a binary address. We replace that selection, its evaluation of matrix columns and the error comparison. In particular no linearity in the original digits is required of the nested addresses.

## Integer selection without enumerating the alphabet

Put $`t_0=\lceil4\log_2u\rceil`$, $`B_j=2^j-1`$. For each query coordinate introduce $`0\le p_j\le B_j`$ for $`0\le j\le t_0`$ and, for $`j\ge1`$, impose

```math
 p_{j-1}\le p_j,\quad p_{j-1}\le B_j-p_j,\qquad\space
 0\le c_j\le1,\quad c_j\le p_j-p_{j-1},\quad\space
 1-c_j\le B_j-p_j-p_{j-1}.
```

Set $`q_0=0`$, $`q_j=q_{j-1}+B_j(p_j-p_{j-1})`$. This is the sheared reflection for the integer parabola, compare [Bogomolov, Fiorini, Maksimenko and Pashkovich, v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) ([journal](https://doi.org/10.1007/s00454-015-9682-1)). The two last inequalities read off choices at integral optima. Indeed

```math
 q_j-p_j^2=(q_{j-1}-p_{j-1}^2)\space
             +(p_j-p_{j-1})(B_j-p_j-p_{j-1})\ \ge0 .
```

At a specified integer $`p_j`$ equality requires and permits folding to the smaller of $`p_j,B_j-p_j`$ and continuing with equality. Exactly one factor vanishes and the other is an integer at least one. The resulting $`c_j`$ is zero in the first case and one in the reflected case. The leading bit of $`p_j`$ is $`c_j`$, and its other bits are those of $`p_{j-1}`$, complemented when $`c_j=1`$. This recovers every bit by a Boolean circuit. Throughout we use ordinary linear descriptions of Boolean gates on bounded real wires, exact and feasible at binary inputs. For AND take $`0\le y\le x_1,x_2`$ with $`y\ge x_1+x_2-1`$, and for NOT take $`y=1-x`$. The notation for AND means both upper bounds.

Write $`p_i^*,q_i^*`$ for the top variables of coordinate $i$. For every query the quantity

```math
        \Psi_a=\sum_i(2a_i p_i^*-q_i^*)\ \le\ \sum_i a_i^2       \qquad (17)
```

has equality exactly at the canonical folding data for $`p_i^*=a_i`$. This follows by completing squares. At the origin of the primary price space we will also use the two extreme choices zero and $`B_{t_0}`$, so all gates must work on unused codes too.

## Evaluating one real matrix with few active inequalities

Use the notation of [the nested proof, equations (2)–(6) and final tiling](https://github.com/amcnamara/research-complexity/blob/52d3832efddadcbab801a26b948cb0cea38712a3/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-address/proof.md). The inputs to our argument are the following.

* The composed formula has $`R_*=O(u^{1/8})`$ input rows, $`J_*=O(u^{1/2})`$ output columns, $`N_*=O(R_*J_*)`$ paths and final signed addresses of absolute value strictly below $`2^{t_f}`$. Here $`t_f\lt 2^{16}`$. All starting $`t_0`$-bit magnitudes are permitted.
* One stage computes each next signed address as a fixed integer linear form of the signed digits of its input vector. By the binary maps and the coefficient sum bound $`2^M`$ there, each coefficient on a signed digit has absolute value at most $`2^M`$. The intermediate integers and coefficients use $`O(\log u)`$ bits. All potentially nonintegral inverse maps are in the measurement and output factors, separate from the address calculation.
* In the composed formula the query alone determines the vector of final addresses. The same vector works on every column tile with the same input rows. The output coefficients at a given path are fixed. In particular the tile formula holds on arbitrary real input matrices including repeated entries.

Here is the cost of realizing the possibly nonlinear address choices in the lift. For one path on one slice of $`R_*`$ input rows, implement its successive signed-digit conversions by a Boolean circuit of size $`O(R_*(\log u)^C)`$ for an absolute constant $C$. To see this, at a stage with row factor $R$ group the current inputs into vectors of length $R$. For each vector form just the current path's signed sum on at most $`Rt_0`$ signed digits. Each digit selects zero or one of two signed constants. Add the positive and negative magnitudes separately, compare and subtract to obtain the new sign and magnitude, taking a fixed sign for zero. Even partial sums fit $`O(\log u)`$ bits by the coefficient bound and $`R\le R_*`$. Ordinary bitwise addition with carry, comparison and subtraction use linear size in this bit length per operation. The number of entries entering a stage is at most $`R_*`$, and there are at most $`O(\log\log u)`$ stages. This proves the estimate without sharing intermediate paths. The gate description already given uses a constant number of rows per operation on individual bits.

Take the bounded symmetric retained table $T$ from [the box construction](shared.md#selecting-an-entire-graph-inside-one-primary-face), and view $`W_{ib}=T_{x_i b}`$ as a real $`u\times d`$ matrix. With zero padding set

```math
 g=\left\lfloor\frac{\log_2 u}{2(t_f+1)}\right\rfloor,\qquad\space
 s=\left\lceil\frac{u}{gR_*}\right\rceil\space
   \left\lceil\frac{d}{J_*}\right\rceil N_*,\qquad\space
 h=g(t_f+1).
```

We have $`g=\Theta(\log u)`$ eventually. For every row tile, each of its $g$ slices and every path, calculate the signed addresses once for **all** column tiles. Padding uses zero bits. This costs at most

```math
 O\left(\left\lceil\frac{u}{gR_*}\right\rceil\space
        gN_*R_*(\log u)^C\right)\space
 =O(u^{13/8}(\log u)^C)=o(u^2/\log u)                          \qquad (18)
```

rows, even charging all of them as active. The inequality uses $`gR_*\le u`$ eventually and $`N_*=O(u^{5/8})`$. The $h$ address bits per row tile and path encode its $g$ signed values.

For each of the $s$ tile and path occurrences use a variable $D$ for its chosen reading. For each binary pattern $b$ of length $h$ let $`D_b(W)`$ be the corresponding linear reading in the final table, the sum of the $g$ fixed slice forms weighted by the decoded signed values. Allow duplicate readings for the two encodings of zero. For the actual bit wires $w$ impose

```math
       |D-D_b(W)|\ \le\ C_0\sum_{i=1}^h |w_i-b_i|.
```

The right side is affine. Take $`C_0`$ strictly larger than the largest difference of any two such readings on the bounded box for $T$. These inequalities bound $D$ even on fractional data. At a binary address they force the selected value, with both rows tight there and **all other rows strict**. No existence claim about every fractional wire choice is needed. At every binary address and every $T$ these exact values are feasible. The printed count here is $`2s2^h\le2s\sqrt u`$. The active count here is at most $2s$. Applying the fixed output factors and summing row tiles gives $`V_b=\sum_i a_i T_{x_i b}`$ on the selected fold for every retained bit $b$. With $`O(ut_0)`$ more rows gate the bounded $`V_{x_i}`$ by the individual digits with positional weights to obtain $`D_{\rm tot}=\sum_i a_i V_{x_i}`$. The gating of bounded real values uses [the four linear inequalities](reset.md#canonical-prices-and-a-bounded-linear-system).

For the one-stage version use the [linear digit addresses with polynomially logarithmic ranges in the parent](../slq-transfer/addresses.md#sharper-input-and-both-ceilings), representing the integers with $`O(\log\log u)`$ bits each, padding to this width. The row, column and path sizes are powers of $`\log u`$ up to polynomial bounds. Use the same half-width formula with that many bits per slice. Then $`2^h\le\sqrt u`$, (18) is at most $`u(\log u)^{O(1)}`$, and $`s=O(u^2\log\log u/\log u)`$. Unused pattern values can be assigned arbitrary bounded linear forms, since no valid selected code needs them.

## Primary comparison and every tie

Replace the Boolean marker on the low register-input products by $`M p_i^*`$ and its contribution to the low register single by $`M\sum_i q_i^*`$. Use [equation (7)](shared.md#a-box-with-an-aggregate-constraint) for the register-product intervals and aggregate, with $`V_b`$ from above and $`D_{\rm tot}`$ in the low single alongside the branch loss $L$. Keep the signed branches, indicator parameters, guard and expanding intervals of [the Boolean reset](reset.md). The scalar $c$ for the canonical primary score is now evaluated using digit gates for multiplication by the proposed integers, with the same gate on each digit and free positional recombination. It takes $`O(u^2 t_0+ur+r^2)`$ rows. At the chosen fold this is exactly the required score whenever the branch data are canonical. At the guard it vanishes for **all** fold parameters because the last multipliers are zero.

For the two auxiliary systems and the common outer system the resulting primary score is

```math
 \tau M\Psi_a-\tau L+z^\top f\space
 +\tau(-D_{\rm tot}+2a^\top V_x-a^\top T_{xx}a)\space
 +z^\top(T_{xy}^\top a-V_y).                                   \qquad (19)
```

This follows by expansion of the primary score with diagonal reduction and the aggregate equations. At the chosen fold the last two terms vanish identically by the column calculation. The residual $`-\tau L+z^\top f`$ is always nonpositive and zero is attainable for every such fold.

To justify **one finite** $M$ even at fractional wires, first fix the radius constants, then the common boxes, all gate and pattern tolerances and the interval width. Before adding the marker to the projection the systems projected onto these bounded data are polytopes. They are independent of $M$. The grid is finite. At each vertex and each $a$ either (17) is exact or the loss there is positive. Take the minimum of the positive losses over those finite lists, ignoring an empty list. Normalize a nonzero primary by setting $`\tau=1`$. The absolute value of the last two terms of (19) is uniformly bounded over the three polytopes, the grid and $`\|z\|_1\le1`$. Choose $M$ times the minimum loss greater than that bound. No vertex with the wrong fold can win. By convexity the entire maximizing preimage has the correct fold and zero residual. Conversely every feasible point with those properties wins. This avoids any positive separation assumption on the continuum of primary prices.

For clarity the order of constants requires only the following data before the radius choice. At a chosen fold all true input points are feasible with the prescribed digits. Restrict the bounded projection of the auxiliary core, through the scalar $c$ but before expanding intervals, to those folds and the residual-zero conditions. These conditions depend only on which canonical class occurs. This is the finite family used in [the two preferences (13)](reset.md#two-exact-preferences-at-the-secondary-price). In particular, the choices of $`M_1,M_2,D_0`$ do not need the later marker magnitude or the table gates. After adding those gates every such core point still admits all the required choices of expanded intervals at its binary fold.

At a mixed-sign boundary or strict primary only ordinary mass is possible. At a same-sign boundary the secondary radius first chooses the branch of the indicated sign and exactly the nonzero support, including when some $`z_j`$ vanish. It then selects **all** original optimizers at that canonical primary and the original secondary price, by the two strict preference comparisons for nonzero secondary norm. The common terms cancel. At the origin apply the guard. Its largest reward is independent of the fold. The marker on a tested register product, if present, can be maximized on the guard by choosing the appropriate endpoint of $`[0,B_{t_0}]`$ on that coordinate, attainable at a binary fold with every original point. Hence it is again harmless. At zero secondary norm both sides have zero secondary value. This includes the zero query, extreme grid entries, all signs on the tested product and all ties. Equality on the whole subspace of prices for each tested product gives the full projected maximizing-face identities by support addition.

## Accounting on the actual lifts

Use [the outer intersection](stars.md#keeping-the-unused-branches-off-the-active-list) with the same fold, selection and marker on both sides. The outer system takes independent bounded boxes for $T,Z$, with $`0\le L\le2`$ and $`|f_j|\le L`$. Choose the boxes strictly larger than required for the expanded data. At every chosen fold a primary witness in the auxiliary core with ordinary branch, any original point and strict choices of the aggregate intervals gives a simultaneous outer witness. Its box constraints are slack. All pattern rows away from the chosen reading have strict slack, including when the chosen and unchosen readings happen to coincide numerically. At zero primary these same witnesses suffice. The interior enlargement makes every inequality of the additional lift simultaneously slack there after conversion of globally tight rows to equations.

Let $P$ be the number of rows in one outer system, and $`C_\pm`$ the additional rows used to make one corresponding auxiliary system from the given lift, **excluding** the $`N_\pm`$ original rows. The cap can be checked before the intersection by

```math
       N_++N_-+4P+C_++C_-+4\ \le\ u^3 .                       \qquad (20)
```

Indeed each side uses two outer systems, one auxiliary system and two mixing inequalities. This sufficient inequality counts both lifts and all inactive copies. Each of $`P,C_+,C_-`$ is at most $`2s2^h`$ plus $`O(u^2\log u+u^{13/8}(\log u)^C)`$. These extra terms cover all Boolean gates, tables outside the pattern rows, expansions, score gates, simple bounds, residuals and interval rows. With $`d=\Theta(u)`$, $`s=O(u^2/\log u)`$ by the tile estimate. Thus the left side of (20) is at most $`N_++N_-+O(u^{5/2}/\log u)`$. The combined primary active count is at most $`4s+O(u^{13/8}(\log u)^C+u\log u)`$ because only the two direct outer systems need be counted, the display boxes are slack and the remaining outer selection and interval rows outside (18) and the patterns take $`O(u\log u)`$. After a secondary price one can instead charge all overhead rows and the original active counts at the canonical sequence, by the same midpoint witness as in [the Boolean proof](reset.md#rows-and-scope).

For every fixed $`\epsilon\gt0`$, inputs of total cost at most $`(1-\epsilon)u^3`$ therefore fit for all sufficiently large $u$. An input costing the full $`u^3`$ need not leave room. If one also uses [the separate split obstruction](deletion.md), the sufficient condition is twice the left side of (20) plus four at most $`u^3`$, with at most twice the primary active count. In particular the combined obstruction works for any subcubic input sequence. No doubling is used in (16).

A physical pair for $`C_m`$ would be a valid input. An arbitrary pair for just $`C_d`$ has no supplied register tests. Neither its conversion to such an input nor the existence of any cheap full-grid input has been proved. The conclusion concerns a single fixed pair on the specified price tests. It gives no circuit construction, no bound on physical cost from above and no new unrestricted query lower bound.

## A conservative numerical row count for replay

For the nested version a deliberately loose bound per $P$ or $`C_\pm`$, useful for checking (20) with integers, is

```math
 T_*=\left\lceil\frac{u}{gR_*}\right\rceil gN_*R_*,\space
 \qquad\space
 B_{\rm rows}=2s\,2^h+2^{20}(u^2+T_*)(t_0+1)^5 .               \qquad (21)
```

Here $g$ must be positive, $`u\ge128`$, $`d\le6u`$, $`r\le2(t_0+1)`$ and the stage parameters must satisfy the hypotheses above. To make the slack in this estimate explicit, use $`4(t_0+1)`$ bits for magnitudes within each stage. At most $`Rt_0`$ contributions of magnitude at most $`2^M`$ occur in one address, with $`R\le2^{t_0}`$ and $`M\le t_0`$. Accumulate positive and negative sums separately. Each bit of the two gated constants and the two additions per contribution uses fewer than 256 AND gates with free complements. For example, a full adder uses two XORs and a carry given by the OR of two ANDs, with three ANDs per XOR sufficient. Two final subtractions and a choice by borrow also fit 256 per bit. Charge at most $`Rt_0+1`$ such rounds per group of $R$ entries, four rows per AND, at most $`R_*`$ entries total at each stage and at most $`t_0`$ stages. This costs at most $`2^{15}T_*(t_0+1)^4`$ rows in (18). No gates for finding the fixed real measurement bases are included or needed.

For the rest outside the $`2s2^h`$ pattern rows, the folds use at most $`10u(t_0+1)`$ inequalities and $`u(t_0+1)^2`$ XORs. Form the input-square score by two matrix and vector passes with digit gates, the register cross term after a free weighted sum, and the output cross vector with another digit pass. Together with the final branch gates and the aggregate scalar, fewer than $`20(u+1)^2(t_0+1)`$ bounded real gates of four rows suffice. All simple bounds, expanding intervals, aggregate intervals and branch constraints together use fewer than $`100(d+r+u+1)^2`$ rows by counting two per retained or register-product entry per box and the indicated mass and indicator bounds. For these sizes $`d+r+u+1\le10u`$. This gives (21). It is a sufficient allowance, not a minimum. In particular it is valid to check $`N_++N_-+6B_{\rm rows}+4\le u^3`$ directly. A numerical budget with a placeholder for the input size certifies only the space left over for an input.
