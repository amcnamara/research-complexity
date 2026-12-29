# A cheap decision on the entire embedded test

Keep [the construction](obstruction.md#active-permissions-shared-by-many-failures) at `fefb8c24e73b83066f3f20d0670864713de975d1`. The earlier threshold circuit served just two classes. Here we restore **every** vector on the data, paths and spare, and even free every other permission on every unused socket except the pinned zero tuple. The number of free permissions is $`M-J-o(M)`$. The affine lists on the used sockets and the compulsory zero tuples elsewhere are still part of the restriction. This is a proper subset of the full task on $M$ independent bits.

On this whole restriction there is one monotone decision per band of $`w=d+1`$ consecutive weights, at cost

```math
 O\left(M^2+(m+d+1)m^3\sum_{i=0}^d\binom m i\right)
 \ \le\ O(M^2)+2^{d\log_2\ell+O(d+\log_2\ell)} . \qquad (8)
```

Here $`m=\Theta((d+1)\ell)`$ as before. Thus for fixed $`c\gt0`$ and $`d\le c\ell/\log_2\ell`$ the cost is at most $`P^{\max(2,c)+o(1)}`$. In particular every fixed $`c\lt8`$ gives literal eighth-power slack eventually. The lower bounds on shared permission sets and [forced OR choices](choices.md) still apply. This supplies a cheap **complete** decision on this subproblem for many growing widths where any polynomial list of supports fails.

## Combine the small intervals by positive gates

Write $x$ for the $m$ data bits, $j$ for the total of **all other free bits**, and $B$ for the number of fixed ones. Let $f$ be the data span bit. The answer on the entire restriction is $`f(x)`$ AND the intact-path test. The free padding may be non-affine. The used-socket affine argument of [the projection](band.md#finite-comparison) ignores it on failure and chooses zero there on success.

Compute all thresholds of $j$ in quadratic monotone size. For each possible integer $l$ from zero through the number of those other free bits, put

```math
 I_l=[a-B-l,a+d-B-l]\cap[0,m].
```

Skip empty intervals. At most $`m+d+1`$ remain by the two endpoint inequalities. Let $`C_l`$ be the clipped circuit for $f$ on $`I_l`$, zero below it and one above it. Use the [fixed-width recursion](obstruction.md#two-controls-used-to-choose-the-data) on just $m$ inputs. OR the terms $`[j\ge l]\wedge C_l(x)`$ and AND the answer with the path test.

On a legal word $`|x|\in I_j`$, so the term for $`l=j`$ supplies the correct data answer. For any live term $`l\le j`$, the upper endpoint of $`I_l`$ is at least $`|x|`$. Hence no live term can accept a false data input. The path AND and OR trees cost linear size. This proves the first estimate in (8). For the second, $`d\le m/2`$ eventually, so the sum is at most $`(d+1)(em/d)^d`$ and $`m/d=O(\ell)`$. This saves a factor in the exponent over counting all ordered deletion sequences.

The argument applies separately to every band of the given width on the same restricted graph. It needs neither a negated selector nor a supplied label. It does not compute the remaining unrestricted affine constraints on the used sockets when their lists are allowed to change. It also gives no one fixed degree from (8) for **every** growth rate $`d=o(\ell)`$. The one-copy assembly for both closures in [the return](band.md#one-copy-back-on-the-whole-host) requires a decision on the full permission band.
