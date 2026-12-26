# A common diffuse law works, with a sharp distinction between a supplied circuit and redesign

**TABLE · reuse · candidate for review.** Allowing a change of fixed positive exponents, the common-law condition is **equivalent** to one uniform set witness, even on the same signed DAG. Mixing allowed proofs separately on each graph leaves the condition unchanged. At fixed numerical parameters a supplied circuit can incur a logarithmic loss or even a square-root loss on passing to one set. These examples do not separate the family hypotheses after redesign. For regular widths the family can actually be redesigned with zero requests at the original start and span, using polynomially larger source orders.

**The original ordinary size premise alone still gives no new growing saving here.** The first missing step is deriving the common witness after redesign at a slowly growing width.

## Which witness and which cost?

Assume eventual ordinary native HALF-CLIQUE size $`N^A`$ on $`N=\binom V2`$ labelled edges with target clique size $`\lceil V/2\rceil`$. The additional test uses one polynomial-size signed circuit, possibly after a paid redesign, one central start $w$, and one edge law $`\mu`$ with atoms at most $`1/m`$. Every true graph of weight $w$ must have some genuine accepting proof whose **distinct** negative labels $T$ satisfy $`\mu(T)\le\varepsilon`$. False graphs must be rejected throughout the given interval, or at one specified higher weight as below. No edge, relabelling or circuit is chosen anew for evaluating the input.

| Question | Decision |
|---|---|
| Can one keep the minimum support? | [Equations (2)–(4)](threshold.md) give a common prefix of size at least $m$ with density at most $`(\varepsilon+\sqrt{\varepsilon^2+4\varepsilon L})/2`$, where $`L=\sum_{i=m+1}^N1/i`$. With minimum size halved, density $`O(\varepsilon(1+L))`$ suffices. This sharpens [the earlier dyadic estimate](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/eligible.md#applying-the-packing). |
| Are these losses real? | [Native examples (5)–(7)](sharp.md) attain both orders up to constants, for example at $`m=\lfloor N^\beta\rfloor`$, $`\varepsilon=N^{-\gamma}`$, $`0\lt\gamma\lt\beta\lt1`$. The circuit is correct on two layers under the ordinary premise. Deleting a conjunction removes the obstruction. |
| Can proofs be mixed? | [Equations (8)–(10)](mixed.md) permit arbitrary mixtures for a fixed law. Letting a proof see a sampled set first can instead turn constant cost into $`O(N^{-1/2})`$ on the same circuit. [The adaptive test (17)](challenges.md) characterizes the common-law value even against history-dependent replies. |

## Direct transfer and the limits of the implication

Suppose at **every sufficiently large** $V$ the signed price is at most $`N^C`$, $`m\ge N^\beta`$ and $`\varepsilon\le N^{-\gamma}`$, for fixed positive constants. For a rejection interval of width $`D\to\infty`$ take $`d=\min(r,D)`$. For rejection at just $`w+g`$, require $`g\to\infty`$, $`g\le m/1024`$, $`g\varepsilon=O(\log N)`$ and take $`d=\min(r,g+1)`$. Here $`r=\binom v2`$ is the old length and the promises are at $`V=\lceil r^{2/\min(\beta,\gamma)}\rceil`$.

[Equations (11)–(16)](weighted.md) give exact old HC with at most $`\lceil\log_2\lceil r/d\rceil\rceil`$ NOTs and one polynomial in $r$. The bound charges binary AND and OR, unary NOTs including input negations, and all copies, masks and selection with free constants, wires and fan-out. In particular the reserve price is exponential in $`O((r+g)\varepsilon)`$ with **no** threshold loss. The construction uses only fixed positive wired copies before the selector. For a bound depending only on $A$, the additional constants would have to follow from $A$.

[The redesign condition (23)](redesign.md) preserves even the exact destination span if the chosen enlarged order supplies at least that span. It covers a square-root logarithmic span. This puts a single central low test and one upper no test at the width of [LIMIT's every-start positive band question](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/result.md#precise-equivalence). Isolated peaks of an irregular schedule and a fixed original size exponent are outside this stronger conclusion.

[Under the separate sparse matching input (19)–(21)](obstruction.md), at a gap from a sufficiently large multiple of $`\log N`$ through $`m/1024`$ with polynomially large $m$, some low input forces mass $`\Omega_C(1/\max(\log N,\sqrt g))`$ on every proof for each fixed admissible law. The hard input distribution for that law can be chosen before the circuit. [Example (22)](obstruction.md#a-support-boundary-for-the-single-gap-inference) shows why simply extending that estimate to $`g=m`$ fails.

**Next decision.** Test whether ordinary size can provide the single-gap witness at $`g=\lceil\sqrt{\log N}\rceil`$. A sufficient intermediate result by (8) is one fixed proof policy such that for every distribution on low true graphs, its average marginal vector has inverse-power average on the cheapest $m$ positions. Selecting the policy after the distribution is the strictly weaker test (9) for supplied circuits.

[Sources, checks, replay and remaining verification limits](evidence.md)
