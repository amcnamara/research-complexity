# Condition (8) alone permits a genuine loss for a common reader

Keep the [parameters, suppliers and first partition](menus.md) with $H$ groups. Extend the questions to $`(u,S,v)`$ with $`|S|\in\{1,2\}`$. Admission requires the row's group to belong to $S$ and its symbol to differ from $v$. The observer again has a row and a binary table. Require matching rows and constancy of the table on $S$. Return that constant. As before, separate costs zero and one are exact. The observer can evaluate the table on the actual group for the one-bit code.

The minimum fractional weight is unchanged. Restrict to singleton questions for the lower bound. Extend each balanced cut's right side to pairs containing its group and using one of its allowed exclusions. This preserves complete rectangles and full coverage. Restricting any optimum to singleton questions gives an optimum without losing weight, hence the same [bound on each term](examples.md#no-optimum-avoids-tiny-weights). Use the extended balanced cuts and the same optimal global law.

**Every class still passes (8).** In [the earlier count](menus.md#every-test-in-8), again omit row two, which is fixed. In the other rows count each projected group occurring in at least one queried singleton or pair in its row. Conditional on that group, the class supplier admits some queried question there with probability at least $`1-1/n`$. The row-wise events still depend on just that row. Every live rectangle is associated with a counted group. The estimates for its weight and two scaled probabilities are identical. Thus the entire calculation of (8) applies, including to arbitrary collections of mixed singleton and pair questions.

Each class is still an intersection of complements of question supports, using singleton questions alone. The classes are disjoint.

## A lower bound without a format restriction

For this fixed first partition the optimum report length is

```math
\Theta(k\log J).
```

For the upper bound send the requested row's projection and the table bits there. At most $`\sum_{a=0}^g \binom Ha`$ projections can arise. This sum is at most $`(g+1)(\mathrm e H/g)^g`$ for large $H$. On a legal question the projection meets $S$ and any entry there works. The row number is unnecessary. This costs $`O(g\log(H/g))`$.

For the lower bound take $`g/2`$ disjoint blocks of groups, each containing $`m=\lfloor H/g\rfloor`$ disjoint edges in a fixed order. Such blocks fit since $`gm\le H`$. Independently in every block select one of its $m$ edges. Their endpoints form a $g$-set. Use a first class projecting to precisely that set in row one. The fixed second row can be chosen separately for each selection. Bins in rows beyond the second can be fixed throughout. Define an observer table on row one as follows.

* In each block give the selected edge values zero and one in fixed endpoint order.
* Give every earlier edge in the block both values one and every later edge both values zero.
* Fill unused entries by zero.

This takes the [single matching construction](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/pairs.md#a-matching-forced-by-every-first-message-map) independently in many blocks. Given two different selections, choose any block on which they differ and call the two selected edges there earlier and later. Take the zero endpoint on the earlier edge and the one endpoint on the later edge as the pair $S$. The earlier table is zero on the pair and the later table is one there. In both classes the question $`(1,S,2)`$ is legal for some supplier, taking symbol one and the respective selected endpoint. One common report cannot work for both.

There are $`m^{g/2}`$ pairwise conflicting reports required. Consequently $`q\ge(g/2)\log_2 m=\Omega(k\log J)`$. The proof allows all the bits to depend arbitrarily on the first message and observer input. In contrast, a reader given the first message for free needs exactly $g$ bits. Send just the table on the projection, and use singleton questions on a full projection for the converse.

## Why this leaves the ticket question open

A different first partition makes even $`o(k)`$ bits possible. In each row send the bin of the actual group using $`s=\lfloor p/t\rfloor`$ bits with $`2^s`$ nearly equal bins. These bins exist for large $H$ since $`s=\Theta(J)=o(\log H)`$. Report the requested bin name and its table bits. The reader knows the bin and can use any intersection with $S$. The first length is $`ts\le p`$, and the report length is

```math
s+\lceil H/2^s\rceil=o(k),
```

since $`H/k=\Theta(J)`$ and $`s=\Theta(J)`$. All exclusion symbols are ignored.

The simpler balanced cut test in [the list obstruction](menus.md) admits small common reports on that very partition. Here the added pair questions force the loss on the same partition. This rules out deducing a common report of length $`O(k)`$ for **arbitrary** covers by affordable classes satisfying (8). A stronger selection principle, or a first construction retaining more of the distributional argument, could still succeed.
