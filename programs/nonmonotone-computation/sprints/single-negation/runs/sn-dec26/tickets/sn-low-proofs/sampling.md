# A low producer by sampling positions and sharing a field sum

For the original polynomial graphs, the tests in [the first certificate bound](separation.md#an-upper-bound-on-the-optimized-low-price) can share much more work. This bound is for the optimized price, even with acceptance fixed to **all** low supports. It does not use the [endpoint reversal](endpoint.md).

Keep the $M$ field points with $q$ values each, $`n=Mq`$, excluded graphs of polynomials of degree below $d$, and $`d\le a\lt p\le b'\le n`$. In the main range $`d+1\le a\le M`$ we have

```math
 S_0(f)+C_{\mathrm{low}}\le
 \mathrm{poly}(n)\frac{\binom{M}{d+1}}{\binom{a}{d+1}}
 \le \mathrm{poly}(n)\left(\frac{M}{a-d}\right)^{d+1}. \qquad (8)
```

The polynomial factors have fixed exponents. The new producer uses at most one accepting rectangle per node. The family of sampled positions is fixed nonuniform wiring. The decisions have zero error on the entire cube.

## Finding a small family of point sets

Start with any clear word of weight $a$ at distinct points. Every choice of $d$ of those points determines a polynomial, and some further point violates it. Hence at least $`\binom ad/(d+1)`$ subsets of size $`d+1`$ are themselves clear. The division is valid because a fixed subset is counted at most once for each choice of further point in it.

A uniform $`(d+1)`$-subset of the $M$ points therefore detects this word with probability at least

```math
 \eta=\frac{\binom{a}{d+1}}{(a-d)\binom{M}{d+1}}.
```

Choose $`\lceil(n+1)/\eta\rceil`$ independent sets. The union bound over at most $`2^n`$ words gives failure probability at most $`2^n e^{-(n+1)}\lt1`$. Keep one successful list, deleting duplicates. For weights above $a$, a clear input with distinct points contains a clear word of size $a$ by extending an inconsistent $`(d+1)`$-subset within it. Inputs with multiple labels at a point are handled separately.

## One positive circuit per chosen set

Order the fixed points $`t_1,\ldots,t_{d+1}`$. Values $`v_1,\ldots,v_{d+1}`$ fail to fit precisely when the leading coefficient of the interpolation polynomial is nonzero, that is,

```math
 \sum_{i=1}^{d+1}c_i v_i\ne0,\qquad
 c_i=\left(\prod_{j\ne i}(t_i-t_j)\right)^{-1}.
```

All coefficients are constants in the wiring. Use a wire $`D_{i,z}`$ for each prefix and each field value. Start with one only at the empty prefix with zero sum. Compute

```math
 D_{i,z}=\bigvee_{v\in\mathbb F_q}
       (D_{i-1,z-c_i v}\land x_{t_i,v}).
```

Take the OR at the end over nonzero sums. The cost is $`O((d+1)q^2)`$ binary gates. Induction gives **all** the violating choices, and every proof selects exactly one label from each position. This remains true when the raw input enables several values at a position. No proof needs to read a selected value twice.

AND with a prefix threshold selecting exactly $`a-d-1`$ distinct extra labels from positions **outside** the chosen ones. Each proof now has exactly $a$ labels. Every clear $a$-word at distinct points is covered by some such term. For each conflicting pair of labels at one position also include its conjunction with a threshold selecting $`a-2`$ labels from all remaining labels. This covers every collision at weight at least $a$. There are fewer than $`n^2`$ pairs.

OR the resulting branches into $J$. It computes the clear predicate gated by weight at least $a$ exactly. For the positive decision OR with the threshold above $`b'`$. For the producer OR with $H$ on separate gates. Now $`J\lor H=L`$ and the proof weights in the two arms are exactly $a$ and $p$, respectively. This proves (8) with the gate and leaf accounting in (1). Every internal acceptance test is constant on each arm. This is stronger than just finding a short proof on each missed minimum.

For $a=d$ there are two possible small weights. Handle collisions at weight $`\max(2,a)`$ and non-fit at distinct points at weight $`d+1`$ by the same construction with all point sets of that size. If either weight reaches $p$, omit that arm from the producer while keeping it in the decision. If $`a\gt M`$, every input of that weight has a collision and one can use the threshold at $a$ alone. These conventions also cover $d=1$.

## Price on the hard splits

At [the reselected parents](https://github.com/amcnamara/research-complexity/blob/eda6eec0dd609fa3630d3abeddb0c2b6e250bbf0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-low-proofs/separation.md#selecting-hard-parents-with-controlled-slack) we have $`a\ge q^{7/16}`$, $`d=O(q^{2/5})`$, $`M\le q`$. In particular (8) gives

```math
 S_0(f)+C_{\mathrm{low}}\le q^{(9/16+o(1))d}.
```

The corresponding two-invocation lower bound is $`q^{\Omega(a)}`$ at these very splits, even if each invocation uses an optimal original circuit. The power loss relative to $`s+C+1`$ remains. The cost of the sampled tests could still exceed the cost of the two supplied children, and (8) gives no reverse inequality on $`C_{\mathrm{low}}`$.
