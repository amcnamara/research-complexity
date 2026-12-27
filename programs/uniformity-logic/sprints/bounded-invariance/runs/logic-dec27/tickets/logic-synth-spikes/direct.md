# Ordinary exact simulation inside the guarded class

There is a way to see both thresholds **without an oracle**, by testing a more restrictive interface. Require the receiving producer itself to belong to $F[Y[h]]$. The [assigned common target](answers.md#short-proofs-and-deterministic-writers) ranges over unrestricted polynomial-time verifiers. These results separate the two **direct** requirements below and do not imply an ordinary separation with that unrestricted final target.

* **Exact outputs.** For each globally sound $F[D]$ producer require a globally sound $F[Y[h]]$ producer and a polynomial-time map on all full proofs preserving the exact string. This holds iff [condition (1)](routing.md#how-far-must-one-look) holds.
* **Exact outputs with prefix control.** In addition require a polynomially bounded full proof horizon $q(t)$ such that all source custom outputs through custom length $N(t)$ have proofs through $q(t)$, and every target **custom** proof of full length through $q(t)$ outputs either the fallback or a custom value of the source through $N(t)$. This holds iff [condition (3)](density.md) holds. The common truth-table branch is still allowed for coverage. The reverse requirement is confined to custom proofs because a longer common branch can make additional truths available.

The sufficient maps are [the tags](routing.md#an-exact-tag-inside-the-row) and [greedy selection](density.md#enough-different-lengths) respectively. For prefix control take $`q(t)=1+N(g(t))`$. Failed custom proofs may always go to the empty proof.

## A single test of necessity

Adapt [the signed-unit producer](https://github.com/amcnamara/research-complexity/blob/cc179bed7aa6f620d8ba9d4c09f8a02fd54f65a5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-updates/transfer.md#why-supplying-the-output-separately-matters). Print a negated conjunction of units starting with both signs of $`X_0`$. Echo every bit of the first interleaved block, then each new bit in the remaining blocks, by a signed $`X_0`$ unit in the observed order. End with positive units $`X_1,\ldots,X_t`$. There is a contradiction already at the beginning, so the producer is globally sound. Work is logarithmic with a fixed polynomial clock, names are nondecreasing and the binary header supplies the typed length. Whole-word rejection gives the usual fallback.

At parameter $t$ this one producer has $`2^{b_t}`$ different nonfallback strings, $`b_t=(t+1)w(t)`$. All these strings are disjoint across parameters by the last name in the suffix. Each has $t+1$ different variables. Thus the [common branch](https://github.com/amcnamara/research-complexity/blob/79a3d2e5a899923a6b2e4859ec1953f2d94ee06e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof/sparse.md#source-and-costs) requires at least $`2^{t+1}`$ rows of truth padding and is too long under any one fixed polynomial bound for large $t$.

Suppose all the strings at $t$ can be obtained with full proof lengths at most $`t^d`$ for some fixed $d$, enlarging it to absorb any polynomial in $N(t)+1$. At parameter $T$ there are at most $`2^{w(T)+h(T)}`$ admitted inputs, by the [initial row and replacement log](https://github.com/amcnamara/research-complexity/blob/cc179bed7aa6f620d8ba9d4c09f8a02fd54f65a5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-updates/pages.md#how-many-bits-and-how-many-inputs). Invalid proofs supply only the fallback. Even allowing $M(t)$ receiving producers under the **same** bound, the number of distinct covered strings from a set $S$ of contributing target parameters is at most

```math
 M(t)\,t^d\,2^{w(t^d)+\max_{T\in S}h(T)}.
```

Consequently any cover by polynomially many producers needs some contributing $`T\le t^d`$ with

```math
 h(T)\ge b_t-w(t^d)-d\log_2 t-\log_2 M(t)\ge b_t/2\ge t
```

for large $t$. This proves (1) even for a mere length guarantee on the chosen producer's proofs. If (1) fails, along arbitrarily large $t$ with $`H(t^d)\lt t`$ the count requires $`M(t)\ge2^{b_t-O_d(t+L(t)^3)}`$. Assigning a different competitor per input would also lose the common polynomial bound.

Under prefix control use just the one receiving producer. The new strings at $t$ have no eligible target custom proof through $q(t-1)$, since they were absent at all earlier source parameters. Hence $`q(t)\gt q(t-1)`$ eventually. By the same count some $T$ with $`h(T)\ge t`$ must satisfy

```math
 q(t-1)\lt 1+N(T)\le q(t).
```

Those intervals are disjoint. Taking the $x$ integers $`x\le t\lt 2x`$ forces $x$ **distinct** parameters with $`h(T)\ge x`$ below a fixed power of $x$. This proves (3), without assuming an effective choice of either $q$ or the simulated proofs. Conversely (3) gives even a computable strictly increasing bound. In particular the double-exponential support permits direct exact output simulation while ruling out this prefix condition.

[cover.py](cover.py) checked 36,876 distinct signed-unit outputs for all matching inputs through parameter four, using the actual width and testing the distinct-variable padding cost. It also checked 1,552 counting margins with polynomially many components. The asymptotic comparison uses the displayed bound.
