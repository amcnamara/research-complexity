# Can exact half be recovered at the same size?

BALANCE · [Realization obligation](../../../../../../OBLIGATIONS.md) · candidate, awaiting independent review

**No in general.** Even with the global type counts capped and fixed, two graphs at the same even size can fall one success either side of half while no graph of that size balances. The [path example](paths.md) gives the sharp minimum distance for every prescribed positive constant. It supplies an integral midpoint of two realizable rooted histograms which no graph realizes.

**For the historical one-isolate square sentence**, let $S$ be the accepted square areas, $c$ its cell parameter, and $D$ the allowed distance from half in successes.

| Size and allowance | Exact consequence |
|---|---|
| $2cK$, $D=1$ | Every qualifying graph already balances. |
| $2cK$, $`2\le D\le c-2`$ | $K$ must be a sum of one through $D+1$ members of $S$, and any such sum suffices. The additional possibilities yield genuine false positives. |
| $2cK+2D$, $`2D\lt c`$ | Existence within tolerance is equivalent to exact balance at $2cK$. This changes the size. |

The [proof](squares.md) accounts for malformed graphs, disjoint cells and simultaneous overlap. At a multiple of $2c$, any nonzero shortfall below $c-1$ precludes replacement preserving all unmarked ball counts at radius at least the shortfall capped at two or higher. With only the isolate count capped at three and the nonisolate total capped, a one-isolate example admits replacement exactly when $`K\in S`$. The older replay already contains examples missing two successes. The proposed advance is the full shortfall law and its consequences.

**For a separate fixed sentence** with $c=2h+1$ and an altered schedule, [one additional allowed vote](tolerance.md) changes the positive-even binary size language from $`\mathrm{NE}`$-complete at $D=h$ to polynomial time at $D=h+1$. This uses a finite exception set with an ineffective bound. At $D=h+2$ all sufficiently large even sizes pass with an explicit onset. The count comparison on multiples of $2c$ alone would miss this change. [Sources and checks](supply.md) include the representation estimates and adverse finite examples.

**Decision.** A successful local edit cannot be assumed to exist. A same-size approximation would need an additional restriction such as the single residue condition in the [shift argument](squares.md#a-different-prescribed-size-recovers-the-exact-answer). The realization register gains an exact criterion in one small-deficit range. Deciding single accepted areas in unary remains open. This does not establish either class outcome, clear priority, or meet the sprint renewal condition by itself.

**Suggested independent test.** Challenge whether every checked cell must vote, whether an uncovered vertex can remain alone and whether shifted queries admit a second area. In the changed schedule test the last physical tick before the second relay, and the three-square estimate for nonsquarefree arguments. The two Lean files verify arithmetic deductions from explicit premises. Python checks finite graphs, timer intervals and sums. Neither verifies the full graph compiler or the new machine construction.
