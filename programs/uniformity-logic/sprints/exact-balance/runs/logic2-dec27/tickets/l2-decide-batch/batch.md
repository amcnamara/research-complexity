# Recovering every promised bit in a sparse block

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Walk](walk.md) · [Machine costs and limits](table.md) · [Tests and prior work](checks.md) · candidate for independent review

**Yes, conditionally.** The per-table error guarantee suffices for a positive sparsity exponent even when $`\eta+\gamma\lt1`$. One table can test many candidate lengths per query by asking for a single length with enough successful samples. This makes a low length hard to recognize if it often occurs alongside a length of intermediate fraction. We count **every** fraction above a low threshold as a potential obstruction. The decoder uses a majority within each containing group, then outputs one only if **all** those groups voted one. A low length only needs one favorable group. The decoder never needs to know which one.

## Assumption and conclusion

Use exactly the [per-table premise](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers) $`G_{\eta,\gamma}`$ for fixed positive rationals $`\eta,\gamma`$. Write $`I_N=[N,2N)\cap\mathbb Z`$ for dyadic $`N=2^n`$. For a valid [CLOCK table](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) $e$, let $`p^\zeta_e(r)`$ be the fraction of words of length $r$ with some legal path accepting by

```math
 D_\zeta(r)=2^{\lfloor(1+\zeta)\log_2(r+1)\rfloor}. \qquad (7)
```

Time zero and the last tick count. A word counts only once. Assume one deterministic procedure on separated inputs $`1^L,v`$, with common time bound $`2^{O(L+1)}`$. For every sufficiently large dyadic $W$ and **each** valid table $v$ of length at most $`\eta\log_2 W`$, there are at most $`A W^{1-\gamma}`$ promised errors over $`L\in I_W`$. The correct reply is zero for $`p^\eta_v(L)\le1/3`$ and one for $`p^\eta_v(L)\ge2/3`$. Either reply is allowed in between. The onset and finite coefficient $A$ are uniform. The sets of errors may depend arbitrarily on the table.

**Sufficient tradeoff.** Fix a real $`1/2\le\theta\lt2/3`$ and rationals satisfying

```math
 0\lt\xi\lt\eta,\qquad
 a\ge0,\qquad 0\lt b\le\min(1/2,\gamma),\qquad
 \kappa=a+b\le1,\qquad
 \beta\gt0,\qquad C(\beta+2a)\lt\eta . \qquad (8)
```

Here $`C\ge1`$ is an absolute [description constant](table.md#literal-bits). For $`b=\gamma`$ the construction may use a fixed upper bound on $A$ in choosing one constant. Strict inequality needs no error constant. The stated implication is existential even if that bound is unknown.

One deterministic procedure on $`1^r,e`$ in common time $`2^{O(r+1)}`$ works on **every** sufficiently large dyadic block $`I_N`$ and **every** valid $e$ of bit length $`k\le\beta n`$ satisfying

```math
 S=\{i\in I_N:p^\xi_e(i)\gt\theta\},\qquad |S|\le N^\kappa . \qquad (9)
```

It answers zero at each $`r\in I_N`$ with $`p^\xi_e(r)\le\theta`$, and one at each $r$ with $`p^\xi_e(r)\ge2/3`$. Thus it answers all original promised cases at the target deadline, with a stronger low guarantee. It need not output $S$. The whole vector costs $`2^{O(N)}`$, including construction, calls and decoding. No list, error indicator, randomness or free preprocessing is supplied. Only the common upper bound in the hypothesis over lengths and table sizes is used. No graph image is needed for this implication.

* For $`a=0`$ a single pooled table per source covers $`\kappa=b`$. It is the same literal table across blocks. For example $`b=\min(\gamma/2,1/2)`$ always works. The same procedure covers **every fixed table** once its length fits, with eventual guarantees if (9) holds eventually. One can choose $`\beta=\xi`$ sufficiently small or set the source deadline and width exponents separately.
* For $`a\gt0`$ there are $`O(N^{2a})`$ tables per source. Even $`\kappa\gt\gamma`$ is possible for $`\gamma\le1/2`$ by taking small positive $a$ and then $`b\lt\gamma`$ sufficiently close to $`\gamma`$. In particular $`\kappa=\gamma\le1/2`$ can be obtained without a bound on $A$ by splitting off a small $a$ when the width has slack.
* For gap decision it also suffices that $`\sum_{i\in I_N}(p^\xi_e(i)-1/2)_+^d\le N^{\kappa_0}`$ for fixed $`d\gt0`$, $`\kappa_0\lt\kappa`$. At $`\theta=7/12`$ there are at most $`12^d N^{\kappa_0}\le N^\kappa`$ exceptions eventually. This gives a consequence of numerical centering alone under this shell premise, even for arbitrary unrelated half sets. Compare the [different clock and density assumption](https://github.com/amcnamara/research-complexity/blob/d13218b8196cb20c058d86a8e760588f893aba67/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-center/reference.md#scope). There is no inference of general fraction estimation here.

## Two uses of polynomial evaluations

For each positive $`s\in\{a,b\}`$ let $`d_s=\lceil1/s\rceil`$, $`U_s=8d_s 2^{\lceil sn\rceil}`$. Take the first prime $`q_s\gt U_s`$. Bertrand's theorem gives

```math
 8d_s N^s\lt q_s\le 2U_s\le32d_s N^s. \qquad (10)
```

Use the $`d_s`$ digits in base $`q_s`$ of $`i-N`$ starting with the units digit as ascending coefficients of $`P_i^s`$ over the prime field. Pad with zeros. There is room since $`q_s^{d_s}\ge N`$. Distinct labels give distinct polynomials. Define

```math
 H^s_{x,y}=\{i\in I_N:P_i^s(x)=y\},\qquad
 0\le x,y\lt q_s. \qquad (11)
```

A label occurs in $`q_s`$ rows. Any pair of distinct labels occurs together in at most $`d_s`$ rows by the root bound on their difference. This is the classical [Kautz–Singleton construction](checks.md#external-comparisons).

**Outer groups.** If $`a=0`$ use only $`G=I_N`$. Otherwise use all the groups $`G=H^a_{x,y}`$. Give each indexed group one table. A fixed $`i\notin S`$ belongs to at least one group with $`|S\cap G|\le N^b`$. For $`a=0`$ this is (9). For positive $a$, sum over all groups containing $i$ to get

```math
 \sum_{x=0}^{q_a-1}|S\cap H^a_{x,P_i^a(x)}|
 \le d_a|S|\le d_aN^{a+b}\lt q_a N^b/8 . \qquad (12)
```

This is an existence statement for each low label separately. In [Pools.lean](Pools.lean) the integer capacity in `light` may be taken as $`\lfloor N^b\rfloor`$, which is at least $`N^b/2`$. Crowded groups can give the wrong answer for that low label.

**Inner rows.** Put $`q=q_b`$. Use a fixed power of two $`c_0\ge\max(4,(32d_b)^2)`$, with one further restriction below. Set $`W=c_0N`$, $`R=\lfloor W/q^2\rfloor`$. Since $`2b\le1`$, we have $`q^2\le W`$ and $`R\ge1`$. For a fixed outer group use the lengths

```math
 L=W+jq^2+xq+y,\qquad 0\le j\lt R,\qquad 0\le x,y\lt q. \qquad (13)
```

All are distinct within $`I_W`$. Ignore the tail. The **same** table for $G$ at each such input length uses the pool $`G\cap H^b_{x,y}`$. It infers the block and row from $L$. No repetition index is stored in the description. Each $`i\in G`$ has weight $`w=qR`$ among these lengths.

## The bit read at a row

Use the [threshold walk](walk.md) on the first $`4N`$ bits of the input of length $L$, ignoring the rest. Its accepted-prefix sets at lengths $i$ are exactly the word sets for $`p^\xi_e(i)`$. Accept if **some** member of the pool passes the threshold of successful indices on this seed. A branch can choose that member and witness enough indices. All such tests share the seed. By the [literal table bounds](table.md), the table fits $`\eta\log_2 W`$ and this event is realized exactly through the unchanged $`D_\eta(L)`$, uniformly on all sufficiently large blocks.

By the population lemma the table's fraction is at most $`1/12`$ on a pool disjoint from $S$, and at least $`11/12`$ on a pool containing any label with fraction at least $`2/3`$. In the first case the union bound includes every alternative label. In the second case a single high label suffices. A pool meeting only intermediate members of $S$ among its exceptions may return either bit at **every** copy.

## Decoding against edits

For each $G$ and $`i\in G`$, take the strict majority over the $w$ incident slots in (13), assigning ties zero. Output one at $i$ precisely if every containing group's majority is one. This decoder depends only on the given input and the actual replies.

Let $E$ count promised errors for this group's table among used lengths. By (10) and the premise, eventually

```math
 8qE\le W,\qquad
 w=q\lfloor W/q^2\rfloor\ge W/(2q),\qquad E\le w/4 . \qquad (14)
```

Indeed $`8qE/W\le256d_b A c_0^{-\gamma}N^{b-\gamma}`$. For $`b=\gamma`$ take $`c_0^\gamma\ge256d_b A`$. The weight bound uses $`\lfloor t\rfloor\ge t/2`$ for $`t\ge1`$.

* A high $i$ forces the high promise on every incident slot of every containing group. At least $`3w/4`$ replies are one in each group, so the output is one.
* For $`i\notin S`$ choose a group from (12) or the single group. Within it, at most $`d_b R |S\cap G|\le d_b R N^b\le w/8`$ incident slots can also contain a member of $S$. Even giving all of those a one and spending the entire budget on the others leaves at most $`3w/8`$ ones. This group forces output zero.

There is no union bound on errors across tables. Even perfectly coordinated errors obey (14) within each table. The [Lean checks](Pools.lean) use one shell per inner matrix, setting $`m=1`$ in `copies` and `noise`. The union of slots meeting potential distractors is counted in `low`.

There are $`O(N^{1+2a})`$ procedure calls, all of length $`O(N)`$ including the description. One may scan every used row against every label and maintain the vote counts and final conjunctions by polynomially many tape sweeps. Block arithmetic and listing the descriptions cost polynomial time. Work tapes of each call can be cleared within its time bound up to a constant factor. All this stays within one $`2^{O(N)}`$ bound. On single-length input determine $N$ from $r$ and read out that entry. After reading $`1^r`$ cap the description scan at $`\lfloor\beta n\rfloor+1`$ bits. Return a dummy bit on invalid, too long or ill-sized inputs. Early blocks need no correctness guarantee.

One slot can protect many labels, outside the [direct-copy limitation](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/lengths.md#limitation-of-direct-repetition). This is a sufficient region. Neither optimal tradeoffs nor general recovery without (9) follow from this argument.

## A matching exponent for one collection of disjunctions

Here is a finite control on the tradeoff. Give the decoder only a fixed layout and its replies. There are $N$ labels, each empty or full, with at most $d$ full. Each row reports the disjunction on a fixed subset of labels, as the threshold pools above do on these extremes. Count repeated rows separately. Allow $m$ collections of at most $W$ rows each, with arbitrary flips of up to $E$ replies **in each**. Require exact recovery for all these populations and flips. Suppose $`1\le d\le N`$ and $`E\ge0`$ are integers. Put $`F=mW`$ and

```math
 h=\min\big(d,\max(0,N-\lfloor F/(2E+1)\rfloor)\big).
```

Then necessarily

```math
 d(2E+1)\le F,\qquad
 \sum_{j=0}^{h-1}(d-j)\le F . \qquad (17)
```

Any two admissible supports must differ in more than $`2E`$ clean replies in **some one** collection. Otherwise split the differing positions in each collection into two parts of size at most $E$, giving a common perturbed report. Fix a support of size $d$. Deleting any one of its labels changes precisely the rows meeting the support at that label alone. These changed sets are disjoint across deletions. This proves the first bound.

At least $h$ distinct labels have at most $`2E`$ singleton rows each over all collections, by counting those rows. Take $h$ such labels in order. When $j$ have already been taken, consider the next label. At least $`d-j`$ **non-singleton** rows through it must avoid the earlier labels. Otherwise pick one other member of every such row. These picks together with the earlier labels have size at most $`d-1`$ and meet every non-singleton row through the next label. Adding that label could change only its singleton rows, a contradiction. The rows charged at successive steps are disjoint. This proves the second bound, a version of the [classical disjunct-matrix argument](checks.md#external-comparisons) with a separate charge for private rows.

In particular let $`W=\Theta(N)`$, $`E=\Theta(N^{1-\gamma})`$ with $`0\lt\gamma\lt1`$, and $`m=O(N^\sigma)`$ with $`0\le\sigma\lt1-\gamma`$. The first bound gives $`d=O(N^{\gamma+\sigma})=o(N)`$, so eventually $`h=d`$. The second then yields

```math
 d=O\big(\min(N^{\gamma+\sigma},N^{(1+\sigma)/2})\big).
```

For one collection the exponent $`\min(\gamma,1/2)`$ in (8) is therefore sharp in this finite model. For $`\sigma=2a`$ and $`\gamma\ge1/2`$ the exponent $`1/2+a`$ also matches when the width and collection conditions hold. There is a gap in general for several collections. If the budget is bounded, singleton repetitions alone can work with a sufficiently large length multiplier.

This comparison allows all supports, adversarial flips and only the specified disjunction reports. A table description can disclose the answer on simple supports. Neither realizability of arbitrary populations by one short source nor a limitation on other queries or unrestricted computation is asserted.
