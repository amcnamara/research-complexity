# A single set of recipients can carry all the full-rank blocks

**JOINT · counterexample for one path's equations.** On one fixed layout and any prescribed path, take **all sibling masks** at every stage. Include their full continuations with the original masks at later stages, every payload order, every word and every translated column. Even the following requirements together are consistent with $`O(n^2)`$ positions on each side of this sample.

* There are $`I=tm`$ distinct positive sources. Every source has exponentially many disjoint blocks, each with one end and $s$ alternative starts. Here $`s=\binom{\lfloor d/1024\rfloor}{2}=\Theta(n^2)`$.
* Restrict **every** block of **every** source to the **same** $s$ negative positions. Its raw matrix there is a scalar multiple of the identity with diagonal at least one. Each alternative can pay its whole unit demand at the matching position. The rank survives arbitrary deletion of entries below one and also survives normalization of the original columns by their diagonal losses.
* Give sources quota $s$, put $`T=2^{d/512}`$ in [CUT's graph](../pr-cut/cut.md#1-common-data-and-the-cut) and take any positive integer recipient cap $`B=o(t)`$. The optimum after reselection is at most $`B\,O(n^2)=o(Is)`$. For **every minimizing cut**, every nonzero payment on the displayed alternatives lies in its high-degree set $H$. This last assertion concerns the unmodified entries, including those off the identity minor.

These are exact numerical identities on true summand and sum points. They are also actual multiplier and slack payments of two bounded outer formulations that support this price list. The formulations **fail the all-price identity** at a specified objective below. The result refutes a direct sum of ranks based on the listed hypotheses, including exact concentration in $H$. It leaves the [unrestricted decision](../../../../SPRINT.md) open.

## 1. One fixed realization

Use [the branching factorization](branching.md) at `a9da4d55c86911efaf788f5bfebdb8fd2827bfe5` with all bits fixed by a prescribed path $P$ and at most **one** departing stage. In this note $s$ denotes the quota above, not the number of free bits. Start with a point and add only REGISTER's $`td`$ segments $`[0,M(E_{u_{h,1}}/2+E_{i,u_{h,0}})]`$ of the length specified there. Denote their sum by $Z$. Use [DESIGN's scaled padding](../pr-design/pairs.md#what-changes-and-what-it-costs) at `b6ba8464f6fe6d1266a40069f21c8302a1d55814`.

```math
 \lambda=n^9,\qquad Q_*=(1+\lambda)Z+\lambda C_n,\qquad
 R_*=(1+\lambda)(Z+C_n).
```

Use precisely the elementary prices, cumulative gaps and probes in the [historical review](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f`. We only need the direct gap identities. Take multiplier three on the preceding price at each step. Include also the rows obtained by using two at the last multiplication. Include all prefixes. All readings on one history have a common optimizer on the true bodies. Indeed at each stage $g$ the mask $`V_g`$ prescribes the segment endpoints $`B_g=V_g`$ minimizing all the readings there, and all other stages evaluate to zero on those segments. A closing square can have ties. The target has a common zero whenever the registers match.

Write $S,T$ for the original columns of $`Z,Z+C_n`$ as in [the one-path proof](path.md). Here $T$ with column arguments denotes a column, not the threshold. For a complete history $V$ let $`q^0_V`$ be its endpoint in $Z$. For each data set $X$ of size at most two take the word $`c_V(X)`$ with matched registers and zero payload and spare bits. At the terminal negative optimizer

```math
 q_V(X)=(1+\lambda)q^0_V+\lambda c_V(X)
```

use the right factors of $`S(q^0_V)+\lambda T(q^0_V,c_V(X))`$. Take the uniform average over these $`N_0=1+d+\binom d2`$ points **and their preimages** as the terminal witness. For the translation by any word $Y$ use the same average with $`S(q^0_V)`$ replaced by $`T(q^0_V,Y)`$. Use all the original factor positions on each side separately. Thus all losing crosses and all components use one common list. Other column labels take the decompositions in [Section 4](branching.md#4-which-costs-persist-after-changing-the-bodies). Repeated labels may keep their own preimages.

**Realizing the payments.** For either true body $`P_*`$ write $`m_w=\min_{v\in P_*} w\cdot v`$ and let $`u_w`$ denote the left factors. Use variables $v,z$ with

```math
 w\cdot v-m_w=u_w z\quad\text{for each sampled }w,\qquad
 z\ge0,\qquad -L\le v_i\le L .
```

Choose one $L$ strictly exceeding every absolute true coordinate on both bodies. The right factors are feasible at all column points, hence the projected body contains the true body by convexity. Each $`u_w`$ is a feasible optimal multiplier on the nonnegativity rows, using zero on the added box rows. Thus the prescribed payments are actual products at optimal value. The $`2D`$ bounding inequalities are counted per side. One can discard unused factors, making the entire feasible set bounded since a positive coefficient in some equation bounds each retained component. These constrained lists are finite even with all payload orders. If the same price has several labels, use their individual equations and the specified dual choice per test.

The main cumulative step $`w=3w_{\rm prev}+f`$ is the sum of the previous price and the auxiliary price $`2w_{\rm prev}+f`$. They have a common true optimizer, so their minima add also on the outer body. Every optimizer at $w$ therefore wins the previous price. Within that face it minimizes $f$, as required for the successive exposures. The argument applies to every main prefix.

**Failure elsewhere.** No sampled price uses the pair of two distinct payload bits. That output can vary over $`[-L,L]`$ on each outer body independently of the equations. Maximizing this coordinate gives difference zero, while the target maximum is one. For the true bodies the [duplicate-bit prices](path.md#3-what-changes-when-more-rows-are-required) still force exponential rank by the invariance of the positive block under scaling. These outer formulations are witnesses only for what follows from the sampled equalities.



## 2. Sources, blocks and starts

For each stage $h$ and payload $j$ use the positive word position of [Section 1](branching.md#1-set-up-the-reserves) for that elementary reading. Its multiplier at this substep is one. Its column value on any disjoint probe at that sibling is one, since the word term uses the actual endpoint mask. The added word components $`c_V(X)`$ contribute zero at this position. The full positive gap is one, so every other position contributes zero. This holds for every sibling and every disjoint mark using the specified continuation. Consequently there are exactly the indicated distinct payers for these marks, with **all masks tied** in the order for each. For the path itself one can use the empty data probe at every substep.

Write $`p=\lfloor d/1024\rfloor`$ and $`K_0=2^{\lfloor d/64\rfloor}`$. Choose a common set $J$ of $p$ indices, two separate data indices $z,w$ outside it and $`\log_2 K_0`$ further tail indices. They fit for all sufficiently large $n$. At each stage $h$, make one block per binary tail.

* Its common end $`V_h`$ is zero on $J$ and $z$, opposite to $`P_h`$ at $w$, equal to the indicated pattern on the tail indices and zero on all remaining bits. Use the terminal history $V$ agreeing with the path at every other stage. Use data probe $`\{z\}`$.
* Its starts $`A(E)`$ are obtained from this end by setting $z$ and exactly the pair $`E\subset J`$ to one. Both masks depart at stage $h$. Every start can itself use the empty disjoint probe on its own history.
* Order all starts before the end, and place these groups consecutively in the chosen tie order, using the same choices for every payload. Include all other masks too. If marked-mass blocks are desired as in DESIGN, insert unused masks after each group until its mass reaches $`2^{-d/64}/(2K_0)`$. Under the uniform disjoint-pair law the group has mass at most $`(s+1)(2/3)^d`$, below that threshold eventually. The overshoot per group is at most $`(2/3)^d`$, so there is ample remaining mass. All disjoint cells were retained.

At the end the current register is one, the payload is $`e_j`$, and $`V_h`$ misses $z$. At the start $`A(E)`$ hits $z$ once, so the same probe has target gap zero at every current substep and matches the earlier counts. The switch demand is one, from the original end payment. Only **one** switch per block can be used in the disjoint family for a given source. Every choice of one per block works. There is no claim that the same blocks survive all tie orders.

## 3. Reading the very same negative positions

Use the data terms from slot one of [the branching proof](branching.md#3-paying-an-exceptional-stage). For each $`i\lt v`$ in $J$ select the physical position with oriented mismatch $`A_i=1,C_i=0`$, second index $v$, and selected start bit $`A_v=1`$. Denote this set of $s$ positions by $`H_0`$. There is **no** stage or payload index in $`H_0`$.

For the source at the current stage, the previous departure counts agree at zero, and the decoded slot mask $C$ equals $`V_h`$. At a starting payload step write $`c=\sum_j\lambda_{hj}/2\ge1/2`$ as in [Section 1 of the one-path proof](path.md#1-quantifiers-and-the-added-inequalities). There is no closing square at this stage yet. On the indicated row of the negative lift the multiplier is $`c[A_i=A_v=1]`$. The column is zero on the original $S$ block. Its value on the translated word component is $`1+x_i x_v`$ because $`C_i=0`$. Exactly one data set in the average contains both indices. Therefore the **raw negative payment** here is

```math
 Y_{iv,E}=\lambda c(1+1/N_0)\,[E=\{i,v\}].                          \qquad (9)
```

All other entries in the full matrix are retained. On this restriction each column is a positive multiple of a different coordinate vector. Hence the columns are independent and the span on $`H_0`$ is exactly the same in every block and every source. The start coefficient $c$ is common within each block with one order used for all siblings. Varying the payload order by stage poses no problem. Run cyclic choices of the pairs across the blocks, allocating the whole demand to the corresponding row in (9). Every source can then give each of the same $s$ recipients at least $`\lfloor K_0/s\rfloor`$ units. These choices coexist. For the individual maximum $`W_{i\ell}`$ in [CUT, equation (2)](../pr-cut/cut.md#1-common-data-and-the-cut) at `844ebd73eb356ae8a7cbff358c1feb0fdb336bdf`, each recipient in $`H_0`$ can instead get $`K_0`$ per source.

## 4. Why even the remaining payments lie in the cut

Let $`a_*`$ be the number of negative positions of this sampled realization including its box bounds. Here $`a_*=O(n^2)=O(s)`$. Use all the retained switch options to form the graph, with an edge when the individual maximum reaches $T$. For a source subset $X$ write $`d_X(\ell)`$ for its degree at recipient $`\ell`$. If $X$ minimizes the cut expression, then

```math
 s(I-|X|)\ \le\ \Phi
 =s(I-|X|)+\sum_\ell\min(B,d_X(\ell))\ \le\ B a_* .                  \qquad (10)
```

The last comparison uses all sources. Thus $`I-|X|=O(B)`$. Every recipient with at least $`\min(t,m)`$ neighbors over the whole graph belongs to $`H=\{\ell:d_X(\ell)\ge B\}`$ once $`B=o(t)`$. This already includes $`H_0`$.

To check **every** nonzero position on the displayed alternatives, put $`F=E\cup\{z\}`$. The masks differ precisely at $F$, all from one to zero. All preceding positions yield zero by matching, all later multipliers are zero, and the old point incurs no cost. In the current stage the word term at the endpoint is zero on the matched components. The counts agree, so there is no refund, no earlier discrepancy charge and no term (5) of the branching proof. The following list exhausts the nonzero possibilities, indexed by $`i\in F`$.

| Position | Payment on the alternative | Number of sources able to repeat it |
|---|---|---|
| Direct segment and current mismatch on the two original blocks | $`Mc`$ and $`\lambda(M-K)c`$, respectively, with $K$ from the one-path proof | All $m$ at this stage |
| Data index $v$, bit case $`e=A_v`$ | $`\lambda c\,\mathbb E(1+e x_i x_v)`$ | At least all $m$ at this stage |
| Count term | $`\lambda c\,\mathbb E(d+x_i C\cdot x)`$ | All $`tm`$ |
| Current register term | $`2\lambda c\,\mathbb E(U-x_i u_h)`$ | All $m$ at this stage |
| Payload term at an already read index $`j'`$ | $`\lambda(\lambda_{hj'}/2)\mathbb E(1+x_i)`$ | At least its own substep at every stage |

Expectations are uniform over the $`N_0`$ components. In the register term $`u_h\le 2`$ and $`U\ge3`$. All listed payments are at least one. The closing term has zero coefficient. The box bounds always use zero multipliers.

For a fixed pair and a fixed stage, repeat the same alternative in every block. A data bit case occurring at all then occurs on at least $`K_0/2`$ blocks because it is constant or a tail digit. The bit at $w$ may differ across stages with $`P_h`$, so in that case only the $m$ sources of this stage are needed or asserted. All other data bit cases repeat at every stage. Each listed recipient therefore has its own disjoint unit-paying family of size at least $`K_0/2\ge T`$ for at least $`\min(t,m)`$ sources. These are separate tests of possible edges. The simultaneous allocation following (9) instead divides the blocks among the chosen recipients. Equation (10) proves the asserted exact containment. Further reselection in the same lists cannot exceed $`Ba_*`$ chosen edges because the recipient capacity applies to the entire negative list.

## 5. Verification and remaining decision

[Core.lean](Core.lean) proves the cut retention step with the precise sufficient inequality $`B a_* + s B\le s\,\lvert\mathrm{active}\rvert`$, the two-index test and independence given the diagonal entries. With Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero, `#print axioms` reports subsets of `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](core_check.py) forms start and end data separately, checks all 1,296 alternatives on a small gadget with six payload orders against the **total** scaled slack, tests the identical minor and the repeat counts on all 105 active tags per order, and checks 16,595 finite cut comparisons. The gadget uses $`d=8,m=t=3,r=4`$ and three paired indices for visibility. It tests identities, not the large-size thresholds. The geometric realization and asymptotic statements are hand proofs. No independent verdict.

```sh
p="$PWD/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-joint"
python3 -B "$p/core_check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$p/Core.lean")
```

DESIGN supplied the averaged terminal points, large scaling and pair readout. CUT supplied the graph before reselection. The supervisor proposed testing large rank on a common set of recipients from the minimizing cut. The [one-path proof](path.md#4-limits-checks-and-provenance) records the box sources and search limits. The contribution here is the simultaneous realization with a **common diagonal submatrix** and support contained in every minimizing cut for the stated capacities. It uses the elementary conclusions of the register test directly. The [independent review](../pr-check/review.md) concerns the historical polynomial pairs, with recipients allowed to depend on the split. No review of that result extends to this outer model, or conversely. No priority claim is made.

A proof using actual inequality counts must force incompatibility across a broader set of prices or use another consequence of equality of the bodies at every price. The missing step is to rule out shared factors across those additional rows. Requiring more columns or summing the ranks of the displayed restrictions cannot do it.
