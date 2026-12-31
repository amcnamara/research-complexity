# Strict comparisons at one price while a whole smaller cover survives

**Supervisor candidate for [signed reuse](../../../../../OBLIGATIONS.md).** In the exact [output-free model](../../../SPRINT.md), take $`n\ge2`$ payload bits, $`m\ge1`$ selector bits and $`b=\lceil\log_2(n+1)\rceil`$ further bits. Put $`k=n+m+b`$ and $`D=1+m(n-1)`$. For every cover there is one price at which at least $`T`$ distinct physical maxima compare strictly, where

```math
 T=\min\left\{t\in\mathbb N:2^t\binom{D+t}{D}\ge(n!)^m\right\}.
```

At **every** price of the family below, the tied maxima and the additions alone suffice for a full smaller cover. Consequently

```math
 L(k)\ \ge\ L(n)+T,\qquad
 T\ \ge\ mn\big(\log_2 n-O(\log\log (n+2))\big).
```

This charge counts physical gates simultaneously and allows arbitrarily many other ties. The recurrence is additive. Even its iteration is consistent with polynomial cost.

## A face carrying orders and a full cube

Use $`x`$ for the payload word with weight $`s`$, selector bits $`z_i`$ with sum $`j`$ and unsigned binary value $`u`$ of the last $b$ bits. Independently in each selector row choose a ranking $`r_i`$ of the payload positions from one through $n$. Use apex price zero and base score

```math
 2us-u^2-2n(1-j)u
 -\sum_{i,h}(2r_i(h)-1)z_i x_h -8n^2\binom j2 .
```

This is a legal price since the expression is quadratic in bits with zero constant. When $`j=0`$ it is nonpositive and vanishes precisely for $`u=0`$, with every $x$ allowed. For $`j=1`$ it equals $`s^2-(u-s)^2`$ minus the selected row cost. The least sum of $s$ distinct positive odd numbers is $`s^2`$, so equality with zero occurs exactly for a prefix of that row with $`u=s`$. For $`j\ge2`$, use $`2us-u^2\le n^2`$ and $`u\le2n`$. An upper bound in units of $`n^2`$ is $`1+4(j-1)-4j(j-1)\lt0`$.

The tight word set distinguishes all $`(n!)^m`$ prices by their labeled chains. Only the selector by payload entries vary and each row sum is fixed. Thus the linear span of the prices has dimension at most $D$.

## Why a ternary record determines the tight words

Write $`X=\{w:(e-c_x)\cdot w\ge0\text{ for all full words }x\}`$. Keep the outcomes left strict, tied or right strict at **all** maxima, including discarded wires. A binary completion chooses either input at ties. Substitution gives linear input gaps and the corresponding weak inequalities define a closed cone. On it all wires are linear by induction. At each price in $X$ some compatible cone has full dimension and is contained in $X$.

Indeed, approach the price through the interior of $X$ avoiding the boundaries of the finitely many full cones and all lower-dimensional cones. Pass to one full cone repeatedly attained. If its interior also met the exterior of $X$, an open segment crossing could be perturbed to give a simple wall patch inside the cone interior. More explicitly, choose interior endpoints on opposite sides and avoid intersections of distinct boundary hyperplanes along the segment. Delete the finitely many proper within-wire cuts on that patch. All wire supports are linear on a neighborhood, contrary to required coverage there. This argument uses the full signed price domain and allows arbitrarily small positive margins.

For two prices in $X$ with identical ternary records, take such a cone at the first one. The second satisfies the same completed inequalities, with the same equalities. Their segment extends slightly at both ends inside the cone, since every other inequality is strict at both ends. Every apex gap is nonnegative along the extension. Vanishing at either original point therefore implies vanishing at both. In particular the records of the displayed family are distinct. Other completions can have lower dimension or fail to lie in $X$. They are used only for counting.

## Counting strict comparisons without charging ties

Fix a binary completion. Its gaps are linear on the span of the prices after formal substitution. For compatible prices the subset of nonzero gaps specifies the entire ternary record. In dimension at most $D$, any list of linear forms has at most $`\binom{D+t}{D}`$ different such subsets of size at most $t$, independently of the length of the list.

To see this, take one representative per subset and split on the first form. If all values are zero, discard it. Otherwise the zero branch lies in a subspace of dimension at most $`D-1`$ and the other branch has at most $`t-1`$ nonzeros left. Pascal's identity gives the bound by induction on the list length, starting at one for an empty list. The split with a nonzero value requires both $D$ and $t$ positive.

For $g$ physical maxima, a price with at most $t$ strict comparisons is compatible with at least a $`2^{-t}`$ fraction of all $`2^g`$ completions. Ties at repeated inputs still permit both formal choices. Counting incidences in the two orders gives

```math
 \#\{\text{family prices with at most }t\text{ strict comparisons}\}
 \ \le\ 2^t\binom{D+t}{D}.
```

This proves the lower count at one price. For its asymptotic estimate use $`T\le \lceil m\log_2(n!)\rceil`$ and $`\binom{D+T}D\le(e(1+T/D))^D`$ with $`mn/2\le D\le mn`$. Integral comparison gives $`\log_2(n!)=n\log_2 n-O(n)`$. All constants are independent of $m$.

## The remaining physical graph

At any displayed price $w$ expose all wire faces. A strict maximum passes its selected child's face, a tied one uses the hull of the two faces, and addition uses the sum. Bypass the strict maxima and project to the apex and the payload singles and pairs. Deleted input coordinates become zero. This uses no new gates and preserves every shared use, even on losing branches.

Take any smaller simple wall price $v$ and perturb $w$ by a sufficiently small positive multiple of the zero lift of $v$. Among base labels tight at $w$, exactly those projecting to the designated payload label tie the apex now. They exist by the zero-selector branch. All other labels are strictly below. This new price is a limit of generic simple prices for the original graph. Favor one tied full label by adding a small Hamming distance penalty to the other labels' scores, absorbing its constant in the apex price, then delete the finitely many proper cuts in the simple wall.

By [finite closedness of positive height width](one-bit.md), some original maximum has positive height width at the perturbed price. Generic coverage suffices because the required direction has height one. For sufficiently small perturbations, all wire faces there are precisely the second exposures of the faces at $w$, by finiteness. Projection preserves height and commutes with this second exposure. Thus a wire in the reduced graph has positive height width at $v$, even if the original witness was bypassed. A sum with positive width has a child with positive width, and inputs are points. Hence a remaining physical maximum witnesses coverage. One reduced graph works for all $v$. This proves the recurrence.

## Limits and verification

The [prefix count](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md), [block orders](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-045327-startup.md) and [strict profiles](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-163022-strict-profiles.md) are antecedents. The additional claims here are the sparse count for actual coverage records and its simultaneous use with an entire surviving cube. The earlier total counts alone do not specify the strict gates at such a price. I used the high chamber observation of [CHARGE](../tickets/ac-charge/collapse.md). Sources compared at `46a0ffed72ccc0c6d8e91e8679d34e8b930f286e`.

These prices differ from the disjoint group truncations where [CHARGE can confine strict work to quadratic size](../tickets/ac-charge/common.md). This test charges no width of a residual polytope from its approximation. Extra breaks, multiple witnesses and [one common supplying comparison](../tickets/ac-glue/links.md) are allowed. No independent payment for different survivors follows. A superpolynomial recurrence still needs to limit sharing of residual costs or charge more work in a single restriction. This is a structural bound with no extraction, compiler or class implication. Independent review and priority are open.

[SparseSigns.lean](SparseSigns.lean) proves the support count on a subspace and the incidence inequality from the two fiber bounds. The two Lean 4.19 axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. [Exact fixtures](strict_centers.py) check 402,656 single-selector identities and 1,204 multiple-selector bounds for $`2\le n\le6`$, including the full zero-selector branch for each size. The geometry, application to the graph and asymptotics are written proofs.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/strict_centers.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/SparseSigns.lean")
```
