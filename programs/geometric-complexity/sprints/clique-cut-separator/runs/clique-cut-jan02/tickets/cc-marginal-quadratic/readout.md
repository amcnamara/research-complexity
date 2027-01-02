# How many shared coordinates does exact bit recovery need?

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · candidate on [the signed grid](../../../../MODEL.md). The [square construction](fold.md) at `d0faf82aba65b9a986cc34aa05ff2e052a62db39` uses $`d=\binom{3r}2`$ shared coordinates to force the ordinary decoded bits inside a private block. The physical inequalities can be arbitrarily numerous in the lower bounds here. We charge the **dimension of what is shared**, even allowing unrestricted real precision.

## Requirement and bounds

There is a distinguished central private block with no raw input. It must output the canonical binary digits of the decoded pairs at **every feasible witness** of each genuine binary input. It suffices to have affine output equations on its own variables and common data. All blocks see the decoded pairs. Each other block may also see both fields of one specified raw edge. At fixed raw pattern its lifted constraints must be convex, as they are in the ticket. Only finitely many blocks are used. There are $b$ unrestricted extra shared reals. The bounds apply if those are the quadratic coordinates.

* With only affine functions of the decoded array supplied for free, $`b\ge d`$. More generally, if the allowed sets of raw edges are a family $\mathcal H$, the exact minimum is their **cover number** for all $d$ edges. No cover means recovery is impossible.
* Even allowing unlimited prescribed shared affine statistics of **one selected law**, $`b\ge d-6`$ for one raw edge per block. With up to $a$ raw edges per block, $`ab\ge d-6`$. More precisely a union of at most $b$ observation sets must have full row-observation rank on the simplex described below.
* If the affine statistics must work for every generating law, the full cover bound holds again.

The selected-law conclusion counts coordinates modulo affinely supplied statistics. For example if all prescribed quadratic readings are linear combinations of $b$ functions plus affine statistics, the system can instead use just the $b$ values and affine statistics by substitution. The lower bound even permits the $b$ values to have no prescribed semantics. Only the existence of one simultaneous witness having the promised affine readings is needed.

These are bounds for an exact reader of the kind used to supply an arbitrary lift with binary inputs. A separator that only has to get the accept/reject answer right need not contain such a reader. The [smaller fixed-mass test](common.md) does not have the full readout requirement.

## A simplex with only six fewer columns than edges

On $3r$ labels reserve four pads, named $1,2,3,4$ for this argument. Among the $`n=3r-4`$ other labels fix an initial set $B$ of size $r-2$. Toggle one or two of the $n$ labels, meaning remove it if in $B$, add it otherwise. Complete to size $r$ by these rules.

| Toggles | Pad choice |
|---|---|
| One addition | Any one |
| One removal | Any three |
| Two additions | None |
| Two removals | All four |
| A removal and an addition | Exactly pads $1,2$ |

There are $`h=\binom n2+4n=d-6`$ masks. **Every nonnegative measure on them is the unique measure among all masks having its pair readings.** Moreover the incidence columns are linearly independent.

Write $`T_i`$ for the indicator that nonpad label $i$ was toggled, $`D=\sum_i T_i`$ for the toggle count, $`R=\sum_{i\in B}T_i`$ for the number removed, and $`P_a`$ for pad membership. Each is affine in the physical label bits. Pair readings determine mass and singletons by the fixed mask size, so every quadratic expression in these indicators has determined total. Since $`(D-1)(D-2)`$ is nonnegative and has zero total, each positive atom of any alternative measure has one or two toggles. The number of pads is $`2-D+2R`$.

For each pad pair $a,b$ consider

```math
                   P_aP_b+R(1-P_a-P_b)+\binom R2 .                \qquad (1)
```

When $R=0$ at most one pad occurs and this vanishes. With two removals all pads occur and it vanishes again. At $R=1$ it is $`(1-P_a)(1-P_b)`$. This vanishes for a single removal. Thus (1) is precisely the indicator of a mixed double toggle avoiding pads $a,b$. For every pair except $3,4$ its total is zero in the displayed family. The other five zeros force the two selected pads for a mixed double to be $1,2$. This proves support inclusion.

Now each $`T_i T_j`$ reads the entire weight of its unique double toggle. Subtract all these columns. In the residual, a single addition $i$ with pad $a$ is identified by $`T_i P_a`$ and a single removal $i$ missing pad $a$ by $`T_i(1-P_a)`$. These are linear readings of the residual pair array. This is also a linear left inverse for signed combinations supported on the family. It proves independence. At mass one the family spans a simplex face. The zero totals used above successively expose faces, since the second set of functions is nonnegative on the face exposed by the first.

## What an exact reader would imply

Let $V$ be the $`d\times h`$ incidence matrix of this family. Give each column $d!$ units of mass. Denote the resulting measure by $`q_0`$ and its array by $`Y_0`$. Choose the canonical input at $`Y_0`$ and fix every shared affine statistic to its value at $`q_0`$. These readings are jointly feasible by uniqueness and the existence assumption.

Project each noncentral block at this input and these fixed readings onto the $b$ extra coordinates. These convex sets have a common point. For the central block add the condition of **positive Hamming disagreement** from the correct output string $u$ before projecting. With its affine output $v$ this is the open half-space

```math
                  \sum_{i:u_i=0} v_i+\sum_{i:u_i=1}(1-v_i)\gt0 .
```

This additional convex set cannot intersect the joint intersection, by exact recovery. Since the family is finite, Helly's theorem applies also to this open condition. The additional set and at most $b$ other blocks already have empty intersection. Indeed an empty subfamily of size at most $b+1$ must include the additional set. Let $I$ be the union of the raw edges read by those other blocks.

We claim $`V_I`$, the restriction to these rows, has rank $h$. Otherwise choose a nonzero integral kernel vector $z$ with $`\|z\|_\infty\le d!`$. For example express one dependent column on a column basis by a nonsingular row minor, then clear its determinant. All determinants have the stated bound, including the rank-zero case by a unit vector. The two measures

```math
                     q_+=q_0+z,\qquad q_-=q_0-z
```

are genuine with distinct arrays by independence. Both arrays agree with $`Y_0`$ on $I$. Every entry lies between zero and $`2d\,d!\lt 2^{dJ}`$ by the registered widths. Take their canonical encodings. These share the same raw bits at the selected blocks and all the affine shared readings average to the fixed ones, because both laws are forced.

Choose simultaneous feasible witnesses with the prescribed affine statistics at the two inputs. Average all common coordinates and the selected private witnesses. The selected noncentral blocks now pass at $`Y_0`$ with the **same** extra coordinates, since their raw bits did not change. The central block passes there too. Its output is the average of the two correct strings. At least one differs from $u$, giving strictly positive disagreement. This contradicts the small empty intersection. It proves the rank claim and hence $`ab\ge h`$. The construction uses only actual required inputs. It relies on convexity of individual blocks at fixed observations, with no correctness assumption on fractional inputs.

If the common readings supplied for free are affine in $Y$ alone, use any $d$ independent clique columns instead. They exist by [the span calculation](fold.md#one-copy-of-the-supplied-lift). The same argument works, since no law needs to be identified for these affine readings. It also works with arbitrary affine statistics if all generating laws must admit witnesses, by using the specified three measures. Now $`V_I`$ has rank $d$, so the selected observation sets cover every edge.

## Matching construction for a prescribed cover

Choose a minimum cover. Assign each edge to exactly one covering set. In place of the separate squares share one quadratic per chosen set, the sum of $`Y_e^2`$ over its assigned edges. Inside the block for this set use [the local upper bounds (3)](fold.md#the-local-upper-bound) on the individual edges with private outputs, equating their sum to the common coordinate. In the central block use separate [lower chains (4)](fold.md#recovering-all-the-bits-privately) and equate their starting heights' sum to the same coordinate. The upper sum is at most the sum of the squares, the lower sum is at least that much, and equality forces zero excess for every edge. Thus each bit is forced individually. The physical overhead remains $6N$ including the cube. The additional equations are sparse sums. The cover comparison is nonuniform for an arbitrary family, requiring the chosen cover as data. For a budget of any $a$ edges per block one can give successive disjoint groups of size at most $a$, obtaining $`\lceil d/a\rceil`$ coordinates directly with [the same bit accounting](fold.md#one-copy-of-the-supplied-lift).

## Checks and related geometry

[Readout.lean](Readout.lean) proves the small empty-intersection implication from Mathlib's finite Helly theorem, the pad identity and the two roots of the count test. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. [readout.py](readout.py) checks 1,155 individual columns and signed combinations for $`3\le r\le9`$, and screens all 22,146 masks through $r=6$ against the supporting tests. The general simplex, rank and application arguments are manual.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-quadratic
python3 -B "$D/readout.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Readout.lean")
```

For the finite version see [Danzer, Grünbaum and Klee, Helly's Theorem and Its Relatives, introduction, p. 102](https://academicweb.nd.edu/`andyp/teaching/2013SpringMath366/DanzerGruenbaumKlee.pdf#page=2). The earlier [shared-coordinate test](../cc-marginal-selected/thin.md#extra-unrestricted-shared-coordinates) at `444d1c3faa4b2356e69dde18490cc2284ad648cb` combined many subfamilies to count inequalities. Here a particular central output supplies the one set that must occur in the empty intersection. Compare [Maksimenko, 2013, abstract](https://www.mathnet.ru/php/archive.phtml?jrnid=fpm&option_lang=eng&paperid=1501&wshow=paper) on neighborly faces without the fixed mask size, and [the rigid-state construction](../cc-marginal-selected/states.md) at the same earlier revision. The purpose here is near-full linear dimension with an explicit left inverse on a single fixed-size slice. I searched the shared index and offline titles for simplex faces, Boolean quadric polytopes and convex partitions, and checked the reference and citation coverage for DOI 10.1007/s10958-014-2171-x. No exact S2AG seed resolved and only one Crossref reference was returned. See [the coverage dates](fold.md#checks-and-attribution). Priority and independent review remain open.
