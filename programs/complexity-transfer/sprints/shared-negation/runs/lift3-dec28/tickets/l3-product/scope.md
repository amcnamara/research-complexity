# Scope, replay and next decision

[Product and prefix bound](product.md) at `86682b0a0c758623998ecc4f32f4378a58c4789a` · [Lean deductions](Spacing.lean) at `9696b2f8d30ba417c56a60805a9ebe1320cc333e` · [Compatible certificates and repeated partial task](pins.md) at `cb9cb2c48173da348bcd6f33c150d992ad24941a`

## What the comparison decides

Under the three [Lift2 lower inputs](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) at `c060812c806717c8acbca153a2de1d39121b3dfc`, the uniform guarantee at the eighth power is of order $`P/(2^j\ell)`$ up to constants and rounding for one positive product with a common prefix of length $j$. This includes the uncut $`j=0`$ case. Each block is individually hard at the eighth power. The opposing example uses the supplied graph alone. It pays the full reviewed gate costs and works against **every** wire map, including maps selected after inspecting its gates. The two sides use the same physical promise.

For a concrete short prefix take $`j=\lceil\log_2\ell\rceil`$. Every separator in scope admits this cut eventually by the uncut bound and descent. Full agreement keeps order $`P/\ell^2`$ in the worst case, so $`\alpha=1`$ and $`W=2^{-j}`$ give only order $`P/\ell`$. Allowing partial coverage on the minimizing sequence still cannot guarantee more by a growing factor, even with data-dependent nonnegative prefix weights at every depth up to $j$. This is a limit on that proof method across all separators. It leaves the value of $`K_8`$ open. In particular the counterexample saves a fixed number of NOTs. A hypothetical separator with a growing saving need not have its transcript.

### If hardness is measured at actual size

The [control](../../../../CONTROL.md) also allows blocks known hard only at the actual circuit size $s$. Keep the same reviewed selector transcript on positives. For $`s\ge P^{2+\delta}`$ with fixed $`\delta\gt0`$, the proof works unchanged with $`d=\lfloor\delta\ell/2\rfloor`$ and $`b=\lfloor(d+1)/4\rfloor`$. Indeed $`O(P^2 2^d)=o(s)`$. This is a separate comparison of hardness thresholds.

Here is a version requiring **no lower size premise** on the implementation of that transcript. Every separator on the full closures needs at least $`P-1`$ binary gates. For any port choose a coherent row using it. Removing just that port gives a negative by using constant table entries equal to the path mask from the charged vertex to its vertex, empty if they coincide. The only defect is there. Thus every port is essential and counting wires in the connected cone proves the bound.

Let $`u_i`$ be the number of physical ports reading wires of block $i$. Then $`\sum_i u_i\le P`$ even with repetitions. At the step of this block there are at most $`2^{u_i}`$ physical images. Testing one fixed point of the top solution space involves only the at most $`u_i`$ groups touched by these ports. All other groups still accept that point. Consequently the hitting argument costs $`O((1+u_i)^2 2^d)`$. For $`u_i\le P^{1/4}`$ take $`d=\lfloor\ell/4\rfloor`$, giving $`O(P^{3/4})\lt s`$ eventually. At most $`P^{3/4}`$ steps have larger $`u_i`$. The transcript still decreases throughout by the guard. Within any one prefix, count the first visit, the large steps and the remaining drops of at least $`b=\lfloor(d+1)/4\rfloor`$. Visits are consecutive. For maximum score depth $J$ this gives

```math
 \frac{\alpha(m+1)}{W}\le (1+P^{3/4})2^J+\frac{2^{k_*}}b.
```

This suffices for $`J=O(\log\ell)`$ also under the actual-size convention. The stronger eighth-power statement has no exceptional steps. Neither assertion supposes that a redesign must preserve the dimension statistic.

## Verification boundary

* [Spacing.lean](Spacing.lean) checks a finite counting form of the simultaneous hitting lemma. In `hitAffine` translate the top affine space to its direction group. Each smaller nonempty solution set is stable under differences with the same tag, obtained by evaluating the extra equations and padding to $d$ bits. The theorem uses an injection into tags times the smaller set, then counts avoiding lists via `missBound` and `hitAll`. It gives the same list length as the hand proof. `binDrop` treats minimization with ties. `capacity` checks occupancy of one interval under pairwise spacing. All five declarations passed with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and trust zero. The printed axiom union was `propext`, `Classical.choice` and `Quot.sound`.
* [checks.py](checks.py) checked 340 odd tensor extensions, 180 repeating a logical wire, and 2,251 rounded middle cuts. Two groups sharing both crossing coordinates gave 2,593 comparable live pairs, with strict slack in the density bound on 1,062. It checked 199,331 width-four drops and interval counts at ten or fewer bits. Strict slack tests the risk of treating dependent equations as independent.
* [wiring.py](wiring.py) uses a square and a six-cycle as the small skeletons, $`q=3`$, $`L=4`$, core parameter 3,000 and order 23,252. Both adjacent pairs use their own internal link and omit their two common crossing links. All 1,040 guest requests meet distinct positions of the **same** first core cycle. The two factors use 216 permission wires among 372,032 ports. Bit sets check the $`3^9`$ address rows of each block in parallel. The program checks disjoint vertex use and constant unused edges, covering all 387,420,489 joint rows by independence. For each possible negative block it checks local defect forms in 27 formal table bits, using the path offset from the first core vertex to the anchor. Across both choices there were 50,488 enabled port forms, including every possible extra port of the other block. This checks the hard row and table subsets at toy parameters. It does not enumerate all permission words or test asymptotic hardness.

The installation for arbitrary permissions, the tag construction from affine equations, the gate counts and DAG maps, the pin recovery, the repeated-task implication and the assembly are hand arguments. The external release is assumed at the recorded pin. I checked the source statements and polynomial syntax without rebuilding that release. This is candidate evidence, with independent verification outstanding.

Run from the repository root.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product
python3 -B "$d/checks.py"
python3 -B "$d/wiring.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Spacing.lean")
node graph/github_math.cjs "$d/product.md" "$d/pins.md" "$d/scope.md"
node --test graph/test_markdown_math.cjs
```

## Prior work and decision

See the [method comparisons](product.md#attribution) and the [disjoint proof rule](pins.md#identical-partial-copies-if-desired). The latter is a specialization of Hakoniemi's prior result. I searched published program records, the older local index and public vectors for disjoint copies, permissions, affine dimension, limited negations and affine hitting. The history index reported staleness. I also checked academic titles and both citation directions for `2301.09457` and `10.1112/jlms.12938`, `2301.00136` and `10.1007/978-3-030-58150-3_23`, `10.4230/LIPIcs.ICALP.2020.63`, `2608.07611` and `2612.00464` including their arXiv DOI forms. Local coverage included S2AG CS v2 dated 10 November 2026, Crossref to arXiv through July 2026 and arXiv metadata through 25 December. Recent citations and edition matches were incomplete. The S2AG title for `2608.07611` conflicted with the primary PDF, so I used the versioned Sheshadri PDF. The Cruz endpoint intermittently returned a maintenance page. Its indexed abstract supplied a comparison only. No priority claim follows.

**Suggested next decision.** Review the spacing obstruction on the actual selected sequence, especially the use of a different top solution space at each step and uniform sampling within that one space. For further lower work require a quantitative use of a hypothesized growing saving, for example an upper bound on the cost of compatible positive certificates specific to such separators. A generic short-prefix concentration assertion across all implementations fails by the width-four example. The result changes neither the reviewed class comparison nor the standing of the circuit obligation by itself.
