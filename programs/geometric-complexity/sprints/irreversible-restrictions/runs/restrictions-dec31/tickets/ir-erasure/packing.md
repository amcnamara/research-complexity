# Packing independent raw equations after one common erasure

**RECURSE · signed · author deduction.** The [parent's test (21)–(23)](../ir-feasible/erasure.md) at `b8d3947135e45485e6f7c431dd80d86a88d28c0a` charges short combinations on actual patches. Here a group may include many raw rows and see arbitrarily many incoming wires. A common space of incoming signals can be eliminated even when every row uses all of it. The other incoming signals incur a measured rank cost. The proof buys a deletion when this cost is small, and gives a necessary sharing condition when it is large. No bound on coefficients is used.

## Graph and patches

Use the [sprint model](../../../../SPRINT.md). At the **current** length $n$ take a graph computing $`h_n`$ on all real prices of singles and distinct unordered pairs. Divide each wire at price $`tw`$ by $t$ and send $t$ to positive infinity. Biases disappear, maxima commute with this limit, and even a bounded absolute error on the entire space vanishes. Normalize as in [the actual equations](../ir-feasible/split.md#actual-prices-and-orientations). Keep arbitrary signed real linear operations, depth, shared wires and direct price bypasses. Each physical binary maximum costs one. In topological order its gap satisfies

```math
       g=Bw+A[g]_+,\qquad A\text{ strictly lower triangular}.                 \qquad (26)
```

Every vector in the kernel of $B$ gives a line on which the graph is linear. The empty word, singles and doubletons show that the hull is full dimensional, so $B$ is injective.

Take $`u=\lfloor n/3\rfloor`$ for large $n$. Use retained banks $`x,y`$ of $u$ bits each and $`\ell=\lceil\log_2(2u+1)\rceil`$ other bits encoding an integer $U$. For a uniform sign vector $`a\in\{-1,1\}^u`$ let $`q_a(z)`$ be the price of

```math
           -(u+a\cdot x-U)^2+(u+a\cdot x-U)(z\cdot y),
                 \qquad \|z\|_1\lt 1 .                                      \qquad (27)
```

Reduce bit squares and drop constants. Every retained word has its own unique completion with discrepancy zero. Every nonzero integer discrepancy gives strictly negative score before the constant is dropped. The exposed face projects onto the full smaller hull. The price variation $`T_a z=q_a(z)-q_a(0)`$ depends affinely on $a$ and includes the mixed block $`az^\top`$.

Choose any one nonempty open patch of $z$ per sign with constant ternary gap signs, using finite piecewise linearity. The choices are common to all rows and decoders. Write $`f_i(a)`$ for the row of variation in gap $i$ on the patch. Write $`f_i^+`$ for that row on strict positive occurrences and zero elsewhere, and likewise $`f_i^-`$ for negative occurrences, **without** reversing its sign. Both vanish on persistent ties. Put $`p_i=\Pr[f_i\ne0]`$. Each occurrence counted by $`p_i`$ is strict. Constant strict gaps also pay in the derivative.

For any positive integer $t$, set

```math
 H_t=\{i:p_i\ge 1/(4t)\},\qquad
 |H_t|\le 4t\sum_i p_i\le4ts,                                                \qquad (28)
```

where $s$ bounds the strict count on these patches. These nested sets work simultaneously for all decoders. Indeed at most $t$ outside positions together respond with probability strictly less than one quarter. A nonzero affine row is nonzero with probability at least one half, by conditioning on one bit with a nonzero coefficient, or by constancy. No combination of either slot at those positions can agree with it with error probability at most one quarter. The [parent's dimension argument](../ir-feasible/erasure.md#what-a-cheap-survivor-would-require) leaves at least $`u^2-2|H_t|`$ mixed dimensions for each decoder. For this use of (21) the polynomial degree is one.

## Fixed signed substitutions before grouping

Restrict (26) to **any prefix**. Its row equation on the patches is $`BT_a=f(a)-Af^+(a)`$. Choose any fixed lower triangular real matrix $P$, including its diagonal. Write

```math
 \begin{aligned}
 K&=(I-AP)^{-1},& W&=KA,& R(a)&=KBT_a,\\[0pt]
 e(a)&=f^+(a)-Pf(a),&& R(a)&=f(a)-We(a).
 \end{aligned}                                                             \qquad (29)
```

Since $`AP`$ is strictly lower triangular, the inverse exists with diagonal one. This is a test on the actual responses. The derivative retains the original choices. With diagonal entries zero or one in a diagonal $P$, the errors are respectively $`f_i^+`$ and $`-f_i^-`$. Choose the scarcer of the two separately at each gate if desired. General $P$ allows prediction by signed earlier unsplit rows as well. The choices are fixed across all signs.

The dimension $`d_0`$ of the span of the rows of $R$ **as functions of the sign** is unchanged by the inverse. On the whole graph it is at least $`u^2`$ by injectivity of $B$ and independence of the mixed functions $`a_i z_j`$. No decoder has been selected in this conclusion. One can discard any $h_0$ positions from the raw row list and still select $`d\ge d_0-h_0`$ independent rows, provided the right side is positive.

Let $I$ index $d$ selected independent rows. Write on this list

```math
                   R_I(a)=F(a)+C Y(a)+Z(a),\qquad
                   \mathrm{rank}\, C\le h\le d/4 .                            \qquad (30)
```

Here $`F=f_I`$ initially. For any common set $H$ of at most $h$ predecessor positions take $`C=-W_{I,H}`$, $`Y=e_H`$, $`Z=-W_{I,H^c}e_{H^c}`$. The common matrix can be dense. One may also put **any** part of the incoming contribution of the form $`CY(a)`$ into this term, with arbitrary real row functions $Y$ and fixed coefficients $C$. The bound needs the rank of these coefficients only. The remaining $Z$ can depend arbitrarily on the sign. This distinction matters when trying to apply (30) to rare predecessors that vary with the trial.

## Disjoint groups

Put $`r=\lceil d/(4(u+1))\rceil`$. There are disjoint groups $`J\subseteq I`$, numbering $`b\ge d/(2(h+r))`$, and fixed row operations $`L_J`$, with

```math
 \begin{aligned}
    |J| &\le h+r, & L_J C_J &=0,\\[0pt]
    \max_{v\in\mathbb R^u}\mathrm{rank}\,(L_J R_J(v)) &=r,&
    \mathbb E_a\,\mathrm{rank}\,(L_J R_J(a)) &\ge r/2 .
 \end{aligned}                                                             \qquad (31)
```

The maximum uses the affine extension, while the expectation uses just the signs. The groups and row operations can be chosen from $`R,C`$ alone.

**Selection.** While at least half of $I$ remains, take a row basis for the remaining part of $C$, of size at most $h$. Subtract combinations of these pivot rows to cancel $C$ in every other remaining row. The corresponding combinations of raw rows are independent affine functions, since each uses its own nonpivot with coefficient one and no other nonpivot. There are at least $`d/2-h\ge d/4`$ of them. Evaluations at an affine frame of $`u+1`$ points jointly distinguish these functions. The sum of the evaluation ranks is at least their number. Some evaluation thus has rank at least $r$. Choose $r$ witnessing rows, keep their pivot subtractions as $`L_J`$, and remove the **entire** group of these rows and all pivots. Repeat from scratch. There were more than $`d/2`$ removals. No pivot will be charged at another group.

**Signs.** A witnessing minor of size $r$ is a nonzero polynomial of degree at most $r$. At a sign where the row rank is $j$, its vanishing multiplicity is at least $`r-j`$. Indeed constant invertible row operations on the minor can make at least that many rows vanish at the sign. Every term of the determinant then has at least that order. By [Dvir, Kopparty, Saraf and Sudan, Lemma 8, page 9](https://arxiv.org/pdf/0901.2529v2#page=9) ([journal](https://doi.org/10.1137/100783704)), the average multiplicity on the sign cube is at most half the degree. This proves (31). Using just the probability of a nonzero determinant could give an exponentially small guarantee instead. The factor one half is attained for diagonal matrices with entries $`1+a_i`$.

For completeness, expand the polynomial in the last variable with leading power $k$. At a base point in the other variables, take a nonzero Taylor coefficient of least order $l$ in the leading coefficient. The same base multi-index in the whole polynomial gives a univariate polynomial of degree $k$. The multiplicity at an extension of the base point is at most $l$ plus the univariate multiplicity. These last multiplicities sum to at most $k$ on the two signs. Induction on the base, whose leading coefficient has degree at most the original degree minus $k$, proves the estimate, starting with the univariate root bound.

**Error.** Even if *each group separately* is tested only on signs in an agreement set of probability at least $`1-\varepsilon`$, its contribution is at least $`(1/2-\varepsilon)r`$ in expectation, counting zero off that set. This uses the rank cap $r$. In particular one quarter error in the whole group identity is allowed. Separate errors for each row need their union controlled. There is no approximation in the smaller support.

## Counting physical positions

Let $`\gamma=1/2-\varepsilon`$, taking $`\varepsilon=0`$ for exact identities. In a group let $`m_J(a)`$ count responding positions in $J$. We may move to $`F_J`$ any further terms whose row space at that sign is contained in the span of those responses. In particular for diagonal $P$ this absorbs all terms indexed in $J$ from $`-We`$. Keep the same $C$ and call the remaining term $`Z_J`$. Set

```math
       \rho_J(a)=\mathrm{rank}\,(L_J Z_J(a)),\qquad
       \Lambda=\gamma b r\ \ge\ \frac{\gamma d r}{2(h+r)} .                 \qquad (32)
```

On the agreement set, $`L_J R_J=L_J F_J+L_J Z_J`$. Its rank is at most $`m_J+\rho_J`$. The proof allows the remaining rank to be measured **modulo** the local response span as well, by projecting each row onto that quotient. This can only decrease the charge. Consequently, writing $`S(a)`$ for the strict count on the entire current graph,

```math
 \begin{aligned}
 \mathbb E S &\ge \Lambda-\sum_J\mathbb E\rho_J,\\[0pt]
 \mathbb E S &\ge \Lambda/B_* \quad\text{if}\quad
        \sum_J\mathbb E(m_J+\rho_J)\le B_*\mathbb E S,\quad B_*\ge1 .
 \end{aligned}                                                             \qquad (33)
```

The first line uses disjointness of the groups. For a sufficient bound in the second, take diagonal $P$ and the position set $H$ in (30). Form $`c_j`$ equal to the number of groups **other than its own**, if any, reached by a nonzero column $`L_J W_{J,j}`$. Then

```math
        \sum_J\mathbb E \rho_J\le
        \sum_{j\notin H} c_j\Pr[e_j\ne0] .                                   \qquad (34)
```

Each term is an outer product on a trial where the opposite slot actually responds. Thus $`B_*=1+\max_{j\notin H}c_j`$ suffices, with an empty maximum counted as zero. The first line of (33) may be much stronger when innovations are rare, cancel, or lie in a small shared span. For arbitrary lower triangular $P$ use the rank version directly. An error there can be nonzero even at an inactive gate. It earns no separate physical credit.

These inequalities can use a fractional family of groups with nonnegative weights, total weight at most one at any local position, with the same weights applied to all terms including $b$. One can also certify individual groups directly by the rank of a minor in (31) without using the greedy construction. For the greedy choice with $`d=\Theta(u^2)`$ and $`\varepsilon\le 1/4`$, the guaranteed scale of $`\Lambda`$ is $`\Omega(u^3/(u+h))`$. This improves on charging just one recovered row per group. A typical group can be much larger than $t$ in (28).

Select **one** price on a patch attaining at least the ceiling of the best proved bound in (33). Use the right derivative there, feeding it the transpose of projection to all retained singles and pairs. Substitute every strict winner at every consumer, preserving one binary maximum of derivatives at each tie. For each direction, losing words stay out for sufficiently small positive steps since there are finitely many words. Hence this one graph computes the smaller support simultaneously at every real price. The construction costs zero additional maxima. There is no substitution of a predicted value into the child.

For starting length $m$ and cost $M$, current cost $N$ **including every repair**, and total label loss $`k=m-n+\ell`$, let $D$ be the nonnegative integer deletion just certified. The margin against [sprint (2)](../../../../SPRINT.md#the-test-at-a-hard-length) is at least

```math
                  M-N+D-M(1-f(m-k)/f(m)).                                    \qquad (35)
```

The first part of the path may be empty or can, for example, fix a label to zero by a negative single price. Recompute all rows, signs, predictions, decoders and groups after any replacement. The joint quantifier in (28) is within a representation. Neither different sign trials nor different redesigns yield additive savings.

## Verification

[Rank.lean](Rank.lean) proves the dimension inequality used in selection for arbitrary linear tests that jointly distinguish the coefficient vectors, and the rank charge for the exact common cancellation at a single trial before the optional local quotient. [rank_check.py](rank_check.py) checks a triangular example, the greedy selection, the signed substitutions, and a sharp multiplicity example in exact arithmetic. The affine frame, disjoint selection, multiplicity, averaging, optional quotient and derivative arguments are hand proofs.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-erasure
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Rank.lean")
python3 -B "$d/rank_check.py"
node graph/github_math.cjs "$d/packing.md"
```

The two Lean axiom reports list only `propext`, `Classical.choice` and `Quot.sound`.
