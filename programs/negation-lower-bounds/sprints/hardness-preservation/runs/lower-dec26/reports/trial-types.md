# Prescribed external choices with unequal masses

**Supervisor candidate for [compare](../../../../../OBLIGATIONS.md).** The sizes of the individual atoms of external randomness can matter even when the largest atom tends to zero. For a bounded number of distinct probability and budget pairs, the exact width is determined by how often the number of positive votes in each group must fall. This extends the [equal-mass calculation](trial-caps.md) in one direction. That calculation allows arbitrarily many different budgets at equal mass.

## Statement

Fix a total Boolean bit $F$ at each length under the [shared circuit convention](../../../../../../negation-bounds.md). Draw one external atom from a prescribed input-independent law. Its output is one deterministic nonuniform DAG on the full input with binary AND and OR and unary NOT, including input negations. Count each gate once. Constants, wires and fan-out are free, with arbitrary depth, sharing and redesign. No further randomness or splitting of atoms is allowed. Require error at most $`0\le\varepsilon\lt 1/2`$ on each input.

There are a bounded number of types $j$. Type $j$ contains $`H_j\ge1`$ atoms, **each** of mass $`p_j\gt0`$ with $`\sum_j H_jp_j=1`$. Each such atom permits $`q_j`$ NOTs. Put $`b_j=2^{q_j}-1`$. Assume a common polynomial bound on the $`H_j,b_j`$ in total input length. Prices below mean one polynomial size bound on the given length set, allowing a change in exponent.

Let $`D_*`$ be the largest integer $`D\ge0`$ admitting columns $`k=0,\ldots,2D+1`$ with integer counts $`0\le a_{jk}\le H_j`$ satisfying

```math
\sum_j p_j a_{jk}\ \begin{cases}
\le\varepsilon & k\text{ even},\\[0pt]
\ge 1-\varepsilon & k\text{ odd},
\end{cases}
\qquad
\sum_{k=1}^{2D+1}\max(a_{j,k-1}-a_{jk},0)\le H_jb_j
\quad\text{for every }j .
```

Count drops on **all** transitions. Zero width works using zero and full counts. Every odd-to-even transition drops at least one count, so $`D_*\le\sum_j H_j b_j`$.

The prescribed law supports polynomial-size rows exactly when there is an integer rank $`0\le r\le D_*`$ with polynomial-size positive circuits for every threshold of $`2r+F`$. For the actual K3 majority tree the [deterministic ballot split and converse](trial-caps.md#k3-and-arbitrary-external-laws) therefore give the equivalent condition

```math
tu+g\le D_*,
```

where $t$ counts seed occurrences and $u,g$ are polynomial-price widths on the actual seed and graph ballot at the same lengths. This describes the budget. The minimum prices of these widths remain open.

## Extracting a rank

For each atom $i$ in type $j$, let $`x_i\le b_j`$ be its topologically ordered string of NOT inputs read as a binary integer, first bit most significant. Write $`y_i`$ for its output. The [frozen comparator](../tickets/lb-global/address.md) supplies positive cuts of $`2x_i+y_i`$. Counting the even and odd positive thresholds respectively gives positive tests for both counters

```math
U_j=\sum_{i\text{ in }j} x_i,\qquad V_j=\sum_{i\text{ in }j}(x_i+y_i).
```

Use binary AND and OR prefix counting. Consider all integer states $`0\le U_j\le H_j b_j`$, $`U_j\le V_j\le U_j+H_j`$ ordered coordinatewise in both counters. Label a state zero if $`\sum_j p_j(V_j-U_j)\le\varepsilon`$, one if this sum is at least $`1-\varepsilon`$ and omit the rest. Every actual state survives with label $F$.

At each retained state take the maximum number of label falls from one to zero on an increasing chain ending there. This rank makes twice the rank plus the label nondecreasing on retained states. Appending a larger state preserves the rank lower bound and adds one on a fall.

For a chain with $D$ falls, adjoin the bottom zero state and the top one state if absent. Keep one state per consecutive run of identical labels. This leaves $`2D+2`$ columns. Their counts $`a_j=V_j-U_j`$ satisfy the voting conditions. For comparable states the loss in a count is at most $`U'_j-U_j`$ since $`V'_j\ge V_j`$. Summing gives the required drop bounds, so every rank is at most $`D_*`$.

There are at most $`\prod_j(H_j b_j+1)(H_j+1)`$ states, polynomial for boundedly many types. For each score cut, OR over retained states passing it. Each term tests that both actual counters in every type dominate those of that state. Monotonicity on retained states and inclusion of the actual state prove correctness. The differences and real masses are used only to choose terms nonuniformly. No precision or margin assumption on these masses enters the circuit.

## Realizing the counts without splitting atoms

Take a witnessing table at $`D_*`$ and use the integer score $`k=2r+F`$ as its column. Within one type suppress $j$ and put

```math
u_k=\sum_{d=1}^k\max(a_{d-1}-a_d,0),\qquad v_k=u_k+a_k.
```

Both sequences are nondecreasing, with $`u_k\le Hb`$. For $`0\le i\lt H`$ let $`L_i(z)=\lfloor(z+H-1-i)/H\rfloor`$, the number of occurrences of residue $i$ in the integers from zero through $`z-1`$. Use row rank and bit

```math
R_i=L_i(u_k),\qquad Y_i=L_i(v_k)-L_i(u_k).
```

An interval of length $`a_k\le H`$ visits each residue at most once. Thus each bit is valid, their sum is $`a_k`$ and $`R_i\le b`$. Each row score $`2R_i+Y_i=L_i(u_k)+L_i(v_k)`$ is nondecreasing in the column, so every cut is a suffix test on the original score, possibly constant. The [shared binary decoder](face-trials.md#back-to-three-choices) recovers the row bit using at most $`q_j`$ NOTs. At each depth combine active flags with their midpoint cuts, complement the combined answer once, route the flags and finally read the selected odd cut. This has polynomial size. The prescribed counts give the pointwise guarantee.

## One light choice

For integer $`a\ge1`$ take $`3a+1`$ heavy atoms of mass $`2/(6a+3)`$ and one light atom of mass $`1/(6a+3)`$. Give all rows cap $q$ and put $`b=2^q-1`$. At error one third at most $a$ heavy rows may err, regardless of the light row. Discarding or restoring the light row therefore preserves feasibility. The [equal-mass rule](trial-caps.md#the-criterion) yields

```math
D_*=\left\lfloor\frac{(3a+1)b}{a+1}\right\rfloor
=3b-\left\lceil\frac{2b}{a+1}\right\rceil .
```

If each heavy atom were split into two equal choices with separate outputs, the resulting $`6a+3`$ uniform choices would permit width $`3b`$. At $`q=1`$ the prescribed width is two and the split width is three for every $a$. Six-bit parity witnesses a difference on total bits even as $a$ grows. Its Hamming weight is a positive-cut score of width three. Along a maximal chain from zero it falls three times, each requiring a rank increase. This example gives no separation on K3 and no change to its known asymptotic NOT lower bound.

**Verification.** The proof is by hand and awaits independent review. [Lean](TrialTypes.lean) checks five arithmetic lemmas for the cyclic counts, transition bounds and two masses using Std at trust zero with warnings fatal. [Finite controls](trial_types.py) check 11,460 intervals, 19,968 single increments, 370 two-mass columns, 90 ceiling identities and all 67,170 six-column count sequences for one group of size one through five. Neither check formalizes the circuit equivalence. No priority claim.
