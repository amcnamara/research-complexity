# The third message after arbitrary feedback

## Statement

On the [full unique print split](prints.md#domain-and-prices) the successor holder sends $`\alpha`$, the predecessor holder sends $`\beta`$, then the successor holder sends $`\gamma`$. The predecessor holder decides privately from its whole print and the transcript. Each sending function may inspect the sender's whole input and all previous messages, with arbitrary local computation. Messages may have input-dependent lengths with boundaries given free. Only bits on promised executions are priced. Define

```math
 \begin{aligned}
    A&=\max(|\alpha|+|\beta|),\\[0pt]
    C&=\max|\gamma|,\qquad
    D_{\rm tot}=\max(|\alpha|+|\beta|+|\gamma|).
 \end{aligned}
```

**Candidate lower bound.** Even restricted to the promised pairs of [this single family](prints.md#the-private-inputs),

```math
              (m+A)(m+C)=\Omega(mN). \qquad (1)
```

In fact $`C=\Omega(mN/(m+A))`$ whenever $A$ is at most a sufficiently small constant times $N$. Thus $`D_{\rm tot}=\Omega(m\sqrt{\log m})`$, since $A,C$ are each bounded by the worst total even when their maxima occur on different inputs. There is no feedback cap here. Exact deterministic protocols are the base model. For always-correct randomness with a worst-case bit cap, fix the tapes on the finite domain so that all promises are answered correctly within the cap. The argument gives no expected-cost or bounded-error conclusion.

## Retain one interval in a first-message class

Use $n,p,D,X,F,G,J$ from the [print construction](prints.md). Set $`\delta=2^{-14}`$. Fix any power of two $`1\le k\le p`$ and write $h=p/k$. We show

```math
             A\le\delta nk \quad\Longrightarrow\quad
             C\ge nh/2 \qquad (2)
```

uniformly for all sufficiently large $n$. The inputs used to prove (2) may depend on the protocol and $k$. The family and its two private encodings are fixed before the protocol is chosen.

Take all balanced marker arrays $D$ and arbitrary data arrays $X$. Every such successor print has a promised mate, since $J=1$ permits at most one test to pass. Thus $`\alpha`$ has at most $`2^{A+1}`$ possibilities. Each type of the $n$ columns of $D$ specifies the multiplicities of its $`2^p`$ possible letters. The balanced type is largest by the multinomial formula, since moving a unit between two counts differing by at least two increases the number of orderings when moved to the smaller count. The number of types is at most $`(n+1)^{2^p}`$. A common first message therefore retains at least

```math
              2^{2np-A-1-\lambda},\qquad
         \lambda=2^p\log(n+1)=o(n)
```

distinct pairs of arrays. Counting arrays, even if one allowed equivalent encodings, is harmless because each array yields a definite first message.

Form a prefix tree with $k$ levels, reading $h$ consecutive rows of **both** arrays at each level. Some node has at least

```math
      2^{2nh-(A+1+\lambda)/k}\ge 2^{2nh-2\delta n}
```

different children. Otherwise the maximum branching raised to $k$ would be too small. Fix this node and its common prefix of $e$ rows. Here $`0\le e\le p-h`$, and its marker prefix is balanced because every full marker array was balanced.

Discard marker children with fewer than $`2^{nh-2\delta n-1}`$ different data blocks attached. There are at most $`2^{nh}`$ markers, so at least half the stated child count remains. Since a single marker supports at most $`2^{nh}`$ data blocks, at least $`2^{nh-2\delta n-1}`$ markers survive. Both this count and the number of data alternatives at each survivor are at least $`2^{nh-n/1024}`$ for large $n$.

Apply the [two-column lemma](array.md#statement) with this fixed marker prefix. It supplies $k$ surviving marker blocks $`d^1,\ldots,d^k`$. Let $`\mathcal X_u`$ be the data alternatives for $`d^u`$. For each $`x\in\mathcal X_u`$ fix one full lift $`S(u,x)`$ with that prefix, marker block and data block in the same first-message class. Later rows can depend arbitrarily on this choice. Make these choices once.

## One predecessor can prescribe all the comparisons

For **each** tuple $`y\in\prod_{u=1}^k\mathcal X_u`$ we construct one predecessor $P(y)$. Set $J=e+h$. The prefix rows are common, and the suffix is disabled by the cap. For each output bit of $F$ or $G$ prescribe its desired column of values on the vertical stack of the common prefix markers followed by all $k$ marker blocks.

* On the common prefix request the corresponding bit of $D_{j-1}$ for $F$ and of $X_j$ for $G$.
* On block $u$ request the preceding marker row for $F$, starting with the last common marker $D_e$ or zero if $e=0$. For $G$ request the data word $`y^u`$, one row at a time.

By the lemma, every such request across the entire stack is realized by the XOR of one pair of distinct column positions. Put that pair in the appropriate row. The pairs for different output bits may reuse positions. This construction works for every tuple with **the same** $`S(u,x)`$ representatives. No sample index, interval or witness is required from the protocol. In particular, the predecessor holder need not learn the selected index $u$.

On $`(S(u,x),P(y))`$, all $e$ prefix comparisons pass, the next $h$ pass exactly at the positions where $x$ and $`y^u`$ agree as $n$-bit letters, and the rest fail. If those agreements are precisely the first $t$ positions, this is a promised pair with bit $`(e+t)\bmod 2`$. Other agreement patterns impose no requirement.

## Keep the full middle reply fixed

For every tuple, choosing $`x=y^u`$ gives a promised execution with the fixed $`\alpha`$. This bounds the length of the reply on **each** tuple, even under a cost guarantee restricted to the promise. There are at most $`2^{A+1}`$ replies. Some class $B$ with identical $`\beta`$ has

```math
 |B|\ \ge\ 2^{k(nh-n/1024)-A-1}.
```

The replies may partition the tuples arbitrarily. The product of the sizes of the coordinate projections is at least $`|B|`$. For some $u$ the projection $`Z=\{y^u:y\in B\}`$ therefore satisfies

```math
       |Z|\ \ge\ 2^{nh-n/1024-(A+1)/k}
                \ \ge\ 2^{nh-n/512}.
```

Every $`x\in Z`$ occurs in a promised execution with both fixed messages by lifting it to a tuple of $B$. Hence the last message $`\gamma(S(u,x),\alpha,\beta)`$ is defined and has at most $C$ bits.

## Why a bit output still forces distinct messages

Regard $Z$ as leaves in a tree of height $h$ over an alphabet of size $`q=2^n`$. From the bottom up, discard the surviving descendants of any internal node with fewer than three surviving children. At depth $i$ there are at most $`q^i`$ nodes, losing at most $`2q^{h-i-1}`$ leaves each. Total loss is at most $`2h q^{h-1}\le |Z|/2`$ for large $n$.

Take two distinct surviving words $x,x'$ first differing at position $r$, counting from one. Follow $x$ through position $r$, then at every later level choose a surviving child different from both corresponding letters of $x,x'$. At least three choices ensure this is possible. The resulting word $z$ lifts to a tuple $`y\in B`$. With the **same** $P(y)$, the two inputs have exactly $r$ and $r-1$ initial agreements and no later agreements. Both are promised, their bits are opposite, and the first two messages agree. The last messages must differ for any decoder, even if it sees all of $y$. Consequently

```math
        2^{C+1}\ge |Z|/2,\qquad
        C\ge nh-n/512-2\ge nh/2.
```

This proves (2). The [formal projection bound](Game.lean) proves, for any such $B$ and last-message alphabet of size $g$, the single inequality $`|B|\le(g+2h q^{h-1})^k`$. It only assumes correctness on the specified prefix-agreement pairs. In particular this step never completes the partial function in advance.

One cannot skip the pruning and assert pairwise separation on every projection. On the two binary words $`00,11`$ at height two, both diagonal comparisons and both crossed comparisons have even answer. The [finite tests](projection.py) preserve that counterexample, check every height-two subset over four letters, and lift disagreements through arbitrary two-coordinate reply classes.

## Optimizing the interval

If $`A\le\delta np`$, choose the least power of two at least $`\max\{1,A/(\delta n)\}`$. It is at most $p$ and at most twice this maximum. Equation (2) gives

```math
                    (n+A) C \ge \delta n^2p/4.
```

If $`A\gt\delta np`$, then $`(n+A)(n+C)\ge\delta n^2p`$ already. Substitution of $`m=\Theta(n)`$ and $`N=\Theta(np)`$ proves (1).

The first class fixes just one prefix and a rich next block. It need not contain a large complete product across blocks. The second class is handled by projections onto *different marker samples*. Fixing the markers publicly would let the second message reveal a small selection of target rows computed in advance. The simultaneous prescription above is what charges a large reply as well as a large first message.
