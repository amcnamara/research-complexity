# More remaining positions than symbols

Fix $`0\lt\varepsilon\lt1`$. For all sufficiently large alphabets $n$, the [adaptive global cost](adaptive.md#the-finite-game-at-any-length) with no side probes satisfies

```math
A_n(k+p,p)=C_n(k)\qquad
\left(0\le k\le n+(1-\varepsilon)\log_2\log n,\quad p\ge0\right).
```

Here unmarked logarithms are natural. In particular every **fixed** excess $k-n$ is covered for sufficiently large $n$, uniformly in the number of extra questions. This is a hand proof. It needs no numerical ordinary covering estimates. It does not specify how large $n$ must be.

The result rests on the following quantitative statement. Let $U=U(n)$ be a positive integer with

```math
U=o\left((\log n/\log\log n)^2\right).
```

If $`k\ge n`$, $`m\le n+U`$ and $`m\lt C_n(k)`$, then for all sufficiently large $n$, every list of $m$ rows has $`|X(P)|\lt n^k`$. The [necessary test](capacity.md#a-necessary-covering-by-lists) therefore rules out such a budget. For this test a single canonical label supplies every reply, which is consistent on identical questions and is legal on its whole box. A decoder required to work against arbitrary witnessed calls must work against these choices. The ordinary upper strategy accepts unrelated witnesses. Nothing in the proof puts a common-label restriction on that strategy.

## Reduction to short lists of varying positions

Use the notation of [the surplus test](surplus.md#setup-and-large-multiplicities). For $`m\le k`$ use $`s=|X(P)|\le n^{k-1}`$. Otherwise put $`q=m-k`$, so $`1\le q\le U`$, and strip constant positions, leaving $d$ positions.

* If $`d\le k`$ then $`s\le n^k-(n-1)^k`$. Here $`k=n+o(n)`$ so the relative shortfall is bounded away from zero.
* If a digit occurs at least $q+1$ times in a varying position, replace the list by the smaller list from the [large-multiplicity reduction](surplus.md#setup-and-large-multiplicities), at additive cost at most $`n^{k-1}`$ in the count. Over at most $U$ such steps this costs $`o(n^k)`$. Recompute $q$ and strip constants after each step.
* Assuming maximum multiplicity $`H\le q`$, if $`d\ge m`$ the [minimal sublist argument](surplus.md#too-many-positions-for-the-rows) gives $`s\le\sum_{j\le q,\,j\ge1}\binom mj n^{j-1}=n^{O(U)}=o(n^k)`$.

It remains to show $`s=o(n^k)`$ when $`k\lt d\lt m`$ and $`H\le q`$. Write $h=d-k$ and $t=h+1$, so $`1\le h\lt q`$.

## Two exceptional sets

In each column refine the partition of the rows by digit until there are exactly $n$ nonempty classes. Do this by splitting off one singleton row at a time. This is possible since $m\ge n$. Keep the **original digit** on each class. At most one nonsingleton class in a column bears any given digit. At most $U$ classes are nonsingletons and at most $2U$ rows are in such classes, since the sum of class sizes minus one per class equals $`m-n\le U`$. A class is blocked by a word $w$ if its digit equals the corresponding entry of $w$.

Discard the following words from consideration.

1. Words at Hamming distance at most $4U$ from a row. There are at most $`m\sum_{i=0}^{4U}\binom di (n-1)^i=n^{O(U)}=o(n^k)`$ such words for large $n$.
2. Words blocking a nonsingleton class in at least $`B=\lceil(\log n)^4\rceil`$ positions. Their fraction among all $n^d$ words is at most
   $`\binom dB(U/n)^B\le(2eU/B)^B`$ for large $n$. Multiply this by $`n^{d-k}\le n^U`$ to see that their number is $`o(n^k)`$. Indeed $`U\log n=o((\log n)^3)`$ while $`B\log(B/(2eU))`$ grows faster than $`(\log n)^4`$.

Let $W$ be the remaining words in $X(P)$.

**Consequence of distance.** For any $`w\in W`$ we cannot use at most $2U$ distinct positions to meet disjoint groups of rows at unblocked digits with total surplus at least $q-h$, where a group of size $g$ earns $g-1$. Such a choice on $a$ positions leaves at most $`m-a-(q-h)=d-a`$ rows. Try matching them to unused positions where they differ from $w$. A Hall failure on $j$ rows forces all those rows to agree with $w$ at some unused position, so $`j\le H\le U`$. Any one of these rows differs from $w$ in at most $`a+j-1\lt4U`$ positions, excluded above. The matching thus exists, giving an index avoiding $w$ and meeting all rows, impossible.

In particular the [surplus sampling](surplus.md#sampling-the-surplus) applies to $W$ **with zero exceptions**. For every assignment on $k$ chosen positions a word blocking fewer than $t$ units would give the forbidden surplus using at most $q$ nonsingleton groups. From any $b\le t$ prescribed positions and digits we therefore have

```math
|\{w\in W:\text{all prescriptions hold}\}|
\le(q/t)^{t-b}n^{k-1}.
```

Use the same double count for just $t-b$ more stages, using positions outside those already prescribed. For $`h\le4\sqrt U`$ this already suffices with $b=0$, since $`(4\sqrt U+1)\log(2U)=o(\log n)`$.

## Recording the large unblocked groups

Suppose $`h\gt4\sqrt U`$ and fix $`w\in W`$. Set $`g=\lfloor h/2\rfloor`$. Order the refined classes in any fixed way. Start with no selected positions and no covered rows. Repeatedly take the first unblocked class on an unused position containing at least $g+1$ as yet uncovered rows. Add its position to $I$ and its new rows to $R$. Stop when no such class exists.

Let $`l=|I|`$. Each selection earns at least $g$ surplus. The consequence of distance shows that $`lg\lt q-h`$, since otherwise the first crossing would use at most $q$ positions. In particular $`l\lt\sqrt U`$, $`g+l\le h`$ and $`|R|-l\lt q-h`$.

The sequence of selections has few descriptions. At each step consider only classes meeting the size and unused-position requirements, before checking their digits. At most $B$ of these can be blocked since each blocked nonsingleton uses a different position. Thus the rank of the chosen class in this list is at most $B+1$. Sending the ranks and a stop symbol determines $I$ and $R$ exactly from $P$ and the fixed order. The number of sequences is at most $`(B+2)^{\lceil\sqrt U\rceil+1}=n^{o(1)}`$.

For a fixed sequence consider the positions outside $I$ with any class having more than $g$ rows outside $R$. Write $F$ for that set. At each such position the class must be blocked, by termination. If incompatible digits are required there is no such word. Otherwise all of $w$ on $F$ is specified by the sequence.

## Why almost all the required positions are forced

We claim $`|F|\ge h-l+1`$. Otherwise take $k$ positions outside $`I\cup F`$, possible since $d=k+h$. Choose a set $S$ of $g$ rows outside $R$ which are singleton classes on every position blocking a nonsingleton. At most $`2UB+|R|=o(n)`$ rows are excluded, so this is possible. The choice of $S$ here can depend on $w$. It need not be recorded.

On each of the $k$ positions modify the partition as follows.

* Restrict it to the rows outside $`R\cup S`$. Split any remaining blocked class into singletons. In a column requiring such a split there were at most $g$ members of that class outside $R$, since the position lies outside $F$. Removing $S$ freed $g$ distinct singleton classes there, so after splitting there are still at most $n$ classes.
* Label these classes injectively by the $n$ symbols and put the deleted rows back with arbitrary symbols. This gives an ordinary $m$-row list on $k$ positions. Any group of at least two undeleted rows agreeing at one position here agrees on an **unblocked original digit** there.

Since $`m\lt C_n(k)`$, an index meets every row of this modified list. Assign each row to a meeting, using all $k$ positions as in [the surplus count](surplus.md#sampling-the-surplus). This gives $q$ surplus in at most $q$ nonsingleton groups. Removing $`R\cup S`$ again decreases that surplus by at most $`|R|+g`$. Keep the surviving nonsingleton groups on their original unblocked digits. They use positions disjoint from $I$ and rows disjoint from $R$. Together with the greedy groups, the total surplus is at least

```math
q-|R|-g+|R|-l=q-g-l\ge q-h.
```

There are at most $`q+l\le2U`$ groups, contradicting the consequence of distance. This proves the claim.

For each sequence use $`b=\min(t,|F|)`$ prescribed positions from $F$. Then $`t-b\le l\lt\sqrt U`$. The zero-exception sampling bound gives at most $`U^{\sqrt U} n^{k-1}`$ words per sequence. Summing gives $`|W|\le n^{k-1+o(1)}=o(n^k)`$. Restoring the exceptional words and the earlier reductions proves the quantitative statement.

## Ordinary covers for the stated range

It suffices to treat $k=n+j$ with $`0\le j\le(1-\varepsilon)\log_2\log n`$. The [shorter lengths](capacity.md#general-short-lengths) are already exact. Put $a=j+2$. Use the $n-2$ constant words on the nonbinary digits and a binary covering array of strength $a$ on the $k$ positions. An index meeting the constant words has at most $a$ binary entries, so the array contains a row avoiding all of them. This is the same elementary construction as for [the case of two binary entries](surplus.md#the-ordinary-upper-bound-when-k-n).

Take $`\lceil2^a(a\log(2k)+1)\rceil`$ independent fair binary rows. A fixed pattern on $a$ positions is missed with probability at most $`\exp(-a\log(2k)-1)`$, and there are at most $`(2k)^a`$ patterns with their positions. Thus an array exists. The number of its rows is $`O((\log n)^{2-\varepsilon}\log\log n)=o((\log n/\log\log n)^2)`$. This supplies a uniform $U$ for every hypothetical short list in the stated range. The random argument exhibits existence of an ordinary cover. The decoder may fix it deterministically.
