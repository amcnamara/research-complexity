# Complete mixed faces force overlap

**[Cubic decision](../../../../SPRINT.md) — Open.** [Faces obligation](../../../../../../OBLIGATIONS.md) · TRANSFER · author findings, pending independent review.

For $`R=C_n+Q`$, write $a,b$ for the two lift sizes, negative and positive. The tested implication was that $`a+b=o(n^3)`$ should contradict the cost of the complete mixed winning faces. With $`D=n(n+1)/2`$, a charge of $`\Omega(n^3)=\Omega(D^{3/2})`$ against those same physical inequalities would suffice. The [prior review](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-motion/review.md) at `51e6e77b0b2c627ae057b44989fa2db1a1259c69` gets that order when the added body moves only in the mixed coordinates.

## What fails for unrestricted sums

The strongest obstruction is [compulsory overlap](incidence.md) at `36297810b7e5638f97a4160e5affee857d717b40`. Use $`p=m=n/3`$ and complete prefix tests with independent mask choices on a linear number of selector labels. With enough distinct second targets at one first bit, **one positive rectangle reaches any prescribed fixed number of positions**. It can reach a constant fraction of the matched words at one row per selected position. This holds across all real prices giving the raw readings. It already holds before adding the nonnegative translation loss, so it persists on every choice of actual translated columns.

Thus any position weights totaling at most one per visiting rectangle have sum $`o(p^2)`$. With signed local charges bounded by one per dominated product and histories averaged within a position, all raw contributions together give only $`o(n^3)`$. The negative lift contributes at most $a$ across the entire weighted test. The resulting $`a+o(n^3)`$ ceiling on the **charge** defeats the proposed contradiction under the subcubic hypothesis. There is no corresponding bound here on $b$.

Three related obstructions identify different failed steps.

| Step sought | Decisive obstruction |
|---|---|
| Keep the reviewed uniform mask law and choose a short list of translations for each atom. | [Raw losses](loss.md) at `29b2db345cf8324df8792b8e6fdc860aa4c20dd3`. On the [earlier signed permutahedron](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/motion.md) even with additional summands, constant coverage at loss $`o(p^{3/2})`$ needs maximum list size $`2^{p-o(p)}`$. This tests arbitrary prices within the stated slope tolerance. One lift can have exponentially many available points. |
| Separate payments by retaining successive winning faces. | [Nested tests](chain.md) at `11dbf37d67f4f7ebf813a75540c38477d47e8a4f`. With at most $O(n)$ raw column types per stage, the rank sum precludes cubic excess for binary masks. The [numerical extension](weights.md) also treats arbitrary rays with signed unit charges, using the external theorem P1. |
| Allow different pairs of prices to prevent reuse in different directions. | [Disjoint blocks](overlap.md) at `20afdd9581aaf18544eed0bbcd15d93d86d875bc`. With $k$ free labels and $`2^{k-1}\gt2m`$, rectangle exclusion permits at most $`6mn/k`$ blocks. Full masks at balance give only quadratic excess under the stated charge assumptions. |

## Remaining implication

The missing step is to control **the combined entry mass** paid by an actual inequality across changing optimizers. Visiting many positions at one row each can have negligible mass under a distribution on all rows. Conversely fixing one preimage per distinct sum gives no short list of translations per correlation atom. Neither argument charges the number of prices, preimages or histories as physical inequalities.

A decisive reopening would give a simultaneous lower-bound charge on the actual entries, or a restriction on the physical factors stronger than their supports, with total $`\Omega(n^3)`$ after every loss and reuse. It would have to survive arbitrary fibers, the signed permutation example, padding to $`(Q+R,2R)`$ and separate replacements of both lifts. The structural results here leave that implication and the unrestricted lower bound open.

## Evidence

The new overlap theorem is self-contained. The [translation checks](checks.md), [nested checks](verification.md), [disjoint checks](overlap.md#sources-checks-and-limits) and [incidence checks](incidence.md#7-sources-and-verification) give replay commands, original sources and search limitations. The four Python programs check finite identities. The four Lean files check 24 supporting lemmas at trust zero with only standard axioms. The full geometric, asymptotic and simultaneous selection arguments are hand proofs. Only the general signed numerical extension uses Pór's vector subsequence theorem. No independent confirmation, external priority or unrestricted improvement is claimed.
