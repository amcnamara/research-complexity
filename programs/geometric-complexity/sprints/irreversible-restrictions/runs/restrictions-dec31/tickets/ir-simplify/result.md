# Joint slot fixing can miss almost the entire saving

**SIMPLIFY · [signed](../../../../../../OBLIGATIONS.md) · Open.** The evidence gives a simultaneous reduction and two limits on what can certify a large saving. Neither limit applies to all reductions of a minimum graph. The [reviewed lower bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) remains $`\Omega(D_n\log D_n)`$. No new bound on the unrestricted two-lift quantity $`V(n)`$ or class conclusion follows.

## Which reduction fails?

Fix any constant $`c\gt0`$. One supplied signed graph for the full support on singles and pairs works against **all** exposed faces projecting onto the complete smaller hull after $`1\le k\le c\log_2 m`$ label deletions. Its $M$ physical maxima include at most $`O(M/m^2)`$ strict ones at each such price. All linear maps, signs, sharing, depth and bypasses are free. Every identity is exact for the entire real price space after homogenization.

| Operation on that graph | Guarantee |
|---|---|
| Fix slots jointly, including strict choices, preserving the scalar | At most $`3M/m^2`$ gates removed, even with the limited additional corrections of [the slot proof](slots.md#joint-slot-changes-including-signed-reconvergence). |
| Compress the initial projected hinge functions modulo linear readings | At least $`M-O(M/m^2)`$ dimensions remain. |
| Make a common change to the auxiliary ties and then reuse one maximum | At most $`O(M/m^2)`$ gates remain. The same physical comparison is shared at every use. |

The graph costs at most $`m^{O_c(1)}(G(m)+1)`$. [Pattern separation](colors.md) and [specialization of frozen slopes](slots.md) allow the projection and fixes to depend on the coefficients. In a **second**, exponentially padded graph, even [fixing ties before compressing all surviving signals](after.md) retains rank at least $`M(1-4/m^2)`$. Replacing just the scalar again wins. Preserving every internal signal imposes an extra constraint.

## The test that survives

After one projection choose a common part of the computation. Let $r$ be its functional rank modulo raw linear maps and $`\tau`$ the fewest groups of price cones each admitting one linear reading of that part, globally dominated by the target and tight throughout the group. [The construction](child.md) costs $`r+\tau-1`$ including the output tree. It allows new hinges in the common part at their actual rank cost. With $`n=m-k`$, compare **only** this graph against the [record](../../../../SPRINT.md#the-test-at-a-hard-length).

```math
 \Delta=M-r-\tau+1,\qquad \Delta/M\ge 1-f(n)/f(m).
```

* For every fixed $`A\ge4`$ the requirement for $`m^A`$ is at least $`k/m`$ and at most $`Ak/m`$. The slot-only fraction $`3/m^2`$ falls short even for one bit. It also tends to zero, precluding a fixed fraction by that rule on supplied graphs.
* Cubic needs $`1-(n/m)^3`$. The near-cubic test needs $`1-(n/m)^3(\log_2(2m)/\log_2(2n))^2`$. Both are $`(3+o(1))k/m`$ on this range, by expanding at $`k/m=0`$. The first diverging test of the brief similarly needs $`(2+o(1))k/m`$.
* The exhibited redesign clears all those thresholds on its own supplied graph. This earns no growth inference because that graph is nonminimal. Even compatibility on every $d$ cones can coexist with $`\tau=\lceil\binom n2/d\rceil`$ in the [weight-two test](child.md#why-even-large-compatible-groups-can-be-misleading).

**Next decision.** At a putative cubic record, try *one* ordinary bit fixing and a topological order of the derivative. If strict choices already delete $`3M/m`$ gates, stop on that child. Otherwise omit the last $`\lceil6M/m\rceil`$ tied comparisons and keep the earlier part. There are enough ties for large $m$. A maximum matching of size at most $`\lfloor3M/(2m)\rfloor`$ among minimal incompatible groups in (7) would suffice because then

```math
 r+\tau-1\le M-\lceil6M/m\rceil+2\lfloor3M/(2m)\rfloor
           \le M-3M/m .
```

The analogous test uses $`2AkM/m`$ omitted ties and $`AkM/(2m)`$ disjoint groups, with the same rounding directions. A smaller coloring may still work when this matching test fails. No argument forces such a choice at minima under sparse strict sets. This is the first unproved growth step. The supplied-graph slot and rank implications are refuted in their stated scopes. Reopen on evidence about the shared readings available at a minimum, or a different costed replacement.

## Status and pins

These are author candidates. [Comparison and replay](comparison.md) records the stability hypothesis, search limits, exact checks and the scope of the four Lean proofs. The compactness argument after fixing is a hand proof. No independent confirmation or priority claim is made.

| Evidence | Revision |
|---|---|
| [Pattern lemma](colors.md) | `64af02b9803254b8454a483bc10614f15fa290ce` |
| [Joint slot obstruction](slots.md) | `7f63cb9545e10bad6aadd5089c66f883b77b151f` |
| [Common child and compatibility](child.md) | `ce1b49b3c7a7e26e1d2cbe33345c654bb8654d0e` |
| [Rank after genuine tie fixing](after.md) | `578a0db2c4adaf09b7030b1f1ca48cb07dd823e8` |
