# An effective cover on every sparse progression

The [earlier second test](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/orders.md#two-finite-tests) gave density zero. The following construction rejects all but a power-saving number of sizes in the block. The set retained is an overestimate. It never calls a source machine.

## Scope and parameters

Fix the [same stretched clock](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/block.md) with exponent $`d\ge2`$, odd stretch $`L\gt4c`$ and the same one-isolate sentence. At the positive even order $`2N=2(cM+h)`$, $`0\le h\lt c`$, ask whether **one** simple undirected graph of maximum degree three has $b$ successful singleton markings on those same edges with $`|2b-2N|\le2D`$. Take $`D=c-1+x`$, $`0\le x\le c-1`$. The algorithm works also for $`0\le D\lt c-1`$, when no damaged piece fits. Take

```math
F(z)=(1+L(z^d+2z-1))^2,\quad P=2d,\quad f_0=F(0),\quad g=\gcd_{0\le z\le P}(F(z)-f_0),\quad q=2D+1 .
```

A scheduled area is $`K_j=F(j+2)`$. As in the [fixed divisor argument](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/supply.md#small-primes-and-the-common-divisor), the next finite difference vanishes, so this $g$ applies to every integer input. Every scheduled area is $`f_0`$ modulo $g$ and one modulo $L$, with $`L\mid g`$.

Fix a residue $`M\equiv r\pmod g`$. A triple $`(i,s,a)`$ with $`i\in\{0,1\}`$, $`0\le s\le4c`$, $`a\in\{0,1,2\}`$ is compatible if, writing $`v=h-ci`$, $`T=2v+s+1`$, $`Q_a(w)=w(w+a)`$, one has

```math
T\ge1,\quad v+s+[a=2]+[T=2]\le x,\quad r+i\equiv s f_0+Q_a(w)\pmod g\ \text{for some }w . \qquad (1)
```

The sparse hypothesis is **no compatible triple with $`s\ge P`$**. It is checked by finite enumeration, including $w$ modulo $g$. Let $S$ denote the largest compatible count, or zero if the set is empty. We treat absence of triples separately when counting work. In particular $`S\le P-1`$.

**Theorem.** For any such progression and each dyadic block $`[X,2X)`$, put

```math
J=(4P)^{2q+1},\qquad \delta=\frac{1}{2J}.
```

In deterministic $`O(X^{1-\delta})`$ total bit time one can construct a sorted disjoint union of integer intervals of total cardinality $`O(X^{1-\delta})`$ within the progression covering **all passing sizes in the block**. The block can be in $M$ as in the parent, or in the actual order $2N$. Constants are effective for the fixed compiler and tolerance and can be extremely large. The construction is uniform in $X$ and uses no advice.

## Why all possible graphs are covered

Retain $`M=0,1`$ when present. For $`M\ge2`$ use the [graph criterion](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md#criterion) and [ledger](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md#counting-before-using-geometry). For $`D\lt c-1`$, apply the extraction at $c-1$ to the same graph, then use its actual deficit bounded by $D$. Every silent cell would cost at least $c-1$ by the ledger, so only the clean case survives. There is no excess of votes. With $m$ cells, $u$ corners and $f$ missing eligible votes, one needs

```math
T=2(N-cm)+u\ge1,\qquad N-cm+u+f-1+[T=2]\le D .
```

The cells use $2cm-u$ vertices. The best completion on the exact order uses one voting isolate when $T=1$, two nonvoting isolates when $T=2$, and otherwise one voting isolate and a path on $T-1$ vertices. The path cannot supply a hub. In particular the loss at two leftover vertices cannot be discarded in the compatibility test.

The [same bounds](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md#a-silent-cell) give $`u\le q\lt L`$ and $`|N-cm|\le D`$. Thus $`m=M+i`$ with $`i\in\{-1,0,1,2\}`$. At most one cell can be silent. Then $`|N-cm|\le x`$, so $`i\in\{0,1\}`$ and $`x\ge0`$.

* With no silent cell, $m$ is a sum of $u$ genuine scheduled areas. With one silent cell in an orbit missing a cut family, $m$ is a sum of $u$ such areas plus $`1\le H\le63180`$, with $f=c$. The orbit has no corner. Consequently $M$ has the form of [the pure bound](pure.md#inputs-and-claim) with offset $-i$ or $H-i$. The code can reduce $q$ to the largest numerically possible $u$, checking the vertex and vote conditions and $`r+i\equiv u+H\pmod L`$ with $H=0$ in the clean case. This only enlarges the exponent saving. It can skip this part entirely if no count fits.
* Otherwise a rectangle with one failed source has area $`Q_a(w)`$ and one corner. The remaining $s$ corners are genuine. The [sign and endpoint tests](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md#both-cut-families) force $`f\ge c-1+[a=2]`$. Thus (1) is necessary even for small damaged pieces. In particular $`s\le S`$ and $`M=Q_a(w)-i+\sum_{\nu=1}^s K_{j_\nu}`$ with positive $w$.

Allow **all** [framed numerals](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) $`1f(e)f(z)1^\alpha`$ as indices, with $`f(v)=1^{|v|}0v`$. Here $f(v)$ denotes the length encoding, independently of the vote loss. No validity test, simulation or table lookup for acceptance is needed. For every relevant order the sum of genuine areas is at most $2X+2$. The [pure digit cover](pure.md) therefore suffices for the first bullet.

## Pricing the mixed part

Use $`n=\lceil\lambda(2X+2)/P\rceil`$ with positive binary length $`\lambda`$. Any contributing index has at most $n$ bits. For a fixed pair of payload lengths $`E,m'`$ and trailing length $`\alpha`$, there are $`2^{E+m'}`$ possibilities and $`2(E+m')+\alpha+3\le n`$. The number $V$ of enumerated indices is bounded by

```math
V\le (n+1)^3 2^{n/2}=O((1+\log X)^3 X^{1/(2P)}) .
```

For each compatible triple generate all ordered $s$-tuples with repetition, evaluate their sum $Z$, and enumerate $`1\le w\le\lfloor\sqrt{2X+1}\rfloor`$. Keep the points $`Z+Q_a(w)-i`$ within the requested block and residue. Overcounting small rectangles is safe. There are at most

```math
O\big((1+\log X)^{3S} X^{1/2+S/(2P)}\big)
```

points before removing duplicates. The exponent is at most $`1-1/(2P)`$ even at $S=P-1$. The enumeration uses polynomially many bit operations in $n+1$ per tuple or point, including binary arithmetic on fixed-degree polynomials. If no triple exists this part contributes nothing.

## Actual order, output and single queries

[cover.py](cover.py) uses the affine output $`a_0 M+b_0`$ with $`(a_0,b_0)=(1,0)`$ for quotients or $`(2c,2h)`$ for graph orders. Clip the pure intervals and mixed points to the preimage of $`[X,2X)`$ and the selected progression. The preimage in nonnegative $M$ lies within $`[0,2X)`$. Expand only the surviving progression points in each interval and map them individually to the output. This avoids counting the integers between consecutive orders as part of the progression. Sort and merge, removing repeats. One can use a fixed number of tapes for a sequential merge sort with $`O(\log X+1)`$ passes. The Python reference uses in-memory lists.

In the pure proof the **sum** of interval lengths before merging is $`O((1+\log X)^q X^{1-1/J})`$, including overlaps. Thus enumeration, expansion, sorting and bit costs together are bounded, for example, by

```math
O\left((1+\log X)^{q+3P+6}\left(X^{1-1/J}+X^{1-1/(2P)}\right)\right)=O(X^{1-\delta}) .
```

This proves both claims. The same guarantee holds for the union over all qualifying progressions by finite enumeration of $`h,r`$, followed by merging. For a total block of actual orders, odd or nonpositive inputs can be rejected outright. No conclusion about the excluded progressions follows from this algorithm.

After construction an indexed array gives membership by binary search in $`O((1+\log X)^2)`$ bit cost with random access to records. This price excludes construction and assumes indexed access. **Without preprocessing**, test the progression and the pure digit rule directly. In the mixed case enumerate only $Z$, testing $`M+i-Z=Q_a(w)`$ by one integer square root with an exact positive-root check. This gives

```math
O\big((1+\log X)^{3S+4}X^{S/(2P)}\big)
```

bit time and $`O(1+\log X)`$ work bits for fixed parameters, using depth-first generation with a fixed number of frames. In particular membership is polynomial in the binary length if there is no compatible **positive** count. In all cases this is membership in the cover. Outside it the answer is no. Inside it no decision is inferred.
