# Which gate errors must reach the answer?

**CIRCUIT · candidate for the [circuit obligation](../../../../../../OBLIGATIONS.md).** A separator of size $s$ gives one circuit with at most $s$ gates whose local errors cover the required changes of colour. The same circuit works across models, rows and orders of replacing its gates. Even demanding an actual output change in the right direction in **every** order has a limitation. When the sum of the VC dimensions of the models is polynomial, a polynomial-size circuit passes this test for *any* assignment of colours. Its actual answer can be wrong.

The [wire restrictions](wiring.md) and [fixed-input count](stronger.md) give linear lower bounds for every separator. The [fixed successor comparison](slice.md) limits how far independent predecessor records can take this argument. Below, one model makes the cover test itself have exactly linear order on the full promise. The [comparison](comparison.md) quantifies the loss when one fixed model with a freely chosen comparison function is used for all targets. The [controls](controls.md) examine cancellations and completion choices separately.

## An observable on the promised rows

Fix $K$ independently of length and use [the printed format and mutual edges](../../../../../../CONTROL.md) at `42aa24a52fe90123a9fdf7eb7d71019900045588`. At printed length $`N\ge1`$ let $`D=D_0\cup D_1\subseteq\{0,1\}^N`$ be the two promised sides, with label $f$ giving their common non-source endpoint colour. Everything through (3) holds on any nonempty partial domain with any binary labels. An empty domain needs no test. Mixed, invalid-source and malformed descriptions impose no constraints.

Write $`C_D(f)`$ for the minimum number of physical AND, OR and NOT gates, with fan-ins two, two and one, respectively, free constants, all $N$ raw bits and free fan-out. The circuit is nonuniform, acyclic and deterministic. It must be exact on $D$. This minimizes over all completions. One may discard gates outside the output cone. Each two-input Boolean gate expands to at most five such gates by its truth table, including for complemented XOR. Thus any size-$s$ circuit over the full binary basis gives the same conversion with $5s$ in place of $s$.

An approximation model $M$ contains the raw columns and constants and has fixed operations on its members corresponding to each Boolean gate. Evaluate the approximated gate on the two already approximated parent functions, or one for NOT. Members can be functions on $D$ or on the whole cube restricted at observation time. If full functions are used, operations may inspect those full functions. The operations are fixed before testing circuits, so embedding a subcircuit unchanged in a larger one leaves its approximator unchanged. They need not be efficient. There is no randomness. Write $`M|_D`$ for the family of observed columns.

For a candidate witness circuit $A$, choose **any** topological order of its $s$ gates. At step $j$ freeze the first $j$ gates to their approximated values and evaluate all others exactly. Denote the resulting output on $x$ by $`h_j(x)`$. Thus $`h_0=A`$ and $`h_s=\widehat A`$. At step $j$ only a local error at the newly frozen gate can change the output. Indeed, its parents are already frozen or are inputs. If the exact operation on those values equals the approximate one, the downstream computation has identical inputs. Fan-out uses the same replacement everywhere.

For every circuit computing $f$ on $D$ one has the signed identity

```math
f(x)-h_s(x)=\sum_{j=1}^s\big(h_{j-1}(x)-h_j(x)\big). \qquad (1)
```

In particular every $`x\in D`$ with $`h_s(x)\ne f(x)`$ must satisfy

```math
\exists j\in\{1,\ldots,s\},\qquad h_{j-1}(x)=f(x),\quad h_j(x)=1-f(x). \qquad (2)
```

This charges only steps when the downstream output actually changes. The direction refers to the output, since negations can reverse the local sign. Define $`H_D(f;\mathcal M)`$ as the least size of **one** rooted circuit satisfying (2) whenever required, for every model in a finite nonempty list $`\mathcal M`$, every order and every promised row. The witness index $j$ may depend on all three. There is no requirement that $`h_0=f`$. Requiring (1) itself would put exact computation straight back in the definition.

The witness is the gate list, its inputs and the output index. At fixed $N,s$ at most $`(s+1)(2+2\lceil\log_2(N+s+2)\rceil)`$ bits suffice. For each model and order there are at most $s$ sets of directed changes. There is no claim that expanding all sets, checking every order or finding the witness takes polynomial time. In particular we do not charge the separator for this analysis.

## Upper bound even for simultaneous directed changes

For each $`M_i`$ let $`d_i=\max(1,\mathrm{VCdim}(M_i|_D))`$. VC dimension is the largest number of rows on which all binary patterns occur among the model's columns. Set $`L=\sum_i d_i`$. Then

```math
H_D(f;\mathcal M)\le \min\{C_D(f),\,2^{14}N^2 L\}. \qquad (3)
```

The first bound follows from (1). To see why the second holds, first construct circuits with outputs that are hard for a model to approximate on a prescribed set of rows. Use them as separate inputs to a parity computation. A change to any one of these inputs propagates to the root even if other branches have already been frozen. The construction will need the target labels on fewer than $16L$ rows.

### A single labelling for many groups

Fix one model, put $`d=d_i`$, $`k=16d`$ and take any remaining row set $U$ of size at least $k$. Sort it lexicographically. Split the first $`k\lfloor |U|/k\rfloor`$ rows into $k$ consecutive bins of equal size. Regard the rows at the same position in their bins as one column of a rectangular array. These full bins contain at least half of $U$.

For each $`y\in\{0,1\}^k`$ take one circuit $`P_y`$ constant with value $`y_i`$ on bin $i$. For instance use an OR of intervals for the one bins. A comparison to a fixed word costs at most $`2N+2`$ gates by scanning from the least significant end. For a cutoff bit zero, AND the previous comparison with the negated current bit. For a cutoff bit one, OR instead. Use the first word of each bin as a lower bound and the successor of its last word as a strict upper bound. Use true if the successor overflows. Two comparisons, complementing the lower comparison, intersecting and joining intervals cost at most $12Nk$ gates overall. A constant if needed can be built from a literal and its negation within this budget.

On any column the family of predictions $`\widehat P_y`$ has VC dimension at most $d$. Write $`V=\sum_{a=0}^d\binom{k}{a}`$. By the Sauer–Shelah bound there are at most $V$ prediction patterns. The patterns $y$ within $d$ mistakes of their respective predictions number at most $`V^2`$, by encoding the prediction and the mistake set. Indeed

```math
V\,16^{15d}\le17^{16d},\qquad 17^{16}\le 2^6\,16^{15},\qquad 2V^2\le 2^{16d}.
```

The first inequality counts subsets with weight $16$ per absent element. Thus at least half the labellings have more than $d$ mistakes on that column. Sum over columns and average over **one common** $y$. Some $`P_y`$ differs from its own approximation on at least $`1/32`$ of the array and hence at least $`1/64`$ of $U$. This is the [formal counting lemma](Probe.lean). In fact it suffices to bound the VC dimension of the predictions from these interval circuits on each column.

### Combine the tests in one circuit

For each model separately start with $`U=D`$ and remove the rows of disagreement of the chosen circuit. Repeat while $`|U|\ge16d_i`$. At most $64N$ steps suffice per model since $`2^N(63/64)^{64N}\lt1`$. Let $T$ be the union of the final residual sets, so $`|T|\lt16L`$. List all selected circuits $`P_1,\ldots,P_t`$, across all models, using disjoint gates and sharing only raw inputs or constants. Make one further circuit $Q$ by point indicators to prescribe

```math
Q(x)=f(x)\oplus\bigoplus_{a=1}^t P_a(x)\qquad (x\in T).
```

Compute the XOR of $Q$ and all the $`P_a`$ in a tree. Implement each binary XOR as $`(u\lor v)\land\neg(u\land v)`$. Thus **every gate** in this four-gate implementation is downstream of **both** operands. Every test is used once as an operand. The tree also makes a connected witness when there are no selected circuits, in which case take $Q$ alone.

On $T$ this circuit is correct, so (2) follows as before. Outside $T$, fix any of the models and any topological order. At least one of its selected circuits has distinct exact and approximated values on this row. At some step its output therefore changes. That step freezes a gate inside this circuit. No gate in any XOR joining it on the path to the root can have frozen yet, because all depend on the changing subcircuit's output. The sibling operands do not change at that step. Hence the root flips. If the final output differs from $f(x)$, the **last** root flip has the direction in (2). This works even if the initial output was wrong too.

The individual tests use at most $`64N\cdot12N\cdot16L`$ gates. The point indicators and their OR cost at most $`2N|T|+2`$. The XOR tree costs at most $`4\cdot64NL`$. Their sum is below the second bound in (3). All choices are nonuniform. The large sets used in finding the circuit are absent from its description.

## What the forced bit really makes this test pay

Apply the parity restriction of [the two-name construction](wiring.md) on $`n=2pr`$ free bits. Choose a positive row with every first block even and every second block odd, and another with the roles reversed. In the first row flip each bit of each first block separately. In the second flip each bit of each second block separately. All these neighbours are negative. Let $E$ be the resulting set of at most $`n+2`$ rows, including the two positive rows.

Take a model consisting of constants, all raw columns, all subsets of $E$ and the complements in $D$ of these columns and sets. Use exact NOT. On AND or OR use the exact answer on $E$ and zero elsewhere. This has VC dimension at most $`\log_2(2^{|E|+1}+2N+4)`$. All intermediate values are exact on $E$, so (2) forces a correct answer there. The circuit must read every one of the $n$ varying printed positions. Hence $`H_D\ge n-1`$ even by mere connectivity.

Conversely let $P$ compute the linear-size parity restriction on the name positions. Use $`(\neg P)\oplus(1\land1)`$ with the same four-gate XOR. It is correct on $E$. Outside $E$ the constant conjunction always flips when replaced, and so does the root in every order. This gives $`H_D=\Theta(N)`$ on the full promise at the indicated lengths. Its exact output elsewhere has no guarantee. This particular model can see linear cost and no more.

## Where the implication stops

For one fixed $K$, it would suffice to prove that for every positive integer $a$ and arbitrarily large printed lengths $N$, there are models at that length with $`H_D(f;\mathcal M)\gt N^a`$ for the **actual** two sides. This would rule out every polynomial-size separator and therefore uniform polynomial time. Equation (3) excludes such a proof with one polynomial bound on total VC dimension independent of $a$. Allowing exact operations on all columns makes $`H_D=C_D`$, so merely increasing the dimension is insufficient as a strategy. A useful next test is whether the model admits many distinct patterns already on approximations of the short interval circuits above while still constraining the forced answer. Otherwise the same proof applies.

The circuit inequalities and the construction of the interval tests are proved by hand. [Replay and attribution](comparison.md) give the checked part, external comparisons and limitations. Nothing here excludes a polynomial separator.
