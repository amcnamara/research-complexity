# What changes when errors or further queries are allowed?

**Density · nonuniform controls.** In the [uniform list model](fiber.md), a single deterministic map with $`2w-1`$ fixed affine tests per output bit can already attain *both* conditional errors below $`1/3`$ at the exact $`n^2`$ De Morgan decision threshold. This is one test below the [LOCAL exact threshold](../mag-local/image.md). Also, for $`w\le r\le 2w`$, there is a deterministic adaptive reduction with $`O(2^{2w-r})`$ queries, false rejection at most $`3/16`$ and no false acceptance. All claims are for sufficiently large $w$. The deterministic claims refer to uniform lists conditioned on the true class. Randomized variants below attain error bounds on each input. Each target decision is exact.

## One common block for the decision slice

Use the pair construction in [LOCAL](../mag-local/image.md) at `d97dc44be4ede54f82eeac1534dcf4bd26ad01d6`, changing the event that activates a block. The explicit table length can also be shortened. Write

```math
d=\lceil3\log_2 w\rceil,\qquad n=2w+d,\qquad M=2^n\le 2m^2w^3.
```

Choose a fixed truth table $H$ on $d$ bits requiring more than $`n^2`$ De Morgan gates even with free constants. There are $`2^{2^d}`$ choices, and at most $`2^{O(n^2\log(n+2))}`$ descriptions of small circuits, by the listing in [the image proof](fiber.md). Here $`2^d\ge w^3`$ and $`n=O(w)`$. This is pure counting. No efficient way of generating $H$ is required.

Address the $M$ output positions by an ordered pair of word indices and $d$ more bits. In the block for $`i\lt j`$, put $H$ when a specified predicate on this pair holds, otherwise put zeros. Put zeros in all unused blocks. If no predicate holds, the zero table has a one-gate description. If some predicate holds, fixing the pair address in any small circuit for the table gives a circuit for $H$ with at most $`n^2`$ gates and constants available. Thus one exact yes query means that **none** of the specified predicates holds. All correctly accepted lists for this query have the same image. A predicate of agreement on any $r$ specified coordinates costs $r$ fixed parities of two bits per output bit, with the address and $H$ fixed in advance.

## One deterministic query at depth one below the exact threshold

Use pairs from the first $`\ell=\lfloor4m/5\rfloor`$ positions. Reject if any such pair agrees on the first $`2w-1`$ bits. The one query above implements this test. Put

```math
U=\prod_{i=0}^{\ell-1}(1-2i/m^2),\qquad
P=\prod_{i=0}^{\ell-1}(1-i/m^2).
```

Unconditionally the acceptance probability is $U$. Given $D$, the selected positions are a uniform ordered sample without replacement. Prefix distinctness implies full distinctness on those positions, so

```math
a=U/P,\qquad b=(U-p a)/(1-p).
```

Let $`x=e^{-8/25}`$ and $`p_*=e^{-1/2}`$. Taking logarithms in the products gives $`P\to x`$, $`U\to x^2`$ and $`p\to p_*`$. In each case the sum of the squared omitted fractions is $`O(1/m)`$, bounding the error of the linear logarithm approximation. Therefore

```math
1-a\longrightarrow 1-x\lt 1/3,\qquad
b\longrightarrow x(x-p_*)/(1-p_*)\lt 9/32.
```

Indeed $`2/3\lt x\lt3/4`$ and $`p_*\gt3/5`$ by alternating Taylor bounds through degree three, and $`(x-y)/(1-y)`$ decreases in $y$ for $`y\lt1`$. This gives a single correctly accepted image with constant advantage, despite LOCAL's exponential image requirement for perfect correctness at this same depth.

For a one-sided alternative use **all** pairs. Then $`P=p`$, $`b=0`$, and $`a\to e^{-1/2}`$.

## One query with a worst-input error guarantee

Apply the same uniformly random invertible binary linear map to every word, then test all pairs on the first $`2w-1`$ coordinates. This preserves the observation count. Each tested difference of transformed coordinates is one affine parity of the raw input. For any fixed unequal pair, its nonzero difference is sent uniformly to one of $`m^2-1`$ nonzero vectors, since an invertible change of basis carries any nonzero vector to any other. Only one such vector disappears under the projection.

Use this test with probability $`2(m+1)/(3m+2)`$, and otherwise output a constant zero table. A list containing a collision always fails the test when used. For a distinct list, a union bound over pairs suffices. For every individual input in the respective classes,

```math
\begin{aligned}
\Pr[\text{false rejection}]&\le
\frac{2(m+1)}{3m+2}\frac{\binom m2}{m^2-1}=\frac{m}{3m+2},\\[0pt]
\Pr[\text{false acceptance}]&=1-\frac{2(m+1)}{3m+2}=\frac{m}{3m+2}\lt1/3.
\end{aligned}
```

Only a seed independent of the input is used. No joint independence of collision events is needed. The deterministic conditional guarantee above follows by a separate construction, since fixing coins in this mixture need not preserve both budgets.

## Several adaptive queries

Let $`T=2^{2w-r}`$ and let the universe be the $`\binom m2`$ unordered pairs. In analysis only, denote the set of pairs agreeing on the first $r$ bits by $`P_0`$ and those agreeing on the last $r$ bits by $`S_0`$. Because $`r\ge w`$, a pair lies in both exactly when its two words coincide. The controller sees only answers to the block queries above. It may ask whether a specified subset of pairs has no member of $`P_0`$, or no member of $`S_0`$.

Initially all pairs are active. For round $j$ let $`P_j,S_j`$ be the two sets restricted to active pairs and let $`s_j=|P_j|+|S_j|`$. This count is for the proof only. Set

```math
J=1+\log_2(16T),\qquad D_j=16T\,2^{-j},\qquad
B_j=16(j+1)^2D_j\quad (0\le j\lt J).
```

All round sizes $`B_j`$ are integers. Independently in each round give every pair an independent uniform bucket in $`[B_j]`$. For each bucket ask the two emptiness questions on its active pairs. Keep all its active pairs if both answers report nonempty sets, discarding them otherwise. After $J$ rounds accept if no active pairs remain. An actual equality survives every round, so false acceptance is zero for every seed.

For a uniform distinct list, the sets are disjoint. A given pair agrees on any specified $r$ bits with probability $`(T-1)/(m^2-1)`$, since the second word is uniform among the words different from the first. Thus

```math
\mathbb E[s_0\mid D]=m(m-1)(T-1)/(m^2-1)\le T.
```

The probability that $`s_0\gt D_0`$ is at most $`1/16`$. Now fix a distinct input and the full history preceding round $j$. A member of either set can survive only by landing with a member of the other. The fresh bucket labels give

```math
\mathbb E[s_{j+1}\mid X,\text{ history}]
\le 2|P_j||S_j|/B_j\le s_j^2/(2B_j).
```

When $`s_j\le D_j`$, Markov's inequality bounds the chance of $`s_{j+1}\gt D_{j+1}=D_j/2`$ by $`1/(16(j+1)^2)`$. Summing over the first failure gives probability at most $`1/16+2/16=3/16`$, since $`\sum_{k\ge1}k^{-2}\le2`$. Otherwise $`s_J\le1/2`$, hence $`s_J=0`$. Every retained bucket would contain a surviving member of both sets, so no pairs remain. Averaging over the seed fixes all bucket maps for all rounds with conditional false rejection at most $`3/16`$ and still zero false acceptance. The fixed maps need no further random bits. This guarantee is over uniform distinct inputs, without a per-input promise.

For the pointwise randomized version, first apply a common random invertible map as above, independent of all bucket labels. For any fixed distinct list each pair has the same agreement probability as under the conditional law, since $`T-1`$ nonzero differences project to zero on either specified coordinate set. The initial mean bound therefore holds over the map for each such list. Fix that map before exposing any bucket choices. The argument for subsequent rounds is conditional on the resulting list and gives the same overall error bound. Repeated words survive every choice of map and buckets.

The total query count in the worst case is

```math
q=2\sum_{j=0}^{J-1} B_j
\le512 T\sum_{j\ge0}(j+1)^2/2^j
=6144 T .
```

This uses the shrinking idea in [Håstad and Wigderson, section 4](https://theoryofcomputing.org/articles/v003a011/v003a011.pdf#page=4). Their players hold the sparse sets. Here the sets can only be inspected by the two kinds of subset emptiness queries. The fresh buckets, cost and probability argument above are self-contained.

## What the bounds price

For fixed bucket maps and history, an output bit either is zero or uses the same $r$ tests as its pair. At the gate level, both kinds of pair flags can be computed once with $`O(rm^2)`$ ordinary gates. In each round maintain an active bit for each pair, mask the flags by that bit, reuse each wire for all copies specified by $H$, and update from the two answers for the pair's fixed bucket. For fixed coins a common linear word map can be computed once in $`O(w^2m)`$ gates, within $`O(wm^2)`$. With free fan-out, the additional work including the final decision is $`O(Jm^2+q)`$ gates. The $q$ tables have $qM$ input positions counted with multiplicity. Replacing the decisions by ordinary circuits of size $`C(f_{n,2})`$ gives an upper cost of $`O(wm^2)+qC(f_{n,2})`$. For the single query the cost is $`O(wm^2)+C(f_{n,2})`$. These upper costs already allow quadratic dependence on the number of words. There is no useful target gate lower bound by subtraction here.

For $`2w-r=O(\log w)`$ the construction uses polynomially many queries in $w$. The [transcript obstruction](queries.md) excludes that many at $`r\le w/2`$ with no extra observations. The regions between these sufficient and excluded depths remain open for bounded error. For exact single-query encodings, use LOCAL's sharper conclusion instead.
