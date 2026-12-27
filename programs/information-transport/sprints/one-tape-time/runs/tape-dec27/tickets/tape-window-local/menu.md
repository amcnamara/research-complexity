# How much must the common preparation convey?

The [blank lower bound](blank.md) extends to many possible preparations. It gives an order match for **bits of preparation** in the fast sparse regime. The argument uses the same simultaneous substitution across a group of slots, separately on several possible starts.

Fix $`2\le M\le 2^N`$, $`h=\log_2 M`$ and $`n=N-\lceil h\rceil`$. Give a fixed deterministic machine a menu of $A$ initial tapes for this length. The menu can depend on $`N,M`$ and the preparations can have arbitrary size. Suppose that **every** $M$-word catalogue has some single menu entry serving it in the [positive timed experiment](proof.md) within $T$ steps. This imposes no requirements on a run using the wrong entry. Write $`B=\sqrt{T(1+\log_2 N)}`$. There are positive constants $`c_0,c_1`$ depending only on the control bound such that

```math
B\le c_0 n\quad\Longrightarrow\quad A\ge c_1 M n/B. \qquad (1)
```

In particular for at most $a$ consecutive advice bits, including variable lengths, $`A\lt 2^{a+1}`$, so in this regime

```math
a\ge h+\log_2 n-\tfrac12\log_2 T-\tfrac12\log_2(1+\log_2 N)-O(1).
```

For pairs in $`N\,\mathrm{polylog}(N)`$ time this requires at least $`\tfrac12\log_2 N-O(\log\log N)`$ bits. More generally if $`2\le M`$, $`h\le N^{1-\epsilon}`$ for fixed $`0\lt\epsilon\lt1`$, at the constructed time $`T=O(N(1+h+\log N))`$ this requires $`\Omega_\epsilon(h+\log N)`$ bits, matching [the upper order](proof.md). Indeed $`n=\Theta(N)`$ and $`T=O(N^{2-\epsilon})`$ asymptotically. The same lower order holds for $`T\le N^{2-\delta}`$ with any fixed $`\delta\gt0`$ and $`n=\Theta(N)`$. Singletons need no preparation for positive closure. For large $T$ the [single blank start](blank.md) already suffices.

## A balanced record

Take $`c_0`$ sufficiently small. We have $`N\le T\le N^2`$ in the stated regime, and $n$ is large. Fix a prefix of $`\lceil h\rceil`$ bits and work with its $`2^n`$ continuations. For one start, label any word that fails to accept on the marker within $T$ by a failure flag. For other words form the following record.

Use the tiles and slot visits of [the single substitution](blank.md) with $`w=\lceil B\rceil`$ and $`H=\lfloor n/2\rfloor`$. Keep **all** steps, including those before the suffix. Only suffix consumptions count toward the local part number. The total number of visits is at most $`1+T/w+F`$ with $`F\le n/H`$. Each slot consumes at most $H$ suffix bits. List *all* the slot records with absolute ports, flags and snapshots as before. Add the duration, number of slots and a selection bit per slot. In any fixed order select whole slots until at least a quarter of the suffix has been consumed by the selected slots. Their combined set $J$ of suffix positions is determined by the record and satisfies

```math
n/4\le |J|\le 3n/4.
```

For equal success records, the selected visits of the second word can jointly replace those of the first word using the first as the reference. At every selected interval the absolute ports match. Within each tile each selected part starts on common or recorded contents and restores the reference contents on exit when later used. Between parts in the same tile the donor may change and these snapshots still give the required cell transfers. Different tiles have disjoint writes. Stalls transport a single exposed bit up to its advance as in the single-slot proof. The common prefix never changes. The result accepts with the second suffix on $J$ and the first on the complement. Equal duration is included. This construction uses no closure assumption yet.

All records, including failure, can be padded to at most $`C B`$ bits for a fixed $C$. Indeed the sum of the prices of headers, visits and snapshots is

```math
O\big((1+T/w+F)(1+\log N)+2wF\big)=O(B).
```

Here $`T\ge N`$ absorbs the fixed overhead, and each part boundary pays for at most two snapshots. The menu is common, so no initial tape must be described.

## One pair defeating a group

Take any group of at most $`g=\lfloor n/(16CB)\rfloor`$ starts, increasing $C$ to at least one. We can take $`c_0\le 1/(32C)`$ so $`g\ge 1`$. For each suffix form the vector of its records for this group. Some vector class has size at least $`2^{15n/16}`$. Fix one suffix in the class. Each successful entry in the vector defines a set $J$. At most $`2\cdot 2^{3n/4}`$ suffixes in the entire cube agree with the fixed one on $J$ or on its complement. Since $`2g\,2^{3n/4}+1\lt 2^{15n/16}`$ for large $n$, there is a second distinct suffix in the class differing on **both sides for every successful entry at once**. Failure entries miss the required acceptance, and each successful entry admits a splice giving a third word under this prefix.

## One catalogue defeating all groups

If $`A\le \lfloor M/2\rfloor g`$, partition the menu into at most $`\lfloor M/2\rfloor`$ such groups. Assign each group a distinct prefix of $`\lceil h\rceil`$ bits. Choose the two words just proved to exist under that prefix. Complete to size $M$ with words on unused prefixes. With $G$ groups this takes $`M-2G`$ fillers and at least $`M-G`$ other prefixes are available. Every third word produced by a successful entry lies under its own group's prefix and was excluded. Thus no menu entry serves the resulting catalogue, a contradiction. As $`g\ge n/(32CB)`$ this proves (1).

The pairs do not need the same splicing pattern across starts. They only need a common record for each separate start. The catalogue is then fixed before the successful menu entry is chosen. This argument charges no computation for choosing an entry and uses no outside-word soundness. It is a worst-case statement across catalogues, with no lower bound on advice for a designated family.
