# What can be saved by sharing a winner correction?

**PRIMAL decision.** There is a sharp barrier under the [two-sided path condition](tree.md). Write $`L=\log_2 n`$. In this class the least total absolute coefficient size over either integers or reals has logarithm

```math
\frac{L^2+L}{2}+O(1)
```

in base two. One aligned version of the [direct insertion proof](../ge-primal/difference.md) attains it at degree $n$. Terms surviving every winner choice are permitted. In particular one can add **all** arbitrarily refined full outward fans and **all** triangle terms whose fixed comparisons have a vertex cover of size three, with a different cover per term. All compensating terms still pay their own costs. This is a candidate result pending review.

## Exact decision boundary

Use the same literal orientation, tournament inputs and static signed violation columns as in the [parent record](../ge-primal/record.md) at `6b36e56d4ff6c3b8ebf5eacf6c41572b155493fe`. Degree counts every pair fixed in a term. No auxiliary variable is added. The sharp result uses one balanced binary tree. Each pivot discards its half. A term is charged for every surviving path unless its terminal comparisons force a vertex with at most two losses, are covered by three vertices, or use fewer than four labels. With constantly many charged paths per term the displayed estimate holds. Polynomially many give the same leading coefficient with a linear error. The argument counts repeated occurrences in absolute value and works on the merged list.

At degree $n$ all star refinements are permitted. At arbitrary degree the sharp statement allows star multipliers with fewer than four active labels **internal to each leaf**, and unrestricted comparisons between leaves. Normalized stars also suffice. For completely unrestricted stars, [equation (13)](interpolation.md) gives a conversion losing at most a factor $`n+1`$ on triangle mass. One must test the added products and charge up to $`n-1`$ extra literals. No unrestricted mass bound with leading coefficient one half follows here.

There are two separate comparisons with the old one-chain test in [equation (5)](../ge-primal/limits.md) at `b032da4373ebd584d814385bc14b73558dd6b86c`.

* The [averaged restriction](average.md) strictly enlarges the bounded-choice class on the **same** chain while retaining $`2^{L^2/2-O(L)}`$. It admits all the outward fans at once. [Changing the core size](interpolation.md) also handles large sources above a sparse graph and allows more star literals.
* The [binary test](tree.md) counts both directions. It matches the linear term for the aligned benchmark and admits even the [spanning two-star examples](completions.md) that defeat the fair-core tests. The tree hypothesis and the single-chain hypothesis are distinct.

**Why the path condition cannot simply be dropped.** There is one [degree-preserving construction](lift.md) that agrees pointwise with the target on **every** relabeling of a transitive prefix, an arbitrary interval of at most $K$ vertices and a transitive suffix. It costs at most $`(2^K-2K)2^{K-3}n^K/K!`$ in rational triangle mass. This is polynomial for fixed $K$, even when the tree is chosen after seeing the terms. A regular tournament at odd $`n\ge2K-1`$ defeats the list. The failure is a precise limitation of linear tests confined to those tournaments. A fixed partition even permits a linear-size integer list on all its own branches.

## Combining the tests on one chain

One can obtain the leading bound for the union of the main single-chain examples and all the three-cover terms. Here are explicit thresholds to avoid assuming that two different tests can just be added.

Use [equation (7)](interpolation.md) with $`k=31`$, $`d=r=\lceil L^2\rceil`$ and stop the fixed halving chain at threshold $`10^6 k d^4`$. On the remaining $m$ labels take $`h=\lfloor m/(2kd^2)\rfloor`$, $`s_i=khi^2`$ and $`t=64kd^3`$. In every branch of the inner differences replace the fair core by the $k$ ordered groups of size $`hi^2`$ oriented by the **same** [finite measure](groups.md) $`\nu`$. The branch formula still holds by uniform relabeling. Each column has absolute response at most $`2dJ`$ after the inner differences and interpolation, since a fixed sequence of cuts has a single residual. The value on $F$ is one. The measure has fixed total variation $V$ independent of $n$.

Allow the four cases of [the interpolation test](interpolation.md) with these new parameters, **or** in case 4 allow the graph remaining after deletion of $`H\cup G`$ to be covered by three vertices. For all sufficiently large $n$ each such residual has response at most $`4^{-d}`$.

1. Conditional on a fixed tournament on the groups, relabeling is exchangeable, so the matching estimate costs $`2d2^d V 2^{-8d}`$. Otherwise fewer than $`16d`$ vertices cover the graph. The low-outdegree estimate becomes $`2dJ((16dt+d)/(m/2-d))^d`$ by the same head count and pivot bound.
2. If a vertex of outdegree at least $t$ is outside the prefix, a whole group beats it. Inside a group choose any predecessor group, and in the suffix choose any group. Conditional on its position and on the group tournament, the $t$ marked outneighbors have to miss those positions. The cost is at most $`(1-h/(m-1))^t\le e^{-16d}`$. This suffices for a vertex reachable from a cycle.
3. With the notation of case 4, restrict $H$ to the prefix and $G$ to the tail after position $`j+s_r`$. The error in the full test is at most $`2d2^d V\,32d e^{-16d}`$ using the previous step and $`(3/4)^t`$ for a misplaced incoming hub. On those positions all incident comparisons are decided. A surviving triangle must be in the groups. A remaining three-cover projects to at most three rows and gives zero at each node of the interpolation. With fewer than $d$ active labels instead, use [equation (17)](groups.md) on the middle $`s_r`$ positions. The variable tail there has length $`s_r-s_i`$. Interpolation gives the transitive value zero.

Each displayed error is at most $`4^{-d}`$ for large $d$ since $`J,V`$ are constants, the pivot ratio is below $`1/32`$, and $`h\ge m/(4kd^2)`$. The fixed cuts can now charge bounded-choice terms on that same chain using $`2dJ`$ and all these other terms by the residual bound alone. This proves the lower bound $`2^{L^2/2-O(L)}`$ for their mixture. In the [star argument (12)](interpolation.md) the retained winner error at $`j=0`$ is exactly zero because the groups have no winner. The other branches still agree with transitive evaluation for multipliers using fewer than $d$ active labels, by (17). Thus this version includes all star refinements at degree $n$ as well.

## Related bounds and prior work

[Potechin and Zhang, ICALP 2024, Definitions 5–9 and 30, Appendix C, Theorem 32 and section 4 question 2](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) give the model, a $`2^n-n`$ construction and the external coefficient-size question. The [2022 preprint, section 4.2](https://arxiv.org/pdf/2205.03577v1#page=15) reports real cost 52 at six, below the direct construction's 56. The parent proof at `64201003c662c7d8c5763c77323ca869dd77e937` supplies the cheaper asymptotic benchmark and sign counts. The present result limits further savings within the indicated class. It does not replace the unrestricted upper bound.

The [supervisor's report](../../reports/2026-12-26-052058-hour-one.md) at `2f928da38e59c1289fb452411836b2be567077dc` gives a candidate unrestricted lower bound $`2^{L^2/4-O(L)}`$ on real **support**, hence also on integer mass. Real coefficients can be arbitrarily small. The [rank construction](../ge-order-growth/growth.md) at `121e1d8c9e3aa4d51ec03bffa0349758e22ef145` has a [separate review](../ge-check-five/review.md) at `d36fb85976e7a5dcac091332350019a07ee031f7` for a real mass bound $`n^{(1-o(1))\log_2\log_2 n}`$. The [later row-cover candidate](../../reports/2026-12-26-050558-row-covers.md) at `acb5817c2d2818bc8bedafd2ea5b4e2fceb60efb` sharpens it to $`n^{\log_2\log_2 n-O(1)}`$. We use the latter report's generator for a **finite** 31-label calculation and give a direct shared-event test. Only the optional growing-cover extension uses its general array magnitude estimate.

[ORDER's earlier component bound](../ge-order-components/boundary.md) at `1d61a678586052fd2fa7397a4c2a6ac7db751883` already limits signed measures with a bounded leading component on negative inputs, using unrestricted-degree nested cuts. The new lifting calculation uses the smaller test domain with a transitive suffix and achieves exact pointwise agreement at degree $n$ by summing injections and deleting leaves. The external implication concerns coefficient size for this ordering relation only.

The [parent comparison](../ge-primal/record.md) records preprint and proceedings citation checks against S2AG CS of 10 November 2026, July 2026 Crossref links, arXiv metadata through 23 December and the 25 December citation ledger. The proceedings identifier was unresolved in S2AG and the ledger had only two citing records. This follow-up also searched the shared program and paper vectors, local lexical history and the web for signed tournament terms, winner restrictions, loser deletion, graph tautologies and quasipolynomial total coefficient size. Several local shards had stale vectors and used lexical matches. These checks leave priority open.

## Evidence and replay

| Revision | Result and verification |
|---|---|
| `f0e877c697bf7c55deaef448f37f6e8c6404e3da` | [Averaging](average.md), [19,683 cut patterns and eight-label controls](average.py) |
| `3b118514203b888fa68336759e8f81d61309e7a5` | [Interpolation](interpolation.md), [placement counts](interpolation.py), [Lean](Interpolation.lean) |
| `e81aeeca29ffaf2ea8252c2a5d38d0f55be79b56` | [Fair-core counterexample](completions.md) and [direct comparison](completions.py) |
| `b1b2852e8cfa140cb2a1fd9be2b1cb7c3f35c824` | [Both cuts](tree.md), [grouped terminal law](groups.md), [841 interleavings](groups.py), [alignment through twenty labels](aligned.py), [Lean](Tree.lean) |
| `f1a032d51733060ecfbd2f1223356a5cec79f05e` | [Loser deletion](lift.md) and [exact lists through eight labels](lift.py) |

From the repository root with the pinned Git objects present, Python 3.14, Lean 4.19 and the sibling Mathlib checkout, run

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal-sharing
for name in average interpolation completions groups aligned lift; do
  python3 -B "$d/$name.py"
done
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 for f in Interpolation Tree; do
   ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
 done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

Lean verifies polynomial placement cancellation, the first-rank interpolation identity, the finite charge from the supplied path hypotheses and the dyadic count from the recurrence. All five `#print axioms` reports use subsets of `propext`, `Classical.choice` and `Quot.sound`. No claim of formal coverage of the rank generator, the combinatorial restrictions or the asymptotic estimates is intended. The aligned expansion was checked pointwise on all tournaments through seven. All subsequent finite ranges and the exact premises for the group check are listed in the corresponding proofs.

**Next decision.** An independent review should first try to break the common-tree alignment with two previously discarded labels and check the shared-event counts for the 31-label input. To escape the domain obstruction, test cuts leaving two interacting nontransitive parts or no transitive tail at all. Any proposed improvement must pay for corrections on those mixed assignments with the same signed list. The unrestricted real mass exponent and the leading gap for integer proofs remain open.
