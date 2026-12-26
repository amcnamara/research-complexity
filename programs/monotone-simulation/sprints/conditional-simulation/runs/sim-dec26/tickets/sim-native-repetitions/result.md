# NATIVE handback · two positive copies

**Candidate for [native](../../../../../../OBLIGATIONS.md).** Eligible density tending to one still allows a superlinear obstruction. Under a bound of $`O(V^2/\log^2 V)`$ negatively read edges, the worst-case number of physical vertices needed for $v$ old vertices is

```math
\Theta\bigl(v\sqrt{\ln v/\ln\ln v}\bigr).
```

This matches [the one-use order](https://github.com/amcnamara/research-complexity/blob/44bed9ec20d5e1bd5522379771bcb93997a88a14/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/counts.md#dense-eligible-graphs-and-a-sparse-negative-support). The lower proof works for at most two raw uses, arbitrary constants of either value, even a single central old weight and every choice of witnessing cliques. The upper construction uses exactly two live copies. The earlier independent random support model satisfies the additional obstruction with probability tending to one. The statement concerns placements of a fixed representation. It neither supplies a small circuit with a prescribed negative support nor gives a lower bound against arbitrary circuit redesign.

| Evidence | Decision |
|---|---|
| [Consistent choices](https://github.com/amcnamara/research-complexity/blob/7720f931e2d0a25c852758ffe5ad146e62a7e6b9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/patterns.md) | Vary a linear number of old memberships at once. A clique must realize all interior pairs and no other test pair. One frequent link per pair suffices to bound how many old vertices each physical pattern can certify. Two samples then give small sets of sites. The distributed family misses too many adjacencies even after allowing overlaps and exceptions. |
| [Changing the chosen copy](https://github.com/amcnamara/research-complexity/blob/e31bae7c7692c35e77b280dca3628cc1cc552750/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/switch.md) | A six-site example defeats all 64 fixed one-link selections. Packing it forces $`2^{\lfloor v/12\rfloor}`$ distinct vectors of supporting copies inside one linear enlargement. These are choices of witnesses, with no circuit duplication per vector. |
| [Vertex covers](https://github.com/amcnamara/research-complexity/blob/f1094814e45b709408ba708c06e21c1eedbd5b19/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/cover.md) | With $`o(v^2)`$ data sites any cover of all variable links needs $`v-o(v)`$ sites. Thus for complete bipartite positions with subquadratic larger side, the smaller side has leading threshold $v$ given room for padding. The general quadratic transition remains open. |

## One central weight suffices for the obstruction

The proof checkpoints above use adjacent old weights. The following extension also covers $`d=1`$. Choose any single promised old central weight $b$ for the positive tests. Both [the free membership construction](patterns.md#pivotal-tests-varying-many-labels-at-once) and [the vertex cover test](cover.md#making-all-but-a-few-active-labels-reliable) have strictly more available filler links than required, by their limiting coefficients. For each positive example, reserve one unused link $f$ of that pool after filling. In the cover test this comes after selecting the filler with few errors.

Exchange any interior edge $e$ for $f$. The weight stays $b$. Every outsider still has degree at most $`k-2`$ since even the full pool only links it to that many old clique vertices. The original clique is broken and no other $k$-clique is possible. A physical clique missing both copies of $e$ in the sense of using neither link would survive the exchange. Adding $f$ only turns on positive data links. This contradiction forces the same interior labels, including in the switching construction. Nothing about the output of the signed source off its promise is used.

## Conditional circuit consequence

Take native HALF-CLIQUE with $`n=\binom v2`$, threshold $`\lceil v/2\rceil`$, zero off triangular lengths and $`N=\binom V2`$. Use the sprint's eventual ordinary size $`n^A`$ premise. In addition, assume one signed source of size $`N^B`$ at each sufficiently large required order, correct on every graph throughout a growing central band of $D$ weights with the indicated negative count bound. The exponents are fixed. The construction only needs this additional premise. Binary AND and OR and unary NOTs including input negations are charged, with free wires, fan-out and constants.

Tie all negative positions consistently. At old weight $x$ in a block starting at $a$ the new weight is $`w+2(x-a)`$, with $w$ the source band start. Put $`d=\lfloor(D+1)/2\rfloor`$, $`M=\lceil n/d\rceil`$ and $`q=\lceil\log_2 M\rceil`$. The [fully charged construction](patterns.md#native-threshold-shift-and-selector) spans $`2d-1`$ weights per full block. One positive restriction per block and the shared selector give an exact circuit with at most $q$ NOTs and size

```math
MN^B+2n^2+4(2^q-1)+q+2M+1,\qquad N=O(n\ln n/\ln\ln n).
```

This is polynomial at one degree. There is **no improvement from ordinary size alone**. In particular the projection result cannot discharge the signed-source premise.

## Checks and next decision

Eleven Lean statements cover the pivotal and frequency steps, the pattern count, the finite switching example and the per-split second moment estimates. This includes the additional `exchange` lemma in [Patterns.lean](Patterns.lean). Three Python files give finite checks, including 23,040 same-weight exchanges in [patterns.py](patterns.py). The probabilistic lower bound, embedding and asymptotic size arguments are hand proofs. Each proof links its source comparisons and replay commands. Independent review and priority remain open.

A distinct next test is one layer of disjoint positive comparators on the doubled bits before placement. Each comparator replaces two bits by their AND and OR, preserving the sum exactly and costing two gates. A pivotal deletion can now change a link whose other input is also inspected. The label certification step (2) would need a new justification in this model.
