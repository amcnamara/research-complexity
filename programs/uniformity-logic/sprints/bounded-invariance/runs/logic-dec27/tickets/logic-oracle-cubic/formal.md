# What Lean checks

[Prefix.lean](Prefix.lean) checks the [one-state counting argument](prefix.md) and its numerical specialization. It imports only `Std.Tactic`. With the project toolchain Lean 4.19.0, from the repository root run

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-cubic
(cd lean && "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/Prefix.lean")
```

The five `#print axioms` commands report only `propext`, `Classical.choice` and `Quot.sound`. The old [Splice.lean](https://github.com/amcnamara/research-complexity/blob/5e677cf7ab7de36df80febc5e870dfad6536a9a7/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-short/Splice.lean) supplies the notation for tests, some endpoint facts and elementary list-counting lemmas. The midpoint construction is absent from this proof.

## Input and output

* Vertices are natural numbers including their parts. Use one canonical order for the endpoints of every cross edge. A tuple is a list of its selected vertices. The two positive endpoints of a `passes` test must be distinct selected vertices. A negative test cannot be internal to that tuple.
* `Step` specifies allowed transitions by time, source, destination and test. `walk` starts in state zero and prepends each new test to a reverse-ordered transcript. Every source state must be below $W$. The terminal state $u$ has this bound as an explicit premise. Relabel each layer independently. Multiple copies of the same transition do not affect acceptance.
* `smallAccept` asks for one full path working on a properly colored edge relation. Colors of endpoints of present edges are below the palette size. Interpret just the canonical cross edges as undirected edges and give isolated vertices color zero. These operations preserve every test.
* The family $F$ lists the distinct tuples on whose pure cliques the program accepts. `capped r M F` requires a bound $M$ on the length of any sublist all sharing $r+1$ distinct vertices. For $`k=r+3`$ and $D$ labels per part, take $`M=D^2`$. Incompatible vertices permit zero tuples. Otherwise all but two parts are fixed and distinct tuples give distinct ordered pairs of remaining labels. This elementary interpretation of the input premise is a hand step.

## Verification path

1. `Cubic.restore` repeatedly restricts to a frequent vertex, stopping before more than $r$ common vertices are needed. `positive` and `negative` verify respective extensions of the colored prefix. `transfer` permits a new live set of at most $r$ vertices.
2. A list of paths with denominator $d$ represents equal weights $1/d$ with possible repetitions and discarded rows. `Limits` expresses both mass bounds after clearing denominators. `Pack` also bounds the number of positive uses at each outside vertex. `credit` quantifies over positive integer denominators. `common` uses repetition to equalize denominators, `mixture` forms the uniform mixture, and `pairsBound` and `most` count surviving recipient pairs without any independence assumption inside a tuple.
3. `Cubic.reuse` takes all these steps at one state. `pay` bounds the rows actually lost on a negative step by the previous positive count at one endpoint. `advance` charges at most $T/B$ there and `reuse` at most $2T/B$ when changing the tuple.
4. `Cubic.oneState` bounds the number of failures at one time and state. `first` and `finish` give a failure on every accepting path under the soundness premise. `Cubic.bound` proves $`|F|\le M B^{r+1} W T`$ under $`3T^2\lt B`$ and the preceding hypotheses. `Cubic.short` substitutes $`k=h\ge8`$, $`T=2^h`$, $`W=T^h`$, $`B=T^4`$ and $`D=T^{16}`$ to give $`|F|T^4\lt D^h`$.

The machine-to-program translation, applicability to oracle summaries, time and ordinary space accounting, effective diagonal and consequences remain hand proofs. The [earlier general history calculation](https://github.com/amcnamara/research-complexity/blob/5e677cf7ab7de36df80febc5e870dfad6536a9a7/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-short/Stability.lean) applies to the replay argument if **both** tags are treated as questions requiring certificates for yes and a rarity estimate for no. The full application is given in [the oracle proof](cubic.md#preserve-positive-paths-and-control-every-negative-answer).
