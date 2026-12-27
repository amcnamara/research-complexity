# What fails when a third call can select a comparison?

In the [two-call argument](../logic-path-shared/lower.md#separate-tests-and-their-union) at `a960b41edc1e033ff9b7106d605be5c38185d9e9`, a rank on a restricted table can depart from its common invariant bit only on a single orbit fixed by the rank. The responses to changes on disjoint orbits therefore add. With three calls even the sign of the resulting comparison of disagreements can fail.

## First moments survive averaging

Fix one reference rank on the all-zero table and pin the at most three orbits it queries to zero. The reference output $c$ stays fixed on all such tables. By ordinary agreement, every rank outputs $c$ on every invariant table with those pins. A different output needs a transcript containing unequal replies within a free orbit. Otherwise the transcript extends to an invariant table with the pins. At most one orbit can contain such a pair in three calls.

For each free orbit $i$ fix a set of entries to flip, for instance half its elements rounded down. Take an independent uniform background bit $`h_i`$ constant over each orbit. Use the same backgrounds when flipping one set at a time and when flipping them all. For a fixed rank and any particular transcript with output different from $c$, let $i$ be its inconsistent orbit. That transcript has the same probability in the simultaneous and isolated $i$ experiments. Indeed outside $i$ there is at most one further reply, fixed by a pin or a fair independent bit. The transcript specifies its own addresses even under adaptation. No other isolated change can realize it.

Thus if $p$ denotes the fraction of a part differing from $c$ on the simultaneous change and $`a_i`$ the fraction on just change $i$, then $`\mathbb E p=\sum_i\mathbb E a_i`$. Equality can fail at fixed background. Take two six-element orbits $`I,J`$ and flip their last three entries in zero-based order. Query $`I[3]`$. On zero compare it with $`I[0]`$, on one compare $`J[0]`$ with $`J[3]`$. The full test always returns one. The sum of the isolated outputs is zero or two with equal probabilities.

## Second moments can go the wrong way

Take $`u=3`$ and the $`V=9!`$ path ranks. Split them into two consecutive parts of size $`B=181440`$. Sample a mate using the first rank's part and a fresh uniform rank modulo $B$. List the 104 relabelling orbits by least matrix, ordering each orbit by binary matrix value. Let $`I,J,S`$ be the first three of size six. Use no pins here because all invariant outputs equal zero directly.

In the first part, half the ranks query $`S[0]`$ and half query $`S[3]`$. On zero compare $`I[0]`$ with $`I[3]`$. On one compare $`J[0]`$ with $`J[1]`$. Each comparison returns the exclusive OR. In **every** orbit of size $m$ flip the last $`\lfloor m/2\rfloor`$ entries from the invariant background. The two selector replies now differ. The comparison in $I$ succeeds, while that in $J$ fails. Hence $`p=1/2`$ regardless of the background. In isolation only $I$ can activate, and then $`a_I=1-h_S`$. For $`g(x)=2x(1-x)`$ this gives

| First part | Simultaneous | Sum over isolated changes |
|---|---:|---:|
| Expected response | $`1/2`$ | $`1/2`$ |
| Expected squared response | $`1/4`$ | $`1/2`$ |
| Expected disagreement | $`1/2`$ | $0$ |

The same background bit is read at distinct addresses on the isolated $I$ test, so it cannot be averaged independently for the two ranks.

The second part enforces both zero equivalences on **every** table. Its first 512 ranks compare one matrix each to the least member of its orbit. Other ranks return zero. All invariant tables give zero everywhere, while every noninvariant table has both outputs in the second part. If $`k_i`$ is the number flipped in orbit $i$, the second part has simultaneous response $`(\sum_i k_i)/B`$ and isolated responses $`k_i/B`$. With both part weights included the simultaneous disagreement is $`143639/571536`$ and the sum of the isolated disagreements is $`725749/548674560`$. Their difference exceeds $`0.249`$.

This example defeats an intermediate inequality based on the call bound and exact zero. It makes no relative accuracy claim. The probabilities use a single fixed public partition with uniform marginals and conditional independence. It can be inserted at one finite size of the preceding [uniform construction](../logic-path-shared/compiler.md) without changing its asymptotic accuracy or through-bound zero test.

Run `python3 -B selector.py`. [The check](selector.py) enumerates the eight relevant backgrounds and the comparison truth tables on each orbit. It uses [orbit enumeration](../logic-path-adaptive/coupling.py) at `b5f12be903c6d2586144eb46bf44a5dc012ab2ef` only for this finite test. The other background bits cancel.
