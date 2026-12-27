# Growth in the number of active positions

Suppose all distinct lists give a single reference string per seed, always rejected. The reference may vary with the seed. Assume every accepted image has Hamming distance at most $h$ from this string. There is **no** distance assumption on a missed input. Take $`\varepsilon=m^{-3}`$, $`L=m^{1+o(1)}`$ and $h$ polynomial in $w$. Then
```math
 d=\Omega(m/h).
```
This allows the identities of all active positions to change with the input. For example $`h=2`$ can already require examining nearly every output position to identify the realized accepted image. The result only needs the upper distance bound in expectation on successful trials at each of the planted laws below.

Use the laws and conditional simulation of [several planted collisions](planting.md). Write $S$ for the number of positions differing from the reference and $`M=m/8`$. We have $`h\ge1`$, $`\mathbb E_{P_1} S\ge 1-\varepsilon`$ and $`\mathbb E_{P_t}S\le h+L\varepsilon`$ for $`1\le t\le M`$, including the seed in the expectations. Activity of one output bit can be simulated by a randomized switch tree truncated to $`c=\lceil 8(d+w)\rceil`$ reads, declaring inactivity on timeout. If $`c\gt M/4`$ the desired lower bound already follows. The truncation probability is at most $`\delta=2^d(3/4)^c\le2^{-3w}`$.

For one output and fixed coins the truncated tree is inactive at zero. Any singleton on which it is active must read its switched position. Conditional on that singleton position belonging to a uniform $t$-set, no other position of the singleton path is activated with probability at least $`1-(c-1)(t-1)/(M-1)`$. The successful continuations of different singletons are disjoint. Indeed following the singleton path encounters exactly one active response, which identifies that singleton. Averaging over coins and summing over outputs gives
```math
 h+L\varepsilon\ \ge\ \mathbb E_{P_t} S
 \ \ge\ t\left(1-\frac{(c-1)(t-1)}{M-1}\right)
               (1-\varepsilon-L\delta)
```
whenever the parenthesis is nonnegative. Separate simulation for each output is sufficient for this first moment.

Take $`t=\lfloor M/(2c)\rfloor`$. This gives $`h+o(1)\ge t(1-o(1))/2`$ and hence $`d+w=\Omega(m/h)`$, as claimed. The same comparison applies to a sum of up to $L$ nonnegative indicators vanishing on every distinct list and covering every correctly accepted input, each using $q$ encoded positions. Replace $d$ by $qd$ and bound the number of true indicators on successes by $h$.

The [signed layer example](obstruction.md) has many different rejecting strings. The zero-activity premise is substantial. A count of accepted images alone does not supply it.
