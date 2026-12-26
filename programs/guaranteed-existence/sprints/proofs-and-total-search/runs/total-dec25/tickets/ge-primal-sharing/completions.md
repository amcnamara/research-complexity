# Three covering vertices defeat the fair core tests

A near identity for [the core laws](interpolation.md) identifies the limit of both averages. Its columns are spanning, connected, have degree exactly $m$, contain only one cycle and admit a three-vertex cover of the fixed comparisons. They extend to degree $n$ while surviving **every** pivot of the fixed initial cuts. The comparison is with the same ordered triangle and full star definitions as in the [first test](average.md).

## Statement

For $`m\ge7`$ put $`K=\lfloor m/4\rfloor`$. There is **one** signed rational sum $A$ of triangle columns of the stated form, costing at most $`2m\binom m3`$ in absolute coefficient mass, for which

```math
0\le E_{j,s}(F-A)\le 3m^4 e^{-(s-3)/8}
\quad\text{if}\quad s\ge3,\ j\ge0,\ m-j-s\gt K. \qquad (14)
```

With a nonempty prefix the error is identically zero on every sampled tournament. With no prefix it is the **expectation** that is small for large cores. This gives no pointwise upper bound. Indeed $A$ uses only refinements of a single orientation on a single triple. It gives zero on a reversed triangle beating a transitive remainder, where $`F=1`$.

## Two completions

Fix a directed triangle on three labels, one of them $c$. Put $`N=m-3`$. For $`0\le k\le K`$ choose $k$ of the $N$ outside labels uniformly as leaves. Take the indicator $B$ that the directed triangle occurs and $c$ beats all the leaves. Let $U$ consist of the other $`N-k`$ outside labels. For each $`y\in U`$, use two columns.

* The positive column fixes $B$, makes $y$ lose to all the other members of $U$ and fixes $`c\to y`$.
* The negative column fixes $B$, makes $y$ beat all the other members of $U$ and fixes $`y\to c`$.

Use magnitude $`\binom{k+2}2/\binom Nk`$ per occurrence. Sum over **all** choices. The charge in literals is $`3+k+(N-k-1)+1=m`$. Every vertex is joined to the triangle by the two attached trees, and $c$, one more triangle label and $y$ cover every edge. The two signs cost before merging

```math
2\sum_{k=0}^K (N-k)\binom{k+2}2\le 2m\binom m3 .
```

The number of occurrences is $`2\sum_{k=0}^K(N-k)\binom Nk`$ and can be exponential. The small rational mass is **not** a bound of this size on support or integer cost. These coefficients individually need $`O(m)`$ bits and a literal list takes $`O(m\log m)`$ bits.

On success of $B$ the triangle lies in the core. At least one suffix vertex lies in $U$, so the positive sum over $y$ selects exactly one sink, beaten by $c$. If $`j\ge1`$ then the entire prefix lies in $U$, since $c$ cannot beat any prefix member. Thus the negative sum selects exactly one source beating $c$. Their difference vanishes, as does $F$.

## Calculation with no prefix

Write $`l=s-3`$. The oriented triangle occurs with probability $`p=\binom{s}{3}/(8\binom{m}{3})`$. Conditional on that event, let $X$ count core members in the chosen leaves. Conditional also on the positions, the positive success probability summed over $y$ is $`2^{-X}`$. Among the $`l-X`$ remaining core vertices a candidate $y$ must win $`l-X`$ additional fair comparisons, including the one with $c$. A suffix vertex cannot do this. The negative success probability summed over $y$, including the leaf comparisons, is therefore $`(l-X)2^{-l}`$, also valid when $`l=X`$. The total negative debit in the expectation is at most $`m\binom m3 2^{-l}`$.

To evaluate the positive part, extend the bare fan sum through $`k=N`$ for this calculation only. Conditional on the triangle, let $D$ be the number of outside vertices beating $c$, distributed as $`\mathop{\mathrm{Bin}}\nolimits(l,1/2)`$. For fixed $D$, the uniform fan average has the following sum.

```math
\sum_{k=0}^N\binom{k+2}2\frac{\binom{N-D}k}{\binom Nk}
=\sum_{k=0}^N\binom{k+2}2\frac{\binom{N-k}D}{\binom ND}
=\frac{\binom{N+3}{D+3}}{\binom ND}.
```

Count a subset of size $`D+3`$ by the position $`k+3`$ of its third member. Averaging and restoring the triangle probability gives

```math
p\sum_{a=0}^l 2^{-l}\binom la
\frac{\binom{N+3}{a+3}}{\binom Na}
=2^{-s}\sum_{b=3}^s\binom sb
=1-(1+s+\tbinom s2)2^{-s}.
```

Subtracting this from $`E_{0,s}F=1-2s2^{-s}`$ leaves $`\binom{s-1}2 2^{-s}`$. For each omitted $`k\gt K`$ the expected bare leaf factor is at most $`(1-l/(2N))^k\le e^{-l/8}`$ by marking a fair subset of the leaves and bounding the probability it misses the other core labels. This costs at most $`\binom m3 e^{-l/8}`$. Adding both debits and the binomial remainder gives (14).

## Which inference fails

Take any signed combination $`\Phi=\sum_{j,s}a_{j,s}E_{j,s}`$ with the above suffix condition. If $`|\Phi(F)|\ge1/2`$ and

```math
3m^4\sum_s |a_{0,s}|e^{-(s-3)/8}\le\tfrac14,
```

then $`|\Phi(A)|\ge1/4`$. At least one of the individual columns has

```math
|\Phi(W)|\ge\frac{1}{8m\binom m3}. \qquad (15)
```

This only uses the coefficients of the no-prefix laws in the error budget. It covers both [the single-size average](average.md) and [the square-size interpolation](interpolation.md) at their stated asymptotic halving thresholds. Indeed the smallest core grows at least quadratically in $d$, the leftover size $m$ is polynomial in $d$ there, the suffix has size greater than $K$ and the relevant weights have absolute sum at most $`2d`$ for $`r=d`$. To extend each term to the original $n$ labels add $`c\to v`$ for each earlier discarded vertex $v$. Every fixed cut has positive sign for every pivot, leaving exactly the desired residual. The degree becomes $n$ and the same three vertices still cover the term. Thus testing all such columns **one at a time** by any of these averages cannot prove a superpolynomial lower bound on that mixed family, even though the term answering the test may depend on it.

This is a limitation on the law being tested. In particular the [supervisor's row-cover candidate](../../reports/2026-12-26-050558-row-covers.md) at `acb5817c2d2818bc8bedafd2ea5b4e2fceb60efb` predicts that a genuine identity with all terms covered by three vertices is impossible from fifteen labels onward. The obstruction (14)–(15) uses no premise from that report.

[Exact checks](completions.py) generate the two completed lists on seven through ten labels, test all free core comparisons through core size six conditional on the specified triangle, and use symmetry of the list outside that triangle. The code verifies the convolution through forty outside labels. With 200 labels, no prefix and a core of 100 the expected deficit is about $`2.30\cdot10^{-5}`$. At ten labels and core size three it is still $`23/96`$.
