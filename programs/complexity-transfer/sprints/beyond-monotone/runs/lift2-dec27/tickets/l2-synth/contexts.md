# Counting the connections between physical NOT gates

**SYNTH, comparison with GLOBAL.** Fix a DAG $G$ of allowed connections between NOT gates. Its vertices are topologically numbered from 1 to $k$. An arc $`j\to i`$ permits a path from the output of NOT $j$ to the input of NOT $i$ with **no intervening NOT**. A direct wire counts. Parallel paths count once. There is no transitive closure. Unused gates or permissions are allowed. Count binary AND and OR gates and unary NOTs once each, with inputs, constants, fan-out, depth and wires free.

There is an integer $L(G)$ with three uses.

* Without a binary size cap, it gives the exact inversion criterion for any finite vector of Boolean functions on any common partial Boolean domain.
* For complementing all $P$ independent inputs it is necessary and sufficient that $`L(G)\ge P+1`$. The realization is polynomial in $P+k$.
* For a polynomial separator of the [two host closures](../../../../CONTROL.md#the-promise-matters) one must have $`L(G)=\Omega(P/\log^2 P)`$ under the external premises in [sources.md](sources.md). This holds even though the specified answer on the promise has **zero** decreases. Here $`P=\sum_w2^{d_w}=\Theta(v)`$ for fixed degree bound, with $P=16v$ on four-regular hosts. A budget of $P+1$ levels suffices at polynomial $k$, via the inverter and the polynomial span extension.

The first two statements are unconditional. The third uses [GLOBAL's projection](https://github.com/amcnamara/research-complexity/blob/467830140a56f863779f8974894887f7a23b3aee/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md) and its [review](https://github.com/amcnamara/research-complexity/blob/412aac754b4b12c3178fad13e1deec8530644a1c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/review.md). The new comparison concerns the graph of direct dependencies. The restriction to a smaller game and the unrestricted $`2^k`$ bound are prior work.

## Exact criterion

Write $N_i$ for the direct predecessors of $i$. Use words of **inputs** to the NOTs, with gate 1 most significant. Let $L(G)$ be the maximum length of a list of distinct words $`w^0,\ldots,w^{L-1}`$ satisfying the following implication for **every** pair of positions and every $i$.

```math
t\lt u,\quad w_i^t=1,\quad w_i^u=0
\quad\Longrightarrow\quad
\exists j\in N_i\quad w_j^t=0,\quad w_j^u=1 . \qquad (1)
```

No first differing bit can fall. The words thus increase lexicographically. Length one works at $k=0$. Checking consecutive pairs alone fails. On the three-gate path the list `001, 010, 100` passes both steps, but gate three loses its one between the endpoints without any gain at gate two.

For a prescribed vector $f$ on a nonempty subset of a finite cube, let $D$ be the largest number of steps on an increasing chain of domain points at which **some** output decreases. Count a simultaneous loss only once. Then

```math
f\text{ has a circuit using the allowed connections}
\quad\Longleftrightarrow\quad D+1\le L(G). \qquad (2)
```

On a chain of actual inputs, each producer is increasing in the raw inputs and in the outputs of its direct predecessors. This proves (1) for all pairs. A decrease of any final output needs a changed NOT word. Delete repeats, which are contiguous by lexicographic order. This proves necessity.

Conversely let $r(x)$ be the largest number of decreases on a chain ending at $x$. It is nondecreasing by appending points. On comparable domain points of equal rank every output is nondecreasing. Take a list of length $D+1$ from (1). Produce the input at gate $i$ by

```math
\bigvee_{t:\ w_i^t=1}
\left([r(x)\ge t]\ \land\,
\bigwedge_{j\in N_i:\ w_j^t=0}\neg w_j^{r(x)}\right). \qquad (3)
```

All complements in this expression are earlier physical outputs. A threshold on the rank can be extended monotonically from the domain by taking the OR over its true domain points of the AND of their one coordinates. At rank $u$, term $t=u$ works whenever the desired bit is one. Whenever it is zero, (1) kills every earlier term. This inductively realizes the list.

For each desired output take the OR over domain points $a$ with output one of the test $`a\le x`$ conjoined with all available NOT outputs at positions where $`w^{r(a)}`$ has a zero. At a strictly larger rank, the first differing bit rises, so one demanded complement is absent. On equal ranks use monotonicity of that output. For completeness choose $a=x$. This proves (2), allowing unrestricted binary size. For a complete ordered graph every lexicographically increasing list works, recovering the usual Markov count.

**Price of an inverter.** On the full cube for all $P$ complements use rank equal to weight $W$. There are $P$ decreases along the chain adding one input at a time. In (3) compute weight thresholds with prefix counts. For output $`\neg x_a`$, use

```math
\bigvee_{t=0}^{P}\left(
\left[\sum_{j\ne a}x_j\ge t\right]\ \land\,
\bigwedge_{i:\ w_i^t=0}\neg w_i^W
\right).
```

Only $t=W$ can work, and its first test says $x_a=0$. The prefix recurrence for at least $j$ ones among the first $i$ bits is the OR of the old $j$ test and bit $i$ AND the old $j-1$ test, with constants at the boundaries. Separate threshold banks for the total and every deletion cost $`O((P+1)^3)`$. The conjunctions and unions cost $`O((P+1)(k+1)^2+(P+1)^2(k+1))`$. The list is nonuniform advice built into the wiring. This proves polynomial size even if finding an optimal list is costly. With all complements available, both polarities of a binary computation cost at most two binary gates per original binary gate and no more NOTs by De Morgan duality.

## Count only the contexts that an input can see

Let $`d_i=|N_i|`$. On any given increasing chain let $c_i$ count the distinct patterns on $N_i$ that occur. Among the gates choose any subset $A$. For each $i$ outside $A$ and each such pattern, cut the preceding NOTs, supply the fixed complemented pattern at the direct predecessors and evaluate producer $i$. This is an increasing Boolean test in the raw inputs. The tests are used for counting only. The number of distinct actual NOT words on that chain is at most

```math
2^{|A|}\left(1+\sum_{i\notin A}c_i\right)
\ \le\ 2^{|A|}\left(1+\sum_{i\notin A}2^{d_i}\right). \qquad (4)
```

Record the actual bits in $A$ and the sum of all the tests. On any two positions with different words but equal recorded bits, the first differing input is outside $A$ and has equal earlier context. Its test strictly increases. All other tests are nondecreasing. This proves the injection even when many later bits drop simultaneously. By (3) every list occurs on a weight chain, so the second bound holds for $L(G)$ too.

For at most $d$ predecessors per gate, $`0\le d\le k`$, take $A$ empty and use $`d_i\le\min(i-1,d)`$. The sharp maximum over allowed graphs is

```math
\max_G L(G)=2^d(k-d+1). \qquad (5)
```

Use a complete ordered prefix of $d$ gates feeding every one of the remaining parallel gates. For each lexicographic prefix list the suffix increasing in a unary count from zero through $k-d$. A loss inside a prefix needs an earlier gain there. A suffix loss needs a change of prefix and sees the first such gain. Thus (1) holds. At $d=0$ the bound is $k+1$, covering arbitrary parallel global producers. For a serial graph having only consecutive arcs it is exactly $2k$ for $k\ge1$. Start with all zeros, raise the final bit, then for $i=k-1$ down to 1 list the two words with earlier bits zero, bits $i,i+1$ equal to `10` then `11` and all later bits one. Each loss has its immediate predecessor raised across the two positions.

The [supervisor's path count](https://github.com/amcnamara/research-complexity/blob/1c24fffd0d411e7ca08f80817fd18daacab3ecef/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/layers.md) gives one plus the number of nonempty paths, or $`1+k(k+1)/2`$ on that serial graph. It correctly prices full layers. The chain in (1) can also be longer than the number of complete subsets. On the graph with arcs $`1\to3,2\to4,3\to4`$ there are eight such subsets including the empty set, but these nine words are possible.

```text
0000  0001  0010  0011  0110  1100  1101  1110  1111
```

## A necessary condition for every small separator

Use [GLOBAL's shared charge tree](https://github.com/amcnamara/research-complexity/blob/467830140a56f863779f8974894887f7a23b3aee/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md#projecting-the-blocks) with $m=L(G)$ copies. For this argument it suffices that the projection $`\pi`$ uses positive wires and constants, sends any tuple with a positive block to the host upward closure and sends all-negative tuples to the downward closure. Each source is a subdivided cubic graph with its new vertex charged. Zero is negative. The source uses $q$-way addresses and a port per vertex and incident tuple. Its positives contain a matching row and its negatives are contained in a column's satisfied tuples.

Start at all zero blocks. In order vary one fresh block. If a negative replacement changes the true word entering the NOTs, save one such negative there and go on. Each save increases the host input weakly. Distinct words at consecutive saves make them all distinct by (1). Saving on all $m$ blocks would give $m+1$ words counting the start. Thus some block admits no change on any negative. Vary it alone with the saved prefix and zero suffix. This is the deterministic form of the [earlier negative-chain argument](https://github.com/amcnamara/research-complexity/blob/a41fa83254bc5a9965294b5462e5204320a6b954/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-density/review.md). The number of required blocks is the new ingredient.

Freeze every NOT output to the complement of its input at this background. Retain the same positive DAG, OR its output with each recomputed NOT input whose baseline input was zero **and whose NOT feeds another NOT**. All negatives agree at every NOT, so the extra tests stay zero and the output rejects. On a positive, if any nonterminal NOT changes, the first such input rises and is recomputed correctly since its predecessors are unchanged. If only terminal NOTs change, their inputs can only rise. Using the old outputs can only increase acceptance. This is the dual of the [positive-chain test](https://github.com/amcnamara/research-complexity/blob/1c24fffd0d411e7ca08f80817fd18daacab3ecef/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/layers.md). It uses at most $B+k$ binary gates for $B$ original binary gates, with all producers retained once. It costs at most $B$ in the parallel case, including a single shared NOT.

A positive circuit on the retained block gives a full rectangle DAG on source row-column pairs. At each gate use the product of rows evaluating to one and columns evaluating to zero. At OR a row has an accepting child, at AND a column has a rejecting child. Input ports decode to the associated defective vertex. A connected cone of at most $B+k$ binary gates has at most $B+k+1$ distinct leaves by counting incoming wires. This keeps every shared sink and node once.

Apply the [reviewed source parameters](https://github.com/amcnamara/research-complexity/blob/412aac754b4b12c3178fad13e1deec8530644a1c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/review.md) at the new copy count. With $`q=2^{32784}`$, $`\beta=1/4096`$ and the minor budget $`\gamma v/\log_2 v`$ of [sources.md](sources.md), take

```math
t=6\left\lfloor\frac{\gamma v}{210m q^3\log_2 v}\right\rfloor .
```

For $`v/(m\log_2 v)`$ above a fixed sufficiently large threshold, the combined guest size is at most $`35mtq^3`$. The middle boundary is at least $`\beta t`$. The fixed-alphabet lifting and connected rational degree estimates imply

```math
\log_2(2(B+k)+1)\gt \beta t/768-2 . \qquad (6)
```

This proof only uses $m$ as an upper bound on the number of levels of a chain of **negative** host words. One may also use the minimum of (4) over $A$ with contexts realized on the whole negative promise. For $k=1$ the uniform choice gives two copies. For the [designed four-regular graphs](https://github.com/amcnamara/research-complexity/blob/467830140a56f863779f8974894887f7a23b3aee/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/span.md#a-polynomial-same-host-comparison-for-a-family-of-controls) one may first prescribe an upper bound $m$ on levels, then build the host using $`t=6\lfloor v/(600m q^3)\rfloor`$. This gives exponent $`\Omega(v/m)`$ for large ratios, with no minor theorem. The host can depend on the chosen bound.

For a polynomial size family on arbitrary allowed hosts we get $`L(G)\ge cP/\log_2^2 P`$ for some fixed $c\gt0$, including when the ratio is below threshold. For graphs with $d$ predecessors per gate at most, this forces $`2^d(k-d+1)\ge cP/\log_2^2 P`$. Conversely when that product reaches $P+1$, the graph realizing (5) inverts all ports at polynomial cost for polynomial $k$. Follow it by a dual computation of the [total span predicate](https://github.com/amcnamara/research-complexity/blob/c6c8286124d4a2d7b510ab2066f72ffdb48c31eb/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/tseitin.md#a-specified-total-extension) using ordinary binary rank. The latter is correct on the two closures. This leaves a logarithmic gap for the separator itself.

**Near the logarithmic number of gates.** Sort the indegrees decreasingly as $`d_{(1)},\ldots,d_{(k)}`$. In (4) store the first $a$ of them. Write $`p=\log_2 P`$. Then for every $`0\le a\lt k`$,

```math
cP/p^2\le 2^a(k+1)2^{d_{(a+1)}} .
```

In particular if $`k=p+O(\log p)`$, summing the positive lower bounds $`p-a-O(\log p)`$ gives at least $`(1/2-o(1))p^2`$ arcs. This is almost every allowed pair. The same lower bound on **arc count** holds even at $`k=o(P/p^2)`$. If there are already at least $p^2$ arcs we are done. Otherwise at most $2p^2$ gates have any incident arc. Deleting all isolated vertices costs at most $k$ levels because each isolated input changes once at most and the other words still obey (1). Hence the reduced graph still has at least $`(c/2)P/p^2`$ levels eventually. Its gate count is at most $2p^2$ and at least $`p-O(\log p)`$ by the trivial word bound. Repeat the sorted estimate on it.

This condition is on distinct **direct dependencies**, allowing an arbitrary positive subcircuit on each path. It counts neither all pairs joined by paths through other NOTs nor a separate binary gate per dependency. To see the difference, a serial chain has every transitive pair and only $k-1$ direct ones. At polynomial size such a chain needs $`\Omega(P/\log^2 P)`$ NOTs. At the opposite extreme a complete graph with $`\lceil\log_2(P+1)\rceil`$ NOTs realizes the all-input inverter, so the leading constant for the arc count cannot increase.

## Provenance and checks

Compare [Markov's theorem, Jukna section 10.2](https://web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf#page=290), [the negation-limited inverter literature](https://doi.org/10.1137/S0097539794275136), [Cruz, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/) and [Thompson, Lemma 5](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=3). The latter restriction gives the unrestricted copy count. [SUPPORT](https://github.com/amcnamara/research-complexity/blob/e2e2b45ba3bf03960cbcc02a29b20e31204d71ae/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/rank.md) counts cross-promise intervals, and [the supervisor](https://github.com/amcnamara/research-complexity/blob/1c24fffd0d411e7ca08f80817fd18daacab3ecef/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/layers.md) gives the path bound and an exact product criterion for layer sizes. Count the common chain observation and the one-NOT conclusion once. Searches for prescribed dependencies in inversion complexity and for bounded negation predecessors did not settle priority. The graph criterion, cost bounds and application here are candidate hand proofs. The cited independent review concerns the earlier uniform bound.

Run `python3 -B contexts.py` in this directory. [Replay](contexts.py) checked 76 topologically numbered graphs through four gates, all 273,110 nonempty admissible lists there, a longest list on each graph including 186 simultaneous transitions in total, 45 prefix and suffix examples through eight gates, and serial examples through ten. On the selected lists it runs (3), the inverter for every possible weight and marked input bit, and all subsets in (4). It also rejects the false adjacent test.

[Contexts.lean](Contexts.lean) checks the injection in (4) under explicit monotonicity, context and realization hypotheses. It checks the terms in (3), the rank decoder at equal ranks and the inverter output under (1) with distinct words. It also checks the repeated-label obstruction used for exceptional rectangles. Use the [Lean replay command](alphabet.md#consequence-and-tests) with `Contexts.lean` in place of `Alphabet.lean`. Lean 4.19.0 with trust zero and warnings as errors reports only `propext` for `trace` and `propext`, `Classical.choice` and `Quot.sound` for `invert`, `decode`, `budget` and `reversed`. The domain rank construction, physical DAG interpretation, growth estimates and use of the host projection are hand arguments.
