# Two changes already force the omission lower bound

Use the [same decision, groups and raw chain](pool.md). Write $`a=|H|`$, $`b=|J|`$ and $N=2^k$. We prove

```math
                 |S|/N = O\left(a^{-3/2}+(ab)^{-1}\right).         \qquad (4)
```

Thus only $`b=\lceil\sqrt a\rceil`$ later targets are needed for the full loss. Neither the chain nor the pooled words need visit consecutive codes.

## Many usable pairs despite actual direct paths

Order the $H$ pairs by increasing **source** $i_p$, writing $j_p$ for the target. Split the ordered list into $A$ of the first $`\lfloor a/2\rfloor`$ indices and $D$ of the rest. For each pair apply [prediction (1)](pool.md#pool-all-first-trials) to $S$ in place of $T_c$. Also apply the same rule on the complemented words, reversing the raw order. Call these the one and zero rules. In either orientation a wrong prediction forces an effective first intervention with the indicated constant. Indeed for the one rule the earlier witness has ordinary input one, which is dominated after clamping at the later point. For the zero rule the witness is later in the original order, with ordinary input zero, and clamping at the earlier point makes every other input dominated by the witness. The error counts on $S$ are therefore each at most $35N/b$ by [the pooled budget (3)](pool.md#pool-all-first-trials).

At a word $w$ call $p$ usable with sign $s$ if $`w_{i_p}=w_{j_p}=s`$ and its sign rule abstains. For sign one this means no $`y\in S`$ can have all of the following properties,

```math
 y_{i_p}=0,\qquad y_{j_p}=1,\qquad y_{\lt i_p}=w_{\lt i_p},\qquad
 y_h\ge w_h\quad(h\lt j_p,\ h\ne i_p).                             \qquad (5)
```

For sign zero swap the bits and reverse the final inequality. These are conditions on individual words and pairs. We do **not** assume the matching is unwitnessed on $S$, even after pruning.

Except for $`O(N\exp(-\eta a)+N/(ab))`$ words of $S$, with an absolute $`\eta\gt0`$, there are at least $a/64$ usable pairs in each of three classes,

* sign one in $A$,
* sign one in $D$,
* sign zero in $D$.

To prove this, suppose $a\ge2$. Under uniform words, before the abstention requirement each count $M$ is binomial with at least $a/3$ trials of probability $1/4$. By averaging $2^{-M}$ the fraction below $a/32$ is at most $`2^{a/32}(7/8)^{a/3}`$. For each sign discard from $S$ points with at least $a/256$ errors for that sign, at most $`256\cdot35N/(ab)`$. If a remaining word with the three raw counts loses a required quota, one rule has at least $a/64$ correct predictions. Its quantity in [equation (2)](pool.md#pool-all-first-trials) is at least $`(3/2)^{a/128}`$. There are at most $`N(3/2)^{-a/128}`$ such points per sign. Complementation preserves uniform measure. This proves the exceptional bound. Bounded $a$ is harmless in (4).

## Ordered variation with the new usability condition

Use the [square charging argument](../l3-omitted-arcs/squares.md#charging-the-other-path) at `212b39e6d88f33b26c9d0a94d87458b1cef65727`. There usability is defined by an available alternative at the target and a globally unwitnessed pair. Here the three required comparisons follow directly from (5). We give them to check that the change is sufficient. Write $e_p$ for the unit vector at **source** $i_p$.

For $p\in A$ usable with sign one at $w$, mark $y=w-e_p$ with label $p$. On a subcube varying only sources in $D$, suppose $y\le y'$ are marked with labels $p,p'$ and $p\lt p'$. The word $y'+e_{p'}$ would witness (5) for $y+e_p$. It agrees before $i_p$, lacks that source bit, retains the one at the target, and contains all the other ones. Here the varying sources are later than $i_p$ and never equal a target. Thus labels decrease weakly, including uniqueness at $y=y'$. Extend them to a decreasing function $F$ on each subcube by taking the largest marked label above or equal to each point, or zero if none exists.

At each remaining good word take all triples $p,q,u$ of usable indices in the three respective classes. Put

```math
           y=w-e_p,\quad z=y-e_q,\quad v=y+e_u,\quad
           x=z+e_u=v-e_q .
```

The two increasing paths from $z$ to $v$ go through $y$ and $x$. Only $y$ must be marked. At fixed $z$ the possible middle points $y$ have distinct labels. Otherwise the words would be $z+e_p+e_q$ and $z+e_p+e_{q'}$ with $q\lt q'$. The second would witness (5) for the first at $q$. At fixed $v$ the labels are also distinct. Otherwise the words would be $v+e_p-e_u$ and $v+e_p-e_{u'}$ with $u\lt u'$. The second would witness the **zero** version of (5) for the first at $u$. In both cases the target bit is common by disjointness. This last comparison explains why the proof uses both constants on the early group.

When $F(y)\ge F(x)$ charge edge $z\to x$, otherwise charge $x\to v$. For any fixed upward edge with drop $h$ in $F$, the first case gives at most $h+1$ triples with words, the second at most $h$. In the first case $F(y)$ is between the endpoint labels inclusively. In the second the upper numerical value is excluded. The associated end and label identify $y$, then $p$, the original word, and the other two source positions by the edge directions. The total drop over all upward edges divided by $N$ equals

```math
          \mathbb E\!\left[F(z)\sum_{q\in D}(1-2z_{i_q})\right]
                   \le |A|\sqrt{|D|}.
```

Pair the two endpoints of each edge and use Cauchy–Schwarz on the uniform cube. Thus if $G$ words are good,

```math
              G(a/64)^3\le N\big(2|A|\sqrt{|D|}+|D|/2\big).
```

This gives $G=O(Na^{-3/2})$. Adding the exceptional bound proves (4).

## Consequence

With the original three lower premises the common chain has $`|S|=\Omega(P/\ell)`$. For the two groups we obtain

```math
 k\ \ge\ \ell-L+\log_2\!\left(\min\{a^{3/2},ab\}\right)-O(1).  \qquad (6)
```

For any $r$ disjoint designated supplies with the required success up to size $t\ge2$, take the first $`a=\lfloor r/2\rfloor`$ by target order and the remaining $b$ last. Then

```math
             k\ \ge\ \max\{2r,\ell-L+\tfrac32\log_2(1+r)\}-O(1). \qquad (7)
```

This includes every interleaving, full redesign, multiple inputs to a shared positive producer and arbitrary recovery. The trivial count $k\ge2r$ uses disjoint endpoints. Every fixed size degree works with its own constants. In particular, a cheaper circuit passing all single tests must fail some two-change trial on the residual. The comparison uses actual full outputs. A change to a transcript alone would be insufficient.

[Pool.lean](Pool.lean) checks the pooled order at a source, the second-change implication, the moment estimate, the prediction tail and the common sign-parametrized collision argument. [pool.py](pool.py) tests reversals across trials, the injection and square charges on finite sets.
