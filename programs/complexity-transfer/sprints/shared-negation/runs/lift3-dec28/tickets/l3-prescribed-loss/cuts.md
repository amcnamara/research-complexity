# How far the common-cut estimate can be from the word cost

Use [the order, matching, loss and disjoint interval quantity](packing.md) of (1)–(2). All logs are base two. For a group of pairs, a common cut is a gap in the position order crossed by every pair in the group. Let $J$ be the minimum of $`\sum_i\log(1+s_i)`$ over all partitions into groups admitting a common cut, with group sizes $`s_i`$. For $`r\ge1`$,

```math
              1\le\frac JF\le\log\log(1+r/F)+O(1).                  \qquad (7)
```

The coefficient one is sharp. A family with $`r=2^n-1`$ has $F=n$ and $`J=n\log n+O(n)`$. The [shared sum](packing.md#one-sum-and-one-parity-per-group) gives **actual list loss** $`\lambda=\Theta(n)`$ there, so $J$ fails as a constant-factor estimate of that loss. The gap also occurs with a binary tree of nested groups alone.

## Upper bound for every order

For the lower inequality of (7), take any disjoint collection. A group can contribute internal pairs to at most one of its intervals, since the group's cut would have to be inside that interval. Apply $`1+\sum s_i\le\prod(1+s_i)`$ within each interval and take the two optima.

For the upper inequality use the exact real prefix score in the current subproblem, retaining just the wholly internal pairs. If its final score is $`Q\gt0`$, take the first position at which its prefix score exceeds $Q/2$. This position is a second endpoint. Put all pairs crossing the gap just before it in one group. Recurse on the two sides. The left score is at most $Q/2$. The right side has the same score on deleting its first position, since the end there has lost its start. So disjointness from the prefix through that position gives a right score strictly below $Q/2$ as well.

At depth $t$ the subproblems are disjoint, their scores sum to at most $F$, and the cost of the group chosen at each node is at most its score. There are at most $`2^t`$ groups, with total cardinality at most $r$. Padding with empty groups and using concavity bounds the level cost by

```math
                  \min\{F,\ 2^t\log(1+r/2^t)\}.
```

Depths end at $`\lfloor\log F\rfloor`$, since every nonempty score is at least one. Put $`H=\log(1+r/F)`$, so $`1\le H\le F`$ by $`\log(1+r)\le F\le r`$. From $`t_0=\lceil\log(F/H)\rceil`$ onward, there are at most $`1+\log H`$ levels. For $`t=t_0-i`$ with $`i\ge1`$, $`2^t\lt 2(F/H)2^{-i}`$ and

```math
            \log(1+r/2^t)\le i+\log(1+Hr/F)\le i+2H.
```

Summing these earlier levels costs $O(F)$. This proves (7), uniformly even when $r/F$ stays bounded.

## The partition step and its precedent

View each pair as the interval of gaps it crosses. Groups are cliques of this interval graph. The partition problem for $J$ is a special case of [Gijswijt, Jost and Queyranne, 2007](https://doi.org/10.1051/ro:2007024). See [technical report 2006-14, Theorems 4.1 and 5.1, Lemmas 5.2 and 5.3](https://egres.elte.hu/tr/egres-06-14.pdf#page=6). The cost $`\log(1+s)`$ is nondecreasing and concave in cardinality. The existence of a maximal clique in some optimum and the interval dynamic program are prior results.

For this logarithmic cost the step follows immediately. Choose a largest group in any optimum, of size $s$. If it could absorb a further pair from a group of size $`t\le s`$, the two factors $(1+s)(1+t)$ in the product would become $(2+s)t$, a strict improvement. A largest group is therefore maximal. Removing all pairs crossing its cut leaves two independent subproblems on the two sides, since intervals confined to opposite sides cannot share a cut. Conversely any such split gives a partition upon completing the sides. These facts justify the exact recurrences below. The comparison in (7) and the implication for binary words are separate from this partition algorithm.

## The nested test

Take a perfect binary tree with $`n=2^h`$ leaves. At a node of height $t$ put $`m_t=2^{2^t}-1`$ pairs around its subtrees. Write all their starts, the left and right subtrees in succession, then all their ends, using distinct positions. There are $`r_t=m_t+2r_{t-1}`$ pairs in the subtree with $`r_0=1`$. In particular $`\log(1+r_h)=n+o(1)`$, since the root contributes $`2^n-1`$ and all other nodes together contribute at most $`2n2^{n/2}`$.

An interval containing even one complete root pair excludes any disjoint interval containing another pair. Without a root pair, split intervals across the two children and use $`1+x+y\le(1+x)(1+y)`$. Thus

```math
         F_0=1,\qquad F_t=\max\{\log(1+r_t),2F_{t-1}\},\qquad
         F_h=2^{h-1}\log6\quad(h\ge1).
```

Indeed $`r_1=5`$, and for $`t\ge2`$ we have $`m_t\le r_{t-1}^2`$.

A maximal group contains exactly the pairs at the nodes of a root-to-leaf path. No cut can meet incomparable nodes, and every path has a common cut in its leaf. Removing that path leaves one disjoint subtree at each smaller height. With $`A_t=\log(1+\sum_{i=0}^t m_i)=2^t+O(1)`$, the maximal clique step gives

```math
      J_h=A_h+\sum_{t=0}^{h-1}J_t
          = A_h+\sum_{t=0}^{h-1}2^{h-t-1}A_t
          = (h/2+O(1))\,2^h.                                       \qquad (8)
```

Thus the cut groups repeatedly spend order $n$ per two levels. The class of words in (6) spends only $O(n)$ bits overall. In fact $`\lambda_h/2^h`$ has a positive finite limit. The two child intervals give $`\lambda_h\ge2\lambda_{h-1}`$ by prefix conditioning, and (2) bounds the ratio above.

## A family attaining the leading factor in (7)

Take $n$ successive cells. For **each** run of $d$ consecutive cells, create one pair when $d=1$, and $`2^{d-2}`$ pairs when $`d\ge2`$. Put their starts in the first cell of the run and their ends in the last. Put all starts of a cell before all its ends, in arbitrary fixed orders, with a distinct position for each endpoint. A span of $d$ full cells contains exactly $`2^d-1`$ complete pairs. This follows by summing the multiplicities with weights $d-i+1$ for lengths $`i\le d`$, or taking second differences of $`2^d-1`$.

Call the gap between starts and ends the center of a cell. Every pair crosses the centers of precisely its designated cells. A position interval containing $d$ centers internally can therefore contain at most $`2^d-1`$ pairs, even if its boundaries pass through cells. Disjoint position intervals have disjoint sets of internal centers, giving $`F\le n`$. The whole order gives equality.

Every maximal group is the set crossing one center. A cut within a cell can shift to its center without losing a pair. A cut between cells can shift to a neighboring center. Each center has a private pair. In a subproblem of $t$ cells with $a$ cells to the left and $b=t-1-a$ to the right of the chosen center, the cost factor of that group is

```math
                1+(2^t-1)-(2^a-1)-(2^b-1)=2^t-2^a-2^b+2.
```

This lies between $`2^{t-1}`$ and $`2^t`$, using $`2^a+2^b\le1+2^{a+b}`$. Thus a split costs between $t-1$ and $t$ bits. Every resulting binary tree has $n$ nodes. The sum of its subtree sizes is the sum of node depths plus $n$, by counting ancestor pairs including equality. With at most $`2^i`$ nodes at depth $i$, the least such sum is $`n\log n+O(n)`$. For the lower bound, sum $`n-(2^i-1)`$ over $`0\le i\lt\lfloor\log n\rfloor`$ as a lower bound for the total of depths plus one. For the upper bound take balanced splits. Consequently

```math
             F=n,\qquad J=n\log n+O(n),\qquad
             J/F=\log\log(1+r/F)+O(1).                             \qquad (9)
```

Here $`\lambda=\Theta(n)`$ by (2), while $`J/\lambda=\Theta(\log n)`$. Repeating this order in any number of disjoint consecutive copies multiplies $`F,J,\lambda`$ by that number. For $F$ split every interval at the copy boundaries. For $J$ groups cannot cross between copies. For $`\lambda`$, fixing the preceding prefix gives the product upper bound on the number of words, and concatenating the lists gives equality. This proves sharpness even when the number of copies grows.

[Finite checks](cuts.py) compare both recurrences with direct enumeration over 1,069 endpoint matchings. The exact product $`2^J`$ reached twice $`2^F`$ there. The checks also compare explicit endpoint layouts with the two family recursions before increasing the cell or leaf count to 256 in the recursions alone. At that count the calculated $J/n$ was about 5.127 for (8) and 6.912 for (9). The unbounded separation follows from the proofs.
