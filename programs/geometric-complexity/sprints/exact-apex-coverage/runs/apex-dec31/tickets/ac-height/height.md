# The right jump can occur below the apex wall

**The local sufficiency claim fails.** For every $`k\ge 2`$, seven extra gates can expose the exact primitive jump $`H_x=e-c_x`$ at a strictly losing word of weight two. They add **zero** witnesses on every genuine apex wall generic for the enlarged graph. The same holds with at least $`2^j-1`$ unrelated break heights from $`8j+2`$ more gates. This applies to any fixed finite covering graph. A two-bit control below makes the counterexample unconditional, with rational lines and arbitrarily small positive margins.

The [sprint model](../../../../SPRINT.md) uses real price coordinates, zero and binary addition and maximum. All physical gates count once, including unused ones. Write $`s_w=p(w)^\top y`$, $`c_w=(0,p(w))`$ and $`e=(1,0)`$. At a break with jump $`\lambda H_x`$, $`\lambda\gt0`$, equality of the two linear pieces implies $`a=s_x`$. Here is where the inference to strict dominance fails.

## A segment that never supplies a required generic wall

Fix $`x=(1,1,0^{k-2})`$, $`z=(0,1,0^{k-2})`$, $`X=s_x=y_1+y_2+y_{12}`$ and $`Z=s_z=y_2`$. Adjoin

```math
 T=\max\{a+Z,\ \max\{X+Z,X+X\}\}.
```

Two additions form $X$, three form the arguments, and two maxima finish the wire. Its triangle has vertices

```math
 A=e+c_z,\qquad B=c_x+c_z,\qquad D=2c_x .
```

Indeed $B,D$ are distinct at height coordinate zero and $A$ has height coordinate one. When $`X\lt Z`$, the inner maximum strictly favors $B$. At $`a=X`$ the exposed face is exactly $`[B,A]`$. The adjacent slopes in increasing height are $B$ then $A$, with $`A-B=H_x`$. Yet $`s_z\gt a`$.

At a genuine generic wall for any word $w$, $`a=s_w\ge X,Z`$. The difference $`B-D=c_z-c_x`$ is nonzero and horizontal. Also $`A-D=e+c_z-2c_x`$ has first coordinate one and coefficient $-2$ on the first single. Neither is parallel to $`H_w`$, so both ties are excluded, even below the exposed face. A tie of $A,B$ requires $`a=X`$, hence $`w=x`$ and $`X\gt Z`$. Now $D$ strictly dominates both. Thus neither maximum supplies a nonpoint face on a required generic wall.

Adjoining these gates leaves all old wires unchanged. Every wall price generic for the enlarged graph was generic for the original graph. At such prices the set of witnessing physical gates is exactly the original set. Even a single last maximum with shared suppliers can stay last, by ordering the independent additions and maxima before the old graph. For several simultaneous false positives, reuse $`a+Z`$ and the inner maximum, add $X$ to each, and compare them again. These three gates give a translated segment with the same jump. All the new within-wire differences already occurred above.

## Four segments and an explicit regular line

For $`k=2`$ take the four segments $`S_w=[e,c_w]`$, each at its own maximum of point inputs $a$ and $`s_w`$. These cost four maxima and the two additions for $X$, which can be shared with $T$. Every price on each word hyperplane exposes its whole segment. Thus the combined graph costs eleven gates before padding and covers all required prices. It even has two distinct witnesses at the losing height, from $`S_x`$ and $T$. To obtain multiple witnesses on a true wall as well, a translated copy $`\max(a+X,Z+X)`$ costs at most three more gates, sharing $X,Z$.

For any integer $`n\ge3`$ take

```math
 y=(1,3,-1-1/n),\qquad
 (s_{00},s_{10},s_{01},s_{11})=(0,1,3,3-1/n).
```

The scores are distinct. Each control segment ties only at its own height. In the triangle, $B,D$ never tie, $A,D$ tie only at $`3-2/n`$, outside the four scores, and $A,B$ tie at $`3-1/n`$ with the required difference. This also checks the inner segment and all translated copies. Every remaining wire is a point. This is regularity for **every** word and every vertex pair. The loss and the margin at the true wall are both $`1/n`$ at fixed $`\lVert y\rVert_\infty=3`$. On these same lines $T$ alone misses the true wall. Its local false positive persists after adjoining it to the cover.

## Exponentially many irrelevant breaks on the same line

Use the [sprint's tent control](../../../../TRANSFER.md#failure-test-for-b) with the shifted input $`a+y_{12}`$ and $`c=y_1`$. Start $`U_0=a+y_{12}`$, $`V_0=0`$ and form $`2c`$ once. Each step uses seven additions by sharing doubles, and one maximum.

```math
 U_{i+1}=2U_i+2V_i+2c,\qquad
 V_{i+1}=\max\{4U_i,4V_i+2c\}.
```

Only for the proof, $`t_i=U_i-V_i`$ gives $`t_{i+1}=\min(2t_i,2c-2t_i)`$. For $`c\gt0`$, each affine traversal of $`[0,c]`$ splits into two full traversals in opposite directions, alternating across successive subintervals. Hence there are $`2^j-1`$ interior bends on $`0\lt a+y_{12}\lt c`$, each requiring a break in at least one actual wire. For the displayed line this interval lies strictly between $`s_{10}`$ and $`s_{11}`$.

After the initial sum, all padding slopes lie in the span of the forms $`a+y_{12}`$ and $`y_1`$. Thus each difference in a nonsingleton padding wire has equal coefficients on $a$ and $`y_{12}`$. No nonzero such difference is parallel to any $`H_w`$. Thus padding adds no generic wall witnesses. To check regularity explicitly, write a difference as the form $`h(a+y_{12})+b y_1`$. With $`m=8j+2`$ padding gates, $h,b$ are integers and $`|h|\le 2^m`$, since each gate can at most double the largest input coefficient. At the four scores the values of $`n(a+y_{12})`$ are $`-n-1,-1,2n-1,2n-2`$. A tie therefore forces $n$ to divide $h$ or $`2h`$. Taking $`n\gt 2^{m+1}`$ forces $`h=b=0`$. This handles nonmaximizing pairs too.

For any $k$ and any fixed original graph, regular rational lines exist in the same strict region. For a within-wire difference $`(r,v)`$ and word $w$, the forbidden equality is $`(v+r p(w))^\top y=0`$ unless $`v+r p(w)=0`$, exactly the allowed parallel case. Avoid these finitely many proper hyperplanes and all score ties. The two-bit example extends to an open set by taking the other singles sufficiently negative and other pairs near zero. The strict inequalities and any prescribed positive upper bound on the gap persist in a sufficiently small neighborhood. Rational points remain after the exclusions. All gates were fixed before choosing the line. Taking $`j=k`$ has linear added cost.

## Exact subtraction and the approximation check

Let $P$ be the Minkowski sum of all physical maximum polytopes, counted once each. Put $`C=\mathrm{conv}\{c_w\}`$ and $`K=\mathrm{conv}(C\cup\{e\})`$. In the four-segment control there is a direct certificate for $`P+C=Q+K`$. Take $Q$ to be the convex hull of endpoint sums with at least one base endpoint. Then $`Q\subseteq P`$ and $`Q+e\subseteq P+C`$ by exchanging that endpoint for $e$. Conversely, the only endpoint sum left to handle is $`4e`$, and $`4e+c_w=(3e+c_w)+e\in Q+K`$.

Given any such identity, appending maximum polytopes summing to $R$ adds $R$ to both $P$ and $Q$. The residual is still the prescribed intersection. Indeed the identity forces

```math
 h_Q(u)=\min\{h_P(u),h_P(u)+h_C(u)-\langle e,u\rangle\},
 \qquad Q=P\cap(P+C-e).
```

The equality of sets follows by intersecting the support halfspaces, also after augmentation. No cost bound for $Q$ follows. At the losing price $u$, $`F_C(u)=F_K(u)`$ because $`Z\gt a`$. Taking exposed faces and cancelling the common summand by support functions gives $`F_P(u)=F_Q(u)`$. Thus exact subtraction permits the entire spurious segment.

For a separate two-bit precision control, replace just the $`S_x`$ comparison by $`\max(Na+y_1,NX)`$ for a positive integer $N$, using $`O(\log(N+1))`$ binary additions. After division by $N$ solely for measuring error, its support differs from that of $`S_x`$ by at most $`|y_1|/N`$. At $`a=X`$ its tie would require $`y_1=0`$ and its vertex difference $`NH_x+c_{10}`$ is nonparallel to $`H_x`$. The other three segments tie only at their own heights. Every generic true wall price for $x$ is missed, even with $T$ and the padding. Such prices exist with arbitrarily small positive margins by perturbing near $`(1,3,-1+1/n)`$ as above. The losing segment can still be present on regular lines on the other side. This check separates a failure of coverage after perturbation from a false positive in the exact cover.

## Scope and checks

The [published brief](../../../../SPRINT.md) and [transfer note, B and its failure test](../../../../TRANSFER.md#failure-test-for-b) are pinned at `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. The note requires a true crossing to be present. It does not require every correctly directed crossing to be genuine. This counterexample rejects only that stronger local inference. It leaves the cost of simultaneous exact coverage, in particular exclusion of every polynomial bound for $`L(k)`$, open. No compiler premise is used or decided.

[Height.lean](Height.lean) checks the two-bit integer arithmetic after clearing denominators. It covers the listed vertex pairs, the four segment ties, the losing jump and strict sides, the inequalities excluding new generic witnesses, and the padding tie bound given the coefficient limit. Run from `lean/` with `lean ../programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-height/Height.lean`. Lean 4.19.0 reports only `propext`, `Quot.sound` and `Classical.choice` across the five axiom checks. The graph interpretation, real-price arguments, gate counts, padding induction, general perturbation and Minkowski identities are proved here in prose. This is an author check.

The triangle iteration is classical. See [Telgarsky, COLT 2016, Lemmas 3.8 and 3.10, Corollary 3.9](https://proceedings.mlr.press/v49/telgarsky16.pdf#page=8). The shift and all-pair check above concern the sprint's wire model. The scoped program index and semantic paper search were checked alongside the academic graph (S2AG CS 2026-11-10, arXiv through 2026-12-29, Crossref 2026-07). The preprint and its DOI resolve together. Local reference coverage was empty and incoming links partial. No priority claim is made.
