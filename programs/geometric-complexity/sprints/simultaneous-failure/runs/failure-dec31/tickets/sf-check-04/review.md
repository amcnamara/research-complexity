# Independent check of the residual rank at one vertex

**Confirmed for the [pinned statement and proof](https://github.com/amcnamara/research-complexity/blob/f06d6b72acf956fde53a312a6ce743da235c142e/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-residual/proof.md#L5-L23).** The complete default pin for `sf-residual` at `f06d6b72acf956fde53a312a6ce743da235c142e` contains only `proof.md`, SHA-256 `594de735cbb40ea5077e528ad757831d279a89e0c9fdcfa40c859946839b1648`. I checked the tree and file digest against the review record. This verdict covers that revision alone. The [faces obligation](../../../../../../OBLIGATIONS.md) remains open in the unrestricted problem.

```math
 ptm\le pr+\sum_{i=1}^{b}\min\{p,25d_i+12\log_2 L_i\}. \qquad (1)
```

The key to the factor $p$ is that each selector needs $m$ readings at every step, but the same residual can spoil readings for **all** selectors. The proof charges each residual dimension up to $p$ times. It counts a physical row at just one step of a given history.

## Quantifiers and adverse test

Take any positive integers $`n,p,t,m`$ with $`p+t+m\le n`$. Use the convex hull $`C_n`$ of the bits and distinct pair products of binary words, a nonempty real polytope $Q$ in the same space, and any polyhedron $P$ mapping affinely onto $`C_n+Q`$ with $b$ inequalities and free equations. For every original vertex $q$ of $Q$, selector $`j\in[p]`$, control word $`x\in\{0,1\}^t`$ and payload $`y\in\{0,e_1,\ldots,e_m\}`$, fix any preimage of $`q+v(e_j,x,y,0)`$. Use its actual slacks. In column $`(j,x,k)`$ with $`1\le k\le m`$, $`F(q)`$ subtracts the zero-payload slack vector from the one for $`e_k`$.

* Fix a finite list of $`L_i\ge1`$ real linear spaces of functions on the **whole** column set per physical row $i$, each of dimension at most $`d_i`$. For each $`i,q`$ use any one listed space and any one member as that row of $`G(q)`$. The spaces can intersect, repeat and have different dimensions. They need only be fixed across vertices and histories. The choices can be arbitrarily correlated. Choosing a separate space for each column would change the premise.
* Require a zero of $G$ when both endpoint slacks are zero. With endpoints $`(2,2)`$, the difference is zero and $`G=-7`$ is locally allowed. With $`(0,2)`$ or $`(2,0)`$ even the sign of $G$ is free. All entries remain subject to list membership and the rank bound.
* For **each** vertex separately require $`\mathrm{rank}_{\mathbb R}H(q)\le r`$ for $`H(q)=F(q)-G(q)`$. No common image, kernel, row space or column space is needed. A usable vertex can be chosen after seeing the full history.

I had reviewed the three earlier CHECK assignments in this run, including translated slacks, subspaces, lists and payment ranks. I had also seen selector and profile leads. The frozen disclosure records that exposure. Before seeing this proof I challenged reuse of the control and payload directions across selectors, conflicting masks with a common maximizing vertex, free movement in a fiber, signed rows, changes of residual space and switching among dependent spaces. I tested the rank by projecting nested column spans and the selection cost by averaging over every split.

## Geometry and arbitrary preimages

Fix an arbitrary binary array $`\sigma`$ of $p$ selector histories of length $t$. Write $`\mathrm{dir}(X)=\mathrm{span}(X-X)`$. I checked [the faces and readings](https://github.com/amcnamara/research-complexity/blob/f06d6b72acf956fde53a312a6ce743da235c142e/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-residual/proof.md#L25-L51) as follows.

1. The squared error for having exactly one selector, plus the spare sum, is affine in the given coordinates after replacing binary squares by singles. Each subsequent mismatch score is affine too. Its zero set among the previous words consists precisely of the words agreeing at the next bit of their own selector. Every selector, suffix and payload remains available subject to the prefix. Minimization preserves exactly the convex hull of the zero words.
2. Write $`C^h,Q^h,R^h`$ for the nested faces at step $h$, including the initial restriction at zero. The reversed score, with constant discarded, lies in $`\mathrm{dir}(C^h)^\perp`$ and strictly separates the chosen face from all excluded target parent vertices. These strict comparisons persist on a nonempty relatively open subset of that complement. A pair of vertices of the current parent of $Q$ whose difference lies outside $`\mathrm{dir}(C^h)`$ ties only on a proper hyperplane there. Finitely many such hyperplanes cannot cover the relatively open set. If the complement space has dimension zero there are no such pairs. Equality in the support sum now gives

```math
 R^h=C^h+Q^h,\qquad \mathrm{dir}(Q^h)\subseteq\mathrm{dir}(C^h).
```

3. The same choice works for every continuation of the current prefix. With $`u_l`$ the selector bits, the readings $`B_{hk}=x_hy_k-\sum_l\sigma_{lh}u_ly_k`$ use pair coordinates. They vanish on the target face and hence kill its directions. They are constant on $`R^h`$, even when the other summand has ties. Each lifted face $`P^h`$ is the whole inverse image in $P$. Any vertex of $`Q^t`$ is an original vertex by successive exposure. Choose one $q$ there for the entire history. The same $q$ may recur for incompatible histories, necessarily so for a point summand. No injectivity is used.
4. For each inequality admitting a strict point in $`P^h`$, take one such point. Average these witnesses, or take any point there if there are none. Nonnegativity makes the average strict on every row for which we took a witness. Translate this point to zero. In $`X=\mathrm{dir}(P^{h-1})`$ all original equations and previous exposing equalities persist. Thus checking slack nonnegativity suffices for membership in the parent. Every row tight at zero is either tight throughout the parent or newly tight in $`J_h`$. The former have zero differential on $X$.

For a direction $v$ killing the new rows, write $s$ for the base slacks and $D$ for the slack differential. Both signs of $`v/K`$ stay feasible with

```math
 K=1+\sum_{i:\,s_i\gt0}\frac{|(Dv)_i|}{s_i}.
```

The new price cannot increase in either sign. Linearity forces equality, so all reading differentials vanish on $v$. Factoring through the restricted slack differential and extending from its image gives one map $`A_h`$ on the new rows for **all** parent directions. This justifies the step even for unbounded fibers, redundant inequalities and lower dimensional parents.

Let $`I_h`$ be exactly the columns matching their selector through $h$, so $`I_0`$ is the full set. Both endpoints of each column in $`I_{h-1}`$ are in the lifted parent for any vertex in $`Q^{h-1}`$. Subtraction cancels the translation and all affine constants. The reading vector is $`(x_h-\sigma_{jh})e_k`$, proving (4) of the parent. For each selector take a word matching through $`h-1`$ with the opposite bit at $h$, using the same suffix for its $m$ probes. The reading matrix is $`\pm I_m`$, including for $`m=1`$. No special choice among preimages was needed.

## Paying for the residual once per history

On $`J_h\times I_h`$ both endpoints are in $`P^h`$ and both slacks are zero. Hence $`F=G=H=0`$ there. This is the only use of the endpoint implication. In [the pinned minor proof](https://github.com/amcnamara/research-complexity/blob/f06d6b72acf956fde53a312a6ce743da235c142e/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-residual/proof.md#L53-L68), the minor at step $h$ can be chosen in the exiting columns because all remaining columns vanish on those rows. Its rows and columns are disjoint from earlier choices. Later columns have zero entries in these rows. The resulting block lower triangular minor has invertible diagonal blocks. Empty blocks contribute zero.

Independently, keep $`H=H(q)`$ fixed. Let $`V_h`$ be the span of its full columns in $`I_h`$ and $`D_h`$ the coordinate projection to $`J_h`$. Since $`V_h\subseteq V_{h-1}\cap\ker D_h`$, rank and nullity give

```math
 r_h=\dim D_h V_{h-1}\le\dim V_{h-1}-\dim V_h,\qquad
 \sum_{h=1}^t r_h\le \mathrm{rank}\,H(q)\le r .
```

At time $h$ and label $j$, let $`S_{hj}`$ be the rows in $`J_h`$ nonzero on some opposite probe in $G$. The $m$ probed columns of $F$ restricted to $`J_h`$ lie in the sum of $`D_h V_{h-1}`$ and the coordinate subspace supported on $`S_{hj}`$. The signed identity therefore forces $`m\le r_h+|S_{hj}|`$. This remains true for $`r_h\gt m`$. The nested faces make the new row sets pairwise disjoint. Writing $`N_i`$ for the number of labels charged to row $i$, double counting gives

```math
 \sum_i N_i=\sum_{h,j}|S_{hj}|\ge ptm-p\sum_h r_h\ge ptm-pr,\qquad N_i\le p .
```

This checks (5) and (6). Even complete reuse of directions across selectors is allowed. For example, if $`G=0`$, the argument forces $`r\ge tm`$ at the chosen vertex. Combining different vertices inside one rank calculation would be invalid.

## Fixed lists and adaptive choices

For a listed space $E$ of row functions, form in $`E^*`$ the span $`U_{j,x}`$ of evaluations at **all** $`(j,x,k)`$ for that $`j,x`$. For label $j$ let $`B_j(h)`$ sum these spans over words matching its first $h$ bits. Put $`W_S(h)=\sum_{j\in S}B_j(h)`$. Let $`C_S(h)`$ count labels in $S$ for which $`B_j(h-1)\not\subseteq W_S(h)`$. Use $M$ for the maximum of $`C_{[p]}(h)`$ over all times and listed systems for this row.

If the row receives any charges, they occur at a single time. One listed space contains its function $g$ for that history. Every surviving evaluation kills $g$ by the double zero. Thus every functional in $`W_{[p]}(h)`$ does too. For each charged label an opposite evaluation lies in $`B_j(h-1)`$ and is nonzero on $g$. Consequently $`N_i\le M`$ on every history, also when the row is never charged. This checks [the application](https://github.com/amcnamara/research-complexity/blob/f06d6b72acf956fde53a312a6ce743da235c142e/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-residual/proof.md#L105-L113). It places no general position requirement on the evaluations. The maximum is over fixed systems, so neither $q$ nor $g$ is conditioned on when bounding that maximum.

### Direct check of the pinned probability calculation

Use independent uniform bits only for averaging. For this row take $`L=L_i`$ and $d$ the largest actual dimension of a listed space, an integer at most $`d_i`$. I checked [the three estimates](https://github.com/amcnamara/research-complexity/blob/f06d6b72acf956fde53a312a6ce743da235c142e/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-residual/proof.md#L70-L103) in their stated order.

* Fix a system, a set $S$ and a time $h$. Conditional on earlier prefixes the next bits are still independent and fair. Reveal one label at a time, starting with the zero span $W$. Each parent subspace is the sum of its two children. Whenever it escapes the current span of already revealed children, at least one child adds a dimension. With $`\lambda=4/3`$, the multiplier of $`\lambda^{\#\mathrm{trials}}2^{-\dim W}`$ has conditional mean at most $`\lambda(1+1/2)/2=1`$. Without a trial it is at most one. Any parent escaping the final span incurred a trial. Hence $`\mathbb E\lambda^{C_S(h)}\le2^d`$, including for empty $S$.
* Split labels independently with equal probabilities into training $T$ and held out $S$. A given system has at most $d$ strict training dimension drops. Conditional on $T$ and all its words, the selected pairs of system and time are fixed. The bound just proved holds on $S$ at each such pair. Let $`Z_T`$ be the largest held-out count there, including zero. Bounding the exponential maximum by one plus the sum gives $`\mathbb E\lambda^{Z_T}\le1+Ld2^d`$. Dependence among the pairs is harmless.
* Conversely fix a history and one maximizing pair **before** splitting. Let $A$ be its $M$ counted labels. If $`A\cap T\ne\varnothing`$, an escaping training parent witnesses a strict training drop since even the new full span misses some vector in that parent. Every label in $`A\setminus T`$ escapes the new held-out span at this same pair. Thus $`Z_T\ge|A\setminus T|`$ on this event. For $`M\ge2`$ each counted label is held out with a designated different counted label in training with probability $`1/4`$. These events count distinct labels at one pair and need no independence. Therefore $`M\le4\mathbb E_T Z_T`$ there. Adding one handles $`M=0,1`$, including a single selector.

Average over histories and use $`\lambda^{\mathbb E Z_T}\le\mathbb E\lambda^{Z_T}`$ by convexity. Since $`(4/3)^3\ge2`$ and $`2^d\ge d+1`$, this gives

```math
 \mathbb E M\le 1+4\log_{4/3}(1+Ld2^d)
 \le 1+12\log_2 L+24d\le25d+12\log_2 L\quad (d\ge1).
```

Indeed $`1+Ld2^d\le L2^{2d}`$. At $`d=0`$ every count vanishes. These checks include $`L=1`$ and $`t=1`$. Taking the minimum with $p$ for each row before summing the expectations proves (1). No independence across rows enters.

### Independent split calculation

As a separate check on selection bias, keep the same full-history maximizing set $A$. Over all splits, the mean of $`\lambda^{|A\setminus T|}`$ is $`((1+\lambda)/2)^M`$. The entire contribution from $`A\cap T=\varnothing`$ is $`(\lambda/2)^M\le1`$. On the other splits use the detection inequality above. Thus

```math
 (7/6)^M\le1+\mathbb E_T(4/3)^{Z_T},\qquad
 \mathbb E(7/6)^M\le2+Ld2^d\le L2^{2d}\quad(d\ge1).
```

The last inequality uses $`L2^d(2^d-d)\ge2`$. Convexity and $`(7/6)^{12}\ge2`$ suffice for the claimed constants. This check also works for a tied maximum chosen by any fixed rule before the split.

## Evidence and limits

[Exact finite tests](adverse.py) check all 729 ternary fillings of a two-row, four-column matrix with the later two entries of the first row forced to zero. Two rank-one matrices supported on different rows can yield rank two if their nonzero rows are spliced together. With the forced zeros removed, the all-ones matrix has rank one despite two unit local ranks. These are controls on the rank argument alone.

I also checked the fixed-prefix moments, selected-pair moments, detection implication and split inequalities on every history and split for five small lists. Two had $`p=t=1`$, in dimensions zero and one. Each remaining list had $`p=4,t=3`$, giving 4,096 histories times 16 splits. A line supported at the zero word for every label attains $`M=4`$, with mean $`1031/1024`$. Adding the complementary word as a second system raises the mean to $`1655/1024`$ while either fixed system alone has the original mean. Adding a third system with dependent and independent payload evaluations in a plane gives $`8719/4096`$. A fixed-time or fixed-space bound by itself would miss the selection issue. For a single line at one bit, the parent can escape simultaneously for all $p$ labels when every bit misses its sole support. This occurs with probability $`2^{-p}`$ and illustrates why the dimension estimate is in expectation.

The parent is a hand proof. I found no additional mathematical premise or unchecked implication in (1). The following formal checks cover parts of my verification. All ten `#print axioms` outputs in namespace `ResidualCheck` list only `propext`, `Classical.choice` and `Quot.sound`.

| Lean file | Verified part | Inputs supplied by hand |
| --- | --- | --- |
| [Geometry](Geometry.lean) | `readings` gives one factorization on the parent by testing both signs. | Faces, strict point, prices and constancy on the child. |
| [Flag](Flag.lean) | `flag_rank`, `probe` and `history` prove the span drop, support charge and sum over times and labels. | Restrict to one vertex. Mask all but the new rows, absorb the common sign in the map for each label and shift the step index by one. Disjointness gives the row double count. |
| [Selection](Selection.lean) | `one_time` bounds the exponential moment by a recursive average over arbitrary subspace pairs. | Given fixed earlier words, those pairs are the two child spans and each bit has two equally likely values. |
| [Split](Split.lean) | `split`, `selected` and `menu` verify the independent split calculation, sum over selected pairs and logarithmic constants. | Identify the maximizing set, prove detection, count the drops and group histories by training words and earlier held-out prefixes. Apply `one_time` within each group. For dimension zero all escape sets are empty. |
| [Rows](Rows.lean) | `counted` checks the dual witness. `aggregate` applies the cap and sums marginal bounds. | Each dual has the dimension of the chosen space. Identify the appropriate listed system and step, then compare to the maximum on the same history. |

Replay from the repository root with Lean 4.19.0 and the built sibling Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -eu
ticket=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-check-04
python3 -B "$ticket/adverse.py"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in Geometry Flag Selection Split Rows
do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$file.lean"
done
```

## Attribution and scope

The [selector pivot argument](https://github.com/amcnamara/research-complexity/blob/d4c9a3ce842877664036ec14304cceef430820ff/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-partition/flag.md#L15-L42) supplies the earlier geometric idea. The [prefix rank report, section 1](https://github.com/amcnamara/research-complexity/blob/39d8537d8d6a9158e7d3f7506e22ab493a554678/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/reports/2026-12-31-100034-prefix-rank.md#L13-L27) already gives the list estimate for separation and even allows different witnesses within one space for the charged labels. Here the surrogate can lose nonzero probes. Its residual at one vertex bounds the loss over all times. I checked the pinned derivation directly without assuming either earlier result.

For comparison, [Hertrich and Loho, version 4, page 3](https://arxiv.org/pdf/2411.03006v4#page=3) define virtual extension complexity by minimizing the sum of the two costs ([journal](https://doi.org/10.1137/25M180130X)). [Kaibel and Weltge, version 6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) give an exponential bound for the ordinary correlation polytope ([journal](https://doi.org/10.1007/s00454-014-9655-9)). [Aboulker and coauthors, version 2, Observation 5](https://arxiv.org/pdf/1806.00541v2#page=2) give monotonicity of ordinary extension complexity under graph minors ([journal](https://doi.org/10.1016/j.orl.2018.12.001)). None of those statements supplies a bound on this decomposition for arbitrary summands.

Priority is unresolved. After freezing I searched the program and history indexes by selector prefixes, translated slack differences, common faces and subspace sampling, and checked the academic graph for preprint and journal references and citations. The 31 December 2026 search used arXiv updates through 29 December, the 10 November S2AG computer science snapshot with citing years from 2020, July Crossref and 30 December OpenAlex and Semantic Scholar updates. The history index was stale, outgoing references sparse and the Hertrich–Loho and Aboulker journal identifiers lacked computer science corpus matches. The primary comparisons above use the linked arXiv versions. I did not verify identity with all published editions.

**Unrestricted decision remains open.** With $`p=t=m=\lfloor n/3\rfloor`$ and $a$ inequalities for $Q$, the two bounds

```math
 r\le tm/2,\qquad \sum_i(d_i+\log_2 L_i)\le C(a+b)
```

for the same admissible data at a fixed $`C\gt0`$ would give $`ptm/2\le25C(a+b)`$ and hence $`a+b\ge ptm/(50C)`$. The proof does not establish simultaneous control of those quantities for arbitrary lifts. A verdict on that additional implication or on a later revision requires separate evidence.
