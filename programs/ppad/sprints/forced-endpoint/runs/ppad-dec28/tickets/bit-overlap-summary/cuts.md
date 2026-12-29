# Repeated parents can require almost the entire address table

**Candidate for [sharing](../../../../../../OBLIGATIONS.md).** Consider $r=2n$ slots. Each later slot uses one privately addressed earlier digit and a constant-size local rule. The signed alphabet has constant size. Every legal prefix has one more positive than negative continuation digit. There are explicit locality-two prints of width $m=\Theta(n)$ and full length $N=\Theta(n\log n)$ for which **a linear number of shared bits in the width is insufficient** for the [fixed bank](../bit-paired-agreement/bank.md), even with unrestricted rematching.

A precomputation on the entire verifier passes $b$ bits, common to every evaluation, to the two proposal maps. Each map gets a tagged name and at most $h$ adaptive old-role queries, with no other access to the print. A role returns sink, source other than the distinguished one, or neither, on any name. Give the distinguished name away. Allow arbitrary computation and one common independent random seed. Success means at most $R$ unmatched names, **each** projecting to a genuine original answer. On failure there are no guarantees. Take $1\le R\le C\log_2(m+1)$.

With logarithms to base two, put $H=h+1$. For this family, for any polynomially bounded $h$, the minimum message lengths to within an additive $O(n)$ are

```math
\begin{aligned}
b_{\rm perm} &= n\max\{0,\log(n/H)\}+O(n),\\[0pt]
b_{\rm repeat} &= n\log\big(n/\log(h+2)\big)+O(n).
\end{aligned}
\qquad (1)
```

The first line restricts the parent table to permutations. The second allows every function. Both lower bounds hold already for fixed positive success on a specified input law. Both [upper bounds](production.md) are exact and leave one valid survivor. For constant $h$ the bounds are $n\log n-O(n)$ shared bits, attained up to the stated error. With $h=n$ the permutation case takes no address message while arbitrary repetitions still require $n\log n-n\log\log n-O(n)$ bits. A constant number of colour bits may be supplied separately.

## The words and one observable

Use positive symbols $P_0,P_1,P_2,P_3$ and negative symbols $N_0,N_1,N_2$. Write

```math
D_0=\{P_0,P_1,N_0\},\qquad D_1=\{P_2,P_3,N_1\}.
```

These two allowed sets are disjoint. At each of the first $n$ positions use $D_0$. Let $X\subseteq[n]$ consist of the positions with negative digit. For $j\in[n]$ let the private parent of slot $n+j$ be $f(j)\in[n]$. The slot uses $D_1$ if $f(j)\in X$, otherwise $D_0$. The sign of a word is the product of its digit signs. Each set has signed sum one, so downward induction gives signed sum one over all completions of every legal prefix, counting suffix signs only. Each prefix of length $i$ has $3^{2n-i}$ completions. Both choices of the forced colour are available.

By [the explicit construction](print.md) the old answers are exactly the canonical encodings of these words, sinks for positive words and sources for negative ones. For fixed colour the encoding of a valid word is independent of $f$. There is one such encoding per word. A role query can check syntax, canonicality, first-half validity and membership of each later digit in the union of the two allowed sets without seeing $f$. If these pass, let $Y$ name the later positions using $D_1$. The only remaining test is

```math
f^{-1}(X)=Y.
\qquad (2)
```

The sign is already known. Conversely any such equality can be queried by taking representative digits. In particular even a query on an incorrectly encoded vertex reveals nothing else. The proof allows arbitrary adaptive tests (2).

For every original $m$-bit name $w$, retain the old graph and add the edge $a_w\to b_w$. All three names project to $w$. A proposal can be disabled. Match opposite roles exactly on reciprocal proposals, excluding the distinguished source. All bank roles are fixed. To decide whether a specified name is unmatched takes at most

```math
Q=2h+2
```

tests (2), including both directions and the two role checks. Internal computation can be arbitrarily shared. Totalize the proposals on artificial replies, truncating after the allowed number of queries per evaluation. This cannot remove a success on the true inputs. The argument even allows free access to a single known positive answer, the all-$`P_0`$ word.

## Restricting only frequent answers

Use tables whose values lie among $q\le n$ active parent positions, with the other $n-q$ positions unused. At first take any nonempty set of tables with a single common message and fixed seed on which the system succeeds. Each active position is used at most $D$ times by a table. Equip the set with uniform probability after each restriction.

Initially all active positions are in one cell. The unused positions each form a singleton. Each later slot has a known cell containing its parent. Preserve this invariant. If $X$ is a union of cells, (2) is determined by this information. Otherwise, if there is **any** choice of $X,Y$ with $X$ splitting some cell and (2) having conditional probability at least $1/(2Q)$, restrict to the tables answering yes. Split each cell by $X$, discarding empty parts. The known cell for slot $n+j$ is refined by whether $j\in Y$.

Each restriction retains at least a fraction $1/(2Q)$ and strictly increases the number of active cells. Thus there are at most $q-1$ restrictions. At termination, every query either is determined by a union of cells or has yes probability less than $1/(2Q)$. This is simultaneous for all potential tests, independent of the size of the proposal system. In particular a cell may contain many parents that actually have different children.

## A role table with too much signed mass

Use the following artificial role table with that same message. For any union of cells use the determined answer to (2). For every other $X$ return no. The old roles are exactly the words constant in **parent sign** on every cell, with the actual corresponding choice of child sets. This table need not come from a legal print. The bank roles and the direction tests of reciprocity still make sense. A cell of size $k$ contributes $2^k$ from its all-positive sign pattern, since there are two positive choices independently, and $(-1)^k$ from its all-negative pattern. For every such prefix assignment the suffix sign sum is one. Thus the excess of positive names over negative names on this table, after adding the balanced bank, is

```math
M=\prod_{\text{cells }C}\big(2^{|C|}+(-1)^{|C|}\big).
\qquad (3)
```

Each singleton contributes one. Each reciprocal pair removes one name of each sign. Even with arbitrary cross-cell matches, arbitrary links to bank names and arbitrary failures on the artificial input, at least $M$ distinct names are unmatched there.

Fix any one of these names and run its unmatched test on the artificial replies. The resulting list of at most $Q$ probes is fixed. On a uniform remaining table, only a no on a split cell can change. By the union bound the whole transcript replays with probability at least $1/2$. This includes the queried roles and both proposals. Consequently the **expected** number of unmatched names on the actual remaining tables is at least $M/2$. There is no requirement that all the tests replay together. Since each of those inputs succeeds,

```math
M\le 2R.
\qquad (4)
```

Here the proof only used the cap. It still works if invalid projections are tolerated, and even if every prescribed partner is discarded. Requiring genuine projections in the upper construction will be essential for the intended task.

## Counting the remaining tables

Let $L=\lceil\log_{3/2}(2R)\rceil$. For $k\ge2$ the cell factor in (3) is at least $(3/2)^k$. Indeed $2^k-1\ge(3/4)2^k$ for $k\ge2$. Thus at most $L$ active parent positions in total are in nonsingleton cells. Each child assigned to a singleton has its parent specified. The remaining ambiguous child indices are fixed by their known cells and number at most $DL$. Each has at most $L$ choices. For permutations there are at most $L!$ possible tables left. In general $L^{DL}$ suffices.

It follows that **before** the restrictions, at most

```math
(2Q)^{q-1} L^{DL}
\qquad (5)
```

successful tables can have had this message. On any fixed finite input class $\mathcal F$ satisfying the degree and active-position bounds, success on a uniform table is at most $2^b$ times (5) divided by $`|\mathcal F|`$. This is uniform in the deterministic system, so it holds also after averaging over independent seeds, even with different query schedules, messages and circuits for every seed.

For a uniform permutation use $q=n,D=1$, $`|\mathcal F|=n!`$. The integral of $\log x$ from $1$ to $n$ bounds $\log(n!)$ below by $n\log n-O(n)$. Since $L=O(1+\log\log n)$ and $2Q=4H$, this gives the first lower bound in (1), including the nonnegative truncation.

For repetitions take $d=\lceil\log(h+2)\rceil$ and $q=\lceil n/d\rceil$. Prescribe positive degrees adding to $n$, each at most $D=d$, using $d$ except for the final remainder. Use the uniform law on all functions with those degrees. If the degrees are $d_i$, then

```math
|\mathcal F|=\frac{n!}{\prod_i d_i!}\ge\frac{n!}{d^n}.
```

The logarithm of the loss in (5) is at most $(q-1)(2+\log H)+dL\log L=O(n)$ for polynomial $h$. This gives the second lower bound in (1). The logarithmic terms in the error are smaller than the leading saving when $h$ grows polynomially with positive exponent.

The disjoint choice of digit sets makes a complete role test an equality, even when the parent's name comes from a private field. It does not postulate a prescribed inverse map. The [scope controls](production.md#which-observations-are-being-priced) explain why a direct read of an arbitrary address, a complete unrestricted call to some other graph, or an individual slot test would change the argument.
