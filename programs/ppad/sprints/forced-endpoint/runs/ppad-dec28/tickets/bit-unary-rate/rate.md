# Bounding the alternating sum without listing all active assignments

**Candidate theorem.** Suppose $f$ is a Boolean function of $`n_0`$ independent bits. It has an exact sum modulo two of at most $s$ literal products with an optional free bit. Suppose $f$ or its complement has the form $`C\land\neg D`$, where $C$ and $D$ are conjunctions of clauses of width at most $h$ with at most $L$ clauses in total. Take $`h,L\ge1`$ as upper bounds. There is no bound on how often a bit occurs. Define

```math
 \begin{aligned}
 H&=h+\lceil\log_2(L+1)\rceil+\lceil\log_2(n_0+1)\rceil+4,\\[0pt]
 \lambda&=\lceil\log_2(s+2)\rceil,\qquad B=H\lambda .
 \end{aligned}
```

On **every face**, the alternating sum of $f$ has absolute value at most $`2^{420B}`$. The whole function has an exact integer literal representation of absolute mass at most $`2^{844B}`$. All products refer to the original input bits. The constants are for explicit accounting only.

The [halving argument](halving.md) bounded the number of active assignments at each step. Here we keep a much smaller set of partially specified assignments. Some can include many inactive settings. The discarded parts have zero alternating sum, which suffices for this estimate. [Signed reconstruction](faces.md) then turns the estimate into an ordinary flat sum.

## Two facts used throughout

For any face, call its alternating sum the integer sum over settings of its free bits weighted by $`(-1)^{\text{number of ones on free bits}}`$. Either overall sign convention has the same absolute value. A face is active if that sum is nonzero. Splitting one free bit gives a difference of two such sums. The same rule iterated over a set gives a signed sum over assignments to the set.

1. If the remaining clause width is at most $k$, every active face has a cover of its free coordinates by at most $`2k`$ members of the original parity list compatible with its pins. This is the [maximal monomial argument](halving.md#a-maximal-monomial-hits-every-clause-of-the-first-conjunction), checked in [Hit.lean](cover.md). Briefly, the derivative in a maximal binary monomial is identically one. Such a monomial must meet every remaining clause of $C$ and lies in one surviving product. Pin its coordinates to keep a nonzero integer sum on the rest. This shortens every remaining clause of $C$. After $C$ passes everywhere, repeat on $D$. The products need only agree on the initial pins. They can disagree on the free bits.
2. Write $V$ for the number of active faces divided by $`2^{n_0}`$ and $W$ for the sum of their absolute alternating sums divided by the same factor. The cover gives $`V\le(s+1)^{2h}`$ by recording a padded sequence of products. Per coordinate there are at most two possible operations on that sequence, as [counted previously](halving.md#a-maximal-monomial-hits-every-clause-of-the-first-conjunction). The signed reconstruction gives integer cost at most $`W^2`$. Thus it suffices to bound the **magnitude** of each alternating sum.

## A pruning lemma

Let $X$ be a finite set of bits. Suppose a function on assignments to $X$ is zero outside the union of $u$ boxes, each specifying all but at most $j$ of the bits. Repetitions are allowed. Fix a positive real stopping threshold $m$ and put $`\delta=j/m`$. There is a binary variable tree whose discarded leaves contain only zeros. Each retained leaf leaves at most $m$ bits free. The number retained is at most

```math
 (1+\delta^2)^{|X|}u^2.
```

At a node, drop incompatible boxes, discarding the node if none are left. If at most $m$ bits remain free, keep the node. Otherwise, with $v$ surviving boxes, some free bit is omitted by at most $`\delta v`$ of them by averaging. Query it. The child counts $a,b$ satisfy

```math
 0\le a,b\le v,\qquad a+b\le (1+\delta)v,\qquad
 a^2+b^2\le (1+\delta^2)v^2 .
```

For the last inequality, if $`a+b\le v`$ then use $`(a+b)^2`$. Otherwise expand $`(v-a)(v-b)\ge0`$ to obtain $`a^2+b^2\le v^2+(a+b-v)^2`$. Induct on the number of free bits to get the leaf bound. The square is useful when many boxes prefer the same value and the other branch retains only the omissions. There is no charge for assignments separately within a retained leaf. [Prune.lean](Prune.lean) checks this count and the corresponding absolute-sum inequality.

## One reduction of dimension

Consider an arbitrary face with $n$ free bits. Keep $`H,\lambda,B`$ fixed from the original instance. If $`n\lt256B`$, the elementary bound $`2^n`$ suffices. Otherwise put

```math
 t=\log_2(n/B)\ge8,\quad R=2^{t/4},\quad n=BR^4,\quad
 k=\lceil 4H/t\rceil,\quad q=2k .
```

For this step, simplify the original parity products by the existing pins. Drop zero products. The variable set of each remaining product is now fixed. In particular it is fixed **before** choosing the next random subset. Pad any sequence of at most $q$ such products with empty products. Since $`t\le H`$, there are at most

```math
 (s+1)^q\le 2^{10B/t}
```

possible padded sequences. We will arrange that every useful sequence specifies almost all of the bits at this step.

### Choosing the retained set

Include each of the $n$ bits independently in $Y$ with probability $`1/R`$, and put $`X=[n]\setminus Y`$ after locally numbering the free coordinates. There is a choice with all three properties below.

1. $`|Y|\le 3n/(2R)`$, by Markov's inequality with failure probability at most $`2/3`$.
2. Each clause contains at most $k$ bits of $Y$. For a violation, some subset of $k$ positions of one clause must be retained. Its probability is $`R^{-k}`$, so the total failure probability is at most $`L2^h R^{-k}\le L2^{h-H}\le1/16`$. This controls the surviving width **for every fixing of** $X$.
3. Every padded sequence whose union covers $Y$ misses at most $`j=12BR/t`$ of the $n$ bits. A fixed sequence omitting more than $j$ bits covers $Y$ with probability at most $`(1-1/R)^j\le e^{-j/R}\le 2^{-12B/t}`$. The union bound gives failure probability at most $`2^{-2B/t}\le1/4`$.

The three failure bounds sum to less than one. Only existence is used.

### Projecting to the outside bits

For each assignment $x$ on $X$, let $`g(x)`$ be the alternating sum over $Y$ with $X$ pinned to $x$. If $`g(x)\ne0`$, the cover fact with residual width $k$ gives a padded sequence covering $Y$ with every specified bit of $X$ agreeing with $x$.

For each padded sequence covering $Y$, intersect its requirements **on** $X$ and discard the intersection if it is inconsistent there. Ignore all conflicts on $Y$. The resulting boxes cover the support of $g$. There are at most $`2^{10B/t}`$, each omitting at most $j$ outside bits. This use of the cover only requires a necessary condition for a nonzero sum. Counting all assignments in the boxes would introduce a factor as large as $`2^j`$.

Apply the pruning lemma with

```math
 m=\frac{n}{2R},\qquad
 \delta=\frac{24BR^2}{nt},\qquad
 n\delta^2=\frac{576B}{t^2}\le\frac{72B}{t}.
```

Thus the number of retained leaves is at most

```math
 (1+\delta^2)^n 2^{20B/t}
 \le 2^{2n\delta^2+20B/t}\le 2^{164B/t}.
```

Each dropped leaf has zero alternating sum because $g$ vanishes throughout it. Each retained leaf contributes, up to the sign from its pins, **one** alternating sum of the original Boolean function over a subface with at most $`3n/(2R)+n/(2R)=2n/R`$ free bits. This follows by summing over the free outside bits and $Y$ together. The intermediate function $g$ need not be Boolean. The recursive call is on a restriction of $f$, so the same clause and parity budgets apply.

## Accumulating the costs

By the triangle inequality a nonzero parent sum costs at most the number of retained leaves times the largest absolute child sum. Follow such a largest child until the dimension falls below $`256B`$. If another reduction is needed its logarithmic parameter satisfies

```math
 t'\le\log_2(2n/(RB))=3t/4+1\le7t/8 .
```

Consequently the sum of $`1/t`$ over the reductions is at most $`(1/8)\sum_{i\ge0}(7/8)^i=1`$, counting back from the last reduction. The total log cost is at most $`164B+256B=420B`$. This holds starting from any face, including one with no free bits.

Finally $`V(f)\le2^{2B}`$ and $`W(f)\le V(f)2^{420B}`$. The integer cost is at most $`W(f)^2\le2^{844B}`$, as claimed. The argument does not give a small tree of monochromatic products. It controls a signed representation through the size of the alternating sums.
