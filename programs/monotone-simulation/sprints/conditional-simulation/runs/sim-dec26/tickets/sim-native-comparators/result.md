# NATIVE handback · one layer of disjoint comparators

**Candidate for [native](../../../../../../OBLIGATIONS.md).** One comparison layer on doubled labels cannot guarantee linear enlargement for native HALF-CLIQUE. The [two-copy obstruction](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/result.md) survives even with arbitrary unmatched wires transmitted raw. The distinction between one weight and two is decisive if every wire must be compared with a different label.

For $v$ old vertices and $V$ physical vertices let $`n=\binom v2`$, $`N=\binom V2`$. Thresholds are the respective half-orders rounded up. Each old edge has two wires. Keep both outputs of each disjoint AND/OR comparator and put all $`2n`$ outputs on distinct links outside the negative support $R$. All other links are constants. Require exact preservation of the native bit on the old block by one wiring. For $`|R|\le C_0 V^2/(\ln V)^2`$ with $`C_0\gt0`$ fixed, the worst-case orders for the best allowed matching are as follows.

| Allowed wiring | One old central weight | Two adjacent old central weights |
|---|---|---|
| Perfect matching requiring distinct labels | $`\Theta(v^2)`$ | Impossible at any order |
| Perfect matching allowing the two copies of a label to be compared | $`\Theta(v\sqrt{\ln v/\ln\ln v})`$ | Same order, only self-comparisons possible |
| Partial matching with raw bypasses | $`\Theta(v\sqrt{\ln v/\ln\ln v})`$ | Same order, at most one mixed comparison per label |

* [Exchange and counting](https://github.com/amcnamara/research-complexity/blob/68b9ffdf243d90dda33c7a6feb8d98854f509d5f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-comparators/exchange.md). If both copies of a label meet other labels, a planted old clique can be broken while every compared output weakly increases. Two distinct partners cost one unit of weight. On a single promised weight, deleting a free filler edge pays this unit. A physical clique must therefore record all selected free fillers, forcing quadratically many sites. On that layer, constancy of HC on the fibers of the comparison map suffices with a star and a compatibility graph of quadratic order. Odd cycles of comparisons give an injective example.
* [Distributed support and vertex covers](https://github.com/amcnamara/research-complexity/blob/8ce454b3738711e50b3891b7469fcde3988ac54f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-comparators/distribution.md). Otherwise, exchange each internal edge for its partner if absent, or for any missing edge if the partner is present or there is none. A common witnessing physical clique must test the edge by a raw bit or by an AND that certifies both labels. Counting these occurrences preserves the distributed lower bound and the $`v-o(v)`$ vertex cover requirement for $`o(v^2)`$ data sites. The upper construction for partial matchings can reserve unused clique space for excess outputs. All outputs still contribute to weight.

## Conditional size and scope

Keep eventual ordinary size $`n^A`$. The [charged construction](https://github.com/amcnamara/research-complexity/blob/8ce454b3738711e50b3891b7469fcde3988ac54f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-comparators/distribution.md#conditional-circuit-budget) additionally assumes one signed circuit of size $`N^B`$ at every sufficiently large chosen order, correct on all graphs throughout a band of $`D\to\infty`$ consecutive weights between $`\lceil N/3\rceil`$ and $`\lfloor2N/3\rfloor`$, with the stated support bound. Exponents are fixed. The doubled shift spans $`2d-1`$ weights per block of length $d$. In the self-comparison or bypass setting put

```math
d=\lfloor(D+1)/2\rfloor,\qquad
M=\lceil n/d\rceil,\qquad q=\lceil\log_2 M\rceil .
```

Charge two binary gates per comparator, shared over all blocks, all source copies and the full selector. With $`\ell\le n`$ comparisons one exact output needs at most $q$ NOTs and total size at most

```math
MN^B+2\ell+2n^2+4(2^q-1)+q+2M+1,
\qquad N=O(n\ln n/\ln\ln n).
```

This is polynomial at a fixed degree. The extra premise remains open under ordinary size alone. The support examples are obstructions to the specified placement rule. They do not assert the existence of small signed circuits with those supports or a lower bound against unrestricted preprocessing.

## Verification and next decision

[Seven Lean lemmas](Exchange.lean) cover the exchange logic, abstract pattern injection, odd cycles and the fiber test. [Matching tests](exchange.py) and [pattern and cost tests](bounds.py) supply finite controls. Both proof notes give replay details and primary comparisons. Graph constructions, probability and size estimates remain hand proofs. Independent review and priority are open.

A distinct next test is a second disjoint layer on the same wires, with no fresh copies. Coordinatewise domination persists through any monotone continuation, so on adjacent central weights the first layer can have at most one mixed comparison per label. The unresolved case starts there. The second layer can combine a remaining raw bit with an earlier OR. Test whether the resulting active outputs still force a bounded list of certified internal labels per link.
