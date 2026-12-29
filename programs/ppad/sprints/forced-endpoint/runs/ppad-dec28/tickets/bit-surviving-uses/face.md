# How uniqueness bounds the number of independent copies

**Claim.** In the [forced endpoint model](../../../../../../CONTROL.md) with exactly one endpoint besides zero, binary tables and joint named use at most two, the worst-case randomized adaptive map-bit cost of the **full answer** at success $2/3$ per input is

```math
O\!\left(m\ell\frac{\log_2 B}{B}\right)=o(m\log m),
\qquad \ell=\lceil\log_2(m+1)\rceil,\qquad B=\Theta(\sqrt{\log_2\ell}).
```

This includes a linear surviving set after logarithmically many deletion rounds. Here is the first part of the proof. The [second part](routing.md) constructs a candidate sequence of words and the [third](verify.md) verifies a long enough prefix in the same cost. All growth estimates below are for sufficiently large $m$. Use the exact distinguishing list at smaller widths.

## Access, preparation and parameters

The arity and ordered truth table of every output are public. The distinct named coordinates within a record are hidden. Even ignored names count towards two uses over **both** maps together. One query chooses $S$ or $P$, one output position and **any** input word, and receives that output bit. The probes are adaptive. Count the maximum over all inputs and tapes, including preparation on the particular input. Computation and storage are free. Random bits are fresh and independent of the hidden names. Costs of literal randomness are specified separately.

We first grant membership tests on individual essential names of a row, in an order in which we also know its function. Such a test asks whether that name belongs to any specified set of positions. It costs one query. To implement this with map bits use the [separation test](../bit-random-depth/peeling.md#how-to-test-one-hidden-name) at `24b52e0d48494438ab33b6cf4572a1ef458fafb7`.

* A single essential argument is already readable by the set indicator or its complement. With two essential arguments try a random partition of the positions. Assign constant values on each of its two parts in all four ways. Both part variables are essential in this table exactly when the names are separated.
* Choose each partition by an independent uniform $\ell$-bit selector, assigning positions the parity of their selected binary name digits. Two different names are separated with probability $1/2$. On success use part order and the newly observed table. To read a membership bit of either name, fix the other part to a constant witnessing dependence and put the desired indicator on the chosen part. This handles arbitrary signs and asymmetric tables.
* There are at most $m$ two-essential rows. Use a cap of $256m$ trials total. The uncapped mean is at most $2m$, so exhaustion has probability at most $1/128$. This costs at most $1024m$ probes and $`256m\ell`$ random bits. No ambiguous result is accepted. All name tests after a successful preparation are exact, even when later sets depend on previous replies.

In particular an essential name can be read in full for $\ell$ probes. The rest of the proof works in this membership model. A direct observation of a word of either map takes at most $2m$ membership probes, or $m$ map-bit probes. Define

```math
J=\lfloor\sqrt{\ell}\rfloor,\qquad
B=\text{largest power of two with } B^2\le (\log_2\ell)/32,\qquad
D=B^2,\qquad M=2D+2 .
```

We assume $B$ is large enough for the estimates in the second part. All the parameters depend only on the public width.

## Restrict the tables as well as the names

Let $`v_0=0,v_1,\ldots,v_L`$ be the actual source path, ending at its sink. The only endpoint besides zero is this sink. Directly follow the first $`2J+2B+4`$ steps, returning the verified sink if continuation fails. This costs $`O(m(J+B))`$. Henceforth we know all words in this prefix. We do not know $L$.

Starting with $`W_0=[m]`$, restrict both maps at round $e$ by fixing all coordinates outside $`W_e`$ to those of $`v_e`$. Keep in $`W_{e+1}`$ precisely the indices of $`W_e`$ at which **both** restricted outputs are nonconstant. This refines [deletion by essential inputs](../bit-random-depth/peeling.md#the-middle-of-the-path-lies-in-one-face). The sets decrease. For each row test the membership of its inputs in $`W_e`$ and read their bits in $`v_e`$ by testing membership in its support. Thus we can determine the truth table after restriction, including which individual names still matter, in $O(m)$ probes per round over all outputs.

For all $`e\le J`$ the words from $`v_e`$ through $`v_{L-e}`$ agree outside $`W_e`$. This is vacuous at zero. On dropping a position because of a constant successor row, use the preceding word at each time in the next trimmed interval. For a constant predecessor row use the following word. In either case those inputs lie in the previous face by induction. Positions already fixed retain their values.

Choose $`d\lt J`$ with $`a=|W_d\setminus W_{d+1}|\le m/J`$ by summing drops. Write $`W=W_d`$. Use from now on the face through $`v_d`$ varying just $W$. All actual edges with both times in $`[d,L-d]`$ lie entirely in this face. If $W$ is empty, two consecutive words in this interval would agree, which is impossible on a source path.

## Two graphs for the restricted equations

Each of the $`2(|W|-a)`$ outputs at kept positions needs at least one essential input in $W$. There are at most $`2|W|`$ reads of positions in $W$ in total. Define a **regular row** to be an output at a position in $W$ with exactly one essential input after restriction. It copies or complements the specified bit. Among rows within $W$, at most $4a$ are not regular, counting up to $2a$ at dropped positions and at most $2a$ extra two-input rows. Outside $W$ at most $2a$ outputs are nonconstant. Call the nonregular rows within $W$ and the nonconstant rows outside it exceptional. Thus at most $6a$ rows are exceptional, all of whose essential names on the face can be learned for at most $`12a\ell`$ probes. Every other outside output is already known on the face.

We use two graphs for counting and for explaining the probes. Neither graph is supplied to the observer.

1. The graph on positions has an arrow from a row index in $W$ to its input for each regular row, marked $S$ or $P$ with its complement bit. Indegree is at most two by joint use. Traversing an $S$ arrow expresses the current coordinate at time $t$ by one at $t-1$, and $P$ uses $t+1$. A walk is valid for this purpose whenever all its times stay in the trimmed interval.
2. At a single mutual edge $`x\to y`$, make nodes $`X_i,Y_i`$ for $`i\in W`$ representing the two words separately. For a regular successor row draw $`Y_i\to X_j`$ for its input $j$. For a regular predecessor row draw $`X_i\to Y_j`$. This graph has outdegree at most one. Each node on a directed cycle alternates sides. Its basin consists of all nodes whose forward walk reaches that cycle. Distinct cycle basins are disjoint. A regular arrow has either both ends in a specified basin or neither end in it.

## First use of uniqueness

Consider the actual pair $`(v_d,v_{d+1})`$. A cycle basin is blocked if an exceptional output reads a node of that basin in its restricted equation, using the tail side for $S$ and the head side for $P$. At most $12a$ basins are blocked. For each remaining basin we may complement **all** its bits on both sides of the edge. Every regular equation still holds since either both of its bits or neither are complemented. An exceptional equation has no output node in this basin because that node would lack an outgoing arrow. Its inputs are unchanged. Outside constants are unchanged too. Any subcollection of these flips therefore gives another actual mutual pair. Since every cycle has a tail node, the resulting tails form a cube of disjoint nonempty block flips through $`v_d`$.

Here is the restriction on such a cube. Among all genuine tails, the equality

```math
S(P^{d+1}(x))=P^d(x)
```

can fail only on $`v_0,\ldots,v_d`$. Indeed every tail except zero has an incoming edge by uniqueness. Moving backwards, every predecessor on such an edge is again a tail. Unless one has reached zero by step $d$, the equality follows. If zero is reached by that step, determinism of $S$ puts $x$ in the displayed list. At $`v_d`$ the equality **does** fail because $P(0)=0$ and $`S(0)\ne0`$.

Fix one failed output coordinate at $`v_d`$. By binary locality, the comparison of its two sides depends on at most $`2^{d+2}+2^d`$ input bits. These are the original unrestricted maps. All block flips avoiding those bits can be combined arbitrarily while preserving failure at that coordinate. If there are $f$ free basins in total, at least $`f-(2^{d+2}+2^d)`$ blocks are untouched. The number of distinct resulting tails is at most $d+1$. Hence the number of directed cycles of the second graph is at most

```math
12a+2^{d+2}+2^d+\log_2(d+1).
```

The test involving iterated predecessors is used only for this counting argument. We do not read its support or its table.

## Consequence for short walks

In the position graph flag the indices of nonregular rows inside $W$ and the indices of the nodes on cycles of the second graph of length at most $M$. Call a starting position good if no walk of length at most $M$ reaches a flagged index, including length zero. By reversing arrows and using indegree at most two, the number of other starts in $W$ is at most

```math
2^{M+1}\big(4a+M(12a+2^{d+2}+2^d+\log_2(d+1))\big)
= o(m/B^{20}).
```

Indeed $`2^{M+1}\le8\ell^{1/16}`$, $`a\le m/J`$, $`d\le\sqrt{\ell}`$ and $`B^2=O(\log\ell)`$. Every fixed power of $B$ is absorbed by the saving. No goodness oracle or table of flags is needed.

From a good start every prescribed walk of length at most $M$ exists. After any initial segment, a suffix of alternating $S,P$ steps cannot repeat a position at the same even phase within the length budget. Such repetition would repeat a node of the second graph, giving a cycle of length at most $M$ reachable in that walk. We will use the resulting distinct positions to reach a sampled set, and handle possible coincidences **between** different initial segments separately.
