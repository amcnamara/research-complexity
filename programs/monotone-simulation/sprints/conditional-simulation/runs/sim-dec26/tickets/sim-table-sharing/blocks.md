# The same guard and answer can have two very different table costs

**TABLE · reuse · candidate.** With one paid NOT and linear full source size, separate tables of width one at every unfolded use can require exponentially many simultaneous signals at a physical gate. Even the multisets of separate matrices agree with a linear-cost order of the **same** function. For this example we can price copying at all gates together. The monotone minimum of the answer is linear in either order.

## Source and forced proofs

Use $d$ positions, two independent inputs $`x_{i,0},x_{i,1}`$ at each, and a partition into $r$ nonempty blocks. Take a fixed path on the members of each block, with $`e=d-r\ge1`$ edges in total. For a chosen order of the positions use the following positive DAG, indexing in that order.

```math
\begin{aligned}
T_0&=1,\qquad P_{i,b}=T_{i-1}\land x_{i,b},\qquad
T_i=P_{i,0}\lor P_{i,1},\qquad D=T_d,\\[0pt]
C&=\bigvee_i (x_{i,0}\land x_{i,1}),\qquad
G=\bigvee_{uv\text{ edge}}\bigvee_{b=0}^1(x_{u,b}\land x_{v,1-b}),\\[0pt]
f&=D\land(C\lor\neg G).
\end{aligned}
```

Throughout, count every binary AND and OR and every unary NOT, with free constants, wires and fan-out. The producer, collision test and guard cost $`3d,2d-1,4e-1`$ binary gates respectively, keeping the initial ANDs with one. With the last two binary gates the full source costs $`5d+4e`$ binary gates and one NOT. Changing the order changes only the producer. A proof of $D$ chooses one arm at each OR and both children at each AND. The proofs are in bijection with words of $d$ bits. A proof is enabled if its chosen ports are present.

Consider the [shared-wire test](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#two-kinds-of-table) with the positive producer $D$ after folding the one cofactor. Use one language of proofs and let $J$ indicate that some accepted proof is enabled. The zero cofactor is $`D\land C`$. On an input with exactly one port per position, precisely one proof is enabled and the zero cofactor vanishes. Thus any sound language covering the pivotal positives must take **exactly** the block-constant words. This also holds under the copying rule below. Both constant substitutions fail, by an agreeing word and a word differing on an edge.

On the whole cube we have

```math
J=\bigwedge_{B\text{ block}}\left(
  \bigwedge_{i\in B} x_{i,0}\ \lor\ \bigwedge_{i\in B} x_{i,1}
\right),\qquad
f=(D\land C)\lor J.
```

Indeed $J$ implies occupancy $D$. With occupancy and a collision the answer is one. With occupancy and no collision the word is unique and avoids the guard precisely when constant on each path. This proves monotonicity with no promise. Each block of size $s$ costs $`2s-1`$ gates in $J$, so $J$ costs $`2d-1`$. Computing occupancy directly by a product of two-port ORs costs $`2d-1`$. The entire positive output costs at most $`6d-1`$. All $`2d`$ inputs matter by deleting one chosen port of a constant word. The ancestor graph of any binary positive implementation therefore needs at least $`2d-1`$ gates by connectivity.

## Which data can be relabelled?

At a gate use a matrix with proofs as rows and full one-hole proof contexts as columns. Its entry is acceptance of the completed proof. At an *unfolded occurrence* keep just the paths through that occurrence, including every proof of every off-path sibling. At a *physical gate* pool all its occurrences using the **same row names**. A prime row is a distinct nonempty row that is no union of strictly smaller rows, and dually for columns. Row tables activate prime rows whose union is the union of enabled rows. Column tables compute for each prime column whether an enabled proof meets it. These auxiliary bits must be correct on all inputs.

After position $i$ let $`r_i`$ count blocks finished in the prefix and $`k_i`$ count blocks meeting both sides. A column at $`T_i`$ specifies a suffix. It is zero on an internally inconsistent suffix. Otherwise it accepts precisely the internally consistent prefixes with matching values on the $`k_i`$ crossing blocks. Every crossing assignment occurs on each side, by extending blocks constantly. Up to repetitions and zero lines, the matrix is the identity of order

```math
s_i=2^{k_i}. \qquad (1)
```

Hence both prime counts and the minimum number of all-one rectangles covering the ones are $`s_i`$. A rectangle containing two different diagonal representatives would hit a zero. This is the standard distinguishable-pairs argument of [Glaister and Shallit, Theorem 1 and Example 2](https://cs.uwaterloo.ca/~shallit/Papers/nfa.pdf#page=2). The state count itself is classical.

At a single occurrence of $`T_i`$ or $`P_{i,b}`$ there is only one suffix context because the siblings along the path are literals. At a literal there is just one row. Thus every separate table has width at most one and the all-row rule works on the unfolded tree. More precisely, the following data give the **entire multiset** of occurrence matrices at each gate, up to independent row and column permutations within occurrences and permutation of occurrences at that gate. A live occurrence has at least one one. The nonspecified entries are zero.

| Gate | Occurrences | Matrix dimensions | Live occurrences | Ones per live occurrence |
|---|---|---|---|---|
| $`T_i`$ | $`2^{d-i}`$ | $`2^i\times1`$ | $`2^{r-r_i}`$ | $`2^{r_i}`$ |
| $`P_{i,b}`$ | $`2^{d-i}`$ | $`2^{i-1}\times1`$ | $`2^{r-r_{i-1}-1}`$ | $`2^{r_{i-1}}`$ |
| $`x_{i,b}`$ | $`2^{d-i}`$ | $`1\times2^{i-1}`$ | $`2^{r-r_{i-1}-1}`$ | $`2^{r_{i-1}}`$ |

For the first row assign every block touching the suffix, then the remaining blocks. For each other row include position $i$ in the suffix and fix its block to $b$. The literal sees the prefix as its sibling. This also accounts for the constant $`T_0`$ by the first row.

**Matched orders.** Use a long block $`H_1,\ldots,H_{m+1}`$ and pairs $`A_j,B_j`$ for $`1\le j\le m`$, with $`m\ge2`$. Thus $`d=3m+1`$. Compare

```math
\begin{aligned}
& H_1,\ldots,H_m,\ (A_1,B_1),\ldots,(A_m,B_m),\ H_{m+1},\\[0pt]
& A_1,\ldots,A_m,\ (H_1,B_1),\ldots,(H_m,B_m),\ H_{m+1}.
\end{aligned}
```

Match positions in the producer, forgetting the names of the ports. The last occurrences of blocks are at exactly the same positions, so all entries in the table above match. Even local relabellings are unnecessary for the number of live occurrences. In the first order at most two blocks cross anywhere. In the second, immediately after $`H_1`$, all $`m+1`$ cross. One common permutation of prefix proofs across the uses at this cut cannot identify the two matrices, since it preserves the number of disjoint nonzero row types. This comparison forgets which suffix and prefix gave each occurrence its entries. It does **not** equate the pooled physical matrices or the attachments to the guard.

## Exact copying rule and total charge

Start with one copy of $`T_d`$. Each copy of $`T_i`$ retains both tagged ANDs, each wired to **one fixed copy** of $`T_{i-1}`$. The two choices may differ. Wires may converge freely. Leave the input ports shared. Each word still has exactly one proof by following its suffix choices from the output. A copy receives the suffixes whose paths reach it. Give every gate a width cap $w$ on its prime table. Let $`c_i`$ count copies of $`T_i`$, including their two ANDs as part of the same unit for $`i\ge1`$.

For every positive integer cap, $`c_i w\ge s_i`$. In fact a copy needs exactly the number of distinct crossing assignments among its consistent suffixes, by the restricted identity matrix. Across copies every assignment must occur. For $`w=2^h`$, $`h\ge0`$, **all the lower bounds rounded up are attainable at once**.

```math
c_i=2^{\max(0,k_i-h)}=\left\lceil s_i/w\right\rceil. \qquad (2)
```

Proceed from right to left. At cut $i$ keep a set $`F_i`$ of $`\min(k_i,h)`$ free crossing blocks. Start empty at $d$. When moving left, retain every still crossing member and fill to the new size from other crossing blocks. Use one copy per assignment on the crossing blocks outside $`F_i`$. Each copy contains at most $w$ possible full assignments. To wire arm $b$, every previously crossing block still required as fixed at the next cut was already fixed here. Any newly crossing block is the block of position $i$ and has value $b$. Thus the arm determines a single predecessor copy. If $b$ contradicts an already fixed value, the augmented suffix is inconsistent and can go anywhere. Inconsistency persists on every extension. Every consistent suffix reaches its specified copy by induction. A tagged AND has at most the width of its parent, since fixing $b$ only restricts the prefix rows. This proves (2). For other caps rounding the cap down to a power of two costs at most twice the separate copy lower bound at each cut.

For the simultaneous construction compile one bit per crossing assignment at each cut. It indicates an enabled, internally consistent prefix with these boundary values. Start with one. For each assignment, try the bit $b$ it requires at position $i$, or both values if the block ends here. The preceding assignment is obtained by keeping common blocks and using $b$ on the block of $i$ if needed. AND its bit with the port, then OR the at most two contributions. This is exact by splitting the prefix at its last position. These are also precisely the required tagged AND replies, with constant zero for impossible combinations. The wiring above routes every needed predecessor. No consistency oracle or input-dependent routing is used.

The copied producer syntax costs $`3\sum_{i=1}^d c_i`$ binary gates if explicitly retained. The compiled table replies cost at most $`3\sum_{i=1}^d s_i`$ gates including all the auxiliary products. Even keeping a separate occupancy circuit, collision test and final two gates costs only another $`4d`$. The guard was charged in the source and is discarded on removal of its NOT. All bounds count one output on the entire cube. No free menu of outputs is assumed.

Conversely, even with sharing among copies there must be at least $`\sum_{i=2}^d s_i`$ distinct noninput signals for the prescribed prime tables. For each assignment choose a consistent suffix with that value. At its copy the queried bit is forced in either representation by disjointness. A constant-on-blocks prefix with that value distinguishes it from all other assignments at that cut. Its minimum true weight is $i$, distinguishing different cuts and excluding free inputs and constants. This lower bound concerns actual prime replies, not general encodings with arbitrary decoders.

Consequently for these producers polynomial total table cost is equivalent to $`\max_i k_i=O(\log d)`$. For the two orders the costs are linear and at least $`2^{m+1}`$ respectively. Copying cannot make the latter polynomial even when each individual use looks trivial. The displayed factorization of $J$ bypasses the prescribed replies entirely.

## Comparison and limits

* [Carme et al., Definition 2 and Theorem 2](https://arxiv.org/pdf/cs/0609015v1#page=7) give the prime bottom-up residual construction. [Wegener, Chapter 3](https://epubs.siam.org/doi/10.1137/1.9780898719789) covers ordering effects for decision diagrams. The matching of all separate occurrence data, simultaneous copy allocation and charged one-NOT realization are the points tested here. Priority remains open.
* [The earlier distributed queries](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/family.md#a-sharp-count-when-copying-is-allowed) split uses of one subcircuit under a row cap. Here a copy fixes its predecessors recursively, and the obstruction holds for both prime directions. [The sharp repair example](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/price.md) pays for an expensive guard. Here the guard remains linear.
* [The two-read control](https://github.com/amcnamara/research-complexity/blob/7710d3e45e8eecee16f9a6a161c39abf3d8958f8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-proof/twice.md) and [the reversed guard](https://github.com/amcnamara/research-complexity/blob/213940d1776a6e1738a74ac1a8507d579778a674/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-090558-guard.md) warn that other languages or producers can change the certificate price. Here the legal language is forced on the displayed producer. No such restriction on redesign follows from ordinary polynomial size.


## Replay

Run `python3 -B blocks.py` here. [The check](blocks.py) pins the [physical compiler](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/compiler.py) by digest. It constructs and compiles the actual pointers for all nonsingleton partitions (at least one edge) in canonical label order through five positions and both seven-position orders. Over 72 instances and 88,848 full inputs, 426 compilations with rows or columns checked the widths, copy counts and enabled answers. Separate enumeration matched the occurrence profiles at $`m=2,3,4`$, with maximum physical widths four versus eight, sixteen and thirty-two. These are finite tests. The general claims above are hand arguments.
