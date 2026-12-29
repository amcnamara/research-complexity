# The control survives a change of linear coordinates

The [quadratic example](barrier.md#two-redesigns-with-different-effects) collapses at width two after a suitable invertible linear change. Replace the Boolean circuit in the [same endpoint templates](maps.md) by a cubic. The following stronger obstruction allows arbitrary affine leaves on the free data, including limited redundancy. It still fails to imply a time lower bound.

## Statement

For each $k\ge4$ take $`n=3k`$ free printed bits. Use three elements $x,y,z$ of the field $`\mathbb F_{2^k}`$ in binary polynomial coordinates and set $`H=\mathrm{Tr}(xyz)`$, with absolute trace to $`\mathbb F_2`$. Fix any irreducible defining polynomial of degree $k$. Two ordinary polynomial products and reductions use $`O(k^2)`$ binary gates by convolution and eliminating high coefficients in descending order. Trace is a fixed linear form. The skeleton can be built in polynomial time given the defining polynomial. It is enough here to choose a skeleton at each length. Thus $`N=O(k^2\log k)`$ with all wiring charged. The same scan of gate rules works across the synthetic family.

Grant $q$ adaptive affine bit queries on this cube, where $`0\le q\le k-4`$. Each nonempty transcript leaves a uniform affine space of dimension $d$ under uniform inputs. Let the transcript choose a subcubic tree of width at most $R$ whose leaves read **any** $`d+e`$ or fewer affine bits on that space, including repetitions. Constants do not count and can be folded into tensors. The tree and its real entries are unrestricted within the width bound. A worst-case budget of $q$ queries charges only one unit per query, even for dense parities. A list of $`d+e`$ dense forms could be implemented with $`O((d+e)n)`$ XOR gates and coefficient bits per branch. Branch descriptions and these gates are free for the lower bound.

If the root mean square error on $H$ is at most $1/3$, put $`t=\lfloor(k-q)/3\rfloor`$. Then

```math
2^e R+1\ \ge\ \frac{5}{9}\,2^{t-1}. \qquad (5)
```

Thus even after any invertible affine coordinate change with no probes, the width is $`2^{\Omega(k)}`$, hence at least $`2^{\Omega(\sqrt{N/\log N})}`$. The price applies to the optional pair count, the unsigned excursion and the promoted answer. The unpromoted answer is still a projection. This counts affine leaves **after restriction**. A code using all $N$ printed positions as redundant data channels may exceed the budget in (5).

## Directional estimate and transfer

[Gryaznov, Pudlák and Talebanfard, CCC 2022, Theorem 15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol234-ccc2022/LIPIcs.CCC.2022.4/LIPIcs.CCC.2022.4.pdf#page=9) give the cubic and the following bias estimate ([26 January preprint, Theorem 14](https://arxiv.org/pdf/2201.10997v1#page=8)). For any nonzero direction $a$ and affine space $W$ of dimension $`2k+c`$, $c\ge0$,

```math
\left|\mathbb E_{v\in W}(-1)^{H(v+a)+H(v)}\right|\le 2^{-c}.
```

To see the estimate, permute the three blocks so the third component of $a$ is nonzero. Fixing the third input block in the difference leaves the nondegenerate trace pairing of the first two blocks scaled by that component, plus affine terms. Each nonempty slice has dimension at least $`k+c`$ inside $2k$ bits. Against any parity the absolute normalized sum over the entire $2k$ bits is $`2^{-k}`$, by first summing over one block. Expanding the indicator of the slice as the average of parity signs of its equations gives the same upper bound for the sum with that indicator. Divide by its density at least $`2^{c-k}`$ and average over slices. Nondegeneracy follows because multiplication by a nonzero element is bijective and the trace polynomial is nonzero of degree less than the field size.

Choose a transcript of conditional mean square error at most $1/9$. Its dimension $`d\ge3k-q`$ may exceed the minimum because equations may repeat. The leaf linear parts must span the dual on this space. Otherwise a nonzero direction within it preserves every leaf. At least a fraction $`(1-2^{-(d-2k)})/2`$ of points change the desired bit under this shift. On each disagreeing pair any common real answer incurs average squared error at least $1/4$. This forces mean square error at least $`15/128\gt1/9`$.

Choose $d$ independent leaves as coordinates. Weight them one and all others zero. Rooting the tree by subdividing an edge, descend to a minimal subtree containing at least $t$ weighted leaves. Its weight $p$ lies between $t$ and $2t$ since each child has weight below $t$ (a leaf is allowed). It is a proper subtree since $`d\gt2t`$. For the sign of $H$, flatten across this cut in those independent coordinates. Two distinct rows differ by a fixed nonzero input translation. Their normalized inner product has magnitude at most $`2^{-t}`$, since the remaining $`d-p\ge2k+t`$ coordinates range over an affine space. The row Gram matrix divided by $`2^d`$ has absolute row sums at most $`2^{-p}+2^{-t}\le2^{1-t}`$. This bounds its largest eigenvalue. The [singular-value argument](barrier.md#one-input-cube-against-every-tree) now requires rank at least $`(5/9)2^{t-1}`$ for the sign approximation.

For each extra affine leaf write its two possible vectors as their midpoint plus the parity sign of its bit times half their difference. Expand multilinearly at the at most $e$ extra leaves. Each of at most $`2^e`$ resulting terms contracts with fixed vectors there, times a parity sign that factors across the chosen cut. It therefore has rank at most $R$. Passing from the numerical output to its sign approximation costs at most one additional rank, proving (5).

This is a hand proof. The published directional estimate is prior work. The cost comparison concerns an approximation by affine leaves on each selected tree. Unrestricted nonlinear processing or unbounded repetition can bypass that contract, for example by expanding the trilinear form into at most $`k^3`$ monomials and grouping the repeated bit leaves under AND and XOR nodes of width two. No lower bound for general circuits follows.
