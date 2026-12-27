# A common decoder by removing sets of questions

Work in the [finite exact model](endpoint.md). Assume $`1\le p\lt bR`$, and put

```math
k=bR/p,\qquad T=p/(2b),\qquad H=\lceil\log_2(R/T)\rceil .
```

For $`p\ge bR`$ the [one-label result](endpoint.md) applies. All logarithms below are base two. The following bounds hold with one reader that only receives the observer's report and the question.

```math
\begin{aligned}
W(R,1,p)&=O\big(k\log(2k)+\log\log(R+2)\big) \quad (b=1),\\[0pt]
W(R,b,p)&=O\big(b k H+\min\{2^b k,H k\}\log(R+1)\big).
\end{aligned}
```

In particular the first bound is $`O(R^{1/4}\log R)`$ at $`p=\lfloor R^{3/4}\rfloor`$. This leaves a logarithmic factor over the indexing lower bound. The constants in these estimates are absolute.

The idea is to **fix some answers before building the supplier tree**. Each chosen set of questions has a common reporting rule for all suppliers. On the remaining questions every sufficiently large supplier class admits a profitable split. The supplier can then spend its entire budget reaching a class that uses a single label on the remainder. No part of the report must identify that class.

## The local test

Use $`K=2^b`$ labels. Restrict attention to a current question set $C$ and any nonempty $`F\subseteq X`$. Let $m$ be the triangular length on $`F\times C`$. Assign every question in $C$ incident to $F$ to its first supplier in a fixed order of $F$, ignoring empty blocks. The number of blocks is at most $m$ by pairing each representative with a question from its block.

For $`m\gt T`$ let $`L=R/2^j`$, where $`0\le j\lt H`$ is the unique index with $`L/2\lt m\le L`$. Set

```math
h=\lceil 2bHL/p\rceil .
```

For an observer value $y$ and a nonempty set $S$ of labels, let $`d(S)`$ count the blocks containing some question $z$ allowed by $`Q(y,z)`$ for which every label in $S$ gives an incorrect answer under $`D_2`$. The correct answer is $`D_1(y,z)`$. Test for a $y$ and a partition $`\mathcal S`$ of the labels into at least two nonempty parts with

```math
\sum_{S\in\mathcal S}2^{-b d(S)/h}\le1. \qquad (1)
```

If present, split the suppliers in $F$ by the part containing $`\beta(x,y)`$. A nonempty child for $S$ has triangular length at most $`m-d(S)`$ on $C$. Indeed all child suppliers miss the chosen incorrect questions by the separate identities. Append one such question per counted block, paired with its representative in increasing order, to a longest child list. This is the [local progress argument](../sb-triangular/upper.md#why-discarding-questions-releases-triangular-length). Rebuild the blocks at each test. All evaluations in the construction use fixed public tie breaking.

## Removing questions globally

Start at $C=Z$. While there is **any** nonempty $`F\subseteq X`$ with $`m\gt T`$ for which (1) fails for every $y$ and partition, choose one. Record the set of all questions in $C$ incident to this $F$, together with its blocks, and remove that whole set from $C$. It is nonempty. This process terminates by finiteness. Existence alone suffices and the search cost is unrestricted.

Write $`m_i,h_i`$ for the quantities at removal $i$, and $g$ for the number of removals. Concatenate the attaining lists in removal order. Later questions are missed by **every** supplier in each previously chosen set. This gives one triangular list on the original relation. Consequently

```math
\sum_i m_i\le R,\qquad
g\le2k,\qquad
J:=\sum_i h_i\le \sum_i(4bHm_i/p+1)\le6Hk. \qquad (2)
```

A label working on a block at removal time answers the same questions for **all** suppliers admitting them. Indeed the representative admits every question of the block, and $`D_1(y,z)`$ is independent of the supplier. The observer can therefore use these blocks without knowing the actual supplier. The immutable division of the questions tells the reader which code to use.

## Paying for the remaining tree

Now keep the final $C$ fixed. Starting at $X$ use (1) at every node of length $`m\gt T`$. Existence at every such node is precisely the stopping condition above. Each nonempty child loses at least one unit, because all terms of (1) are positive.

Within one band $`(L/2,L]`$ the potential $`2^{bm/h}`$ dominates the sum of the child potentials, using that band's $h$ even at its exits. Every exit costs at least one, so a single entry to this band produces at most $`2^{bL/h}\le 2^{p/(2H)}`$ exits. Count stopping at $`m\le T`$ as an exit too. Bands are visited in descending order and skipped bands need only one continuation. Thus at most $`2^{p/2}`$ classes reach $`m\le T`$.

On each, use the [one-label construction](endpoint.md#sufficiency-with-one-common-decoder) on $C$. It increases the number of leaves by a factor at most $`2^{bT}=2^{p/2}`$, including length zero. The supplier can send one of at most $`2^p`$ final leaf indices. The observer sends just $b$ bits for $C$, to be read by $`D_2`$. All descriptions of the removed sets are public. The other fields of the report depend only on $y$.

## One separate bit

Here $b=1$. In a removed set, each block has a working label, namely the representative's label for $y$. A permitted question either allows both labels or forces a bit. Two forced bits in the same block cannot disagree. Let $`a\le c`$ be the number of blocks forcing the less frequent and more frequent bits respectively, with fixed tie breaking. Use $`h=h_i`$. Failure of (1) gives

```math
2^{-a/h}+2^{-c/h}\gt1 .
```

If $a=0$, a constant label works everywhere. Otherwise $`1\le a\le h`$, and concavity of $`1-2^{-x}`$ on $`[0,1]`$ gives $`1-2^{-a/h}\ge a/(2h)`$. Thus $`c\lt h\log(2h/a)`$.

For each removed set send a flag for $a=0$, the majority bit and $a$ in $`\lceil\log(h+1)\rceil`$ bits for that last field. All these fields together take at most $3J$ bits. Given these fields, independently at each block in a nonconstant set use the minority bit with probability $`a/(2h)`$, otherwise the majority bit. The negative log of the success probability over that set is at most

```math
a\log(2h/a)+c\log\frac{1}{1-a/(2h)}
\le 3a\log(2h/a)\le6h.
```

Here $`-\log(1-u)\le4u`$ on $`[0,1/2]`$ and $`x\log(2/x)\le2`$ on $`(0,1]`$. In constant sets use the indicated label. A simultaneous draw therefore succeeds with probability at least $`2^{-6J}`$.

There are at most $R$ blocks in total by (2). Given the fields, only forced positions and their labels in nonconstant sets matter. At most $`D=\lceil J(1+\log(2J))\rceil`$ positions need specifying when $`J\ge1`$. Encode such a profile as a padded list from $`2R+1`$ symbols. Taking

```math
\left\lceil 2^{6J}\big(1+D\ln(2R+1)\big)\right\rceil
```

independent draws suffices. For a particular profile the failure probability is at most $`\exp(-1-D\ln(2R+1))`$. A union bound fixes a public list working for every realized profile for those fields. Use a separate list for each field vector, padding lengths to the same bound. The index costs $`O(J+\log\log(R+2))`$ bits. If $J=0$ omit these fields entirely. This proves the first bound. All random choices only prove existence of deterministic tables.

## Arbitrary label size

Two options suffice. First, failure of (1) for the singleton partition gives a default label failing on at most $`h_i`$ blocks in set $i$. List that label and at most $`h_i`$ exceptions with block numbers and working labels. Padding using block zero, the cost is at most $`bg+J(b+\lceil\log(R+1)\rceil)`$.

Alternatively use the [weighted table calculation, equations (3)–(5)](https://github.com/amcnamara/research-complexity/blob/ffc59b865a02e3e4ae3c8f6e8fe86808e992e9b0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-weight/proof.md#reports-when-no-split-is-possible). Here is the accounting with unbounded block counts. For each removed set send all $K$ counts $`d(\{l\})`$ in $`K\lceil\log(R+1)\rceil`$ bits. Define $`\pi_l`$ proportional to $`2^{-b d(\{l\})/h_i}`$. Independently per block draw a uniform threshold in $`(0,1/2)`$ and a uniform fallback label. On a question give the bit with $`\pi`$-mass at least one minus the threshold when one exists, otherwise the fallback label's answer.

The cited probability calculation requires a working label per block and failure of (1) for every partition, both guaranteed here. It uses neither the former bound on block count nor a comparison of $K$ with $`h_i`$. Specifically the sum of the blockwise worst losses of correct mass is at most $`h_i`$, and at most $`(4h_i/b)2^{-r}`$ blocks have minimum correct mass at most $`2^{-2b-r}`$ for integers $`r\ge1`$. Those two estimates give simultaneous success at least $`2^{-26bh_i}`$ for the set. Draw across all sets independently.

For fixed count fields there are at most $`3^{R2^K}`$ profiles. A type is a block and the vector of all $K$ decoder bits. Each type has either no permitted question or a unique required bit by the working label. As above, a list of $`\lceil 2^{26bJ}(1+R2^K\ln 3)\rceil`$ independent draws per field vector suffices by a union bound. Its index takes $`O(bJ+\log(R+1)+K)`$ bits. Include the counts, choose the shorter of the two complete formats in advance, and add $b$ bits for the remaining tree. Using (2) proves the second bound.
