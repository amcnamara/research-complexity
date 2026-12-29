# Sampling only the sources needed at the upper end

Use the [fixed setting and notation of the first estimate](first.md), including the three hardness premises for the circuit implication. Keeping just the directions needed to restore uniqueness at the upper end gives a distributional restriction on the errors.

## One-sided square inequality

Use the reversed orientation of [rule (2)](first.md#the-one-sided-estimate), so a one prediction represents a physical zero replacement. Take $a$ disjoint sites in order of source. Let $S$ be any subset of the word cube of size $N=2^k$, and $E$ the total number of **errors** of that rule at those sites on $S$. For every integer $`1\le d\le\lfloor a/2\rfloor`$, with absolute constants,

```math
 \frac{|S|}{N}
 \le C\left(\frac1{d^{3/2}}+\frac{dE}{aN}+
                    \exp(-c d)\right).                            \qquad (3)
```

Only one polarity is used.

Take $I$ the first half in source order rounded down. In the remaining half choose $d$ sites $D$ with at most $2dE/a$ total errors. Uniform sampling without replacement has that expected upper bound. Equivalently take the $d$ smallest error counts. This single choice is used for every word and every label.

Discard words of $S$ with **any** error in $D$, costing at most $2dE/a$. Also discard words with at least $a/256$ errors in $I$, costing at most $256E/a$. We retain the following three quotas at all but $`O(N\exp(-cd))`$ further words.

* At least $a/64$ usable double ones from $I$ as in [the first estimate](first.md#the-one-sided-estimate).
* At least $d/32$ usable double ones from $D$.
* At least $d/32$ double zeros from $D$ where the opposite bit at the **target** is available in $S$ on the same strictly earlier prefix.

For the second and third quotas, before testing usability or availability each count is below $d/8$ on at most $`N2^{d/8}(7/8)^d`$ words. Predicting only at $D$ uses the same rule at those sites. Its expectation-one quantity on the fair cube is at least $`(3/2)^{d/16}`$ on any surviving word losing the second quota. For the third, in the tree of nonempty prefixes of $S$ walk to a uniform available child at each vertex. A word with $u$ one-child vertices on its path receives probability $2^u/N$. Hence at most $`N2^{-d/16}`$ words have $u\ge d/16$. Distinct unavailable targets on the path are distinct one-child vertices. Empty $S$ is immediate. Use the original $S$ throughout, including for witnesses involving discarded words.

Use [the ordered label](first.md#the-one-sided-estimate) with the same $I$ and only the $D$ sources variable. For each retained word $w$ choose $p,q,u$ in the three respective quotas. Write

```math
       y=w-e_p,\qquad z=y-e_q,\qquad v=y+e_u,\qquad x=z+e_u=v-e_q .
```

The marked point $y$ has label $p$. At fixed $z$ distinct such points have distinct labels by the lower comparison used in (1).

**Upper comparison.** At fixed $v$, suppose two distinct middle points have the same label $p$. Their words must be $`w=v+e_p-e_u`$ and $`w'=v+e_p-e_{u'}`$ for $u\lt u'$ in $D$. The target $j_u$ is zero in both words. Take an alternative for $w$ at that target from its third quota. This alternative agrees with $w'$ before $i_u$, is zero there against the one of $w'$, and dominates all other digits of $w'$ before $j_u$. The only other possible difference is an extra one at $i_{u'}$. Thus it predicts one on $w'$ at $j_u$, an error **in the sampled set**. This is impossible by the discard rule. No bound on a complementary prediction was used.

Charge the other path exactly as in [the ordered square calculation](../l3-omitted-arcs/squares.md#charging-the-other-path) at `212b39e6d88f33b26c9d0a94d87458b1cef65727`. If $F(y)\ge F(x)$ charge $z\to x$, else charge $x\to v$. On a given upward edge of drop $h$ the two cases have at most $h+1$ and $h$ possible labels between its endpoint values, respectively. The label and fixed end recover $y$, hence $w$ and all three indices from the directions of the edges. Summing drops by the same sign identity as before gives, for $G$ retained words,

```math
             G\,(a/64)(d/32)^2
                \le N(2|I|\sqrt d+d/2).
```

Divide and add all discarded words to obtain (3). This proof also reaches coefficient $3/2$ if a linear set of test sites in the latter half is error-free on a constant fraction of $S$, by applying the count there with that restriction and paying only the first-half errors. The exponentially small losses are absolute counts. The joint trial estimate alone pays the error incidence term of (3) at linear $d$ only at order $1/r$.

## Lower bounds on how spread out the errors must be

There is a stronger sampling statement. Fix $D$ of size $d$ in the latter half. Let $S_0(D)$ consist of the words of $S$ with no errors in $D$. Keep $F$ from the **whole** latter half. The preceding charge bounds $`|S_0(D)|`$ with the actual variation on $D$, plus $O(E/a)$ and the exponential exceptions. Average over uniform $D$. Each edge in a latter-half direction is charged in the variation sum with probability $`d/\lceil a/2\rceil`$. Its multiplicity bound is unchanged since the upper-end injection used just the surviving words. Thus

```math
  \frac{\mathbb E_D |S_0(D)|}{N}
     = O\left(\frac{1}{d\sqrt a}+\frac{E}{aN}+\exp(-c d)\right).
                                                                  \qquad (4)
```

This is also proved by summing the same inequality over a partition into blocks of size $d$ when $d$ divides the number of available sites. Discarding all words with any sampled error in (4) and bounding their average by $2dE/a$ at $E=O(N/a)$ gives $O(a^{-1/2}/d+d/a^2)$ plus the exponential. Balancing at $d$ of order $a^{3/4}$ only recovers $a^{-5/4}$. The earlier attempt to get a larger coefficient by dividing the first square bound by $a$ again would miss the factor $`|I|`$ in its variation.

For $`1\le h\le a/16`$, choose $`d=\lfloor a/(8h)\rfloor`$. Every word with at most $h$ errors in the latter half has probability at least $3/4$ of avoiding all of them. Hence

```math
 \frac{\#\{w\in S:\text{at most }h\text{ latter errors}\}}{N}
      = O\left(\frac{h}{a^{3/2}}+\frac{E}{aN}
                              +\exp(-c'a/h)\right).               \qquad (5)
```

In particular, boundedly many such effective first changes per word on any fixed fraction of the chain give the full joint price. The same holds if a fixed linear set of later sites in this group is error-free on such a fraction, applying the fixed-set bound directly. In (5) an error is an event forced by another word. It implies an effective zero trial. The total incidence bound alone need not put a constant fraction in boundedly many errors.

## Count successful pairs, even below constant density

Suppose all zero singles pass. Let $M$ count successful zero-zero pairs. With $`R=N\ell/P`$ we get

```math
                      M=O\big(r R^{4/5}\big).                    \qquad (6)
```

Pay for all successful versions on the same chain. By [the single-change inequality](../l3-essential-arcs/matching.md#a-finite-inequality) we have $`r=O(R)`$. For a split into earlier and later targets, let $a$ count early sites each having $b$ successful partners on its own list after the cut. For $`b\ge C_1\log_2(2r)`$ with $C_1$ large, [the explicit individual-list estimate](../l3-simultaneous-changes/partners.md#a-pool-with-individual-partner-lists) bounds $E$ by $`32N/b+Na\,2^{b/8}(7/8)^b=O(N/b)`$. Now [the lower-end estimate](first.md#the-one-sided-estimate), with $E$ in place of the early error bound, gives

```math
             1/R=O(|S|/N)=O(a^{-5/4}+1/(ab)).
```

Thus $`a=O(R^{4/5}+R/b)`$. For large $r$ choose $`b=\lceil R^{1/5}\rceil`$, large enough for the list estimate. At every cut only $`O(R^{4/5})`$ early vertices can have this many later partners. Consider the interval of cuts between each site and its successful partner at rank $b$ counted from the far end, omitting sites of smaller degree. Its length in cuts is at least its degree minus $b-1$. Each cut is covered by $`O(R^{4/5})`$ intervals. Summing lengths and allowing for the $b-1$ excluded edges per site proves (6), also trivial for bounded $r$. At $`k\le\ell-L+\log_2(1+r)+O(1)`$ at most $`O(r^{9/5})`$ pairs can pass even this single joint polarity.
