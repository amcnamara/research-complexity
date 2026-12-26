# Removing one NOT on fixed data

**Decision for reuse.** A monotone circuit need only recover the target where the first signal and target differ. One call to the rest of the circuit and four binary gates suffice once that test is available. Conversely there is a legal continuation for which even arbitrarily many adaptive calls on unchanged data require the test. This gives a way to price corrections after choosing the retained matching square.

## Shared circuit and costs

Use total deterministic Boolean DAGs with one output, binary AND and OR, paid unary NOT, free input wires, constants and reuse, and unrestricted depth. Fix exterior inputs by constants. Call the remaining data $x$ and target $`T(x)`$. Write $`g(x)`$ for the monotone input to the first NOT in a topological order. Cut its **output** and tie every consumer to the same new wire $z$. Keep the prefix, including $g$ and any direct uses of it. Denote the resulting output by $`H(x,z)`$. The sole guarantee is

```math
H(x,\neg g(x))=T(x)\qquad\text{for all }x.
```

Let $`\mu(T,g)`$ be the minimum number of binary gates in a monotone circuit $M$ from $x$ satisfying

```math
g\ne T\ \Longrightarrow\ M=T,
\qquad\text{equivalently}\qquad g\land M\ \le\ T\ \le\ g\lor M . \qquad (1)
```

For monotone $T$ the minimum is finite since $M=T$ works. The test can give either answer on the agreement set subject to monotonicity. Correctness of the final output is required everywhere.

**Sufficient.** Supply $`z=M(x)`$ once, and return

```math
(g\land M)\lor\big((g\lor M)\land H(x,M)\big). \qquad (2)
```

If $`g\ne M`$, the circuit receives the legal complemented bit and (2) returns the reply. If $g=M$, (1) forces that common bit to equal $T$ and (2) returns it regardless of the reply. Starting with $B$ binary gates and $`q\ge1`$ NOTs, the counts are at most $`B+\mu(T,g)+4`$ and $`q-1`$. Compute $M$ before the continuation. Share $g$ with every original branch and share $M$ with **all** former NOT branches and the two new gates reading it. Charge the four gates of (2) only once, even when the old branches reconverge before another NOT. If the test uses available prefix gates, its incremental cost can be smaller.

* If $H$ is nondecreasing in $z$, the call alone suffices. When $g=M=0$ the legal reply is zero and lowering the query keeps it zero. When $g=M=1$ raising the query keeps the legal one. This covers the last NOT.
* If $`g\le T`$, take $M=1$ and return $`g\lor H(x,1)`$. If $`T\le g`$, take $M=0$ and return $`g\land H(x,0)`$. These cost at most one new gate.
* With later NOTs, substitution alone can fail for **every** monotone $M$. Take $`H=T\land((g\lor z)\land\neg(g\land z))`$. It returns $T$ on legal inputs and zero on every illegal input. On two comparable positives where $g$ rises, preserving both answers would require the same replacement wire to fall. For example use a permutation and the complete graph on a retained panel where the median lies between their weights. The two branches really do reconverge.

## Necessary for a fixed interface

Give a repair circuit the raw data and the output of each call to $H$. Each query bit may depend by AND and OR on data and earlier replies. All calls in one evaluation have the **same data**. No internal gates of the continuation are exposed. The designer may inspect the whole circuit before choosing a repair. Count all binary gates outside the calls, including any monotone prefix made available to the repair, once each. Calls are free for this lower bound. In an accounting that lends out a prefix of size $b$, subtract at most $b$ from the lower bound on added gates.

Use the single continuation

```math
H_*(x,z)=(g\land z)\lor((g\lor z)\land T).
```

This has two consumers of $z$. At $`z=\neg g`$ it computes $T$. It is realizable whenever $T$ has an ordinary circuit. Order the NOT on $g$ before any NOT in that circuit and add four binary gates. On every input with $`g\ne T`$, both possible queries give $`H_*(x,z)=z`$. Replace every call by a wire from its query to its reply. In topological order this preserves every value at such inputs, even for adaptive queries. The resulting monotone circuit is a test (1), with no extra gates.

Thus for fixed $`T,g`$, the worst continuation requires at least $`\mu(T,g)`$ gates outside calls. A circuit of size $`\mu(T,g)+\mathrm{size}(g)+4`$ outside a **single** call always suffices. The upper accounting in (2) already pays for the prefix inside $B$. This comparison also holds when a choice among restrictions is allowed after inspecting the continuation, since the same $`H_*`$ restricts to this construction on **every** face.

Even if the two consumers were allowed separate query bits $`a,b`$, the continuation

```math
(g\land T)\lor\big((a\land(g\lor T))\land b\big)
```

is legal at $`a=b=\neg g`$ and reduces to $`a\land b`$ on disagreement. In that variant the lower bound applies to outside gates **plus** one binary gate per pair of queries. Splitting the two inputs of the displayed $`H_*`$ itself would be unsound for this argument.

**Paired restrictions.** Suppose $`L(y)\le U(y)`$ coordinatewise, both targets equal $`F(y)`$, and $`g(L(y))=0`$, $`g(U(y))=1`$. At a positive $y$, (1) forces $`M(L(y))=1`$. At a negative $y$ it forces $`M(U(y))=0`$. Monotonicity therefore forces **both** evaluations to equal $`F(y)`$. If $L$ uses just wires and constants, this gives a monotone circuit for $F$ at the same gate count. The upper point can even be chosen separately for each negative.

**Boundary.** The lower bound isolates an interface. Its witness can be bypassed by tapping the internal circuit for $T$. It need not minimize NOTs, and no bounded number of later NOTs is promised for that witness. The argument does not exclude modifying the continuation, reusing internal nonmonotone signals or calling it on changed data. It gives no lower bound on ordinary unrestricted resynthesis of $T$.

## Prior statements and verification

For $`g=x_i`$ and monotone $`M,T`$, (1) is exactly the pseudo-complement interval $`T|_{x_i=0}\le M\le T|_{x_i=1}`$. The lower inequality at $`x_i=0`$ and the upper at $`x_i=1`$ follow from (1) and propagate by monotonicity. The reverse follows at the two endpoints. [Dunne, 1984 thesis, section 6.2, Theorem 6.1](https://wrap.warwick.ac.uk/id/eprint/60767/13/WRAP_THESIS_Dunne_1984.pdf#page=44) and [Jukna, Lemma 1](https://web.vu.lt/mif/s.jukna/boolean/ceilings.html) give this characterization for replacing a negated **input** in De Morgan networks. Here $g$ can be internal and later NOTs may see the modified bit. The extra output gates address exactly that dependence.

The one-sided OR case is the correction used in [Cruz, TR26-361, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/), checked via the full proof in [Thompson, 13 December 2026, Lemma 5, pp. 3–4](https://zenodo.org/records/25165298). The ECCC download was unavailable at comparison. [Xie, 15 December 2026, Lemma 17](https://zenodo.org/records/25224353) uses a transcript comparison for independent copies. The question here is the price of two-sided error correction on one retained instance, including a converse for adaptive queries. Priority is open.

[Repair.lean](Repair.lean) checks (2), the nondecreasing-reply reduction, legality of $`H_*`$, and bypass and paired restrictions for a straight-line register program. Earlier registers can be read any number of times. Each call takes one register and consults the same function at fixed data. Interpreting it by the identity implements a wire. Gate pricing, split queries and graph constructions are hand arguments. From the repository root run

```sh
(cd lean && ~/.elan/bin/lean -t0 -DwarningAsError=true ../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-repair/Repair.lean)
```

Lean 4.19.0 passed with trust zero. `honest` and `run_mono` use no axioms, `correct` and `monotone_reply` use `propext`, and `bypass` and `paired` use `propext` and `Quot.sound`.
