# Small active cost cannot guarantee a common supplier sample

Here is a failure of a proposed extension of [the integer library](integer.md). It applies to **every** library meeting the size bound. In that proof the observer may choose either bit, then a list meeting all relevant questions forcing that bit in its current class. Consider the conjectured replacement of the integer sum by

```math
\sum_{i\in T_j(F,y)} \frac{w_i}{k\mu(U_i)},\qquad k=32w/p.
```

Even if this is $`o(k)`$ for **both** bits, a common library of $`2^{O(k)}`$ lists of length $`O(k)`$ need not supply such a list simultaneously for all classes. This holds for an optimal cover and an optimal weighted logarithmic distribution. The separation persists for a fixed affordable first partition chosen before the library.

## Product with long exclusions

Take $`d\ge2`$, $`t=d^2`$, $`n=(d+1)2^{d^2}`$. Suppliers hold words of $t$ pairs $`(g_u,s_u)\in\{0,1\}\times[n]`$. A question $`(u,g,S)`$ requires $`g_u=g`$ and $`s_u\notin S`$, where $`|S|=d`$. The observer has the same row under the promise, and two arbitrary bits $`V_0,V_1`$. Return $`V_g`$ with identity predicate and separate label $`V_{g_u}`$.

Put $`l=n/(d+1)`$. In each row and group take all $l$-sets of symbols, with rectangle consisting of the suppliers having a symbol therein at that row and group, and questions in that row and group whose exclusion set misses it. Give each rectangle weight $`1/\binom{n-d-1}{l-1}`$, by counting the choices covering one incidence. Total weight per row and group is

```math
c=\frac{\binom nl}{\binom{n-d-1}{l-1}}
 =\frac{n\binom{n-1}d}{l\binom{n-l}d}.
```

This is optimal. For a single row and group the maximum area divided by the full supplier count is $`A=l\binom{n-l}d/(2n)`$. Indeed the ratio of consecutive terms of $`j\binom{n-j}d`$ is at least one just when $`j(d+1)\le n-d`$ in the positive range. For a rectangle touching $r$ rows there is one group per row. Its contribution from each row is bounded by $`A(1/2)^{r-1}`$ because of the other group restrictions. Now $`r\le2^{r-1}`$. Summing incidence constraints proves $`w=2tc`$. We have $`d+1\le c\le\mathrm e(d+1)`$. The lower estimate follows from the formula, and the upper from the [random-subset construction](https://github.com/amcnamara/research-complexity/blob/115caae95dbd48b5d676391df0170df2cd2e6ace/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-weighted-votes/examples.md#incidence-and-covers) with inclusion probability $`1/(d+1)`$.

Under the uniform supplier distribution every left side has probability $`1/(2(d+1))`$, and every supplier touches weight $`tc/(d+1)`$. The weighted logarithmic objective is maximized by this distribution. Its directional derivative toward every supplier is zero. Thus $`w=\Theta(d^3)`$ and $`k=\Theta(d^{3/4})`$ at $`p=\lfloor w^{3/4}\rfloor`$.

## The partition and the adverse question

Partition by the first symbol $`s_1`$, independently of the group. This fixed partition has $n$ classes. For all sufficiently large $d$ it fits since $`\log_2 n=O(d^2)`$ and $`p=\Theta(d^{9/4})`$.

Fix any library of the stated size. All suppliers in all its lists together mention at most $`2^{O(k)}O(k)\lt n`$ first symbols. Choose an unmentioned symbol $s$, its class $F$, and observer input with row one and $`V_g=g`$. On each side the live rectangles for this row and group are exactly those whose symbol sets contain $s$. Their weight is $`c/(d+1)`$. The displayed cost on **each** side is therefore $`2c/k=O(d^{1/4})=o(k)`$.

For each list and either group $g$, put all its row-one symbols in that group into $S$ and pad to $d$ entries avoiding $s$. This is possible because list length is $`o(d)`$. The question $`(1,g,S)`$ is incident to the class, forces $g$ and is missed by the entire list. Hence neither choice of default works. Pooling all public lists before choosing $s$ permits completely arbitrary design of the library given the partition.

## Limits of this test

The class can be handled by sending the two table bits, since the reader knows the group. With unrestricted partition choice the supplier can send all group bits, as $`p\ge t`$ eventually, and the observer then needs exactly one bit. Thus a lower bound based on needing a short list of literal supplier witnesses would fail. The test separates a missing inference about a prescribed partition and library from the communication question.
