# A shared circuit can expose every generated gate error

**Candidate for the [circuit obligation](../../../../../../OBLIGATIONS.md).** For the directed change test, a single circuit can make *every* row with an internal error change its answer in *every* order of replacing gates. A second copy is kept exact until the original gates have all been replaced. The answer at just two cuts in each order suffices. The cost is at most $`9s+4`$ gates starting from $s$ gates, independent of the number, richness or evaluation cost of the models.

## Domain, witness and price

Use the [forced bit](../../../../../../CONTROL.md) at `2dd5348487fa91a2161634b92deb1e03788e7914`. One fixed locality $K$ and printed length $N$ give a domain $`D=D_0\cup D_1`$ of all promised descriptions and the label $`f(x)=b`$ on $`D_b`$. No constraints apply on mixed descriptions or other inputs outside $D$. The lemma works for every partial Boolean function on $N$ bits, including the empty domain.

Keep the [parent's conventions](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/cover.md). Each physical binary AND, binary OR or unary NOT costs one. Constants zero and one, raw input bits and fan-out are free. No additional terminal or model-state input is available. Let $`C_D(f)`$ be the minimum exact cost over all completions. A size bound for all two-input Boolean gates gives at most five times that bound here by expanding each truth table. The transformations below count size, with no depth guarantee.

A nonempty family $`\mathcal M`$ is fixed before the witness. A model contains the input columns and constants and has fixed operations on columns for the three gate types. Its state at a gate is the result of its operation on the approximate parent states. Operations may inspect entire columns. The proof works for columns on $D$ or on a larger cube observed only on $D$. Inputs and constants stay exact. The witness is one nonuniform Boolean DAG on the original terminals, shared over all models, all rows and all orders. A designated output may be a terminal. A description with $s$ gates takes at most $`(s+1)(2+2\lceil\log_2(N+s+2)\rceil)`$ bits including its output index.

Let $`h_j(x)`$ be the root after freezing the first $j$ gates in a topological order to their approximate values and evaluating the remaining gates exactly. All uses of one gate see the same value. Let $H$ be the least rooted circuit size such that for every model, every order and every row $`x\in D`$,

```math
h_s(x)\ne f(x)\ \Longrightarrow \exists j\lt s,\quad h_j(x)=f(x),\quad h_{j+1}(x)=1-f(x).
```

Let $`H_{\exists}`$ allow the order to be chosen separately for the model and row. The last value does not depend on that order.

## A criterion with no orders

Allow a DAG $G$ to have extra gates outside its designated answer $A$, charging all of them. For model $M$ let $`V_M(G)`$ consist of rows where **some gate** evaluates its approximate parents incorrectly. At gate $g$ compare its approximate value to the ordinary gate operation on those same approximate parents. Equivalently, some approximate gate value differs from its all-exact value on that row. For this equivalence take the first differing gate in a topological order, or induct on the order if there is no local violation. This argument stays on one row after the approximate columns are obtained.

Set

```math
U(G)=\bigcap_{M\in\mathcal M} V_M(G),\qquad
S=\min_{G,A}\{|G| : \{x\in D:A(x)\ne f(x)\}\subseteq U(G)\}.
```

Here $A$ is the **ordinary** answer. It must be correct wherever at least one model has a completely correct trace. One could instead require the approximate answer of the same designated node to be correct on each model's own clean rows, since the values coincide there. There is no free comparison function. Then

```math
S\le H_{\exists}\le H\le \min\{C_D(f),9S+4\}. \qquad (1)
```

In particular $`S=0`$ implies $H=0$, and $`H\le13S`$ always. The statement is simultaneous, even for a family given by all parameter strings of a prescribed length. It charges neither one circuit per model nor one copy per order. Enumerating the family, computing all states or checking the up to $`s!`$ orders need not be efficient.

For the first inequality, a row outside $`V_M(G)`$ gives a constant root sequence for that model. There is no directed change in any order. The next inequality is immediate. An exact answer satisfies the test by taking the first transition away from the required bit if needed. This gives the bound by $`C_D(f)`$.

## The two cuts

Take a witness for $S$ of size $`s\ge1`$. Use all original gates, preserving their physical sharing and parent indices. Build a second copy in the following way.

1. OR all original gate outputs into $R$, and put $`Z=R\land\neg R`$. This takes $`s-1+2`$ gates. For $s=1$ use the single gate as $R$.
2. Replay the gates in the copy with the same wiring to earlier copies or raw terminals. At each gate replace its first operand $u$ by $`u\lor Z`$, including for NOT. Charge $`2s`$ gates.
3. XOR each original value with its replay. OR these $s$ discrepancies into an alarm. This costs $`4s+s-1`$ gates using $`(a\lor b)\land\neg(a\land b)`$ for XOR.
4. XOR the alarm with the replay of the designated answer, using the terminal directly if that was the answer. Charge four gates. All gates are now in the output cone.

Including the $s$ originals gives $`9s+4`$. At the initial cut the alarm is zero, so the output is $A$. For any topological order take the second cut just after the last original gate is frozen. At that instant $R$ might use partly frozen intermediate ORs. Both the NOT of $R$ and the gate forming $Z$ are still exact, since they depend on every original gate. Thus $Z$ is zero regardless of the ORs. No replay gate, discrepancy gate, alarm merge or final XOR gate can have frozen, as each is downstream of $Z$. The second copy is fully exact. The original gates have exactly their states from $G$ because adding downstream uses leaves them unchanged. The second-cut output is

```math
A(x)\oplus [x\in V_M(G)].
```

If $A$ is wrong on a promised row, *every* model gives a discrepancy, so at least one of the two cuts has the required answer in every order. From there to a wrong final bit there must be a directed change. This proves (1). The cut depends on the schedule alone, not the row or model. The lock is syntactic and costs gates. Simplifying it away may destroy the witness. For $s=0$, all traces are clean and the designated terminal already works.

**Boundary cases.** With the exact Boolean model present, $U$ is empty for every DAG, and all three costs equal $`C_D(f)`$. With no gates the same conclusion for that witness holds even under arbitrary approximate NOT. Repeated wires, exact cancellation at $A$ and a gate with several consumers do not affect either cut. The construction compares internal states, so cancellation at the original output cannot mask a discrepancy.

## Two quantitative consequences

For any directed witness of size $s$, deleting the rows of $U$ leaves a separator of size at most $s$. If each reachable local error for one tested model has at most $b$ rows, at most $`bs`$ rows need be deleted. Therefore $`C_D(f)\le s+3Nbs`$ by overwriting each point where the ordinary answer is wrong. Use AND with a complemented point indicator to set a zero, or OR with the indicator to set a one, at most $`2N+1`$ gates per point. This is an existence claim using the actual erroneous points.

Conversely suppose some $s$-gate DAG has $`U=D`$. Then every labelling has $`H\le9s+4`$, by designating a constant. A near converse follows by counting. If all labellings have $`H\le s`$, some such DAG of size at most $s$ leaves at most $`(s+1)(2+2\lceil\log_2(N+s+2)\rceil)`$ rows outside $U$. Indeed pad the DAG for $S$ to exactly $s$ with spare gates, which only enlarges $U$. Each description forces the labels on its complement and allows at most $`2^{|U|}`$ labellings. Count all descriptions. Thus low-cost coverage of almost all rows by **generated** errors is necessary for a universal ceiling. The counting converse does not locate the forced bit among the labellings.

## Comparison and checks

* [Pich, *Localizability of the approximation method*, Definitions 2.1–2.4 and Proposition 2.5](https://d-nb.info/1348971096/34#page=11), Computational Complexity 33, article 12 (2024), gives the ordinary gate-error argument. The [discussion after Problem 3.8](https://d-nb.info/1348971096/34#page=23) distinguishes errors generated by one DAG and restrictions on the comparator. The free comparator in the structured question need not be computed by the charged circuit. Here the output and every error-generating gate are paid. Equation (1) concerns this latter setting with the additional requirement of directed changes. It does not establish a converse for the free comparator. Compare [constructivity in the same paper](https://d-nb.info/1348971096/34#page=9).
* The [earlier support comparison](https://github.com/amcnamara/research-complexity/blob/2dd5348487fa91a2161634b92deb1e03788e7914/branches/when-both-outputs-need-the-full-depth-of-an-unsupported-cover.md#closest-results-and-remaining-work) prices depth and uses a special operation. The [parent construction](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/cover.md#combine-the-tests-in-one-circuit) lifts errors at the outputs of disjoint probes. The present transformation starts with an arbitrarily shared DAG and arbitrary internal errors.
* Comparison with a duplicate has a long history, including [Verdel and Makris, DFT 2002, introduction](https://personal.utdallas.edu/~yiorgos.Makris/papers/dfts02.pdf#page=1) on synchronization in asynchronous circuits. The claim here is the size inequality and the two-cut argument for the formal replacement schedules. No hardware fault model is assumed.
* Searched the local history, programs and papers by literal and semantic matches, and checked primary statements including the [author's version](https://users.ox.ac.uk/~coml0742/papers/approxj.pdf#page=17). The local history index warned of staleness. For [arXiv v1](https://arxiv.org/abs/2212.09285v1) and the [published DOI](https://doi.org/10.1007/s00037-024-00257-0), the offline academic graph gave 18 indexed S2AG references and one incoming citation under each identifier. Snapshot coverage was S2AG CS v2 of 10 November 2026 with incoming years from 2020, Crossref matches of July 2026 and arXiv release 316 updated through 25 December 2026. This is partial discovery coverage. Priority remains open.

From the repository root run

```sh
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-models
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/Replay.lean"
python3 -B "$here/replay.py"
node graph/github_math.cjs "$here"/*.md
```

[Replay.lean](Replay.lean) proves uniqueness of a feed-forward evaluation, the equivalence to a local violation, the lock identity and the directed change from the two cuts. The cut values and consistency of the replay at those cuts are hypotheses of the last lemma. Wiring, timing, size and counting are hand proofs. Lean 4.19.0 reports no axioms for `lock_exact`, `propext` and `Quot.sound` for `unique`, and additionally `Classical.choice` for `local_iff` and `directed`. The [finite check](replay.py) builds the physical graph. It tests all order prefixes through the second cut, merging equal frozen sets, and permits arbitrary replacement bits. It passes 16 traces for a repeated-input gate and 3,840 per output choice for a five-gate circuit with a shared conjunction and complementary arms. These choices include a terminal and a non-root gate.
