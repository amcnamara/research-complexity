# Pay for shared ancestors by changing the readings across one cut

**[Signed](../../../../../../OBLIGATIONS.md) · one legal child, conditional growth.** Even the parent that resists every joint slot fix in [the example](proof.md) loses all but an $`O(m^{-3})`$ fraction by changing just its final linear map and removing unused work. The following rule gives the exact best loss within a specified family of linear changes. It handles overlap among the computations they leave unused.

## Choose the cut after one exposure

Start with $M$ physical comparisons. Use one legal $`q,P,k`$ of the [brief](../../../../SPRINT.md). Suppose the current graph after differentiation and any certified substitutions has $`M-s`$ maxima and computes $`h_{m-k}`$ on **all** prices $u$. Count repairs in this size. A homogeneous graph suffices by the all-space scaling argument.

Choose a prefix in a topological order and, within it, an initial part called the core. Keep the core and the suffix. Let $`\mathcal G`$ index the remaining prefix maxima. Collect a finite list of scalar functions $`v_1,\dots,v_l`$ of $u$ crossing this cut. Require every use of the prefix by the suffix and final output to factor through these readings, the core and raw prices. For example collect the linear contributions from the prefix to each later slot and the output. A linear map can use any number of signed inputs. Include bypasses. For $`g\in\mathcal G`$ let $`S_g`$ be the set of readings whose computation has a directed path from $g$, including a length-zero path. Use the supplied computation of each reading. A gate reaching no reading has $`S_g=\varnothing`$.

Pass to the vector space of functions modulo the linear span of raw and core readings. Write $`\bar v_i`$ for the classes and form the relation space

```math
U=\left\{b\in\mathbb R^l:\sum_i b_i\bar v_i=0\right\}.
```

This tests equality as functions, with one coefficient vector at all prices. Equivalently compare the linear forms on every chamber of a common finite subdivision, extending by continuity. No random price sampling is used.

## One substitution that counts each gate once

For $`D\subseteq\{1,\ldots,l\}`$, suppose the projection of $U$ onto the coordinates $D$ is surjective. For each $`j\in D`$ take a relation equal to the unit vector at $j$ on $D$. It gives $`v_j`$ using **only** the retained readings, raw inputs and core. Substitute all these expressions at every consumer. The retained readings are still computed by their old prefix paths. No circular references are introduced. Induction through the unchanged suffix proves the same scalar on the entire space. Conversely, linear recovery from just those readings implies this surjectivity.

Discard every $g$ whose whole set $`S_g`$ is in $D$. With no new maxima, the child size and loss satisfy

```math
M'\le M-s-\sum_{g\in\mathcal G}\mathbf 1\{S_g\subseteq D\},
\qquad \Delta=M-M'.
```

If an internal signal used by a discarded reading also supplies a retained reading, it stays paid. An omitted reading's old computation can still occur internally. It is precisely the path condition that permits deleting a physical maximum.

## A determinant formula for the best guaranteed count at the cut

Let $`r=\dim U`$ and take any full row rank $`r\times l`$ basis matrix $B$ of $U$. For positive scalings $`w_i`$ put $`A=B\,\mathrm{diag}(w)`$ and $`K_w=A^\top(AA^\top)^{-1}A`$. Use the zero projector at rank zero. Empty determinants are one. Then

```math
\max_{D:\ U|_D=\mathbb R^D}\sum_{g\in\mathcal G}\mathbf1\{S_g\subseteq D\}
=\sup_{w\gt0}\sum_{g\in\mathcal G}\det (K_w)_{S_g,S_g}. \qquad (12)
```

Here $`\mathbb R^D`$ denotes coordinates indexed by $D$. The basis distribution is classical, see [Lyons, 2003, Section 5, Theorem 5.1 and (5.3)](https://arxiv.org/pdf/math/0204325v4#page=14) and [the published article](https://doi.org/10.1007/s10240-003-0016-0). The application uses the set of **all** export paths of each paid gate.

For a direct proof, assign an $r$-set $D$ mass $`\det(A_{:,D})^2/\det(AA^\top)`$. Cauchy–Binet normalizes it. Every supported set is legal since column scaling preserves independence. For indeterminates $`t_i`$ and $`T=\mathrm{diag}(t)`$,

```math
\mathbb E\prod_{i\in D}(1+t_i)
=\frac{\det(A(I+T)A^\top)}{\det(AA^\top)}
=\det(I+TK_w).
```

The second equality uses $`\det(I+XY)=\det(I+YX)`$. Comparing squarefree coefficients gives $`\Pr[S\subseteq D]=\det(K_w)_{S,S}`$. Linearity of expectation gives one supported set $D$ attaining at least the sum in (12) for each fixed scaling. Conversely any legal $D$ extends to a column basis without losing a counted gate. Give the coordinates of a maximizing basis weight $R$, the others one, and let $`R\to\infty`$. Its probability tends to one. This proves (12) including the supremum case. It uses no randomness in the child.

Thus a sufficient test against a [putative record](../../../../SPRINT.md#the-test-at-a-hard-length) is

```math
s+\sum_{g\in\mathcal G}\det(K_w)_{S_g,S_g}
\ \ge\ M\left(1-\frac{f(m-k)}{f(m)}\right). \qquad (13)
```

For example, if at least $`\gamma M`$ gates each have at most $t$ consuming readings and the corresponding principal submatrices dominate $`\rho I`$, $`0\lt\rho\le1`$, then the additional saving is at least $`\gamma\rho^t M`$. With $`s\ge0`$ and a positive constant for this fraction at all large minima, short restrictions give the fixed-fraction recurrence. If $`\gamma\rho^t/(k/m)\to\infty`$ along the putative records for each fixed power, this beats every fixed $`Ak/m`$ there. A bound of $`3k/m`$ would suffice for cubic. These are sufficient hypotheses, with no proof here that a minimum must meet them. At a record, (13) must fail for **all** cuts, cores, readings and scalings of this kind on every legal child.

## Stripping the example just by changing the output

Use the weighted terminals $`J_z`$ from [the construction](proof.md#the-graph), taking the unweighted functions as the cut readings. In the intact parent every one is $`h_m`$. This remains true after **any** parent slot pruning that preserves the scalar. In fact apply the [minor argument](proof.md#isolating-a-slot-without-fixing-the-projection-in-advance) at $`P=I`$ to that pruning. Now $`\delta=0`$. On every full-dimensional cell the error entries themselves vanish identically in the parameters. Set just one averaging weight to one and the rest to zero, leaving the chain parameters as they were. This terminal has the correct linear form there. Continuity finishes the proof. The [rational version](rational.md) included these rank-zero tests.

At any eligible $q$, differentiate that parent in the directions $`P^\top u`$, using strict choices only. Every terminal now computes exactly $`h_{m-k}`$. The core can be empty. The classes all equal the same nonzero class, since the child support is nonlinear. Any one terminal spans them. Keep one and erase everything outside its ancestors. Even charging all pattern copies, the exact child costs at most

```math
NM+(N-3)+T+2=NM+N-1+T .
```

From (10) in [the proof](proof.md), $`T=m^3(M+N+m^4+1)`$, $`N\ge m^4`$ and $`W_0=(1-O(m^{-3}))W`$ for a parent pruned as far as possible. Thus the child costs only $`O(W_0/m^3)`$. This shortcut uses no new comparison and does not require the old unwrapped graph. It abandons most intermediate functions. Their large span never prevented this change. In (12) at unit weights each set of users contributes one minus its fraction of the terminals.

## Failure test and checks

For any graph for the actual target, use its sole scalar as the source of $l$ different nonzero linear rescalings and average after undoing the scales. At the cut of these readings $`\dim U=l-1`$, but every gate reaching the scalar has $`S_g`$ equal to all $l$ positions. Every such determinant is zero. The added readings are free. Even a minimum can be displayed this way, though the example concerns this cut only. A large kernel or large diagonal entries alone give no growth. To reopen (13), force simultaneous rank loss specifically on complete sets of consumers, or change the interface itself.

[Readout.lean](Readout.lean) proves `recoverAll` in the quotient given surjectivity and `oneChoice` given the finite law and inclusion sums. The determinant argument, path accounting and application are by hand. [cut.py](cut.py) checks every subset of three small examples by exact fractions. Five overlapping gates give mean saving $`79/32`$ and best saving three, seven rescalings of one gate give zero, and four disjoint copies give three. These checks say nothing about a minimum's best cut or arbitrary lifts.
