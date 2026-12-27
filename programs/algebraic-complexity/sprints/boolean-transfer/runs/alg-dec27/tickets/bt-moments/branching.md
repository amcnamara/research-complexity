# Few joint settings by limiting branching in label trees

**GRID · formal · candidate.** For the [individual moment problem (1)](interpolation.md#moment-problem) with $`h=O(m)`$, $`k\to\infty`$ and $`\log_2 Q\ge m^3`$, one can use $`T=Q^{o(m)}`$ joint settings. The same settings work for all the required monomials. This holds for every fixed linear excess constant, including constants above two.

The freedom to choose the intermediate moments matters. We keep a hierarchically sparse subfamily of supports. It contains every singleton, and one can reject supports outside the family by testing branching at individual prefixes.

## Finite statement

Let $`m,Q,k\ge1`$ be integers and let $`h\ge0`$ be an integer. Choose integers $`b,t\ge1`$ with $`b^t\le k`$. Write $`n=\lceil Q^{1/t}\rceil`$. There is a binary linear functional satisfying (1) with support

```math
 T\le \sum_{j=0}^{\lfloor h/b\rfloor}
       \binom{mtQ}{j}\left(1+\sum_{u=0}^{\min(b,n)}\binom nu 2^u\right)^j .
 \qquad (10)
```

Both dense and sparse settings are allowed. The rule uses no oracle for the polynomial, its coefficients or a circuit representation. We count settings after all cancellations by giving an upper bound even before cancellations.

## Where to spend the excess

Inject the labels of each seam into words of length $t$ on $n$ symbols, padding the alphabet with unused leaves if necessary. For a nonempty support $`S_i`$ mark the words representing its labels. Call a prefix occupied when at least one marked word extends it. At each internal prefix $v$ write $`C_v`$ for the set of next symbols whose children are occupied and $`s_v=|C_v|`$. Prefixes on distinct seams are distinguished. At unoccupied prefixes $`s_v=0`$. The universe $V$ of internal prefixes of **any** encoded label is fixed before the supports are given, with $`|V|\le mtQ`$.

On one seam the occupied tree has $`|S_i|`$ leaves. If there are $a$ occupied internal vertices then it has $`a+|S_i|-1`$ edges, each counted once as a child. Consequently

```math
 \sum_{v\in V}\max(s_v-1,0)=\sum_{i=1}^m(|S_i|-1).
 \qquad (11)
```

Include unary chains in the tree. They add zero. The identity counts branching across **all** depths at once, avoiding a separate payment of $h$ at each depth.

Call a prefix bad if $`s_v\gt b`$. Requiring no bad prefix gives one on every singleton tuple. Each accepted seam has at most $`b^t`$ leaves, by multiplying the fanout bounds from root to leaf. In particular every tuple with some $`|S_i|\gt k`$ is rejected. Other moments can depend on the actual labels. For instance in a tree of depth two with $`b=2`$ and at least three available children, three leaves under one parent can fail while a split of two and one across two parents passes.

Put $`H_v(S)=[s_v\gt b]`$. In the prescribed excess range (11) permits at most $`J=\lfloor h/b\rfloor`$ bad prefixes. Over the binary field the desired moment is therefore

```math
 \prod_{v\in V}(1+H_v(S))
 =\sum_{\substack{A\subseteq V\\[0pt]|A|\le J}}\ \prod_{v\in A} H_v(S).
 \qquad (12)
```

The set of summands is independent of $S$. All omitted products vanish pointwise in the required range, since each bad prefix costs at least $b$ units of excess. No conditions on the omitted range are used.

## Realizing the multipliers as actual settings

For a joint Boolean setting $X$ let $`p_X(S)`$ denote the evaluation of the monomial in (1), equivalently the indicator that every requested label is enabled. For a prefix $v$ and a set of symbols $E$, let $`X(v,E)`$ have every bit enabled except that, in the subtree at $v$, only leaves whose next symbol lies in $E$ are enabled. Then

```math
 p_{X(v,E)}(S)=[C_v\subseteq E],
 \qquad
 H_v(S)=p_{\mathbf 1}(S)+
    \sum_{\substack{B\subseteq[n]\\[0pt]|B|\le b}}
       \ \sum_{E\subseteq B} p_{X(v,E)}(S).
 \qquad (13)
```

For each $B$, the inner sum counts the interval from $`C_v`$ to $B$ modulo two. It is one exactly when $`B=C_v`$. This includes $`C_v=\varnothing`$, for which the term $`B=E=\varnothing`$ is essential. It follows that (13) has the correct value even at unoccupied prefixes.

For every monomial the pointwise product of responses $`p_X p_Y`$ equals $`p_{X\cap Y}`$, where the intersection is bitwise. Thus each expanded product in (12) is an XOR of evaluations on **single joint settings**, obtained by intersecting the selected masks in (13). This works for nested prefixes, incomparable prefixes and different seams with the same formula. The empty product uses the all-enabled setting. Counting the choices gives (10). Identical settings, including any from unused words, can only lower support after XOR. The construction uses ordinary evaluations on Boolean points only. It is the multiplier of a monomial that factors under intersection, with no assertion that a general polynomial factors in this way.

In particular a nested loop over the sets $A$ and the choices in (13), emitting one intersection per choice, is a direct nonadaptive implementation. With $`N=mtQ`$ the masks can be materialized in polynomial time in $N$ per emitted point using prefix lists and enumeration of subsets through the indicated sizes. Full storage of the distinct settings is unnecessary for streaming the XOR. This answers the support question without assuming the rule is computable by a polynomial-size circuit.

## Exponent

For $`Q\ge2`$, $`n\le2 Q^{1/t}`$. The inner parenthesis in (10) is at most $`(4n)^b`$. For example, label the elements of each $B$ according to membership in $E$, list in order and pad to length $b$ with a special symbol. This gives at most $`(2n+1)^b`$ lists besides the all-enabled term. For $`J\ge1`$, bound $`J+1\le2^J`$ and majorize each summand by $`(mtQ(4n)^b)^J`$. For $`J=0`$ there is just the all-enabled setting. In both cases

```math
 \log_Q T\le
 \left\lfloor\frac hb\right\rfloor
 \left(1+\frac bt+\log_Q(2mt)+3b\log_Q2\right).
 \qquad (14)
```

If $`k\ge Q`$, one dense setting already works. Otherwise take

```math
 t=b=\max\{j\in\mathbb N:j\ge1,\ j^j\le k\}.
 \qquad (15)
```

Then $`b\sim\log k/\log\log k`$ as $`k\to\infty`$, since $`b\log b\le\log k\lt(b+1)\log(b+1)`$. Also $`b/\log Q\le 1/\log b`$ for $`b\gt1`$. Under the stated alphabet growth the bracket in (14) is $`2+o(1)`$, uniformly in $h$. Thus

```math
 \log_Q T\le (2+o(1))\lfloor h/b\rfloor .
 \qquad (16)
```

In particular this is $`o(m)`$ at $`h=\lfloor Cm\rfloor`$ for every fixed $`C\gt1`$ and every unboundedly slow growth $`k\to\infty`$. It yields $`T\le Q^{(1-\delta)m}`$ eventually for every fixed $`0\lt\delta\lt1`$.

The [symmetric obstruction (8)](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/moments.md#bound) needs invariance of the intermediate moments under arbitrary relabelling in each seam. The asymmetry above is exactly where this rule avoids it. No random choice, adaptivity, or averaging over permutations of the labels is needed.
