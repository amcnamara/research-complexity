# Charging one lift restriction using conflicts on individual inequalities

**Supervisor working test for [faces](../../../../../OBLIGATIONS.md). Open for $V$ and $G$.** At a hypothetical polynomial budget, almost every disjoint pair forces **every** witnessing positive inequality to distinguish many different negative choices. Below I count only distinctions witnessed on that particular inequality. The test allows different translations of the columns on every row. It gives a costed path for the degree test under one missing hypothesis. Two lifts of exactly the same bodies can give opposite answers to that hypothesis.

## One node of the descent

Use the [join exposure and test prices](../tickets/ir-lift/deletion.md) at `f1c522bfeba055cef172ae590a237e35b29e8dad`. In the [sprint model](../../../SPRINT.md), let $Q$ be any nonempty polytope and $`R=C_m+Q`$, with arbitrary real polyhedral lifts of total cost $M$ counting inequalities only. The join uses $`k=s+\log_2 p+1`$ extra labels, where $p$ is a power of two and $`n=m-k\ge p(s+1)`$. The base projects onto all $`C_n`$. Each of $p$ blocks has points $`c_{j,B}`$ indexed by $`B\subseteq[s]`$. The separate affine readings on block $j$ are the constant one, singles and pair products of $B$, zero on the base and the other blocks. These suffice for all tests below. Keep the ambient coordinates until the last projection.

Expose the join in both bodies. At a subsequent node write $`C,Q_0,R_0=C+Q_0`$ for the current target and summands. Select one remaining block, suppress $j$, and choose a base point $`c_*`$. For each $`A\subseteq[s]`$, the test $`w_A`$ is zero off the block and gives $`-(1-|A\cap B|)^2`$ on $`c_B`$. Perturb it by subtracting a sufficiently small positive multiple of the block's constant reading to get $`q_A`$. The entire block loses, every other target part stays, and $`F_{Q_0}(q_A)\subseteq F_{Q_0}(w_A)`$ by finiteness of the projected vertices. Choose **one** $`z_A\in F_{Q_0}(q_A)`$, freely and separately on each row.

Let $`T_A,I_A`$ be the sets of remaining positive inequalities tight throughout the full lifted maximizing faces at $`w_A,q_A`$ respectively. Then $`T_A\subseteq I_A`$. Faces upstairs are full preimages, including in the presence of unbounded fibers. Denote the slack at a lifted point $y$ by $`s_i(y)`$ and the projection by $`\pi`$. For $`i\in T_A`$ define its column set

```math
 U_i(A)=\{B:\ \exists y\text{ feasible},\ \pi y=c_B+z_A,\ s_i(y)\gt0\}.
```

Call $i$ a witness at $`(A,B)`$ if $`i\in T_A`$ and $`B\in U_i(A)`$. At every disjoint pair at least one witness exists. The point $`c_B+z_A`$ loses by one at $`w_A`$, so no preimage can satisfy all the equalities of that face. Indeed, an average of one strict witness per remaining nontight row lies on the face and is strict on all those rows. If a point outside the face satisfied the equalities, a short step from the average away from that point would improve the objective. In contrast, at $`|A\cap B|=1`$ there is no witness. Every such preimage is optimal.

For fixed $i$, group just the labels $A$ with $`i\in T_A`$ by equality of $`U_i(A)`$. The groups may differ completely between inequalities. Define

```math
\begin{aligned}
 d_i(B)&=\#\{U_i(A'):i\in T_{A'},\ |A'\cap B|=1\},\\[0pt]
 f_i&=\Pr_A(i\in I_A),\qquad \Pr(A)=2^{s-|A|}/3^s .
\end{aligned}
```

The distribution is the row marginal of a uniform disjoint pair. The probability of deletion uses the actual perturbed child. Each group counted in $`d_i(B)`$ omits $B$ and hence differs from any group witnessing $`(A,B)`$. Distinct sets also require distinct $`z_{A'}`$, since the fiber condition at fixed $B$ depends only on that point. For each such $`A'`$ the slack at both base translates and at $`c_B+z_{A'}`$ is forced to zero. The fourth vertex $`c_B+z_A`$ admits positive slack. Lifting this parallelogram therefore gives a nonzero alternating sum in the kernel of the linear part of $`\pi`$, detected by this same row. These kernel vectors need not be independent.

## One charge despite changes of columns

Let $`K\ge1`$. Write $`\gamma`$ for the proportion of disjoint pairs admitting at least one witness with $`1+d_i(B)\le K f_i`$. Then

```math
      \mathbb E_A |I_A|=\sum_i f_i
           \ \ge\ \frac{\gamma}{4K}(3/2)^s .                         \qquad (1)
```

Here is the counting proof. Fix an inequality with $`K f_i\ge1`$. Independently mark each of its groups with probability $`u=1/(2Kf_i)`$. Keep witnessed disjoint pairs whose own group is marked and for which **none** of the groups counted in $`d_i(B)`$ is marked. For any two kept pairs, the row of one cannot meet the column of the other exactly once. The marked group would have been forbidden for that column. Such a family has size at most $`2^s`$ by the valid-set bound in [Kaibel and Weltge, v6, proof of Theorem 1, pp. 3–4](https://arxiv.org/pdf/1307.3543v6#page=3).

The own group is distinct from every forbidden one. At an eligible pair the retention probability is

```math
 u(1-u)^{d_i(B)}\ge u(1-u d_i(B))\ge 1/(4K f_i).
```

Hence at most $`4K f_i 2^s`$ disjoint pairs qualify through this inequality. A row with $`K f_i\lt1`$ has none. Sum the upper bounds, allowing multiple witnesses for the same pair, and divide by $`3^s`$. This proves (1). The counting argument compares alternative prices only to obtain an expectation.

There is a second conclusion **without the frequencies**. For $`L\ge1`$ use marking probability $`1/(2L)`$ on each inequality. With at most $M$ inequalities,

```math
 \Pr_{A,B}\big(\exists\text{ witness }i\text{ with }1+d_i(B)\le L\big)
                \le 4LM(2/3)^s .                                     \qquad (2)
```

Thus when $`M\le m^a`$, taking $`L=m^b`$ and $`s\ge (a+b+c)\ln m/\ln(3/2)`$ gives an exceptional fraction at most $`4m^{-c}`$ for fixed positive $`a,b,c`$. Outside it **every witness** requires more than $`L-1`$ different column sets on one-hit rows. This is a necessary condition on actual lifts. It applies for each choice of the $`z_A`$ with its own exceptional set. It gives no assertion about a common exceptional set.

## Full child and rate

Fix the order of the $p$ blocks. At each node choose the next $A$ by the displayed marginal. Convert all newly tight rows on both sides to equations. Each step preserves the exact difference, because the face of a Minkowski sum is the sum of the two faces at the same price. At the end project to the retained singles and pairs. This gives one legal pair for **all** child prices, with all surviving rows paid and no repairs. Along any realized path rows removed at different stages are disjoint. If $`\bar\gamma`$ is the average over stages of the expected conditional $`\gamma`$ at the reached node, then one deterministic path has net deletion

```math
                    \Delta\ \ge\ \frac{p\,\bar\gamma}{4K}(3/2)^s .       \qquad (3)
```

The initial join savings and all negative deletions are extra. The argument requires the node tests on the actual residual pairs. If using a replacement, subtract its full excess and reassess the next test on that pair.

Take $`K=m^\beta`$, $`\bar\gamma\ge m^{-\sigma}`$, with $`\beta,\sigma\ge0`$ fixed, and $p$ the largest power of two at most $`m/(2(s+1))`$. For each fixed integer $`A\ge4`$ choose

```math
 s=\left\lceil\frac{(A-2+\beta+\sigma)\ln m+2\ln\ln m}{\ln(3/2)}\right\rceil .
```

Then $`p=\Theta(m/\ln m)`$ and $`k=O(\log m)`$, with constants allowed to depend on the exponent. At putative strict record lows with $`M=V(m)=o(m^A)`$, (3) gives $`\Omega(m^{A-1}\ln m)`$, exceeding $`AkM/m`$. The exact same test with $`A=3`$ would give cubic. Omitting the $`2\ln\ln m`$ term for $`A=3`$ gives $`\Omega(m^2/\ln m)`$, sufficient against $`3kM/m`$ for records of $`m^3/\log_2^2(2m)`$. A fixed fractional loss would require the right side of (3) to reach $`\delta M`$. This guarantee alone with a fixed logarithmic budget cannot force that for arbitrary costs.

The first missing step is to obtain the indicated frequency and conflict condition at minimizing pairs, for unbounded fixed degrees, or to turn the forced changes of (2) into another paid deletion. The [reviewed triangular reduction](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) would transfer a lower rate from $V$ to $G$. No lower rate has changed here.

## Adverse change of presentation on the same bodies

The following comparison holds at every reached node of the specified path experiment. Use only the stated separate block readings for the prices. For each block put $`v_{j,B}=c_{j,B}-c_*`$. These vectors span a space of dimension $`1+D_s`$ with basis the vectors for $`|B|\le2`$, by the join coordinates. For each $`h\in[s]`$ put

```math
 d_{j,h}=2v_{j,\{h\}}-v_{j,\varnothing}.
```

On this block $`w_A`$ evaluates $`d_{j,h}`$ to $1$ for $`h\in A`$ and $`-1`$ otherwise. Use as $Q$ the sum of the segments from zero to each of

```math
         d_{j,h}\pm\epsilon v_{j,B},\qquad |B|\le2,\qquad
         \epsilon=1/(2(s+1)^2),
```

over all $`j,h`$. Thus $Q$ has a box lift of $`a_0=4ps(1+D_s)`$ inequalities. Both signed perturbations of each generator have the prescribed strict sign at $`w_A`$, since $`|w_A\cdot v_{j,B}|\le (s+1)^2`$. The sign persists for sufficiently small perturbations. The join exposure annihilates every segment, and earlier block tests annihilate segments of each later block. The choices therefore remain available. Use the same $`R=C_m+Q`$ in both presentations.

* **Irredundant visible facets of $R$.** Charge $`a_0+\#\mathrm{facets}(R)`$. For a witness $i$ at $A$, its original facet normal $w$ has $`w\cdot v_{j,B}\ne0`$ for some $B$, by the slack difference from the base. Suppose $`i\in I_{A'}`$ too with $`A'\ne A`$. Choose a differing bit $h$. The two restricted faces include a base point translated by opposite endpoint choices for every segment at $`(j,h)`$. Both translated points lie on the original facet. Since each maximizes $w$ on the original sum, its component on each segment must also maximize $w$. Opposite endpoints force $w$ to annihilate both displayed generators for every basis vector. Subtracting shows $w$ annihilates the whole block space, a contradiction. Thus $`f_i\le(2/3)^s`$ for every witness. In fact $`d_i(B)=0`$ when $i$ witnesses $`(A,B)`$. Nevertheless $`\gamma=0`$ for $`K\lt(3/2)^s`$.
* **Simplex for $`C_m`$ and a separate box for $Q$ in the positive lift.** Charge $`2^m+2a_0`$ across both lifts. For a disjoint pair use the nonnegativity row of the simplex coordinate of $`c_{j,B}`$. That word is still available at this node. The row is tight at $`w_A`$ and positive on the point represented by that word plus $`z_A`$. It is tight after **every** perturbation deleting this block. It cannot be tight at a one-hit test on this same $B$ because the word then wins. Hence $`f_i=1`$, $`d_i(B)=0`$ and $`\gamma=1`$ already at $`K=1`$.

The two descriptions differ in which rows persist across incompatible negative choices. Neither description has a minimum-cost guarantee. Even the second description's large deletion might pay only its initial excess over $`V(m)`$. Both permit discarding the entire common addition and using a child simplex of $`2^n`$ inequalities. Neither defeats complete redesign.

## Scope of the checks

The [block path](../tickets/ir-lift/challenge.md) at `c19a2f0811a4c91907ad99b81c02c17aee49abd6` counts common column choices or distinct negative faces. The [earlier edge test](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/edge.md) at `4f624b09212a9096fa5e796b7b4e0aad9e159965` uses the same valid-set cap. Here the forbidden sets are local to each physical row and column, and their cost is compared with actual removal frequency. The probability estimate and alternating scalar difference are checked in [Conflicts.lean](Conflicts.lean). The [exact controls](conflict_checks.py) check 1,024 two-bit column tables, 12,492 group markings and 75,800 generator signs through seven bits. The lift geometry, counting application and rate substitutions are hand arguments pending independent review. Attribution beyond these comparisons remains open.

```sh
python3 -B programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/reports/conflict_checks.py
f=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/reports/Conflicts.lean
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f")
```
