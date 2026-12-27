# Which outputs must coexist after circuit redesign?

MERGE · [sources and two implementations](decision.md) · [common family, equations (1)–(4)](common.md). In the same exact decision model put $`s=n^2`$, $`N=2^n`$, $`L=s\log_2 s`$ and $`\Delta=s\log_2\log_2 s`$. Let $`H_0=\log_2|F|\ge L-O(\Delta)`$ for the common family. All assertions about the full target here are hand deductions from the stated candidate.

**Consequence.** On the same family of yes tables, every sufficiently large child must convey the full index in $F$ through its outgoing signals. A pair of different indices has no accepting completion. A parent can defer almost all the work by passing signals forward. For a separator of the undirected circuit graph, an ordinary gate can transmit at most one ternary digit in the protocol below. This last step fails at the root of an explicit small-oracle circuit. [A linear-size comparison](limit.md) explains the limit of these conclusions.

## All bypasses included

Prune gates unused by the output. The support used here is syntactic, the set of raw input vertices reaching a signal by directed paths, including the trivial path for an input. Every signal has one source vertex even at high fan-out. Treat empty-support signals as public constants without subtracting their actual charge.

For a set of positions $P$, let $`B_P`$ be the distinct signals with nonempty support contained in $P$ that feed a gate whose support escapes $P$, also including the final output if its nonempty support is contained in $P$. Put $`m_P=|B_P|`$. These signals can be evaluated from $P$ alone, and together with all other input bits they determine the decision by topological evaluation. Thus they separate inputs with different sets of accepting completions. This is the minimal semantic condition on any sufficient deterministic summary from that side. The equivalence classes themselves suffice with an arbitrary decoder.

Fix a binary coordinate tree, with root the set of all positions. The following statements hold simultaneously for **every** such tree.

1. For a proper node $P$ with at least $L$ positions, the vector $`B_P`$ is injective on the restrictions of $F$, so $`m_P\ge H_0`$. This follows by completing with the complement of one of the two words in [equation (1)](common.md). A different index must reject.
2. At a node $P$ with children $A,B$ of size at least $L$, feed their local restrictions from any two words in $F$. All pairs can occur because their domains are disjoint. The resulting $`B_P`$ for different indices can **never** equal its value on any extendible labeling of $P$. Otherwise use an accepting completion for that labeling, contradicting (1). For a proper parent, the equal-index outputs must also be distinct from one another. The root is allowed to identify all equal-index pairs.
3. In particular, on the child codewords there exists an exact equality decoder of $`B_P`$. Membership in the set of extendible outputs works. This decoder need not be small. Ignoring the child labels and retaining only their live flags fails on every off-diagonal pair.

These statements quantify over cuts of one physical DAG. They specify neither a least witness nor a requirement that separate node modules appear in the DAG.

## A charge that counts a gate once

For this fixed tree let $`G_P`$ be the gates supported inside $P$ that touch both $A$ and $B$. Each gate with two or more input ancestors lies in exactly one such set, at their least common ancestor. Write $`r_g`$ for the number of distinct nonempty-support predecessors of gate $g$. Then
```math
\sum_{g\in G_P}(r_g-1)
\ \ge\ m_A+m_B-m_P
\ \ge\ 2H_0-m_P . \qquad (5)
```
Only the last inequality needs the size hypothesis on both children. For the first, take the disjoint union of $`B_A,B_B,G_P`$ as signal sources. A source outside $`B_P`$ must feed a gate in $`G_P`$. For a child source follow its edge escaping the child. For a gate in $`G_P`$ follow a use toward the output. In each case the edge cannot leave $P$, and the destination touches both children. Distinct sources use distinct predecessor slots. Counting the sources gives (5).

In the ordinary basis the left side is at most the number of binary gates in $`G_P`$. At the root $`m_P=1`$, so at least $`2H_0-1`$ distinct gates with support meeting both halves are required, even with arbitrary sharing and depth. In the oracle model one root gate of arity at least $`2H_0`$ can pay this entire bill. In general the [two oracle constructions](decision.md) both give exactly one Boolean root query. The compact two-child test can read two projection codes of width $`L+O(s)`$ plus a header. Its data arity is optimal to leading order at an isolated root with no other access to the children.

**Why the tree cannot be charged twice.** The sets $`G_P`$ are disjoint for a fixed tree. Summing $`(2H_0-m_P)_+`$ over large-child nodes of that tree gives at most $`N-1`$. Indeed, let $a$ be the least power of two at least $L$. There are $`N/a-1`$ such nodes. Each proper term is at most $`H_0`$, the root at most $`2H_0-1`$, and $`H_0\le a`$ by injection into a block of size $a$. This ceiling concerns the consequence using $`H_0`$. It does not bound actual gate count.

Reverse the coordinate order in the [grouped construction](decision.md#smaller-oracle-interface). Relative to the original order, every bottom block varies the original first coordinate. Wire every raw block bit to each query in its block. Every oracle gate now touches both original halves, and every proper original subtree forwards its raw bits. All nonroot $`G_P`$ are empty for that original tree. The same phenomenon occurs in an ordinary circuit by writing a disjunction of exact word tests for $Y$, pairing literals across the original halves first in each conjunction. With shared literal negations this costs at most $`N+|Y|(N-1)+|Y|-1`$ gates. This last example tests necessity only. Summing the root charges for different orders would count some physical gates repeatedly.

## Arbitrary cuts and a common input law

A deterministic protocol on $P$ and its complement $Q$ has a transcript $T$. Assume the accepting pairs with each given trace form a rectangle, with the accepting rectangles disjoint and covering $Y$. This holds for ordinary communication followed by a private output at either side. Let $X$ follow the single law in [equation (4)](common.md), supported on $Y$. Conditional on $T$, independently resample its two input sides from their conditional marginals. This stays in the accepting rectangle and preserves the transcript. The entropy of the resampled word is therefore
```math
H(T)+H(X_P\mid T)+H(X_Q\mid T)\le K=\log_2|Y|.
```
Consequently, for $`N\ge2L`$,
```math
H(T)\ge H(X_P)+H(X_Q)-K
\ge\min\{|P|,|Q|,L\}-O(\Delta). \qquad (6)
```
In particular for **any two** deterministic transcripts $`T,T'`$ of exact protocols on cuts with both sides of size at least $L$, evaluated on the same $X$,
```math
I(T;T')\ge H(T)+H(T')-K\ge L-O(\Delta).
```
The first inequality uses determinism on one accepted input. This includes the two sides' separate one-way summaries and interactive simulations on unrelated partitions. For example place each vertex on one side of a circuit partition. Send each distinct source value once, when first needed across the cut, in fixed topological order. This gives (6) even with arbitrary internal oracles. Raw inputs sent are information, and need not be paid gates. The joint bound does not require a common witness on every partition, which would contradict the [three-table test](common.md#a-simultaneous-choice-for-coordinate-trees).

## The first gate inequality that fails for oracles

Use the **undirected wire graph** with a single vertex per input or physical gate. Let $Z$ be a vertex separator. Split the other vertices into two parts with no intervening edge. Inputs in $Z$ can be assigned to either side. Suppose each side has at least $L$ input bits. Process $Z$ in topological order, broadcasting enough to determine each of its values. The two sides may locally evaluate their own gates as soon as all predecessors are available.

* A separator input or a gate with all private predecessors on one side needs at most one bit. Already broadcast bits are public. Count these vertices by $u$.
* For a mixed AND, the left side reports whether its input is zero. If so, stop. Otherwise the right side reports its input. For OR, stop on a left one. There are at most three outcomes, each restricting the two sides independently given the previous transcript. Count these gates by $v$.
* At a mixed oracle $g$, send the smaller list of distinct private predecessor signals to the other side, then return the answer. If the list sizes are $`a_g,b_g`$, at most $`1+\min(a_g,b_g)`$ bits suffice. Write $J$ for these gates.

The final answer is public or local to one side. [Splice.lean](Splice.lean) checks the rectangle property with adaptive queries and a private final output. A sequence of plain bits implements the oracle exchanges. Counting possible transcripts, (6) gives
```math
u+v\log_2 3+\sum_{g\in J}(1+\min(a_g,b_g))\ge L-O(\Delta). \qquad (7)
```
Every separator vertex appears at most once, regardless of fan-out. Hence every such ordinary separator needs at least $`(L-O(\Delta))/\log_2 3`$ vertices. In either binary oracle tree deleting the single root oracle and at most two shared constant sources separates the raw halves. No bound of three outcomes per deleted gate holds there. This refutes extending the **separator inequality**, without asserting low treewidth everywhere in that oracle graph.

**Sharp local control.** A mixed AND cannot generally be replaced by one bit of transcript capacity per separator vertex, even to leading order. Use words of $m$ trits, fixing the number $k$ of ones to maximize $`\binom mk 2^{m-k}\ge3^m/(m+1)`$. Each side checks its own encoding and count. For each position the separator computes one AND of “left trit differs from one” and “right trit differs from two”. Both sides require the vector of returned bits to be the indicator of their own zero trits. One final separator AND joins the private decisions. The zero sets must match. On remaining positions a right one implies a left one, so the two equal counts force equality. Equal valid words pass. The graph is separated by these $`m+1`$ gates, but a rectangle of accepting words contains just one diagonal pair. Thus the leading coefficient $`\log_2 3`$ in (7) cannot be reduced for general Boolean functions by this separator argument. [checks.py](checks.py) tests 65,188 valid pairs through six trits. This is a control on the simulation, with no claim that MCSP itself attains that constant.
