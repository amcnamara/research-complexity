# What the inspection proof checks

[Inspect.lean](Inspect.lean) verifies a finite form of the [upper bound](adaptive.md). It constructs a proof of existence of a decision tree in the actual coordinate model. No computability or size is required of the tree itself.

For a finite set of Boolean variables, take any local constraint family. Each variable has a list including itself and every other variable sharing a constraint with it. Give the variable weight equal to the list length. Take a list of all variables, and let $W$ sum those weights. Repetitions in either list are allowed with multiplicity in the cost. Let a list of length $M$ cover **all** valid words, including the decision output constraint in the circuit application.

**Checked statement.** For natural numbers $`B,m`$, if $`M\le2^B`$ and $`0\lt W\le m^2 B`$, a tree of depth at most $`(4B+1)m`$ identifies valid words. In particular take $`B=\lceil\log_2 M\rceil`$ for a list of distinct valid words with $`M\ge2`$ and $`m=\lceil\sqrt{W/B}\rceil`$. Since there are at most $`2^{|V|}`$ such words and $`|V|\le W`$, this gives $`O(\sqrt{WB})`$. The sharper real constant in [the hand proof](adaptive.md) uses an exponential estimate for sampling.

* `Reads` is an inductive predicate. A leaf at any remaining budget requires all consistent valid words to be equal. A question names one coordinate and requires both continuations at the decremented budget. This covers empty branches without a promise on the actual input.
* `validSplice` uses agreement on all vertices of each scope. `forced` uses the farthest word in the cell. The positive contribution of a new difference follows from the self-neighbor condition and inclusion of every vertex in the list.
* `byDiameter` assumes any two valid words agreeing on fixed questions $F$ have distance at most $r$. It proves depth at most $`2r+|F|`$. In `run` the remaining cost counts unasked neighbors of changed vertices for both the farthest word and the actual word. When a question is pending it decreases this potential for **every** compatible word. Thus the tree can choose it before seeing the answer.
* `adaptive` proves sufficiency of $`(W-r)^q M^2\lt W^q`$ for depth at most $`2r+q`$, with natural number subtraction. Each ordered pair farther than $r$ survives at most $`(W-r)^q`$ ordered batches of $q$ coordinates drawn with multiplicity. The proof counts survivors directly.
* `integerDepth` uses $`r=mB`$ and $`q=m(2B+1)`$. The verified Bernoulli estimate gives $`2(W-r)^m\le W^m`$. Raising this to $`2B+1`$ supplies the strict inequality, also when $`r\ge W`$.

**Application by hand.** Put one constraint at each gate on its distinct input and output wires and fix the final output. Evaluation in topological order gives exactly one valid trace per accepted input. Enumerate all such words once, list every physical wire once and take the simple closed neighborhoods. Each AND or OR contributes at most six ordered neighbor pairs, NOT at most two and a constant none. Hence $`W\le N+7S`$. With $`n\ge1`$ and $`s=n^2`$ use the gate-list count in [the decision comparison](https://github.com/amcnamara/research-complexity/blob/299f3dd4b5eab629908470ef8a76f72a9c746abb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/endpoint.md). The Lean file does not import a circuit or MCSP library. The identification of traces, the catalog size, the majority alternative and the oracle comparison remain prose arguments.

Checked with the repository toolchain Lean 4.19.0, importing `Std`. The four `#print axioms` commands give only `propext`, `Classical.choice` and `Quot.sound`. Replay from the repository root with

```sh
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true ../programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive/Inspect.lean)
```
