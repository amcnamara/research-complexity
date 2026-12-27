# The optimal table cost up to a polynomial factor

Use the [same two branches](proof.md) and the [same table requirement](schedules.md), changing just the matching polynomials. Replace each edge test by equality of its two vertex bits.

```math
 P_i(Z)=\prod_{\{a,b\}\in\mathcal M_i}(1+z_a+z_b).
```

Each test still needs two binary operations. Let $n\ge3$ be odd and $N=n+1$. Take **any** partition of the edges of the complete graph on $N$ vertices into $n$ perfect matchings. For a set of vertices $S$, let $c_i(S)$ count edges of matching $i$ with exactly one endpoint in $S$. Define

```math
 w=\min_{\pi}\max_{0\le d\le N,\ 1\le i\le n}c_i(\{\pi_1,\ldots,\pi_d\}),
 \qquad c=\max_{i\ne j}\#\{\text{cycles in }\mathcal M_i\cup\mathcal M_j\},
```

where the minimum uses all vertex orders. Let $T$ be the minimum gate count over all schedules on this presentation and all circuits providing their distinct rows as individual wires. Then

```math
 2^w-1\le T\le 54(3n+2)\left(1+n+\binom n2\right)2^{w+c}.
```

The upper bound uses disjoint products. The lower bound holds even if the table implementation uses overlapping products. For the cyclic construction in the original proof along odd primes, $c=1$. Thus $`\log_2 T=w+O(\log n)=n/4+o(n)`$ along that sequence. On exactly the same inputs the root still has the [explicit quadratic construction](omissions.md), and the original requests at $H$ still contain $`2\cdot 3^n-1`$ different functions.

## Lower bound for any schedule

Each matching has an identifying input. If precisely the two endpoints of an edge are one, just the matching containing that edge passes. This proves linear independence, hence the count of original distinct restrictions at $H$ as before. Every $P_i$ has degree $N/2$ by disjointness. All rank upper estimates for the two branches and the explicit quadratic construction remain valid.

At a balanced vertex cut, averaging over matchings gives $`w\ge\lceil N^2/(4n)\rceil\ge2`$. Follow the [path taking all first-bank overlaps](schedules.md) to $H$. Record the order in which vertex bits are fixed along it. They cannot be lost. Extend this prefix to any full vertex order.

* If some visited state cuts at least $w$ edges of one matching, isolate that matching by the same selector settings as in the path proof. Keep $w$ crossing edges and fix both ends of every other edge of that matching to zero. The resulting submatrix is identity of order $2^w$. Its rows are distinct point indicators, each of degree $w$ on the free side. None can be a restricted constant or input.
* Otherwise a cut of size at least $w$ in one matching must occur **strictly later** in the extended order. At $H$ there must therefore still be at least $w+1$ free vertices. Fix a free vertex and select $w$ other free vertices. Its edges to these vertices belong to $w$ different matchings. At $H$ all of $X$ is assigned. Set $Y$ and the fixed vertex bits to zero and vary just the selected $w$ coordinates of $X$. Each chosen pair can still be set to one with all other vertex bits zero, distinguishing the $2^w$ sums. Every nonempty sum is one on some such pair but zero on all singleton inputs. It is neither a constant nor an input.

This proves the lower bound without assuming a common order across gates. The second case uses the actual overlap requirement during descent.

## Sharing the rows along a single order

Take an order attaining $w$. Split at the root on all vertex bits in that order, then $X,Y,t$. Only after all inputs are fixed, join down the original graph. Every row of a descended state is then constant.

At vertex prefix $S$ of size $d$, consider the vector of residual matching functions. Its value determines the entire root row since only the $P_i$ use vertex bits. Say a matching survives if its residual is nonzero, equivalently if every fully assigned edge in it has equal endpoints.

* If none survives there is one vector.
* If just matching $i$ survives, the vector is determined by $i$ and the bits on the assigned sides of its $c_i(S)$ crossing edges. This gives at most $n2^w$ vectors.
* If $i,j$ both survive, the assignment is constant on every component of their union induced on $S$. This graph has maximum degree two and
  $`d-(c_i(S)+c_j(S))/2`$ edges, by counting internal edges of each matching. Its components are paths, isolated vertices and at most $c$ cycles. Its component count is therefore at most $`(c_i(S)+c_j(S))/2+c\le w+c`$. There are at most $2^{w+c}$ such assignments per pair. Summing over pairs overcounts harmlessly.

Thus there are at most $`K=(1+n+\binom n2)2^{w+c}`$ vectors at each prefix, including the fully assigned vertex set. For each resulting vector of constants, partial selector assignments at a fixed later level affect the linear form $H$ by one constant bit. Each register chain's multiplier depends on the assigned selectors through their weight modulo three, by the order-three update in the original proof. This gives at most $18K$ rows per level before the last bit $t$ is assigned. All subsequent values are constants.

Build the table backwards. Equal rows on the same level have equal restrictions for each value of the next bit, so one interpolation with three gates per distinct row suffices. Its product is disjoint because the next level omits the split variable. There are $3n+2$ split levels. This gives the claimed upper bound, with no cost for reusing equal outputs. Finding a minimizing order efficiently is outside this existence estimate.

## Rate for cyclic matchings

For an odd prime $n$ the round-robin matchings in [the construction](proof.md) form a perfect one-factorization. Indeed, any component of two distinct matchings avoiding infinity would be closed under the two reflections $`a\mapsto 2i-a`$ and $`a\mapsto 2j-a`$. It avoids their fixed points, which are adjacent to infinity. The composition is translation by a nonzero residue, transitive for prime $n$, a contradiction. The union is a single cycle. This is the classical [prime-order case of perfect one-factorization](https://encyclopediaofmath.org/wiki/One-factorization), where the parameter $n$ counts the finite residues.

For completeness, a uniformly random order gives

```math
 \frac{N^2}{4(N-1)}
 \le w\le \frac{N^2}{4(N-1)}+\sqrt{24N\log N},
```

with natural logarithm inside the square root. For one matching and prefix length $d$, the expected crossing count is $`d(N-d)/(N-1)`$ by exposing the partner of each prefix vertex. Reveal the order one position at a time and take conditional expectations of the crossing count. Completions under two possible next vertices pair by swapping those vertices, changing at most two crossing indicators. Hence each increment has conditional mean zero and absolute value at most two. Convexity on $[-2,2]$ bounds its conditional exponential moment at $`\lambda`$ by $`\cosh(2\lambda)\le\exp(2\lambda^2)`$, the latter inequality following by the power series. Iterating and applying Markov at $`\lambda=a/(4N)`$ bounds the upper tail at excess $a$ by $`\exp(-a^2/(8N))`$. At the displayed excess this is $N^{-3}$ for each of fewer than $N^2$ tests. Some order works for all of them. The lower estimate was the balanced-cut average.

The [small check](equalities.py) uses all prefix sets and all partial vertex assignments for $n=3,5,7,9$. It finds $(w,c)$ equal to $(2,1),(3,1),(4,1),(4,2)$ respectively. Thus promising a single cycle for every odd composite would fail. The check also counts the surviving assignments per pair using connected components, compares with explicit enumeration and replays the changed DAG for $n=3,5$. The asymptotic result is a hand proof.
