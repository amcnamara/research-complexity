# Minimum degree two preserves the entire matching band question

**NATIVE candidate.** The obstruction persists. Requiring minimum selected degree two on both shores on both signs still leaves the full two-weight problem. In fact a positive separator for **one pair** on a suitable cubic host gives a single positive circuit for an entire interval of weights on the original host. The substitution reads each original flag once, changes no weight difference and costs no gates. The existence of polynomial separators through a fixed positive multiple of the logarithm remains open on both sides of the reduction.

This is a restriction theorem for nonuniform binary AND and OR DAGs with arbitrary depth, sharing, fan-out and redesign. Constants and wires are free. The target circuit has no obligations off its two promised sets. All host sizes below count even the flags that the substitution will pin.

## What one separator buys

For any simple bipartite source on $h$ vertices per shore with $`m\ge h\ge1`$ flags, use a cubic target of side $`H=60m+3h`$ and arity $`M=3H\le189m`$. Fewer than $h$ flags makes the source identically negative. Set $`W=7H/3`$.

For any $`0\le D\le m`$, let one circuit accept perfect matching inputs of weight $W$ and reject negatives of weight $`W+D`$. On each side require minimum degree two, connectivity after deleting any one vertex and at least $`1/2244`$ times the smaller side in crossing edges for every cut of the selected graph. Then for **every** original start $a$ there is a circuit of at most the same size agreeing with perfect matching for all weights from $a$ through $`\min(a+D,m)`$. No locations of the vertices of degree two or three are supplied to the circuit.

[The projection and cost](lift.md) use two sets of cycles saturated from opposite shores. This makes many edges available for degree, expansion and adjusting the weight. Splitting vertices into odd paths gives one exit per vertex. Order the optional edges once. At original weight $`a+t`$, the image under a fixed substitution has weight $`W+t`$. Removing $t$ optional edges forces acceptance on a yes. Adding $`D-t`$ forces rejection on a no. Positivity transfers both answers to the fixed substitution. Only the proof varies the optional edges.

Three strengthenings matter for the decision.

1. [Deletion of local profiles](avoid.md) permits removal of **every** input on the two layers fitting any of $`\exp(\eta_q m)`$ prescribed bounded-width count profiles with total excess at most $`\eta_q m`$, for fixed width $q$ and $`\eta_q=1/(q5^q)`$, eventually. Present and missing counts are both allowed. One order of optional edges works for the full source cube after the lists are given. This goes beyond the [polynomial lists with logarithmic allowance](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/profiles.md).
2. [Deficiency and Hall sets](defect.md) show that the projection preserves the exact number of missing matches. When it is one, every deficient set on either shore has size between $`29m`$ and $`H-29m+1`$ in the spliced version. At weight $`W+t`$ the graphic nullity is $`H/3+t+1`$ and the degree-three count on each shore is $`H/3+t`$. Both degree classes are linear. A small **span** of nullities here allows high absolute nullity, outside the [bottom theorem](https://github.com/amcnamara/research-complexity/blob/e59ae9c3fac24cc6c83edc5fe6816f89103a1c5e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md).
3. [One fixed host for all subcubic sources](universal.md) at side $n$ costs $`\Theta(n\log(n+1))`$ flags. For a single positive coordinate substitution preserving the positive gap exactly, this order is necessary even for an arbitrary fixed increasing target predicate. This counts required input positions, independently of gate price. One may further restrict the no side to deficiency one with the Hall bounds above. Then a separator of size $S$ yields a band circuit of size at most $`nS+n-1`$, by using different fixed numbers of available bridges and ANDing the outputs. The simpler [quadratic host](defect.md#a-single-sequence-of-tests) admits arbitrary bipartite sources.

## Return to native HALF-CLIQUE

In [the original cell comparison](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/layers.md), keep all $`N=\binom v2`$ native inputs, threshold $`\lceil v/2\rceil`$ and the same interior laws of the alternating list. On each forward link assume a common mixing law and directed gap at most $`\epsilon`$ at price $s$ **in each component** with a common positive projection realizing subcubic matching on the full cube. Arbitrary pins and repeated flags are allowed. On intervening links just the native wire inequalities are needed.

Take the universal target at $`n=N`$. If its restricted deficiency-one separator of size $S$ exists at gap $D$ and $`s\ge NS+N+2N^2+2`$, then for $K$ forward links
```math
K\big((D+1)(1-\epsilon)-2N\epsilon\big)\le N .
```
[The coupling](native.md) uses an original band test separately at each tail cutoff. Rotating decreasing quantiles once by $`\epsilon`$ couples the original component weights with gain at least $`D+1`$ except on mass at most $`\epsilon`$. Sampling at those weights preserves both original word laws. The inequality includes the cost of repeated flags and intervening wires. No increase from the auxiliary host enters the native weight.

Consequently polynomial separation at **one** logarithmic gap on this sequence would force $`K=O(N/\log N)`$ for sufficiently high fixed polynomial prices at $`\epsilon\le1/N`$. Equivalently up to polynomial degrees, the separator assertion is the unrestricted logarithmic matching band assertion and the logarithmic **one-component** gain assertion. Conversely an escape at arbitrarily high degrees forces even these specified pairs to be expensive at sublogarithmic gaps along a subsequence. The equivalence is local. A single expensive pair does not supply a whole alternating list.

## Boundary and next decision

[The linear construction and scale test](scale.md) give one family of arity $`M=\Theta(n)`$ for which $`\log_2(S+2)=\Omega(\log_2 M+D)`$ simultaneously for $`0\le D\le n`$, using the cited exponential sparse matching premise. This includes the restrictions on both signs, deficiency one on the negatives and the permitted profile deletions. It rules out polynomial size for growing ratios $`D/\log M`$ tending to infinity in that range. At logarithmic gap this lower bound remains compatible with polynomial size.

The native obligation stays open. No integer negation bound changes for HALF-CLIQUE or K3. A useful distinct test is whether **an interior native law shared by two successive transitions** forces gain across the two together when each isolated pair passes the cheap tests. Such an argument would have to use the shared law beyond its separate weight expectation. Another local minimum-degree or absolute-nullity cutoff alone leaves the reductions above intact.

[Verification, replay and prior comparisons](verification.md) separate the mathematical premises, finite checks, Lean coverage and unresolved priority. The starting revision was [17fc194a](https://github.com/amcnamara/research-complexity/commit/17fc194a9f0f8399e3748485cd91ff8d2a878639).
