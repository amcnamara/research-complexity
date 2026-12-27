# A common cut for a bounded list of rational slopes

SYNTH · A negative control for [the two arrangements](layout.md)

Number the data positions $`0,\ldots,m-1`$ in input order. Consider bounded-degree graphs. Apart from $r$ edges, suppose each edge in some orientation satisfies one of a fixed finite number of rules

```math
y=a x+c_m+e_{xy},\qquad |e_{xy}|\le o(m). \qquad (5)
```

The nonzero slopes $a$ are fixed rationals. Every rule may have its own arbitrary real offset depending on $m$. The error bound is uniform. Domains, overlaps and the assignment of edges to rules may be arbitrary. The ordinary path is included by one more rule. **There is a bisection cutting at most $`r+o(m)`$ edges**, uniformly in the offsets. Count bounded multiplicities if desired.

This is an affine obstruction of the kind studied by [Klawe, SIAM J. Comput. 13 (1984), pp. 159–160, Theorem 2.1](https://www.cs.princeton.edu/~zdvir/expanders/Klawe.pdf#page=5). Her integer theorem on a cyclic group controls the escaping images of a set between half a specified density and that density, uniformly in the coefficients. For exact rules one can clear denominators, work modulo a slightly larger integer coprime to all fixed nonzero multipliers, and include both integer maps $`x\mapsto u x+t`$ and $`y\mapsto v y`$ for $`v y=u x+t`$. They are permutations, so a small escaping image also controls incoming points. The slightly larger integer can be chosen within a constant of $m$ using a fixed residue class. Here is a direct proof giving an exact bisection and allowing sublinear errors.

## Constructing a cut

Write $`\|t\|_{\mathbb R/\mathbb Z}`$ for distance to an integer. All choices below before the final size threshold are finite constants for any prescribed accuracy. We construct a real score $f$ on the positions. Its sign is nearly balanced, few scores are close to zero, and few edges of any rule change sign.

1. Choose a finite set $F$ of positive integers with $`|a|F`$ integral for all rules and

```math
|F\mathbin{\triangle}(|a|F)|\le \eta |F| .
```

Here the left side means the size of the symmetric difference of $F$ and $`|a|F`$. Use the primes occurring in the reduced numerators and denominators. Form products with exponents independently in a long integer interval, with lower end large enough for all negative shifts. Multiplication translates this box by fixed vectors, so any prescribed $`\eta\gt0`$ works. For no primes take $`F=\{1\}`$.

2. For integers $J,B,Q$ define

```math
f(x)=\sqrt{\frac{2}{J|F|}}\sum_{j=0}^{J-1}\sum_{\lambda\in F}
\cos(2\pi Q B^j\lambda x/m).
```

For every small $`\tau\gt0`$, after fixing $F$, choose $J$ large and then $B$ large. For every $Q$ in any fixed bounded range of positive integers and all sufficiently large $m$, the positive fraction differs from $`1/2`$ by at most $`3\tau`$, and the fraction with $`|f|\le\tau`$ is at most $`5\tau`$. To see this, set

```math
P(t)=\sqrt{2/|F|}\sum_{\lambda\in F}\cos(2\pi\lambda t).
```

On uniform $`[0,1]`$ this polynomial has mean zero and variance one. The normalized sum of $J$ independent evaluations approaches a standard normal by the central limit theorem. Choose $J$ so its probabilities at the fixed thresholds $`-2\tau,-\tau,\tau,2\tau`$ approximate the normal distribution function to within $`\tau/4`$. With a single uniform $t$, the leading digits in base $B$ of the fractional parts of $`B^jt`$, $`0\le j\lt J`$, are independent. Fill in independent tails to obtain independent uniforms differing from those fractional parts by at most $`1/B`$. The error in the normalized sum is at most $`\sqrt J\max|P'|/B`$. Take this below $`\tau/2`$. Finally $`Qx/m`$ modulo one is uniform on a grid of size $`m/\gcd(Q,m)`$. Couple it to uniform $t$ by rounding down. For fixed $J,B$ the additional error is below $`\tau/2`$ eventually, uniformly for bounded $Q$. The stated bounds follow using the normal density bound.

3. Increase $B$ if necessary so the frequency blocks at different $j$ are disjoint even after scaling by any $`|a|`$. Choose $Q$ so every $`\|Q c_m/m\|_{\mathbb R/\mathbb Z}`$ is as small as needed. This uses only a fixed upper bound for $Q$. For $s$ offsets divide the unit $s$-cube into $`H^s`$ boxes of side $`1/H`$, and difference two of the first $`H^s+1`$ multiples in one box. After $J,B,F$ are fixed make $H$ large enough that the offsets change any normalized score by less than $`\tau/4`$, using the derivative bound for cosine term by term. The uniform errors in (5) cost less than $`\tau/4`$ eventually since $`Q\le H^s`$.

For a rule edge compare $`f(y)`$ with $`f_a(x)`$, the version of $f$ using $`|a|F`$ in place of $F$. Evenness handles negative slopes. The previous paragraph bounds the difference by $`\tau/2`$. For large $m$ the distinct positive integer frequencies are below $`m/2`$, so discrete orthogonality gives

```math
\frac1m\sum_x |f_a(x)-f(x)|^2
=\frac{|F\mathbin{\triangle}(|a|F)|}{|F|}\le\eta .
```

A change of sign now requires $`|f(x)|\le\tau`$ or $`|f_a(x)-f(x)|\ge\tau/2`$. There are at most $`(5\tau+4\eta/\tau^2)m`$ such sources per rule. Charge the degree bound at each source. Repair the positive side to size $`\lfloor m/2\rfloor`$ by switching at most $`3\tau m+1`$ vertices. First prescribe $`\tau`$ small, then $`\eta`$ small compared to $`\tau^2`$. The extra crossing fraction can be made arbitrarily small. The proof permits the list and all its constants to be very large, provided they are fixed **before** sending $m$ to infinity.

## An excluded family of simultaneous layouts

Suppose each of two line arrangements on this same order agrees, except on $`o(m)`$ positions, with a choice per position from finitely many nonzero rational slopes times its index plus arbitrary offsets, up to uniform $`o(m)`$ jitter. Allow decreasing pieces, repeated sweeps, and arbitrary domains for the pieces. Suppose each graph has total length $`O(m)`$ in its own arrangement. In each, all but $`O(\sqrt m)`$ edges have length at most $`\sqrt m`$. Discard those exceptions and edges incident to exceptional positions. Equating the two approximate coordinates of every other pair gives (5) by dividing by the second slope. Use the combined finite list for a common bisection. Thus this layout family cannot realize constant balanced expansion. Applying the same arbitrary permutation to the names of vertices and transporting all edges preserves this conclusion.

The fixed rational slopes are substantive. The increasing partial matchings of [the positive graph example](layout.md#one-common-input-order) also allow a constant number of monotone traversals but are generated by fractional linear maps. Their expansion precludes approximating the two arrangements in this restricted way. The left rotation of a binary index, in contrast, is a two-piece slope-two rule. Including ordinary neighbors still cannot give constant balanced expansion in that control.
