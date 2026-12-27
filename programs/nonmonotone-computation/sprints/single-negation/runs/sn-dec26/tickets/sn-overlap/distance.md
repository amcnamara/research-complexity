# Many odd pairs with a prescribed number of disagreements

Let $t$ be a large prime, $`m=2t-1`$, and let the alphabet consist of all $`\ell`$-bit strings, $`q=2^\ell=\Theta(t)`$. For any $`U\subseteq[q]^m`$ with

```math
 |U|\ge q^{m-t/8-o(t)},
```

one can fix $`m-t`$ positions and their values so that the resulting set $V$ of strings on the remaining $t$ positions contains at least $`q^{(7/4-o(1))t}`$ ordered pairs with both properties below.

1. The two symbols differ at each of the $t$ positions.
2. The inner product modulo two of the concatenated strings is one.

All estimates below apply to arbitrary subsets, including the projections selected by [the circuit cut](cut.md).

## Distance first

Join strings of $U$ if they differ in exactly $t$ positions. A family without such a pair has size at most

```math
 a=\sum_{j=0}^{t-1}\binom mj q^j\le 2^m q^{t-1}.
```

Here is the polynomial argument in full. Work over the prime field of order $t$, independently of the alphabet. For each string $x$ of an independent family take the function of $y$

```math
 P_x(y)=\prod_{h=1}^{t-1}\left(\sum_{i=1}^m {\bf1}\{y_i\ne x_i\}-h\right).
```

It is nonzero at $x$. For any other family member the distance is between one and $`2t-1`$ and different from $t$, hence nonzero modulo $t$. Thus $`P_x`$ vanishes there. These functions are linearly independent by diagonal evaluation. Expand each using $`{\bf1}\{y_i\ne x_i\}=1-{\bf1}\{y_i=x_i\}`$. Repeated tests on the same coordinate collapse. Every term specifies at most $`t-1`$ coordinates and their symbols, so the dimension is at most $a$. This is the [Frankl and Wilson polynomial method, Theorem 1](https://www.cs.umd.edu/~gasarch/TOPICS/CRT/FW.pdf#page=2) specialized to the position-symbol sets of words.

Let $e$ count **ordered** adjacent pairs. In a uniform ordering of the vertices, those preceding every neighbor form an independent set. Their expected number, by Cauchy–Schwarz, gives

```math
 a\ge\sum_{x\in U}\frac1{1+\deg(x)}
 \ge\frac{|U|^2}{|U|+e}.
```

In our range $`|U|/a`$ diverges. Thus $`e\ge |U|^2/(2a)`$ for large $t$. Partition the ordered pairs by their $t$ differing coordinates and the common string on the others. There are at most $`2^m q^{m-t}`$ parts. For some such choice, the fiber $V$ has at least

```math
 \frac{|U|^2}{2a\,2^m q^{m-t}}
 \ge \frac{|U|^2}{2^{2m+1}q^{m-1}}
 \ge q^{(7/4-o(1))t}
```

ordered pairs differing everywhere. The exponent uses $`m+1=2t`$ and $`2^{O(t)}=q^{o(t)}`$.

## Parity with forbidden equalities

For $b$ bits, the sign matrix $`H_{xy}=(-1)^{\langle x,y\rangle}`$ satisfies $`HH^{\mathsf T}=2^b I`$. Two different rows cancel in their dot product by flipping one bit where their indices differ. By Cauchy–Schwarz the absolute sum on a rectangle $`X\times Y`$ is at most $`2^{b/2}\sqrt{|X||Y|}`$. In particular a constant-sign rectangle has area at most $`2^b`$. This is [Lindsey's lemma for inner product](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Communication/Discrepancy.html).

We need cancellation even after dropping all pairs that agree at some position. Use inclusion-exclusion. For a set $J$ of coordinates forced equal, partition the pairs by the common assignment $z$ there. Write $`V_z`$ for the fiber on the remaining coordinates. The common symbols contribute a constant sign within each such square, possibly depending on $z$. The rectangle estimate with $`b=\ell(t-|J|)`$ bounds the absolute total for this $J$ by

```math
 \sum_z q^{(t-|J|)/2}|V_z|
 =q^{(t-|J|)/2}|V|.
```

Summing these bounds over $J$ shows that even and odd counts among the everywhere-different pairs differ by at most

```math
 (1+\sqrt q)^t |V|
 \le q^{(3/2+o(1))t}.
```

This is smaller by a vanishing factor than the pair count above. Half the pair count minus half this error proves the stated lower bound for odd pairs. In particular this argument needs no independence of the symbols of a uniform member of $V$.
