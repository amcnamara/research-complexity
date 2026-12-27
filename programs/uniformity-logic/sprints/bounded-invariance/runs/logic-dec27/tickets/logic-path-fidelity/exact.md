# Exact equality costs more than listing the records

At size $u\ge2$ let $N=2^{u^2}$ count binary matrices with loops allowed, $t=u!$ and $M=(v-2)!$ for a path of $v$ vertices. In the fixed-prefix experiment take a uniform suffix after `1,2` and compare with the swapped mate, which always returns zero. Let $\Delta$ be the probability of different outputs for a uniform graph and an independent uniform relabelling of it. The test may use two nonadaptive table queries at that size.

**Exact criterion.** The exchange probability can equal $\Delta$ for all tables precisely when

```math
\frac{Nt}{2}\ \mid\ M .
```

This also holds with an arbitrary number $M$ of equally likely deterministic tests in place of suffixes. The least feasible count is half the number of graph-permutation records. For factorial counts the minimum path length has order $u^2$, even though the [prior lossless pair code](../logic-path/path.md#using-the-full-permutation-of-a-suffix) has order $`u^2/\log u`$ vertices at `07a08d8508a93024be3a53e7e99bbe3aa02a86b1`.

## Necessity by a single flip

A consistently directed spanning path with no extra arcs has trivial automorphism group. The orbit of any such graph on $u$ points has size $t$. Set the table to one on exactly one graph of this orbit. A uniform relabelling sends any given graph uniformly onto its orbit since the fibres are cosets of a stabilizer. Consequently

```math
\Delta=\frac{2(t-1)}{Nt}=\frac{t-1}{Nt/2}.
```

The numerator is odd and coprime to $t$, so this is in lowest terms. The observed probability has denominator dividing $M$. This obstruction needs only a deterministic comparison on each of the equally likely outcomes.

## Indexing exactly half of the records

An integer from zero through $Nt/2-1$ selects a permutation $\pi$ by quotient on division by $N/2$ and an index $z$ by remainder. Use the [earlier lexicographic unranking](../logic-path/encoding.py) at the same revision. A record tests the XOR of $E(G)$ and $E(G^\pi)$, where $`G^\pi_{ij}=G_{\pi(i),\pi(j)}`$. The full list has $Nt$ records. We need half its XOR sum for every assignment of bits.

* When $\pi$ and $\pi^{-1}$ differ, use the smaller permutation in lexicographic order in **both** blocks. In its own block take $G=z$, and in the other take $G=N/2+z$, using padded row-major integers. The full sums for the two permutations agree by reversing each comparison and reindexing graphs. The two half blocks together give exactly one such sum.
* When $\pi$ is an involution, including the identity, it permutes the $u^2$ bit positions in cycles of lengths one and two. Order the $p$ transposed pairs by their smaller index. Take one matrix of every nonfixed pair $G,G^\pi$ by requiring its first unequal bit pair to read `01`. For the $j$-th pair, starting at one, this leaves $u^2-(j-1)-2$ free bits. Each earlier pair takes one free bit copied to both positions. Use the index within this interval to fill free bits in a fixed order. These intervals have total size $`\sum_{j=1}^p N/2^{j+1}=N/2-N/2^{p+1}`$. Fill the rest of the block with a self-comparison at the all-zero graph. All fixed graphs would have contributed zero.

Every unordered pair of **distinct** endpoints receives exactly half its original multiplicity. There is no need to count automorphisms. When the divisibility holds, suffix rank modulo $Nt/2$ repeats each slot **equally often** and gives exact equality. The indices, permutations, intervals and matrices have polynomial bit cost in $u$ at the minimum path length, and both endpoints are fixed before either query.

## Factorial threshold and inclusive transfer

Write $\nu(j)$ for the exponent of two in $j!$, equivalently $j$ minus the number of ones in its binary expansion, by summing $\lfloor j/2^i\rfloor$ for positive $i$. Put $`m(u)=u^2+\nu(u)-1`$. The exact minimum is

```math
V_{\rm ex}(u)=2+\min\{l\ge u:\nu(l)\ge m(u)\}
              = u^2+u+O(\log u).
```

The threshold implies $l\ge u$ even without that restriction. All odd factors of $t$ then divide $l!$. We have $l\le2m(u)$ by counting even factors and $l=m(u)+O(\log u)$ by the binary formula. At the first crossing the overshoot is less than or equal to $\log_2 l$, since the final factor contributes at most that many twos. This is below $`2u+1\le m(u+1)-m(u)`$ as $`l\le2(u^2+u)\lt2^{2u+1}`$. Hence the exact size map strictly increases.

Let $k$ be least with $k!\ge N$. At $v=k+3$ exact equality is impossible **for every** $u\ge2$. At $u=2$ we have $\nu(5)=3\lt4$. For $u\ge3$, $`(u^2-1)!\ge2^{u^2}`$ by induction from $5!\ge 2^6$ on the exponent. Thus $k+1\le u^2$ and $`\nu(k+1)\le u^2-1\lt m(u)`$. By contrast, preserving the full record as a decodable certificate only needs $M\ge Nt$. That capacity condition by itself gives no unbiased sampling guarantee.

Use $V_{\rm ex}(1)=2$ with no tests, reject sizes outside the image on $u\ge2$, reject nonpaths and require the ordered prefix `1,2`. A scan of $u\le v$ inverts the size map in polynomial time. Positive $\Delta$ is equivalent to a source disagreement, so a path disagreement through $V_{\rm ex}(n)$, even by the prescribed swap, is equivalent to one in the source through unary $n$. A true path answer supplies the source pair in the reverse direction. Both queries are charged, and the wrapper is fixed independently of $n$.

## Controls

Run `python3 -B exact.py`. [The control](exact.py) checks minimality, strict increase and the divisibility obstruction through size 64. For $u=2,3,4$ it compares every nonloop pair multiplicity against the full list, respectively 6, 1,136 and 713,908 distinct pairs. The exact path lengths are 8, 14 and 22. Sampled ranks include the last suffix at each of these sizes, with a zero mate.
