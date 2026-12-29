# The disjoint intervals determine the loss

**Candidate · circuit.** Fix any matching $M$ of $r$ pairs $(i,j)$ with $`i\lt j`$ among $k$ positions in their prescribed order. Order distinct binary words lexicographically, first position most significant. A forbidden comparison for $(i,j)$ is

```math
       x\lt y,\qquad x_j=1,\quad y_j=0,\qquad
       \{p\lt j:x_p=0,\ y_p=1\}=\{i\}.                              \qquad (1)
```

Let $N(M)$ be the largest cardinality of a list with no such comparison, and $`\lambda(M)=k-\log_2 N(M)`$. For an inclusive position interval $I$ let $`r_I`$ count pairs wholly inside it. Use base-two logs throughout. Define

```math
     F=\max_{\mathcal I}\sum_{I\in\mathcal I}\log(1+r_I)
```

over disjoint intervals, allowing the empty collection. Then **uniformly in the prescribed order**

```math
                       F/10\le\lambda(M)\le24F.                     \qquad (2)
```

There is no additive error, even when the matching is empty. Inserting unpaired positions does not change either quantity. Project to the paired positions after fixing all other bits to bound the list size from above. Conversely, insert arbitrary bits in an admissible projected list. Any forbidden comparison would already have appeared in projection. Thus each free position doubles capacity exactly. Intervals can likewise be shortened to begin and end at matched positions.

The question comes from [the two rules for prescribed placements](../l3-omitted-arcs/placements.md#two-rules-for-a-fixed-matching) at `212b39e6d88f33b26c9d0a94d87458b1cef65727`. The main step here is a construction in which **one integer sum serves all scales**. Charging a separate sum for each group can overestimate the loss by an unbounded factor.

## The necessary loss

Fix a prefix ending just before a position interval $I$. The distinct restrictions of its extensions to $I$ avoid the internal matching. A violation would lift regardless of later bits. With $`s=r_I\ge1`$, their fraction among the $`2^{|I|}`$ strings is at most

```math
                 \min\{3/4,10/(1+s)\}\le (1+s)^{-1/10}.
```

For the first bound fix all other bits in the interval. The patterns $01$ and $10$ on one matched pair cannot both occur. The second is [the one-erasure inequality (1)](../../reports/2026-12-29-070129-missing-pairs.md#a-graph-on-physical-gates) at `7cbe7a37a033cb0842d4aa40d81f8d877365f3ca`. Use $3/4$ up to $1+s=16$, and $10/(1+s)$ thereafter. Successive conditioning on actual preceding prefixes multiplies these bounds across disjoint intervals. This proves the first half of (2). One may insert the stronger [square estimate (9)](../l3-omitted-arcs/squares.md) separately on large intervals.

## Integer budgets from disjoint intervals

Number positions from one. Let $f(p)$ be the analogous maximum in the prefix through $p$, with **each** logarithm rounded down before summation, $f(0)=0$. It is nondecreasing and $`F/2\le f(k)\le F`$. Appending one interval gives

```math
              f(j)-f(i-1)\ge \lfloor\log(1+r_{[i,j]})\rfloor.         \qquad (3)
```

Conversely the exact recurrence takes the maximum of $f(j-1)$ and all $f(i-1)$ plus these rounded terms. It suffices to consider intervals ending at a second endpoint and starting at a first endpoint. Replacing addition by multiplication and the rounded term by $`1+r_{[i,j]}`$ computes $`2^F`$ with integers. The budgets are properties of the order, computed before choosing the list.

For $`(i,j)\in M`$ write $u=3f(i-1)$, $v=3f(j)$, $`h=(v-u)/3\ge1`$. Choose the power of two $d$ with $`d\le h\lt2d`$. Assign this pair the half-open dyadic interval $[a,b)$ on the **budget** axis by

```math
    a=(\lceil u/d\rceil+1)d,\qquad b=a+d,\qquad
    a-2d\lt u\le a-d,\qquad b\le v\le a+5d-3.                       \qquad (4)
```

In fact $`a\lt u+2d`$ gives $`b\lt u+3d\le v`$ and $`h\le2d-1`$ gives the upper bound on $v$. Group pairs receiving the same interval. The extra distance from $u$ to $a$ is important.

* Every group has all its starts before all its ends, since its start budgets are below $b$ and end budgets at least $b$. For a group of size $s$ take the position interval from its earliest start to its last end in (3). The difference of the two budgets is strictly less than $7d-3$. Therefore $`3\lfloor\log(1+s)\rfloor\lt7d-3`$, so
```math
               \log(1+s)\lt7d/3,\qquad s(s+1)/2\lt2^{5d}.          \qquad (5)
```

* If another dyadic interval strictly contains $[a,b)$, its length $d'$ is at least $2d$ and its left endpoint $a'$ at most $a$. All its starts have budget at most $`a'-d'\le a-2d\lt u`$. Hence all occur **strictly before** $i$.
* For $T=3f(k)$, there are at most $`\lfloor T/d\rfloor`$ groups of length $d$, hence at most $2T$ groups altogether. Here and below an empty matching gives a full list directly.

## One sum and one parity per group

Within a group $D=[a,b)$ rank the starts from 1 through $s$ in their original order. For a word $x$ use the sum of the ranks of its one-starts in this group, written $`R_D(x)`$. Color words by the parity of the number of one-starts in each group, together with just **one** nonnegative integer

```math
                        Q(x)=\sum_{D=[a,b)}2^{6a}R_D(x).             \qquad (6)
```

For every integer boundary $`B\le T`$ the contribution $`Q_{\le B}`$ of groups with $`b\le B`$ lies in $`[0,2^{6B})`$. Indeed (5) bounds each summand strictly by $`2^{6a+5d}`$. The exponents $6a+5d$ are **distinct**. The largest power of two dividing this exponent is exactly $d$, since $a$ is a multiple of $d$ and $6(a/d)+5$ is odd. The exponent then recovers $a$ as well. For these groups each exponent lies in $[0,6B)$. Sum the distinct powers of two. In particular the number of colors is at most $`2^{6T+2T}=2^{24f(k)}`$.

Suppose (1) holds between two words of one color. Let $D=[a,B)$ be the group of $(i,j)$. The two words agree before $i$ by lex order. There are three cases for any group $D'=[a',b')$.

1. **$`b'\le B`$.** Every start of this group occurs before $j$ since its budget is strictly below $`B\le3f(j)`$ and no start can equal the matched end $j$. Only $i$ can gain. For $`D'\ne D`$ the group sum cannot increase. In $D$ the one gain forces at least one loss by parity. Every loss comes later and has strictly greater rank. Therefore the group sum **strictly decreases**.
2. **$`a'\ge B`$.** This contribution vanishes modulo $`2^{6B}`$, independently of what the word does later.
3. **$`a'\lt B\lt b'`$.** Aligned dyadic intervals are disjoint or nested. This group strictly contains $D$, so its starts occur before $i$ by (4). Its contribution is identical in the two words.

The first case gives $`0\le Q_{\le B}(y)\lt Q_{\le B}(x)\lt2^{6B}`$. The other two cases and equality of (6) force these integers to be congruent modulo $`2^{6B}`$. This is impossible. The largest color class therefore supplies at least $`2^{k-24f(k)}`$ admissible words. Every coordinate other than a matched start is free in this construction. No digits for a separate header have been assumed.

## Collision test

[packing.py](packing.py) computes the integer budgets and groups. The 1,069 perfect matchings on two through ten positions test the geometry, but at those sizes all start patterns had distinct colors within each matching. This is a vacuous test of cancellation. A larger control uses **zero-based** positions for the twelve pairs $(i,20+i)$ with $`0\le i\lt12`$ around $(12,13),(14,17),(15,18),(16,19)$.

The groups $[4,8)$ and $[4,5)$ have starts $(10,11)$ and $(14,15)$. A sole one at start 14 and a sole one at start 10 have equal (6). If the end at 30 falls, this gives (1) in the absence of the parities. With parity enforced the start sets $`\{11,14\}`$ and $`\{10,15\}`$ still have equal color, although their sums change in opposite directions. The gain at 15 prevents (1). Exhaustion of all 65,536 start patterns gives 5,936 colors, maximum class size 42, and 558,592 distinct within-class comparisons. All pass, including 118,272 changing the outer two starts. The script also checks all three geometric cases and the sum range on seeded matchings through 1,024 pairs.
