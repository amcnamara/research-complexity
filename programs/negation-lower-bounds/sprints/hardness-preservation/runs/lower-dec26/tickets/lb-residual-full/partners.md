# Reserving replacements for a deleted position

A monotone vector can distinguish every increment on sparse words by encoding their weight in unary. To handle this case we will **replace** a private bit by other bits when comparing a full row to a row with a deletion. This requires more than finding positions with passing tests.

Use the [lists of locally masked positions](groups.md). The $t$ lists $`H_j`$ are disjoint, with common length $`h_0=\Theta(k)`$. Each $`x\in H_j`$ has a Boolean test $`J_x(R)`$ on $`D_x`$ excluding $x$, where $`|D_x|\le D=O((\log m)^2)`$. With probability at least $`\delta\gt0`$ over the product mask of density $`u\in[u_0,1-u_0]`$, at least fraction $`b\gt0`$ passes in each list. All constants except $D$ are fixed.

Give each list its own partition of the source coordinates into $`q_j`$ blocks with

```math
q_j(D+1)=o(k).
```

Give each block $`d\ge1`$ arbitrary linear orders, where $d$ is fixed. They may be unrelated to each other and to orders in other lists.

**Claim.** Each list can be replaced by a list of $`\Theta(k)`$ candidate positions $x$, each equipped with a possibly always-false test $`\widehat J_x`$ on $`O((\log m)^2)`$ positions excluding $x$. A passing candidate has a predetermined tuple

```math
(x,y_1,\ldots,y_d),\qquad
 x\prec_\ell y_\ell \quad (1\le\ell\le d) \qquad (14)
```

inside one block of the list, such that all entries pass their original tests and every $`y_\ell`$ belongs to $R$. All tuples are disjoint across all lists. No original test at an entry of a passing tuple reads any entry of that tuple. The new lists simultaneously have positive passing fractions with probability bounded below, uniformly in length and the allowed densities.

## Balancing the values of successful positions

For any fixed subset $V$ of one list define

```math
Z(V)=\sum_{x\in V} J_x(R)([x\in R]-u).
```

Each summand has mean zero as $`x\notin D_x`$. A cross term has expectation zero unless each of the two tests reads the other position. If one position is unread by the other's test, average over that position. Thus

```math
\mathbb E Z(V)^2\le (D+1)|V| . \qquad (15)
```

This estimate does not require that shared controls have low fan-out.

Intersect the list with each block, writing $`n_i`$ for the sizes of the intersections. Ignore empty intersections. In each ordering of each intersection use a fixed grid of suffixes, with gaps in cardinality at most $`\epsilon n_i+1`$ for a small constant $`\epsilon\gt0`$. There are $`O_{d,\epsilon}(1)`$ grid sets per block. The expected sum of $`|Z|`$ over all these sets is bounded by

```math
O_{d,\epsilon}(1)\sum_i\sqrt{(D+1)n_i}
 \le O_{d,\epsilon}(\sqrt{(D+1)q_j h_0})=o(k).
```

Writing $M$ for this expectation, Markov gives a bound of $`\sqrt{kM}=o(k)`$ on the sum except with probability $`o(1)`$. If $`M=0`$ the sum vanishes almost surely. The conclusion holds jointly for the fixed number of lists.

Drop blocks with any grid deviation above $`\epsilon n_i`$, losing $`o(k)`$ entries. Also drop blocks with $`n_i\le \sqrt{k(D+1)/q_j}`$, losing $`o(k)`$ entries. On remaining blocks $`D+1=o(n_i)`$ uniformly and the absolute deviation for **every** suffix is at most $`3\epsilon n_i`$ for large lengths. This includes suffixes selected using the realized mask.

Suppose all original lists have the stated success fraction. In each, keep the remaining blocks with at least $`b n_i/2`$ passing entries. They have total size at least $`b h_0/3`$ eventually. In each such block mark the last $`r_i=\lfloor b n_i/(8d)\rfloor`$ passing entries of each order. These are the passing entries of a suffix. Choose $`\epsilon`$ so that $`3\epsilon n_i\le u_0 r_i/2`$ eventually, for example $`\epsilon=u_0 b/(100d)`$. Each marked set has at least $`u_0 r_i/2`$ entries in $R$. At least $`b n_i/4`$ passing entries lie outside the union of the marked sets, by the choice of $`r_i`$.

## Deterministic tuple lists

Independently of the mask, choose a uniform random permutation in each intersection and cut it into disjoint ordered tuples of length $`d+1`$, discarding the remainder. For a fixed mask as above and a kept block, any one tuple has probability bounded below of choosing its first entry among passing unmarked positions and its other entries among the corresponding marked positions in $R$. Indeed each required choice has a positive constant fraction of the block, and at most $d$ earlier choices are unavailable. The chance of any internal test reading another entry is at most $`d(d+1)D/(n_i-1)=o(1)`$ by sampling without replacement. Thus with probability bounded below the tuple satisfies all requirements, including (14).

Use all full tuples of the partition, including those from blocks which were not needed in the analysis. A tuple violating (14) or having an internal read is assigned a constantly false test. For the rest take the conjunction of the original tests on its entries and the requirement that each $`y_\ell`$ belongs to $R$. This test avoids $x$ and uses at most $`(d+1)D+d`$ positions.

The expected count of successful tuples per list conditional on the fixed mask is at least a constant times $`h_0`$, since the kept blocks have this much total size. It is bounded above by $`h_0`$, so there is probability bounded below of at least half the lower bound. The permutations for different lists are independent even if their tests have common dependencies, since the mask is fixed. Multiply the constant bounds, then average over masks and fix the permutations. This produces deterministic lists with a simultaneous positive success probability. Use the common length $`\lfloor h_0/(d+1)\rfloor`$ by padding shorter lists with always-false tests on unused entries, which is possible because an incomplete tuple was discarded in each block with a remainder. This proves the claim.
