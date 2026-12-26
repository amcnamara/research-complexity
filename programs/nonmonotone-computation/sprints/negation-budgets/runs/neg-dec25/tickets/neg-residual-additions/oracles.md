# What the oracle replacement preserves with additions

Use the [repair interface](repair.md#interface) with $`H_*`$ and $`L\gt n+b`$. For one draw write $`h_i,z_i,y_i`$ for a reply, control and data **on the original trace**. Take the same positive and negative layers $U,V$ as in [SYNTH's transfer](https://github.com/amcnamara/research-complexity/blob/a24d83cfe662a51c8434b60d36ae68fb8dbb4922/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-oracles/transfer.md#test-space-and-costs), with the product of uniform measures. These are all permutations and all maximal Hall negatives of the chosen shape. Use [Krajíček and Oliveira's oracle model, section 2](https://cjtcs.cs.uchicago.edu/articles/2018/1/cj18-01.pdf#page=5). The union of the layers is an antichain, so an assignment on it extends monotonically by taking the upward closure of its ones. The least favorable interpretation forces just the specified ones on positives and just the specified zeros on negatives.

## Directed simulation

[SYNTH's gate replacement](https://github.com/amcnamara/research-complexity/blob/a24d83cfe662a51c8434b60d36ae68fb8dbb4922/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-oracles/transfer.md#a-directed-simulation) still works. One can even shrink each negative set by using the actual reply. Give a fresh source $`o_i`$ the requirements

```math
U_i=\{\pi\in U:h_i(\pi)=1\},\qquad
V_i=\{X\in V:z_i(X)=1,\ h_i(X)=0\}.
```

Force it to one on $`U_i`$ and zero on $`V_i`$. At each site replace the call by $`\widehat z_i\land o_i`$, where the hat evaluates the translated circuit. On positives this dominates the actual reply because $`h_i=1`$ implies $`z_i=1`$ by the threshold gap. On negatives where $`h_i=0`$, either the translated control vanishes or the source must vanish. This inductive comparison passes through all ordinary positive gates for every simultaneous admissible interpretation. It needs no new data promise on translated wires. The original larger negative set $`\{X:z_i(X)=1,\ g(y_i(X))=0\}`$ works by [the one-way implication (6)](repair.md#what-breaks-on-the-test-inputs).

Each original reply is replaced once even with sharing. Counting all sources costs at most $`N+2+A+2q`$ nodes including at most $q$ new ANDs and $q$ oracle sources. The directional comparison preserves pointwise error on the two layers, draw by draw and hence in expectation, with the same expected accounting. No deterministic exact conclusion follows from one randomized draw.

## Equality at the least favorable interpretation

For deficiency exceeding $b$, the negative identity used by SYNTH holds on the larger holes. With one added cell against deficiency two it gives exact traces at the least favorable interpretation for $`n\ge4`$, when the two layers still form an antichain. On the original deficiency-one tests, equality can fail. Take $`n=3`$, $b=1$, $L=6$, data equal to the board with a single fixed cell added, and control zero. On the complete board missing that cell's whole row we have $`g(y)=T(y)=1`$. The actual reply is one and the translated reply is zero even at the least favorable interpretation.

There are two simple ways to recover exact traces **at that interpretation**.

* Use a single source per call with $`U_i`$ as before and negative set $`\{X:h_i(X)=0\}`$. This needs at most $`N+2+A+q`$ nodes and can increase locality. It also works without the threshold gap.
* To keep the smaller rectangles in the directed simulation, OR each replacement with a second source having empty positive requirement and negative requirement $`\{X:h_i(X)=0\}`$. This needs at most $`N+2+A+4q`$ nodes. On positives the second source is then always zero and the first replacement equals the actual reply by induction. On negatives the second source equals the actual reply and the first replacement is at most that reply. Any other interpretation only helps separation. Each extra rectangle has empty product and contributes no positive incidence. Thus exact trace recovery costs at most another $q$ ORs and $q$ sources at unchanged locality. It needs no internal copy of the continuation.

## Consequence for the proof

The [raw-edge example](https://github.com/amcnamara/research-complexity/blob/a24d83cfe662a51c8434b60d36ae68fb8dbb4922/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-oracles/transfer.md#why-the-two-bounds-separate-on-changing-queries) already has zero additions, fixed controls one, and union locality one when the test negatives reach threshold. For each cell $e$ take $`y_{e,f}=x_f\land x_e`$ at all positions $f$. The replies on both layers equal $`x_e`$. Every permutation uses some missing edge of every negative. Neither negative-set choice nor the extra empty rectangles change that example. The [short answer set comparison](https://github.com/amcnamara/research-complexity/blob/5855da740b7cc5701a59faf2398b93a0bc6822f9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-060558-oracles.md) still needs low locality. There is no such general guarantee from the call count. This leaves the direct closure argument in [repair.md](repair.md#transfer-to-the-shared-circuit) in place.

These are bounds for an oracle circuit on the test layers. Literal substitution of the original continuation charges $`A+qB`$ external and internal binary gates together and $`qr`$ NOTs for $B$ binary gates and $r$ NOTs per copy. No arbitrary resynthesis bound follows.
