# A short tag suffices for the uniform lower bound

In the [finite exact model](upper.md), for all integers $`R,b\ge1`$ and $`0\le p\le b\sqrt R`$,

```math
\frac{1}{65536}\frac{b^2R}{p+b}
\le W(R,b,p)\le 150\frac{b^2R}{p+b}. \qquad (1)
```

The upper bound is proved separately. Here is the lower bound, including the regime where a $b$-bit word cannot name a position in a set of size $R$.

The supplier picks a position in each row. A question names a set of positions in that row. Every position has a short tag, and each question admits **at most one position of each tag**. The observer with access to the supplier in the separate code can send the tag and the table entry. The reader recovers the position within its own set. For the actual chain we arrange that any large set of possible positions reaches a question avoiding all agreements between any two distinct tables.

Write $`[m]=\{1,\ldots,m\}`$. Logs are base two unless written $`\ln`$. The [ordinary indexing control](controls.md#ordinary-indexing) gives $`W\ge\max\{b,bR/(4(p+1))\}`$. This proves the lower half of (1) if $`R\lt1089`$ or $`b\lt512`$, since $`b^2R/(p+b)\le bR`$ and $`4b(p+1)/(p+b)\le4b`$. Henceforth take $`R\ge1089`$ and $`b\ge512`$.

## Parameters

Set

```math
\begin{aligned}
t&=\lfloor32p/b\rfloor+1,\qquad D=\lfloor R/t\rfloor,\qquad s=\lfloor D/512\rfloor,\\[0pt]
k&=\lfloor b/8\rfloor,\qquad r=2^k,\qquad n=\left\lceil D/(128k)\right\rceil,\\[0pt]
I&=[r]\times[n],\qquad N=rn,\qquad m=2^{b-k}.
\end{aligned}
```

There are $t$ rows, each with triangular budget $D$. Indeed $`t\le33\sqrt R\le R`$ and $`D\ge1`$, so $`D\ge R/(2t)`$. The first coordinate of $`i\in I`$ is its tag. Since $`k\ge64`$ and $`128k\le2^{k/2}`$ for these $k$,

```math
N\le rD,\qquad \log(N/D)\ge k-\log(128k)\ge k/2\ge b/32. \qquad (2)
```

In particular $`N\ge2D`$. The inequality on $128k$ holds at 64 and the right side grows by a larger factor each step.

## A family of question sets

There is a finite family $`\mathcal A`$ of nonempty subsets of $I$ satisfying three properties.

1. Each $`A\in\mathcal A`$ contains at most one position per tag.
2. The incidence $`i\in A`$ has triangular length at most $D$.
3. For every $`G\subseteq I`$ of size at least $D$ and $`T\subseteq I`$ of size at most $s$, there is an $`A\in\mathcal A`$ meeting $G$ and avoiding $T$.

The sets $`G,T`$ may overlap. By shrinking $G$ and extending $T$, it suffices to test exact sizes $`D,s`$.

If $n=1$, use all complements of $s$ positions. Tags are unique, $`D\gt s`$ gives property 3 and the last question of a triangular list excludes every earlier position. This bounds the length by $`s+1\le D`$.

For $`n\gt1`$, we have

```math
D/(128k)\le n\le D/(64k).
```

Draw $`M=Dr`$ independent sets. In each set independently for each tag, with probability one half include no position of that tag, and otherwise include one uniformly random position of that tag. Property 1 always holds. The following bounds apply to the indexed draws, before erasing duplicates and empty sets.

**Bounding the triangular length.** A list of length $`D+1`$ gives two sets of size $`h=\lceil D/2\rceil`$ with no incidences between them. Use the first $h$ positions and the last $h$ question indices. These portions have disjoint indices in the list since $`2h\le D+1`$, and the diagonal conditions force distinct positions and distinct questions within a list.

For $h$ fixed positions with counts $`h_j`$ in the tags, one draw misses all of them with probability

```math
\prod_{j=1}^r\left(1-\frac{h_j}{2n}\right)\le \exp(-h/(2n)).
```

The probability that some such empty rectangle exists is at most

```math
\binom Nh\binom Mh\exp(-h^2/(2n))
\le (2er)^{2h}\exp(-16kh)\le\exp(-12kh). \qquad (3)
```

Here $`N,M\le rD`$, $`h/(2n)\ge16k`$, and $`\ln(2er)\le2k`$. We use $`\binom ab\le(ea/b)^b`$ for $`1\le b\le a`$, which follows by bounding the term of degree $b$ in $`(1+b/a)^a\le e^b`$. Counting two **unordered** sets removes any dependence on $`\log D`$ from the exponent per selected position.

**Avoiding the small set and reaching the large one.** For fixed $`G,T`$ of the exact sizes let $`s_j`$ count positions of $T$ in tag $j$ and $`g_j`$ count those of $`G\setminus T`$ there. The probability a draw avoids $T$ is at least

```math
\prod_j\left(1-\frac{s_j}{2n}\right)\ge\exp(-s/n)\ge\exp(-k/4),
```

by $`\ln(1-u)\ge-2u`$ for $`0\le u\le1/2`$. Conditional on avoidance, tag choices remain independent because the condition factors by tag. The conditional probability of hitting $`G\setminus T`$ in tag $j$ is $`g_j/(2n-s_j)\ge g_j/(2n)`$. Thus conditional failure has probability at most

```math
\exp\left(-\frac{D-s}{2n}\right)\le\exp(-16k)\lt1/2.
```

One draw succeeds with probability at least $`\exp(-k/4)/2`$. The number of choices of $`G,T`$ is bounded by $`\binom{N}{D}^{2}\le(er)^{2D}`$, since $`s\le D\le N/2`$. The probability any pair fails all $M$ draws is at most

```math
\exp\left(4kD-Dr\exp(-k/4)/2\right)\le\exp(-kD). \qquad (4)
```

In fact $`r\exp(-k/4)/2\ge\exp(k/4)/2\ge k^3/768\ge5k`$ for $`k\ge64`$, using $`\ln 2\ge1/2`$. The sum of (3) and (4) is below one. Fix a successful family. Removing empty sets and repeated copies preserves all three properties.

## Many tables over short entries

Use a maximal family $`\mathcal V\subseteq[m]^I`$ in which distinct words agree on at most $s$ positions. With $`a_0=s+1`$, every word agrees with a chosen one in at least $`a_0`$ positions. Counting a choice of positions and arbitrary other symbols gives

```math
|\mathcal V|\ge\frac{m^{a_0}}{\binom{N}{a_0}}
\ge\left(\frac{m a_0}{eN}\right)^{a_0}.
```

We have $`a_0\gt D/512`$ and $`N\le rD`$. Therefore

```math
\log\left(\frac{m a_0}{eN}\right)
\ge b-2k-\log(512e)\ge b/2,\qquad
\log|\mathcal V|\ge bD/1024. \qquad (5)
```

This packing uses the ratio $`N/a_0`$. Bounding the binomial coefficient by $`N^{a_0}`$ would lose the desired estimate for very long tables.

## One task and its two separate messages

Take $`x\in I^t`$, $`y=(u,V)\in[t]\times\mathcal V`$ and $`z=(v,A,H)\in[t]\times\mathcal A\times\mathcal V`$. Require

```math
P(x,z)\iff x_v\in A,\qquad
Q(y,z)\iff u=v\ \land\ \left(V=H\ \lor\ \forall i\in A,\ V_i\ne H_i\right).
```

Return $`[V=H]`$. The domain is nonempty since $`V=H`$ is permitted and the family contains nonempty sets. Within a triangular list for $P$, restrict to one value of $v$ and project each supplier to its entry there. This gives a triangular list for position membership. Property 2 bounds each subsequence by $D$, hence $`\tau(P)\le tD\le R`$.

The first separate message is empty since $`y,z`$ determine the bit. In the second separate code send the tag of $`i=x_u`$ and the entry $`V_i`$. These cost $k$ and $`b-k`$ bits. On a legal triple, property 1 lets the reader recover $i$ as the unique position in $A$ with the received tag. The entry comparison with $`H_i`$ gives the required answer by $Q$. Use an arbitrary default off the promise.

## Every supplier partition forces a large report

Fix any exact chain with at most $`2^p`$ possible supplier messages. If every class had fewer than $D$ positions in every row projection, we would have

```math
N^t\le 2^p D^t.
```

Indeed every class lies in the product of its projections. This inequality contradicts $`t\log(N/D)\ge tb/32\gt p`$ from (2) and the choice of $t$. Fix **one** class, its message $c$, and a row $u$ whose projection $G$ has size at least $D$.

For any distinct $`V,W\in\mathcal V`$ put $`T=\{i:V_i=W_i\}`$. By property 3 a single $A$ meets $G$ and avoids $T$. Choose a supplier in the fixed class with $`x_u\in A`$. The same supplier and question $`(u,A,V)`$ are legal for both observer inputs $`(u,V)`$ and $`(u,W)`$, with opposite answers. Consequently their reports at $c$ differ. The question and supplier can depend on the two words. The class and row do not change. This proves injectivity on all tables for the actual observer map.

Finally, (5) and $`t\le32(p+b)/b`$ give

```math
q\ge\log|\mathcal V|\ge bD/1024
\ge\frac{bR}{2048t}
\ge\frac{b^2R}{65536(p+b)}.
```

The observer could always send the full table index with the supplier silent. Thus this particular task even has optimum $`\lceil\log|\mathcal V|\rceil`$ at the allowed first budget. There is no randomness in the task after the family and code are fixed. No bound on the local computation or codebook size is claimed.
