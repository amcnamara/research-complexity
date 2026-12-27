# Advice versus bit gates of arbitrary arity

Use [the same product, menu and selector](switch.md). For this comparison allow arbitrary one-bit gates, pricing one per gate and counting constants. Write $Q$ for the number of **all** paid gates, including ordinary gates if present. Logarithms are binary. Put

```math
T=tL,\quad U=\log(N/T),\quad H=L\log\binom Bt=TU+O(T),\quad
w_0=\left\lceil\log\sum_{i=0}^t\binom Bi\right\rceil .
```

Thus $`Lw_0=(1+o(1))H=\Theta(N/n^2)`$, using $`(B/t)^t\le\binom Bt\le\sum_{i\le t}\binom Bi\le(eB/t)^t`$. The last bound follows by weighting the binomial expansion at $`t/B`$. Here $`U\to\infty`$.

**Answer at the assigned budget.** If $`a=o(nL)`$ and $`d=o(N)`$, exact identification needs $`Q\ge(1-o(1))H`$, even with arbitrary-arity gates and free raw taps. One fixed list of $`Lw_0`$ simultaneous packed Boolean answers achieves the leading constant for identification. The same observation width works inside an exact decision circuit with $`Q=\Theta(H)`$ and the packed query resources below. The ordinary [lower bound](switch.md) is asymptotically larger by order $`n^2`$.

## Finite bound and the sharp leading tradeoff for identification

For $`1\le r\le T`$, let

```math
\theta=2^a\binom dr(t/B)^r .
```

Then

```math
(1-\theta)\left(\binom Bt\right)^L
\ \le\ 2^{a+Q}\sum_{i=0}^{r-1}\binom di .
\qquad (1)
```

Use a uniform word with exactly $t$ ones in each block, independently across blocks. Fix a list. Deduplicate its raw positions. Any $r$ distinct positions are simultaneously one with probability at most $`(t/B)^r`$, since within each block the successive factors $`(t-i)/(B-i)`$ are at most $`t/B`$ until the probability vanishes. A union bound over raw subsets and indices shows that at least a $`1-\theta`$ fraction of the words hit fewer than $r$ raw ones **on every list**. At a given index the raw answers on those words have at most the displayed sum of possibilities, even with repeated observations. The paid answers have at most $`2^Q`$ possibilities. Count the index once and use identification. No assumption is made about how the index depends on the input.

Suppose $`T\le d=o(N)`$ and put $`D=\log(N/d)\to\infty`$. If $`a/(TD)\to\alpha\in[0,1]`$, then

```math
Q\ge (1-\alpha-o(1))H .
\qquad (2)
```

For $`\alpha\lt1`$ take any fixed $`\alpha\lt\beta\lt1`$ and $`r=\lceil\beta T\rceil`$. We have $`\log\theta\le a-rD+O_\beta(T)\to-\infty`$. Also

```math
\log\sum_{i\lt r}\binom di
\le r\log(ed/r)\le\beta T(U-D)+O_\beta(T) .
```

Thus the raw values and index together cost at most $`\beta TU+O_\beta(T)`$ bits eventually. Use (1) and let $`\beta`$ decrease to $`\alpha`$. For $`\alpha=1`$ the bound is automatic. The assigned advice has $`\alpha=0`$, and enlarging a smaller $d$ to $T$ only helps the observer.

**Matching construction.** Suppose $`Lw_0\le d=o(N)`$. Put $`g=\lfloor d/T\rfloor`$ and

```math
\ell=\min\left(L,\left\lfloor\frac{a}{t(D+\log(3e))}\right\rfloor\right).
```

Use the first $`\ell`$ blocks for raw taps. Partition their $`\ell B`$ bits into $`m=\lceil\ell B/g\rceil`$ groups of at most $g$ bits. A menu item lists all positions in any $`\ell t`$ groups. The selector can cover every one in those blocks, padding with unused groups. When $`\ell>0`$, $`g\ge d/(2T)`$ gives $`m/(\ell t)\le3N/d`$, so the log menu size is at most $`\ell t(D+\log(3e))\le a`$. For $`\ell=0`$ there is just the empty raw list.

Append the same $`w_0`$ fixed signals per remaining block to every list. Use one Boolean query per bit of the block pattern's zero-based rank in a fixed ordering of patterns of weight at most $t$, with arbitrary values elsewhere. These are structural arbitrary gates. One language suffices with $`O(n+\log w_0)`$ header pins and at most two charged constants. Total width is at most $`\ell t g+(L-\ell)w_0\le d`$. Decode by filling unread raw positions with zero and using the ranks. There are $`(L-\ell)w_0`$ queries of arity $`\Theta(B)`$, a single query layer when nonempty, and $`\Theta((L-\ell)w_0 B)`$ query pins. Since $`\ell/L\to\alpha`$, the paid count attains (2) up to $`o(H)`$. This leading constant concerns only identification.

**Raw-only control.** If $`\ell=L`$, no gates at all are needed. This construction works already for $`T\le d=o(N)`$ when using just raw lists. Conversely each such list has at most $`(ed/T)^T`$ patterns on the layer, so its necessary advice is at least $`H-T\log(ed/T)`$. Hence the minimum raw advice is $`T\log(N/d)+O(T)`$, including the support-index scale at $`d=T`$. At that end one may simply name the support and read its positions.

## Keep the decision on all inputs

Specialize to packed prefix blocks $`B=2^m`$ as in the assignment. Here the exact decision uses inner circuits with $`s=n^2`$ paid De Morgan gates, including constants and NOT. The oracle is external to this inner model. Use the [one-bit projection tree](https://github.com/amcnamara/research-complexity/blob/631e983a5990a58374c8b0e1a296ba6adedbbbf3/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/decision.md) with [ORACLE's pin accounting](https://github.com/amcnamara/research-complexity/blob/5d54a8a140d5f40e424f7547664c03a3d246dfdb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle/comparison.md), setting the bottom arity to this $B$.

Let $Y$ be the exact yes set. A topologically ordered gate list gives $`\log |Y|=O(s\log s)`$ including the output. At each nonroot node use a fixed index for the possible projections of $Y$ there, reserving one more code for failure. A common width $`w=\Theta(s\log s)`$ suffices, chosen at least $`w_0`$. At a leaf put all patterns of weight at most $t$ **first**, in the same order as for the ranks above. They are all projections. Indeed $`m=4\log n+\log\log n+O(1)`$, so split the suffix variables into at most five chunks of width at most $`\lfloor\log n\rfloor`$ for large $n$. Shared prefix conjunctions in each chunk, including literal negations, cost at most $`4n`$ per chunk. For each of at most $t$ suffixes conjoin its chunk indicators and disjoin these terms. The total is at most $`20n+5t\le n^2`$ for large $n$, with one constant for the empty pattern. Ignoring the prefix repeats that pattern.

The low $`w_0`$ bits of each leaf code identify the pattern on the product. This is one **fixed** list with $`a=0`$, $`d=Lw_0`$. At a join, valid codes determine all the child bits. Return the index of the concatenation if it is an attainable projection, failure otherwise. Propagate child failure, and request only membership at the root. This is exact even if individually valid children are incompatible. The single Boolean language uses a header giving $n$, the node prefix and the bit selector, including a root convention. It has no imposed computational cost. Every bit is a separate call, with header size $`h=O(n+\log w)`$ padded across nodes and two shared ordinary constants.

Join $`2^{\lfloor\log s\rfloor}`$ children per level except for a possibly shorter last join. For $`I=\Theta(L)`$ nodes including the root of actual arity $`r_*`$ in children, the resources are

```math
\begin{aligned}
q&=w(I-1)+1=\Theta(N/n^2),\qquad Q=q+2 ,\\[0pt]
\text{maximum arity}&=\Theta(B),\qquad \text{query depth}=\Theta(n/\log n),\\[0pt]
\text{query pins}&=hq+wN+w^2(I-1-r_*)+wr_*=\Theta(Nn^2\log n).
\end{aligned}
\qquad (3)
```

Thus the full exact circuit has the right **order** of paid gates for identification, including the decision functionality. There is no assertion that exact decision by itself needs that many oracle queries. This is a direct accounting in the model of [Chen et al., Definition 11 and Proposition 63, final entry](https://arxiv.org/pdf/1911.08297v1#page=52).

## An interpolation with ordinary gates

For $G$ ordinary gates and $q$ arbitrary Boolean queries, include all $q$ answers in the advice, even when queries are nested. Given an answer string, replace query vertices by constants and remove their incoming arcs. This always gives the same remaining binary topology. On actually realized answers its values agree by induction. Therefore [the ordinary bound (1)](switch.md) also applies with $`S=G+q`$ and index budget $`a+q`$. In particular $`a+q\le n^{2-\varepsilon}L`$ for fixed $`\varepsilon>0`$ still forces $`G\ge(3-o(1))N`$. This permits a few high-arity calls without charging their pins. The packed count in (3) lies above that range. The ordinary pin inequality and the bounded number of predecessors per tap both fail for packed gates at unit charge.
