# Paying for a growing gap with short relations

**SUPPORT · circuit · hand construction on a subpromise.** Use the [fixed matrix and costs](exchanges.md#exact-model), $`N=2M`$ and $`d=g+1`$. A negative $Y$ has a $d$-dimensional relation space $`W_Y`$. For integers $`t\ge1`$, $`-1\le b\le g`$ impose one extra condition on negatives only.

> There is a subspace of $`W_Y`$ of dimension at least $`g-b`$ whose **union of supports** has at most $t$ positions.

Accept **all** bases. For $`t=\lfloor(\log_2 N)/20\rfloor`$ and $`b=0`$ there is a binary monotone separator of size below $`n^8`$ at all sufficiently large orders. This includes $`g=\lceil\log_2\log_2 n\rceil`$ and allows a remaining dependency of arbitrary length. The cap here refers to the **matrix index** $n$, not a bound on the host. For every fixed $b$ there is a single polynomial exponent. The answer on other negatives is unconstrained in this statement.

## Make a fixed family of partitions

Join column positions that meet a common row. Each column meets at most three rows and each row meets at most four columns, since the two tree orientations have indegree and outdegree at most two. The resulting graph has degree at most nine. Select each position independently with probability one half. Use the connected components of selected positions of size at most $t$ as blocks and make all remaining positions singletons. For every set $S$ of at most $t$ positions, selecting $S$ and no neighbors outside $S$ has probability at least $`2^{-10t}`$. Thus

```math
K=2^{10t}\big(1+\lceil t\log_2(N+1)\rceil\big)
```

fixed partitions suffice to achieve this event for every $S$, by a union bound over at most $`(N+1)^t`$ sets. Empty sets need no event. On a successful partition, different components of $S$ have disjoint row supports. Each relation supported in $S$ is therefore the sum of its restrictions, each a relation inside one block.

For a partition $`\mathcal P`$, consider the monotone integer

```math
R(X)=\sum_{C\in\mathcal P}\mathrm{rank}(X\cap C).
```

It equals $M$ on every basis. On a negative as above the successful partition has $`R(Y)\le M+b`$, since the direct sum of the block relation spaces includes the entire indicated subspace. We can AND the answers of all partitions. In particular for $`b=-1`$ just threshold each $R$ at $M$. This is a total full-rank threshold on a direct sum relaxation as in [the cover bound](exchanges.md). For $`b\ge0`$ the next step uses more than those tests.

## Pay for the remaining interval

For one partition and any fixed restriction clearing positions, compute $R$ on the surviving input. At width zero return $`[R\ge M]`$. At width $`w\ge1`$ return zero below $M$, one at or above $`M+w`$ and the answer to full rank in the actual space between. Our top width is $`b+1`$. We need a monotone implementation of this clipped predicate. The rank recurrence here uses the [supervisor's rank restriction idea](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#replace-a-negative-test-by-a-smaller-rank-problem) for linear spans of arbitrary column blocks, without routing through local host witnesses.

For each original column $j$ in a block $C$ form $`z_j`$ saying that it lies in the span of surviving enabled columns in $C$. The $N$ bits so obtained describe a list with exactly the same total span as the surviving input. Use a Boolean full-rank circuit on this list, positive in the two input signs. For the negative literal of $`z_j`$, OR the width $`w-1`$ returns after clearing every column in $C$ outside a hyperplane of its full column span **excluding column** $j$. Use all such hyperplanes, sharing a return for each pair of block and hyperplane. Use the empty OR for a zero column. AND the resulting test with $`[R\ge M]`$, allowing $`[R\ge M+w]`$ to override it by OR.

At an interior full-rank input, every needed true negative literal has a hyperplane containing the surviving enabled columns and excluding $j$. Its restriction changes nothing, so its child returns one, including at the new upper cutoff. At an interior deficient input with $`z_j=1`$, every eligible restriction strictly drops the local rank, preserves deficiency, and has new total score below $`M+w-1`$. Its child returns zero. Induction and monotonicity in the two sets of literals prove correctness, with no need for exact literal values in the opposite cases.

## Binary gate count

Here and in the [window comparison](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/bases.md) unused table entries can simply be retained. The following are explicit upper budgets.

* For a block of $r$ positions form all subset conjunctions using at most $`2^r`$ gates by removing one member per subset. For each rank threshold OR the conjunctions of independent subsets of the indicated size. These ORs together cost at most $`2^r`$. The $r$ span membership bits use at most $`r2^r`$ more, by OR over subsets spanning the indicated column. Every subset and span choice here is a fixed list of wires. Sum the block thresholds, $N$ unary bits in total, by the prefix table. Entry $`(i,j)`$ is the OR of the preceding threshold $j$ and the AND of bit $i$ with the preceding threshold $`j-1`$. This uses $`N(N+1)`$ gates for the entire triangular table.
* For clarity, a two-sign full-rank test on $N$ bits in dimension $`M\le N`$ costs at most $`D_N=20N^3+4N^2+N`$ binary gates. Store one row per pivot, initialized to zero. Pass each gated column as a row through all slots. At a slot write $x$ for the residual, $y$ for the stored row, $s,p$ for their respective pivot bits. Update simultaneously to $`y'_j=y_j\lor(s\land\bar p\land x_j)`$ and $`x'_j=(\bar s\land x_j)\lor(s\land p\land(x_j\oplus y_j))`$. This stores a new pivot and clears the residual, cancels an occupied pivot, or passes the residual unchanged. Previous pivots remain zero in the residual. The stored nonzero rows give an echelon basis by induction. AND the final diagonal. With both signs an XOR costs six gates, two signed control bits cost four per slot, and each coordinate including that XOR costs at most twenty gates. Other memory passes by wires. The gated column bits are constants or input signs. There are no unpaid NOTs.
* There are at most $`Q=N2^t`$ block-hyperplane pairs. The negative literal ORs cost at most $`N2^t`$ gates in all, since each column belongs to only one block. Thus the per-call cost including all guards is bounded by $`A=D_N+N(N+1)+4N2^t+2`$ at positive width, and $`A_0=N(N+1)+2N2^t`$ at zero. Each child is a further fixed clearing on the raw inputs. All uses of that child can read the same wire.

Putting $`w=b+1`$, including $`w=0`$, the complete price with no NOTs is at most

```math
K\left(A\sum_{j=0}^{w-1}Q^j+A_0Q^w\right)+K-1 . \qquad (1)
```

Repeated restrictions may be merged. The upper budget permits separate copies when no sharing was specified. At the stated $t$ this is $`O(N^{5/2}\log^2 N)`$ for $`b=-1`$, and $`O_b(N^{3.55+1.05b}\log^2 N)`$ for fixed $`b\ge0`$. Since $`N\lt32n^2`$ the claim at $`b=0`$ follows.

This test is nonempty at the predicted gap. For each outgoing root the identity and $U$ columns coincide. Take all identities except the first outgoing root and add the $d$ duplicates of other outgoing roots. This misses the target, has the two required counts, and has $d$ independent relations on $`2d`$ positions. In contrast, for the [public dense negatives](dense.md) every nonzero relation has support at least $`M/32`$. Even one short relation is unavailable there. Thus (1) supplies no growing saving for the full host.

## Direct price without the extra hypothesis

For all negatives use one partition into singletons. Here every column is nonzero, $`R=|X|`$, and $`w=g+1`$ suffices. At a positive width each child clears just one bit, and the state is determined by the set of distinct bits cleared. A previously cleared position has literal complement one and need not be cleared again. Share all returns with the same cleared set. At the last positive width, the width-zero return for each additional bit is just a threshold on the other surviving bits. All $N$ such thresholds cost at most $`N^2(N+1)`$ gates even with separate prefix tables. With $A$ as above for $`t=1`$ this gives the all-input bound

```math
 B(n,g)\le \left(A+N^2(N+1)\right)\sum_{i=0}^g\binom{N}{i}. \qquad (2)
```

This recovers the [Kardeş interval recursion, v1 Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10), also used for the [earlier full port extension](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md). At $`g=\lceil\log_2\log_2 n\rceil`$ the displayed budget grows faster than every fixed power. This is a cost of this construction. The scalar minimum could be smaller.
