# A sharp pointer tradeoff on the three-block formula

Keep the [three-block formula](../ge-synth-simultaneous/product.md#one-formula) at `0678f4e969e162e882d25e0ae2932376702c2740` unchanged. It is the conjunction of the shrinking count links, one optional matching link and an interval pyramid. Replace every raw variable by the XOR of its own pair of Boolean variables. For every raw forbidden pattern include the clauses forbidding **all** its complete pair preimages. Thus all assignments are allowed. A legal answer is any one violated clause index from any of the blocks, including its specific pair pattern. There are $`N=\Theta(n^3)`$ variables, $`M=\Theta(n^3)`$ clauses and width at most eight.

## Claim and dependence

Use either End-of-Line or End-of-Potential-Line with [these exact rules](replay.md#conventions). Allow one tree of depth at most $d$ for **each bit** of each pointer. Allow one decoder of depth at most $g$ per possible output. Let $m$ count all sites, including unused ones. For integers $`d\ge1`$ and $`0\le g\le d`$, in each model the minimum satisfies
```math
1+\min\log_2 m=\Theta\left(1+\frac nd+\log^+\frac{n}{g+1}\right),
\qquad \log^+ z=\max(0,\log_2 z). \qquad (2)
```

In particular with unrestricted size and depth charged together, the optimum is $`\Theta(\sqrt n) = \Theta(N^{1/6})`$ for separate bits and $`\Theta(n) = \Theta(N^{1/3})`$ for whole pointers. These optima hold even if one requires the set of decoded answers to equal the full set of violated clause indices on each assignment. Equation (2) uses the ordinary condition that every legal endpoint must decode correctly. For constant decoders the last term in (2) is $`\log_2 n`$. When $g=d$ it is absorbed by the other terms.

The lower bound takes as a premise [inequality (1) on the three blocks](../ge-synth-simultaneous/product.md) in the [prior return](../../results/ge-synth-simultaneous.json) at `fe1ac792120cd31228ec90b12f009c594b36cc33`. Only the consequence for integer weights is needed. Every signed sum of violation refinements equal to one on the entire cube has unary mass $`2^{\Omega(n)}`$ when coefficients are integers. Here a refinement fixes a violation and any number of additional bits, and mass is the sum of absolute coefficients. The upper bounds below are independent of that premise.

## Two lower bounds

First use [the charge calculation (7)](../ge-synth-simultaneous/pointers.md#direct-lower-bound-in-both-models) at `5b51ce16f677e9a161030ff6f415a34bef327772`. Give each vertex its root indicator plus incoming minus outgoing **mutual** edges. The sum is one, and nonzero charges are signed units on valid answers. In the grid give the last row no outgoing edges in this count. Any last-row site with an incoming edge is valid whether its flag is set or clear. Four whole pointer reads suffice to evaluate a charge, including both reciprocal checks. Run one decoder for each nonzero charge. Its leaves force violations because all completions of each path give the same valid answer. Summing the signed path indicators gives a unary identity. Thus for depth $D$ per whole pointer,
```math
\log_2 m + 4D+g \ge c n,\qquad
D\le d\lceil\log_2(m+1)\rceil\ \text{for separate bits}. \qquad (3)
```
Here and below $c$ is some positive absolute constant for large $n$. With $`g\le d`$, this yields $`1+\log_2 m=\Omega(n/d)`$. Whole pointers charged directly give the linear lower bound for log size plus depth.

Second, run the $m$ decoders in order without inspecting any pointers. Check each proposed index by querying its at most eight bits, stopping at a violation. A legal output exists by the same charge sum. Decoders on invalid outputs may say anything within budget. There is a correct answer by the end. The resulting tree partitions the cube into at most $`2^{m(g+8)}`$ leaves refining violations, with unit positive weights. Thus
```math
m(g+8)\ge c n. \qquad (4)
```
These estimates together with the additive one give the lower bound in (2). Counting a decoder once per output, producing a complete answer, matters to both arguments.

## The upper bound uses one block

A vertex $`(u,i)`$ on row $u$ represents $`[i,i+u-1]\subseteq[n]`$. Its predecessors are $`(u-1,i)`$ and $`(u-1,i+1)`$ when $`u\gt1`$. All predecessors true force the vertex true, so row one is required true. The apex $`(n,1)`$ is required false. Each value is the parity of two actual input bits. The other two blocks can have arbitrary failures. We always find a violation within this pyramid.

One simple tree reads the apex pair. If true, output its violated negative unit with the observed pair. Otherwise follow false vertices down, reading both predecessor pairs each time. Stop at the first false vertex with all predecessors true, including the case of a singleton. Report the exact lifted implication, using the pairs just seen. At most $4n$ bit reads suffice. This gives the linear upper with whole pointers by using a fixed source and sink and this sink decoder. It also handles $d=1$ in (2) by making each read a separate question and encoding the final answer in the history.

For $`d\ge2`$ set
```math
a=\min(n,\lfloor d/2\rfloor),\qquad b=\min(a,\max(1,\lfloor g/6\rfloor)).
```
One Boolean question can test for a false vertex anywhere in a specified interval of up to $a$ consecutive positions on one row. This costs at most $2a$ actual bit reads. The question returns just one bit, without the location or the observed pairs.

Start by testing the apex. If it is true, only its pair remains to be reported. If it is false, keep row numbers $`0\le l\lt u\le n`$, their gap $h=u-l$ and a consecutive upper interval $I=[L,R]$ with the following properties.

* The interval $I$ on row $u$ has length at most $a$ and contains a false vertex.
* Every position of $`[L,R+h]`$ on row $l$ is true.

Initially $u=n$, $l=0$ and $I=[1,1]$, with row zero a virtual all-true row of length $n+1$. All positions in the second condition exist because $`R\le n-u+1`$.

While $`h\gt b`$, take $`s=\lfloor(u+l)/2\rfloor`$ and consider the interval
```math
J=[L,R+u-s]\quad\text{on row }s .
```
Partition $J$ consecutively into batches of at most $a$ positions, filling each except possibly the last. Ask for the existence of a false vertex in each batch until the first yes or the end.

* If all replies are no, set $l=s$. This row is true throughout exactly the needed interval.
* Otherwise set $u=s$ and replace $I$ by the first batch with a yes. Extending that batch to the right by $s-l$ remains inside the old true interval, since $`(R+u-s)+(s-l)=R+h`$.

The new gap is at most $`\lceil h/2\rceil`$. This procedure needs neither monotonicity of values in the pyramid nor knowledge of a particular false site in a positive batch. Once $`h\le b`$, repeatedly test the left half of $I$, keeping it on yes and the other half on no, until $`|I|\le b`$. Each test, including a half of odd length rounded up, fits one question. All positions to be tested depend only on earlier yes-or-no answers.

**Final decoder.** If $`g\ge6`$, scan the remaining upper interval for one false vertex, then use the earlier downward walk. Its predecessors stay in the cone leading to the true bottom interval. The search ends within $h$ steps. The decoder costs at most $`2b+4h\le6b\le g`$ bit reads. At a true apex it needs only two. Even on a wrong proposed history stop at the budget or the lower boundary and use a fixed default on failure. If $`g\lt6`$, then $b=1$. The singleton upper position and its immediate predecessors determine the rule to report, or the true apex requires its own unit. Use at most six additional single-bit questions to recover their **actual** pairs and give the terminal name a constant decoder. Complete any inconsistent names by an arbitrary fixed answer. There is no free read of a pair from a previous call.

**Accounting.** Put $`r=\lceil\log_2(n/b)\rceil`$. There are at most $r$ row cuts. At step $i$ starting from zero the gap is at most $`\lceil n/2^i\rceil`$, so the sum of gaps is at most $2n+r$. Each cut costs at most $2+h/a$ questions since the length of $J$ is at most $a+h$. Including apex, final narrowing and any extra bit queries, a safe bound is
```math
k\le 8+3r+2\lceil n/a\rceil+\lceil\log_2(a/b)\rceil
= O\left(1+\frac nd+\log^+\frac{n}{g+1}\right). \qquad (5)
```
In fact $`a\ge\min(n,d)/3`$ and $`b\ge\min(n,g+1)/12`$. The combinatorial size bounds hold even on impossible answer strings. Pad early exits. Apply [the mutual-edge construction](replay.md#construction) to these questions. Every bit can recompute its own earlier response on a prefix fixed by the node name. In particular, none has to recompute a whole row, or even find a flagged batch, by itself. This proves (2).

At $`d=\lceil\sqrt n\rceil`$ even $g=0$ gives log size $`O(\sqrt n)`$. For full image equality in either convention, [add a pair per clause](replay.md#construction) with depth at most eight and log overhead $`O(\log n)`$. These pairs include every failure on the two unused blocks. This does not affect the optimal orders. The product in (3) also shows why neither the exponent nor the linear charge for resolving an entire pointer can in general be dropped.

## Checking the new local failures

There is also an application to [UNARY's three-literal four-occurrence version](../ge-unary-three/simultaneous.md) at `d4337517778b933262517898188bfa71777b55a6`. The assignment and answer alphabet change in that construction. Use **its own** clause search on all of its inputs throughout this corollary. Its separate candidate lower bound on integer mass implies (3) and (4) with the new width three. For the upper, the following local conversion suffices even on assignments where copies disagree.

For each original pair coordinate use its initial relay as the representative input bit. Run the pyramid protocol on those representatives. Once it gives a violated lifted word, inspect just the [copy networks](../ge-unary-three/four.md#relays-and-exactly-three-literals) of the at most six coordinates in that word. Each has at most 336 occurrence leaves and that many directed triangles, with three implications and five private bits per implication. Check the padded implications and their forcing clauses. If any is false, report it. Otherwise every triangle forces equality, so every used leaf has the representative value.

It remains to inspect the [split for the reported word](../ge-unary-three/split.md#a-split-and-its-upper-bound-on-arbitrary-assignments). Every position agrees with the forbidden word. For a padded pair one of the two clauses fails. For a longer word the sequence from one to zero must have a descent. Its split clause fails there, regardless of other rises and descents. The additional positive clauses enforcing exact occurrences can be ignored. Thus all possible errors introduced by relying on a representative have a local answer within this check.

For instance $`C=2^{16}`$ extra input bits suffice since $`6(1+2\cdot336+15\cdot336)+4\lt C`$. For $`g\ge2C`$ reserve $C$ decoder queries and use (2) with $g-C$. For $`g\lt2C`$ use the fixed final answer variant and at most $C$ additional Boolean questions along each path, one per read of this local check. In this range replacing $g$ by zero changes the logarithmic term by at most an absolute constant. The whole-pointer upper likewise spends only an additional constant. Hence the same frontier follows with UNARY's premise. Full image equality at the optima again follows by adding a pair per final clause. This argument uses the bounded size of the copy networks. It gives no guarantee for an arbitrary equisatisfiable encoding.

## Test scope

Run `python3 -B pyramid.py` in this directory. [The script](pyramid.py) passes only one bit per question, counts accesses separately, and verifies each actual forbidden tuple. It covers all pair assignments through height three, a seeded lift of every raw assignment at height four, and uniform, thin-path, threshold and seeded cases through height 257. Across the depth choices this gives 106,408 runs. It tests the original pyramid protocol and (5) on realized histories. The conversion to the regular formula, all-input bounds and prior mass premises are outside that test. [The separate site tests and Lean statements](replay.md#verification) concern the graph construction.
