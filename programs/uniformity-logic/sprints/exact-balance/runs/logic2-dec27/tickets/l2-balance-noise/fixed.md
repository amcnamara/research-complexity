# Prescribed winners under noisy restriction

Use the [ordered one-isolate model](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) for the [universal scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) and [compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md). Keep all local requirements and joint graph extension on positive tuples. Only one-name deletions are relaxed, by at most $`\epsilon`$ in TV for every specified deletion **including** the joint preorder. No inventory is supplied. The parameters are

```math
 j\ge1,\quad s=2j+4+(j+2)^d,\quad n=2cs^2,\quad k=\min(n,C(j+1)).
```

For now require the prescribed first-half ballot of every queried name. For sufficiently large effective $C$ and $`\epsilon\le2^{-n^{40}}`$, **the schedule accepts**. At $k=n$ take any atom of the full designated law. Its simultaneous extension realizes all votes so it gives an actual balanced graph at this size. Below assume the large-size conditions in [the accounting](history.md#costs).

## Count before weighting

Apply [the partial lift](lift.md) and use its notation. Let $L$ integrate under the resulting exactly consistent partial laws $p$ with no external observation. Use [the absolute convention](https://github.com/amcnamara/research-complexity/blob/5f91cedb0dbcab58defffded0b2f141f24a4c0e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-bits/loss.md#absolute-errors) at scale $`e=\alpha`$. Thus $`u\simeq v`$ means $`|u-v|\le K(n)e`$ with effective polynomially bounded $`\log_2 K`$, uniformly over retained observations. Later the scale may increase. In particular the right side is independent of the mass $`b=p(E)`$ of the retained observation $E$.

Let $M,A,U,F$ count checked roots, corner roots, uncovered nonisolates and failed eligible ballots. Each is a formal sum of nonnegative unary indicators, zero at erased names. Write $D=A+U+2F$ and use $B$ for the formal vote total. On erasure we can assign either vote for purposes of the sums. In this section give even an erased centre its prescribed vote.

The [two incidences](https://github.com/amcnamara/research-complexity/blob/882902e43cfeb40c1533318bd29145617caa7783/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-upper/recount.md#a-second-way-to-count-the-roots), with $E$ and two spare centres, give

```math
 \begin{aligned}
  2c[M]_E-[A]_E+[U]_E&=(n-1)b+O_c(n^2\alpha),\\[0pt]
  c[M]_E-[A]_E-[F]_E&=[B]_E-b+O_c(n^2\alpha),\\[0pt]
  [D]_E&=(n+1)b-2[B]_E+O_c(n^2\alpha).
 \end{aligned} \qquad (1)
```

Count ordered owner and listed-position incidences in either order first for all slots, then for the eligible tail. Both centres live implies agreement by disjointness in their common extension, with $2c$ positions and $c$ eligible ones less one of each at a corner. Each of at most $`n^2`$ joint tests encounters a missing centre on mass at most $`\alpha`$. Projection itself is exact even for comparisons to $E$. At each singleton the covered population is the nonisolates less uncovered, the winners are successful eligible positions plus the isolate, with at most $`O_c(\alpha)`$ error each. This proves (1). The argument is uniform under extra readings. It will also apply to the scalar test.

For prescribed votes $`[B]_E=(n/2)b`$ exactly. Thus $`[D]_E\simeq b`$. Retain any eligible failure, or two distinct defect units in $D$. Nonnegativity gives $`2b\le[D]_E`$, so its mass is small. It suffices to prove this on the one or two witnessing names. On larger tuples use projection.

A live uncovered nonisolate specifies a neighbour. Query it. It is nonisolated on live readings and a second uncovered answer gives two units. If covered, retain the indicated owner and its first eligible tail. Success at this position certifies all outgoing edges from the owner's slots lead to covered positions by the [neighbour test](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#incidences-and-the-first-two-tests). This contradicts the original reading. Failure was already paid for. Erasure at any queried name costs at most $`\alpha`$ per refinement. Summing the refinements and starting names gives $`L[U]\simeq0`$. Similarly $`L[F]\simeq0`$, and then $`L[A]\simeq1`$ by (1).

## Interface to the computation

The [rest of the argument](history.md) needs only the following input at any scale $`e\ge\alpha`$.

1. Exact consistency on partial answers, with joint graph and comparison tests on the active centres, and erasure mass bounded by $`\alpha`$ per fixed union.
2. $`L[A]\simeq1`$, $`L[F]+L[U]\simeq0`$, and small total mass of pairs of distinct corner occurrences.
3. The first identity of (1) under every required external reading.

Indeed, for each live full corner answer $`\kappa`$ keep it throughout. For any $E$ retaining it, the possible extra corners and uncovered names have small mass by projection and item 2. Substituting $`n=2cs^2`$ in item 3 gives

```math
 [A]_E\simeq b,\qquad [M]_E\simeq s^2 b. \qquad (2)
```

At any tested live checked root insert its first eligible tail. Failure is small by item 2, erasure by item 1. Hence the [letter and port rules](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) hold except on small mass. For more than one local test, add failures on their individual projections. A needed joint check of existing endpoints uses their own common extension. We never combine graphs realizing incompatible extra readings.

This proves the interface at $`e=\alpha`$. On rejection [the computation](history.md) forces $`1\le 2^{O(n^{35})}e`$. As $`\alpha\le 4^n\epsilon/2`$, this is impossible at the indicated precision beyond an effective threshold. The same $C$ covers the finite initial range by making $k=n$. Conversely on acceptance take a genuine balanced graph with its time order and relabel the winners into the first half, its isolate to name one. Its restrictions have zero error.
