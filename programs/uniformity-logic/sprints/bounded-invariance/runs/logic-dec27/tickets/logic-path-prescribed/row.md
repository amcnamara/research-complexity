# A first row with exactly the requested input

Let $M$ be a nondeterministic machine on $`1^k`$ with an explicit polynomial clock. Acceptance means that an accepting branch exists within that clock. For the empty input we impose rejection. We build a two-variable sentence $`\theta_M`$ and an effective $`k_M`$ such that for **every** $`k\ge k_M`$ and **every** $`2^{k-1}\le n\lt 2^k`$,

```math
 A_{\theta_M}(n)\quad\Longleftrightarrow\quad M\text{ accepts }1^k .
```

Here $A$ is [the prescribed graph test](blocks.md). We fix and write the description before seeing the size. Every candidate graph at that size has the same degree cap $k$ and vote requirement $k$ for each sign.

## Normalize the machine once

Use a one-sided tape with head at position zero, $1$ for a mark and $0$ for blank. Compile the supplied clock into the transition rules. A machine with a timeout supplied separately first scans the unary input, constructs the permitted step count, then simulates the source for at most that many steps. Check for acceptance initially and after each permitted transition, including the last one, then reject on timeout. Make rejection absorbing and pad acceptance with stationary loops. Invalid moves through the left end cannot yield acceptance. Extra tracks can be implemented with a product alphabet and simulated head marks.

This gives effective integers $`C\ge1`$ and $`e\ge0`$ bounding the number of steps to an absorbing decision by $`C(k+1)^e`$. For example one can construct a unary clock with nested loops for each monomial of a nonnegative integral clock polynomial, then cross off a mark per simulated step. A sweep of the occupied interval of length bounded by a constant times the input plus the constructed clock suffices up to a fixed number of passes per step. Sum the costs of input scans, initialization, clock construction, sweeps and head resets. Taking the sum of coefficients and the degree of a polynomial majorant gives $`C,e`$. The clock can equivalently be built into the original machine from the start. A larger bound on the simulation never lets the source accept after its own cutoff.

## What is reused

Use the [layout](../logic-path-logdegree/layout.md), [order and table](../logic-path-logdegree/grid.md) and [compiler](../logic-path-logdegree/compiler.py) at `d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac`. This is a dependency on a mathematical argument, pending independent review. For clarity, these are the facts used.

* A successful reading of the five arms fixes the same gate and the same roles for any successful start. The two longest bare arms determine the center, the other lengths identify the remaining arms, and increasing-depth walks from the role attachment points determine the data sets. This is tested on the live part. Isolated starts cannot pass.
* The only possible true starts are the $m$ selectors and three fixed neighbors of the gate. These are precisely its neighbors. Thus $`k\le\#\text{true starts}\le m+3=\deg(\text{gate})\le k`$. In a qualifying graph every selector passes all of its tests, and $`m=k-3\ge2`$.
* Strictly nested column sets impose a common linear order on the selectors. A word vertex reads its last digit along a path of specified roles from a selector. Earlier digits propagate from its parents. Each digit must exist and no selector may be read along with a different letter at that coordinate. These checks hold for all letters by the gate equality. Every parent must have a child with each possible last digit and has three separate nonchild neighbors. Thus its $m$ possible child positions are exhausted with no duplicate. Every child has a parent, and propagation of all earlier digits prevents merging different prefixes. Induction from the singleton empty word yields exactly one vertex per word.
* At length $2a$ the first $a$ digits encode the position $x$ and the next $a$ the time $y$, each least significant first. The side is $`s=m^a`$. The axis paths have the required successors by the carry test at every selector. They stop at the maximal coordinate and keep the other coordinate unchanged. Tile roles partition this table. Adjacent triples overlap horizontally, and vertical steps check the update from the shared choice stored at a head. The initial row determines the initial configuration, then each row has a single head and one computation. Final heads must accept.

We retain the checks except for the initial row. In particular the rule demanding an initially blank tape is **removed**. The selector test on the new initial row is mandatory for all selectors. Neither the frame nor the three fixed votes are changed.

## Reading the length without numbers in the sentence

Let $`Z_i`$ be the set of leaves reading the least selector at coordinate $i$, numbered from one. This set is computed by the same letter path and propagation used for the carry checks. The least selector is the one whose columns are common to all selectors. For example, with $I$ the selectors, $R$ the columns, $N$ the existential neighbor operation and $`\mathrm{Every}(I)`$ the set adjacent to every selector, use

```math
 I\setminus N(R\setminus\mathrm{Every}(I)).
```

The first row $Y$ requires $`Z_{a+1},\ldots,Z_{2a}`$. The origin requires all $2a$ zero digits. Put

```math
 S_0=\bigcap_{i=2}^{2a} Z_i,\qquad
 S_{j+1}=S_j\cup X(S_j)\quad(0\le j\lt3).
```

Here $X$ is the **forward** horizontal image. Take neighbors, intersect with the outgoing horizontal role, take neighbors again, intersect with the incoming role, and take neighbors into the leaf set. These operations bind only the other variable inside a unary test. Membership in $`S_0`$ permits just the low tape digit to vary. Thus $`S_0`$ consists of the first $m$ cells of row zero. Since steps do not wrap, induction gives precisely

```math
 S_j=\{(x,0):0\le x\lt s,\ x\lt m+j\}.
```

Require $`S_3\subseteq Y`$ and $`Y\setminus S_3`$ nonempty. This excludes a clipped unary input, even for small radices. In particular $`s\gt m+3`$. Require the tile centers, after forgetting the outgoing instruction but retaining its source state, as follows.

| Region on row zero | Tape letter | Head |
| --- | --- | --- |
| Origin | $1$ | Initial state |
| Rest of $`S_3`$ | $1$ | Absent |
| $`Y\setminus S_3`$ | $0$ | Absent |

Each test is inclusion in a finite union of tile roles. All tests unfold to ordinary formulas with just equality, undirected adjacency and the actual first singleton. The number three is fixed in the syntax. No iteration of length $m$ is written. The resulting input length is **$`m+3=k`$**. There is no offset in the language recognized on bit lengths.

In any qualifying graph these facts force an accepting computation of the normalized machine on $`1^k`$, hence acceptance under the original clock. The reasoning never converts acceptance at one input length to acceptance at another.

## Fitting every size of the block

Fix

```math
 a=\max(2,2e+\lceil\log_2(C+1)\rceil).
```

For $`m\ge4`$ we have $`k+1=m+4\le m^2`$ and $`C\lt m^{\lceil\log_2(C+1)\rceil}`$. Hence $`C(k+1)^e\lt m^a=s`$, and $`k\lt s`$ as well. An accepting branch stays within the $s$ cells, including the available initial input, and pads to time $`s-1`$. Its history assigns a tile at every address.

Use the [graph realization and degree count](../logic-path-logdegree/grid.md#realization-with-the-stated-degree) with these tiles. The two roles per grid direction, signal trees, column sets and prefix tree do not depend on the initial symbols. The number of tile roles may change. Compute $p$ anew as the number of roles plus $`2a+3`$. With $`h=2a`$, the live bound remains

```math
 B(m)=2+5(p+4)+m+9p\,m^h .
```

In particular each leaf has one tile role regardless of which tile it bears. The degree is at most $`m+3`$ including the coding paths. Find the first $`m_0\ge\max(4,3h)`$ with $`B(m_0)\le2^{m_0+2}`$. This is effective and persists since $`(1+1/m)^h\le3/2`$ there. Set $`k_M=m_0+3`$. For every such $m$ add isolates to the prescribed $n$ anywhere in

```math
 [2^{m+2},2^{m+3}-1]=[2^{k-1},2^k-1].
```

All $m$ selectors and the three fixed neighbors vote true. Every other point votes false and $`n-k\ge k`$. This realizes both truth counts on the same graph at both endpoints and everywhere between. We never need to construct that graph in the inspector reduction.

The compilation depends only on the clocked machine. Its complete syntax, including repeated subterms, has finite computable length. The [two-name printer](../logic-path-radix/syntax.py) at `cfad8bd783934af14f5aa207414ef4dde196b6a7` writes the full tree. No shared-subterm syntax is required by the reduction. [inputrow.py](inputrow.py) implements the new formula given normalized transition rules and the chosen power. It also computes the displayed power from a supplied simulation majorant. Compiling the original timeout and deriving that majorant are standard machine constructions described above, outside this test program.

## Alternation and malformed input checks

[Input.lean](Input.lean) checks the exact interval after any number of horizontal extensions, the equivalence of an unused cell to $`s\gt m+3`$ after three, and the lower-endpoint specialization with an arbitrary answer predicate. The hypotheses connecting the formula to these ordered intervals and the machine semantics are hand proofs.

A blank machine's answer by an increasing deadline can change from no to yes at most once. The unary machine in [inputrow.py](inputrow.py) toggles its state on each mark and accepts at the first blank exactly for even length. Thus the sentence must select alternating blocks forever. For this machine the side $`m^2`$ suffices already for $`m\ge4`$ since $`k+1=m+4\lt m^2`$. With $`a=2`$ the tested compiler produced 159 tile roles, $`p=181`$, $`m_0=28`$, and 53,993 shared terms. The printer recurrence gives 65,212,003,543,075,513,142 ordinary characters. The tests evaluate shared terms and do not write that entire expansion.

[examples.py](examples.py) supplies chosen histories to the pinned graph builder and evaluates the resulting sentence on the relabelled graphs. The three small cases check all eligible points, the center, the empty word and an isolate.

| Required input $k$ | Radix $m$ | Live points | Starts tested | True among those | Row check at each selector | Final acceptance check |
| --- | --- | ---: | ---: | ---: | --- | --- |
| 7 | 4 | 7,133 | 10 | 3 | Pass | Fail |
| 8 | 5 | 9,476 | 11 | 8 | Pass | Pass |
| 9 | 6 | 13,553 | 12 | 3 | Pass | Fail |

These small graphs use three representative isolates and exceed the targeted block sizes. They test the formula internally, without purporting to realize those small prescribed sizes. For $`k=7`$ the tests also supplied **accepting** histories on 4, 6 and 8 marks, and for $`k=8`$ on 6 marks. At the sampled selector the frame, address and remaining tile conditions passed and the new row condition alone failed. Integer checks covered 512 clipped prefixes, 14,640 simulation inequalities and both ends of 128 successive blocks beginning at $`k=31`$, using the construction bound without materializing the padded graphs.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-prescribed
python3 -B "$p/inputrow.py"
python3 -B "$p/examples.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/Input.lean")
```
