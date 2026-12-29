# When the remaining length equals the alphabet size

**Theorem.** On the [cycle family](lines.md#removing-the-graph-and-the-tests) with $n\ge3$ symbols, for every $p\ge0$ the exact combined budget with $p$ adaptive global questions and no other probes is

```math
A_n(n+p,p)=C_n(n).
```

In particular even increasing the support and adding one call for each extra block cannot improve on the [one-call result](lines.md). The [shorter lengths](capacity.md#general-short-lengths) give equality for all $`k=r-p\le n`$. This argument needs no external numerical covering premise.

We also obtain the following lower bound in a longer range. If $`n\ge256`$, $`n\le k\le2n`$ and $`Q=\lfloor(3/2)\log_2 n\rfloor`$, then

```math
A_n(k+p,p)\ \ge\ \min\{C_n(k),k+Q+1\}.
```

The inequality comes from a test of assignments meeting all rows. The central feature is that the test selects a digit proportionally to the **extra rows** it meets. It can still select a fresh position after previously selected ones have been fixed. The choices in this counting argument do not change the adversary or assume common witnesses in the positive direction.

## Setup and large multiplicities

Use the [necessary count](capacity.md#a-necessary-covering-by-lists), so the task is to exclude $`s=|X(P)|\ge n^k`$ for a list $P$ of $`m\lt C_n(k)`$ rows. Throughout $k\ge n$. Strip constants from the list, leaving $d$ varying positions and the same $s$. A word $w$ is in $X(P)$ precisely if there is **no** index avoiding $w$ at every position and meeting each row of $P$ somewhere.

If $`m\le k`$, [the raw bound](capacity.md#general-short-lengths) gives $`s\le n^{k-1}`$. Otherwise put $`q=m-k\gt0`$ and assume $q\lt k$ as in all applications below. For $`d\le k`$, $`s\le n^k-(n-1)^k`$ by [the missing box](fibres.md#the-count-with-a-strict-shortfall).

Let $H$ be the greatest multiplicity of any digit in any varying position. If $`H\ge q+1`$, split at that position. After deleting the most frequent digit there are at most $k-1$ rows, and after deleting the second most frequent there are at most $m-1$. Thus the [section formula](capacity.md#counting-in-any-dimension) gives

```math
s\le(n-1)n^{k-2}+s',
```

where $s'$ is the count for a strictly shorter list with the same strict shortfall assumption. In the next two sections assume $`H\le q`$ and $d\gt k$.

## Too many positions for the rows

If $`d\ge m`$ we claim

```math
s\le\sum_{j=1}^q\binom mj n^{j-1}.
```

For $`w\in X(P)`$ choose a minimal sublist $R$ still handling $w$. Join each row of $R$ to positions where it differs from $w$. Matching all rows to different positions would give an index avoiding $w$ and meeting every row, so Hall's theorem gives a subset of rows with positive deficiency. Choose $S$ maximizing $`|S|-|N(S)|`$, where $N$ denotes neighbours in this bipartite graph only.

All rows outside $S$ can be matched to positions outside $N(S)$. Otherwise Hall's theorem supplies a set $T$ of outside rows with $`|N(T)\setminus N(S)|\lt |T|`$, increasing the deficiency on adjoining $T$ to $S$. If $S$ were proper, minimality would allow an index avoiding $w$ and meeting every row in $S$. All its meetings with these rows lie in $N(S)$, so we can change the outside entries to meet the remaining rows by the matching. This is impossible. Thus $S=R$ and at most $`|R|-1`$ positions differ from $w$ on any row of $R$.

Every position constant on $R$ must have that same constant in $w$, by the [constant-position test](capacity.md#counting-in-any-dimension). Since $`d\ge m`$, some position is constant on $R$ and is varying on $P$. Consequently $`|R|\le H\le q`$, and for each such sublist of size $j$ at most $`n^{j-1}`$ words are possible. Summing gives the claim without a dimension cutoff.

## Sampling the surplus

Suppose $`k\lt d\lt m`$. Set $`t=d-k+1`$, so $`2\le t\le q`$. The bound we need is

```math
s\le n^{k-1}(q/t)^t+M\sum_{i=0}^{t-1}(q/t)^i,\qquad
M=m n^q\sum_{j=0}^{q-1}\binom{d-q}{j}(n-1)^j.
```

At each stage fewer than $t$ coordinates have already been specified. Choose $k$ other positions. Since $`m\lt C_n(k)`$, some index on these positions meets every row. Assign each row to one meeting. We may ensure all $k$ positions receive a row. If a position is empty, move one row there from a position with at least two rows and set its index digit to the moved row's digit. Each group of assigned rows still agrees at its own position.

Make $q$ units by taking a group of size $g$ with multiplicity $g-1$, each copy naming the group's position and digit. Let $J$ be the set of positions of nonsingleton groups, so $`|J|\le q`$. A word $w$ blocks a unit if its entry at that position equals the named digit.

**Claim.** With at most $M$ exceptions, every $`w\in X(P)`$ blocks at least $t$ units. If fewer are blocked, set the index entries on the unblocked nonsingleton groups to meet all their rows. Using $u$ positions in this way meets at least $`u+q-(t-1)`$ rows, leaving at most $`k+t-1-u=d-u`$ rows. Try matching those rows to the unused positions where they differ from $w$. A successful matching meets all the rows while avoiding $w$, an impossibility.

Hence a nonempty subset of $j$ remaining rows has fewer than $j$ available neighbours. There are at least $j$ unused positions, so at some position they all agree with $w$. Thus $`j\le H\le q`$. Take any one of these rows. Outside $J$, $w$ differs from it in at most $j-1$ positions. Enlarge $J$ once to a fixed set of size $q$ and count all choices of that row, the $q$ free entries, and at most $q-1$ changes elsewhere. This gives $M$. The exceptional set can depend on the chosen assignment.

**Iteration.** Keep any current subset of $X(P)$ satisfying the specifications so far. Discard the current exceptions. Counting pairs of remaining words and units they block gives at least $t$ times the number of remaining words. The same count is the sum of the $q$ child counts after prescribing the position and digit of each unit. If each child has size at most $B$, the parent has size at most $`M+qB/t`$. Repeated units are counted with multiplicity. Every child has specified one **fresh** position. After $t$ stages there are at most $`n^{d-t}=n^{k-1}`$ words per child. Expanding the recurrence proves the bound.

[Surplus.lean](Surplus.lean) checks this double count and iteration for a branching certificate, using integer division. The choice of positions, the Hall bound on exceptions and the final cardinality supply its premises by hand.

## Applying the count

First suppose $n\ge256$, $`n\le k\le2n`$, $`1\le q\le Q`$. Then $`Q\le n/20`$ since $`(3/2)\log_2 n/n`$ decreases in this range and is $12/256$ at its start.

* The small-dimension bound divided by $n^k$ is at most $15/16$, since $`(1-1/n)^n\ge1/4`$ for $n\ge2$. The latter expression increases by concavity of $`\log(1-x)`$ and its zero value at zero.
* Both the sum for $`d\ge m`$ and $M$ in the sampling bound are at most $`n^{4q}`$. Indeed $`m\le3n\le n^2`$, $`d-q\le k\le2n`$ in the sampling case, and $`\binom bi\le b^i`$. For $M$ this gives $`M\le3nq\,n^q(n^3)^{q-1}\le n^{4q}`$. For the sublist sum use $`q(n^2)^q n^{q-1}`$.
* Calculus gives $`(q/t)^t\le\exp(q/e)\le n^{27/32}`$ using $`e\gt8/3`$ and $`\log 2\gt2/3`$. The first term in the sampling bound is below $n^k/2$, and the total error is at most $`n^{4q+2}\lt n^k/16`$.
* Each use of the large-multiplicity reduction adds at most $`1/n`$ in normalized units and decreases the list length. At most $Q$ such reductions add at most $1/20$. Since $`15/16+1/20\lt1`$, all cases give a strict shortfall.

This proves the stated longer-range estimate.

## The ordinary upper bound when $k=n$

Let $u$ be the least integer at least four with $`\binom{u-1}{\lfloor u/2\rfloor-1}\ge n`$. Use $n-2$ constant words for digits other than zero and one, and $u$ binary words. Form the $n$ binary columns from different subsets of $`\{1,\ldots,u\}`$ of size $`\lfloor u/2\rfloor`$ containing the first row, putting ones on those subsets. Every pair of columns contains all four binary patterns. Indeed their intersection contains row one, both differences are nonempty, and their union has size below $u$. To meet all the constant words an index must use at least $n-2$ positions, leaving at most two binary entries. A binary word avoids both. This is the strength-two covering array construction, compare Adriaensen et al., [v1, Proposition 8 and Corollary 9](https://arxiv.org/pdf/2602.01080v1#page=6).

Consequently $`q\le u-3=:b`$ under strict shortfall. For $`n\ge256`$ this implies $`q\le Q`$. If $`b\le11`$ it is immediate. Otherwise minimality gives $`n\gt\binom{b+1}{\lfloor(b+2)/2\rfloor-1}\ge2^b/(b+2)`$, since this coefficient is at least half the largest. And $`2^{b/3}\ge b+2`$ from $b=12$ onwards by induction. Thus $`n\gt2^{2b/3}`$.

For $`9\le n\le255`$ run `python3 -B surplus.py`. The [script](surplus.py) substitutes the four bounds above in increasing $q$ from one to $b$. At each step it takes the maximum over the short dimension, the large-multiplicity reduction, the sublist count and all sampling parameters $`2\le t\le q`$. Even if a step lies beyond the actual ordinary minimum it is used only under a strict shortfall assumption, inherited by every shorter list. The largest resulting fraction of $n^n$ is $`256050101341/285311670611\lt0.898`$ at $n=11$.

## Small alphabets

The [earlier exact results](capacity.md) cover $n=3,4$. For $`5\le n\le8`$ the binary construction gives $`m\le n+3`$. The following direct argument works for $n\ge5$ throughout this short range. The raw bounds through $n+1$ rows are below $n^n$.

For a list of $l$ rows, $`4\le l\le n`$, any varying position with a repeated digit bounds its count by $`(2n-1)n^{l-3}`$, by deleting the two most frequent digits in the section formula. The same estimate holds if there are at least $l$ varying positions and all their entries are distinct within each column. Indeed in that case every word other than a row is met by the [distinct-position assignment](capacity.md#four-symbols-and-the-first-loose-count) while avoiding it, so there are at most $l$ witnesses.

With $m=n+2$ and $d\ge n+1$ the raw bound for a triple is $`(3n-2)n^{n-2}`$. Otherwise there are two disjoint double digits in any column. Either deletion retains $n$ rows with at least $n$ varying positions, since the multiplicity cap of two prevents other positions becoming constant. The preceding estimate gives at most $`(2n-1)n^{n-2}`$ across all sections. Including $d\le n$, the count for any short list through $n+2$ is therefore at most

```math
\max\{n^n-(n-1)^n,(3n-2)n^{n-2}\}.
```

For $m=n+3$ take $d\ge n+1$ since the smaller case is settled. If $H\ge4$, add $`(n-1)n^{n-2}`$ to the last display by the large-multiplicity reduction. The result is still strictly below $n^n$ for $n\ge5$. If $H=3$, the second largest multiplicity at that position is at least two. Deleting the triple leaves $n$ rows on at least $n$ varying positions. The second deletion leaves at most $n+1$ rows. Their bounds in the section formula give $`(2n-1)^2 n^{n-3}\lt n^n`$.

If $H=2$, two double deletions each leave $n+1$ rows on at least $n$ varying positions with multiplicity at most two. Split such a list again. There is a double digit. Removing it leaves $n-1$ rows on at least $n-1$ varying positions, with bound $`(2n-1)n^{n-4}`$. If possible use a second double digit for the other deletion. If there is just one double digit, choose a singleton row outside some repeated pair in another varying position. Such a pair exists by pigeonhole and there are $n-1$ singleton rows to choose from. Its deletion leaves $n$ rows with that repeated pair, hence bound $`(2n-1)n^{n-3}`$. Combining the two levels gives at most $`(2n-1)^2 n^{n-3}\lt n^n`$ again.

This finishes the comparison at $k=n$ in all ambient dimensions. To replay the Lean count, from the root run

```sh
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-global-symbols/Surplus.lean)
```

Lean 4.19.0 reports `propext` and `Quot.sound` for `add_word` and `iterate`. The inequalities and the other cases are hand deductions with the finite arithmetic indicated above.
