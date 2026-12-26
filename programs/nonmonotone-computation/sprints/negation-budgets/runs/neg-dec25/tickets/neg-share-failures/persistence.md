# Preserving one selected flag through later insertions

Use the [cube tests and pool of (1)–(2)](cones.md). Fix integers $`L\ge2`$, $`R\ge2`$, and a real $`0\lt \rho\lt 1`$. Put

```math
s_i=3R^{i-1},\qquad
h_i=\sum_{j\lt i}s_j=\frac{s_i-3}{R-1},\qquad
m=2\sum_{i=1}^L s_i,\qquad
u=t+\ln(Lm^3/\rho). \qquad (3)
```

Require $`8m\le n`$. Draw the pool $P$, its transitive outside tail, and the independent circuit. In $P$ choose disjoint sets $`B_1,\ldots,B_L`$ of sizes $`s_i`$ uniformly among such choices. On $`B_1`$ put a directed 3-cycle with a uniformly chosen orientation. On each larger block put a uniform tournament with independent fair edges. Take these choices independently given the labels.

For nonempty $`I\subseteq [L]`$ make a tournament $`X_I`$ as follows. Place the blocks with indices in $I$ first in **increasing index order**, using their internal tournaments. Then put every other label of $P$ into one transitive tail in increasing label order. In particular, no order or partition information from the unused blocks enters this tail. Use the fixed outside comparisons of the pool throughout. All comparisons between parts point forward. Changing $I$ changes only edges within $P$.

Use the **same drawn circuit** on all $`X_I`$. This coupling is permissible since the law is independent of the input. It is a proof device. The actual selector sees only one input.

**Persistence lemma.** For fixed nonempty $I$, suppose there is exactly one asserted valid flag after filtering on $`X_I`$. Except for an event of unconditional probability at most

```math
\delta=\frac{8tm^4}{n}+\sum_{i=2}^L s_i 2^{1-s_i}
        +\rho+\frac{4u+2t}{R-1}, \qquad (4)
```

this flag is a triangle in an active block and stays asserted on **every** $`X_J`$ with $`I\subseteq J\subseteq[L]`$. Formally the probability of success without the stated persistence is at most $`\delta`$. There is no conditioning on the chance of success. No hypothesis on the number of other flags on any board is required for persistence of the one chosen.

## Exposing the active sets

Pay (2) for the pool lemma. The probability that any active block has a winner is at most the second term in (4) by a union bound over vertices. The first block has no winner. Without a winner in the leading block the whole board has none. Any valid triangle is confined to a single active block. On the pool event, each test of a triangle in $`B_i`$ depends inside $P$ only on edges at one or more of its three vertices. Those edges can change on passing from $`X_I`$ to any $`X_J`$ only against vertices in previously inactive blocks **of index less than** $i$. The internal cycle and hence its validity are unchanged.

A selected flag can be very atypical. We first bound a property simultaneously over all flags in the active blocks, before considering the selection.

## How many labels can all the true tests require to lose?

Fix the circuit, the pool and the outside comparisons. For $`i\in I`$ with $`i\ge2`$, fix a cycle label $w$ in $P$, with vertex set $W$. Condition only on $`W\subseteq B_i`$ in the random allocation. For any subfamily of the at most $t$ fixed tests of $w$, let $`D\subseteq P\setminus W`$ be all labels required by some test in the subfamily to lose to some member of $W$. Write $`d=|D|`$. This set is fixed before the internal tournament is known. If the subfamily is simultaneously true then every label of $`D\cap B_i`$ must lose at least one specified edge to $W$. Pick one such required edge per label. These distinct edges are independent and fair given the allocation.

Here $`B_i\setminus W`$ is a uniform $`(s_i-3)`$-subset of $`P\setminus W`$. Thus the probability of simultaneous truth is at most

```math
\mathbb E\,2^{-|D\cap B_i|}
\le \left(1-\frac{s_i-3}{2(m-3)}\right)^d
\le \exp\left(-\frac{d(s_i-3)}{2(m-3)}\right). \qquad (5)
```

For the first inequality independently mark each member of $D$ with probability one half. The left side is the probability that no marked element enters the sample. Given $j$ marked elements, avoiding all of them costs at most $`(1-(s_i-3)/(m-3))^j`$ by sampling without replacement. Average over $j$ by the binomial theorem.

Remove the conditioning on $`W\subseteq B_i`$, retaining that inclusion as a requirement for the event. Union bound over at most $`Lm^3`$ pairs of an active block and a cycle label, and at most $`2^t`$ subfamilies for each. Since $`Lm^3 2^t e^{-u}\le\rho`$, except with probability at most $`\rho`$ the set $D$ for **all the currently true tests together** of each such flag satisfies

```math
|D|\le \frac{2(m-3)u}{s_i-3}. \qquad (6)
```

This also controls the flag selected using the entire board. No independence between selection and a particular test was used. The logarithm of the number of subfamilies is charged just once.

## Exposing the unused labels last

Now condition on the pool, the outside comparisons, the circuit and all the active blocks and their orientations. The input $`X_I`$ and its selected flag, if any, are determined. All tests just made for this fixed $I$, including the event that (6) holds on the active blocks, use only this information. The inactive blocks remain a uniform disjoint allocation in the other labels of $P$.

If the selected cycle is in $`B_1`$, its relevant comparisons never change. Otherwise let it be in $`B_i`$. For its true tests use the set $D$ in (6). For each false test that is not permanently false choose one currently falsified literal. If it can change, add its endpoint outside $W$ in $P$ to a set $F$. There are at most $t$ such endpoints. Literals on two members of $W$ cannot change, and tests containing any free edge disjoint from $W$ have already been made permanently false by the pool lemma.

The union of previously unused blocks of index below $i$ has size at most $`h_i`$. It is uniformly situated in at least $`m/2`$ unused labels. If it misses $`D\cup F`$, all the true tests stay true, since the only possible change is a previous win becoming a loss to a newly earlier label. Every false test keeps a failed literal. The same avoidance works for **all** supersets of $I$ simultaneously. Its failure probability is at most

```math
\frac{2h_i}{m}\left(\frac{2(m-3)u}{s_i-3}+t\right)
\le\frac{4u+2t}{R-1}. \qquad (7)
```

This is a union bound for the one already selected flag. Multiplying by the number of possible flags here would lose the estimate. Summing the four exceptional probabilities proves (4). No conditioning on unused tournaments having no winner was made.
