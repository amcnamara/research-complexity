# A chain of NOTs has an exact parallel budget at linear cost

**SYNTH for SUPPORT, 27 December 2026.** For every $`k\ge1`$, a circuit with at most $k$ serial NOTs and a circuit with at most $2k-1$ parallel NOTs can simulate one another with linear total size. Both simulations preserve every output on the **entire** cube. This gives a positive answer to the transfer question for the two closures without assuming any lifting, degree or minor theorem.

A serial circuit has an ordering of its NOTs in which the only allowed direct predecessor of each NOT is the immediately previous NOT. A wire path between them with only AND and OR inside makes a direct dependency, including a direct wire. Even a path whose value is masked by a constant counts. It is permissible to omit a dependency. Parallel means no such dependencies at all. In both models count every binary AND or OR and every unary NOT once, including input negations and shared producers. Inputs, constants, wires, depth and fan-out are free. Let $B$ count binary gates of the given circuit.

| Given | Constructed | Binary gates at most | NOTs at most |
| --- | --- | ---: | ---: |
| $k$ serial | parallel | $`3B+4(k-1)`$ | $2k-1$ |
| $m=2k-1$ parallel | serial | $`B+42m+4(k-1)`$ | $k$ |

With zero NOTs retain the input circuit. A positive even number of parallel NOTs can be padded by one dummy producer bit zero, charging its place in the displayed construction. With $q$ parallel NOTs the serial count is therefore $`\lceil(q+1)/2\rceil`$ for $q\ge1$. For a cap, use the actual counts in the corresponding rows. Both translations operate on a fixed graph of gates. They need no tests for circuit equivalence.

## Open both continuations

Cut every NOT output, making it a formal input to the positive DAG. At a wire remember the set of cut outputs that can reach it. This set is empty on raw inputs and constants, is the singleton for a newly cut wire and is union at binary gates. The input of NOT number $i$ has set contained in $`\{i-1\}`$ for $i\gt1$, and the first has empty set. No wire with two or more sources can feed a NOT through a positive path.

Keep raw positive gates once. At every gate with a singleton source also compute the two values under the substitutions zero and one for that source. Each child either has that same singleton or is independent of the cuts. These computations use only the raw inputs and positive gates. They cost at most two extra copies of each pertinent gate, even if an intermediate signal is used at several later parents. Retain one actual copy of the entire binary DAG fed by the simulated NOT outputs for arbitrary uses including the final answer. This gives $3B$ before the following small additions.

Let $z_i$ be the actual output of NOT $i$. For the first producer $f_1$, keep $f_1$ and negate it once. For $i\gt1$ let $a_i,b_i$ be its input signal evaluated at $`z_{i-1}=0,1`$, respectively. They are monotone in the raw inputs and $`a_i\le b_i`$. For a missing link use two identical values. Both $`\neg a_i`$ and $`\neg b_i`$ can be made in the same parallel layer as the first NOT. Keep two wires $`z_i,\bar z_i`$, where the second denotes a computed complement. Starting with $`(\neg f_1,f_1)`$ compute

```math
\begin{aligned}
z_i&=(\neg a_i)\land\big((\neg b_i)\lor \bar z_{i-1}\big),\\[0pt]
\bar z_i&=a_i\lor(b_i\land z_{i-1}).
\end{aligned}
```

When the preceding bit is zero this selects $`(\neg a_i,a_i)`$. When it is one this selects $`(\neg b_i,b_i)`$. Even if the input signal just copies the preceding NOT, both signs remain correct through arbitrary alternation. The recurrence costs four binary gates per additional stage. No later NOT reads either decoded wire. The induction is pointwise in the original input, which makes the construction valid for arbitrary reuse on incomparable inputs too.

## Invert arbitrary signals by a chain

Keep each positive producer of the parallel circuit, with all raw shared computations. Let the $m$ producer values be an arbitrary bit vector. The circuit below recovers every complement using $k$ serial NOTs. Then rebuild the original continuation once. Even with wires shared between the two portions this costs just $B$ original binary gates. Independence of producer values is unnecessary.

### One reference between two bits

First arrange the bits in slots numbered $0$ through $m-1$ as specified below. Let $s$ be slot zero. For $`1\le i\le k-1`$ let $l_i,h_i$ be slots $2i-1,2i$. Start by negating $s$ to get $z_0$. The reference $p_1$ is $s$. For the first pair require $`l_1\le p_1\le h_1`$. At every pair use

```math
z_i=\neg\big(l_i\lor(h_i\land z_{i-1})\big),\qquad
\overline{l_i}=z_i\lor\overline{p_i},\qquad
\overline{h_i}=z_i\land\overline{p_i}.
```

Only the first formula contains a new physical NOT. It reads just the two slots and the immediately preceding physical output through positive gates. The other two formulas run on separate wires, using an already recovered complement of the reference. None of these decoded results enters any NOT. At $k=1$ there is only $z_0$.

In addition to recovering both complements the invariant at the end of each pair is

```math
p_i=1\ \Longrightarrow\ z_i=\neg l_i,\qquad
p_i=0\ \Longrightarrow\ z_i=\neg h_i. \qquad (1)
```

This holds at the first pair by the initialization. At subsequent pairs choose one of two rules.

| Rule at $i$ | Required order |
| --- | --- |
| Lower reference | $`l_i\le p_i=l_{i-1}\le h_i\le p_{i-1}`$ |
| Upper reference | $`p_{i-1}\le l_i\le p_i=h_{i-1}\le h_i`$ |

If $`l_i=h_i`$ the formula for $z_i$ ignores the preceding bit and (1) follows. In the only remaining case $`l_i=0,h_i=1`$. The lower rule forces $`p_{i-1}=1`$ and the upper rule forces $`p_{i-1}=0`$. Hence (1) at the previous step gives $`z_{i-1}=\neg p_i`$. This proves (1) again. For decoding, when $`p_i=1`$ the higher slot is one, and when $`p_i=0`$ the lower slot is zero. This proves the two remaining formulas, including all ties. The invariant uses a single true physical bit even when the corresponding decoded complement differs from it.

### Enforce the order with two passes on groups of at most eight

Choose the lower rule at indices $`i\equiv2,3\pmod4`$ and the upper at $`i\equiv0,1\pmod4`$ after initialization. This periodic choice avoids a global sort. Partition the slots into successive groups of eight, possibly truncating the last group. Assign these ranks within every group in slot order.

```text
slot modulo eight    0  1  2  3  4  5  6  7
rank                 7  5  8  2  6  1  4  3
```

Sort each group in ascending rank order, putting zeros at low ranks. Call ranks one through four the lower half and five through eight the upper half, ignoring absent slots. In the second pass sort each lower half together with the **next** group's upper half, again by ascending rank. These second-pass sets are disjoint. Each lower half can only lose ones, and each upper half can only gain ones. Since each half stays sorted, the first-pass relations within every group persist.

To see the resulting inequalities, in group $j$ write $r_t$ for the value at rank $t$ and $s_t$ for rank $t$ of the next group. The following entries are read left to right. The second and third entries in the upper-rule rows are the new low and reference. In the lower-rule rows the first and second entries are the new low and reference.

| Pair | Ordered entries |
| --- | --- |
| $4j+2$ | $`r_2\le r_5\le r_6\le r_7`$ |
| $4j+3$ | $`r_1\le r_2\le r_4\le r_5`$ |
| $4j+4$ | $`r_2\le r_3\le r_4\le s_7`$ |
| $4j+5$ | $`r_4\le s_5\le s_7\le s_8`$ |

Initialization needs only $`r_5\le r_7\le r_8`$ in the first group. Only use rows for pairs that exist. The largest slot referenced by each row is the higher slot of its pair. The proof is unchanged with a truncated group. Either pass uses at most $7m/2$ comparators by insertion sorting each block of length at most eight.

### Restore original wire order and count the cost

For each comparator save its two input wires $x,y$. Its outputs are $`l=x\land y`$ and $`h=x\lor y`$. After inverting the final slots, traverse comparators in reverse order and use

```math
\bar x=\bar h\lor(y\land\bar l),\qquad
\bar y=\bar h\lor(x\land\bar l).
```

These formulas use no further NOTs. Each comparator costs two positive gates forward and four on reversal. Thus at most $42m$ binary gates cover the two passes and their reversals, and the $k-1$ pairs cost another $4(k-1)$. All slot values and original input wires used in the forward comparisons are independent of the NOT layer. The serial dependency graph is literally a path. The decoder can have long positive depth, which is free here.

## Which counts are sharp?

On any increasing input chain each positive producer of a parallel circuit can change only once. Between changes in those producers, all output bits are monotone. A step with a decrease in any output thus consumes at least one producer change. Consequently inverting $m$ independent input bits needs $m$ parallel NOTs and, by flattening, at least $`\lceil(m+1)/2\rceil`$ serial NOTs for positive $m$. The construction attains both bounds. Even for one specified output, take the following function on $2m-1$ bits.

```math
(\neg x_1)\lor\bigvee_{j=2}^m(y_{j-1}\land\neg x_j)
```

On the chain setting $`x_1,y_1,x_2,y_2,\ldots,x_m`$ in order this has $m$ drops. For $m=2k-1$ the function takes exactly $k$ serial and $2k-1$ parallel NOTs, with linear total size.

In fact the [closed host domain](../../../../CONTROL.md#the-promise-matters) itself contains a chain of length $P+1$ from zero to all ones. Here and below the host is simple connected four-regular on $v$ vertices with fixed positive edge expansion, one charged vertex and $P=16v$ ports. Fix an address per edge. Add the $v$ ports selected by this row first, with the charged vertex last. Every proper prefix is below the column with both data entries zero everywhere. The complete row and all supersets are positive. Finish by adding every remaining port individually. Thus the **same** exact costs for full vector inversion hold even on this promise. The scalar drop example also fits on the chain when $`2m-1\le P`$, by naming coordinates in that order. A scalar separator has zero drops on the legal chain. Its required values have a monotone extension, possibly expensive. Inversion bounds alone give no positive lower bound on the NOT budget for that task.

For $`K=\lceil P/\sqrt{\log_2 P}\rceil`$ polynomial size for the serial promise is equivalent to polynomial size for the parallel promise with cap $2K-1$. Both caps are sublinear. The equivalence allows arbitrary monotone producers and preserves the exact graph, charge and closures for each instance. It does not settle existence at either cap or identify the parallel cap $K$ with $2K-1$.

## Replay and scope

Run from the repository root, with `t` the absolute directory containing this file.

```sh
t="$PWD/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial"
python3 -B "$t/serial.py"
(cd lean && ~/.elan/bin/lean -j 2 --trust=0 -DwarningAsError=true --root="$t" "$t/Serial.lean")
```

* [Physical DAGs](serial.py) implement both directions, audit the sets of direct sources and compare every old wire. Serializing the independent producers covers all 2,097,151 inputs across lengths zero through twenty. Through twelve this also flattens the result. Another 16,200 sorted group patterns cover odd lengths seventeen through thirty-one. A dependent family of 51 parallel producers and a shared serial producer of length 4,096 use all 256 inputs on eight bits. The latter goes from 16,381 binary and 4,096 unary gates to 49,141 and 8,191. A separate chain alternates at all 4,096 stages. A bypass hidden under a zero mask is rejected.
* [Lean](Serial.lean) proves the forward recurrence for all lengths at any fixed word, comparator restoration, initialization and the induction for all pairs satisfying the order conditions. With Lean 4.19.0 and trust zero the two list inductions report only `propext`. The initialization and comparator lemmas report no axioms. The path decomposition, the two sorting passes' order hypotheses, cost, sharpness and promise arguments above are hand proofs. The finite DAG tests are separate checks.

The saved-wire reversal is the [earlier comparator identity](https://github.com/amcnamara/research-complexity/blob/3556959265758eadf9f1b580efc1b26075629f50/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-margins/review.md#L93-L103). The earlier [direct dependency analysis](https://github.com/amcnamara/research-complexity/blob/394d174e12ece181467d934db8d51f9d86337a91/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-synth/contexts.md) expands contexts and allows general dependencies. Here the path restriction makes both the number of exposed positive signals and the total simulation cost linear. The additional ingredient in the converse is the periodic choice of references. Independent review and priority remain open.
