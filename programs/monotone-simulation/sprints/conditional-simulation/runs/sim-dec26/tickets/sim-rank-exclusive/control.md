# Two levels on the promise

Consider [the constructed graphs](graph.md) during the selected blocks, from the first selected synchronization through completion of the last. Include all relabellings, partial advances and support increments within the given budgets, and either no deletion or any single internal deletion in $C$. Keep all initial support edges. The following positive circuit computes the exact promise answer.

## Identifying the remainder

The bank support has an important feature. Every one of the $`22d`$ remainder copies has the same support prefix of length $`D_*-s-2d=26d-1`$. Every other bank prefix initially exceeds this. Thus the first $`26d-1`$ bank support vertices see all $`36d`$ banks, and each remaining support vertex sees at most $`14d`$ banks. The other supports see at most $`6d`$ helpers apiece.

The degree interval from $`s+28d-2`$ through $`s+28d-1`$ contains exactly the core remainder vertices and the remainder copies. Indeed the former have degree $`D_*`$ or one less, and the latter always have degree $`D_*`$. All main, helper and matching vertices are above this interval, even with a deletion. Fully included variable copies and private banks are above it as well. A future common position has at least $`D_{r+1}-2d=s+27d+5(r+1)`$ at block $`r\ge d/4`$, also above it. Consequently the fixed number strictly above the interval is

```math
M=s+2d+14d+2d+14d+(26d-1)=s+58d-1 .
```

Use the following bits, with sums over $`z\ne i`$.

```math
\begin{aligned}
U_i&=[d_i\ge v-1], \qquad B_i=[d_i\ge s+28d],\\[0pt]
J_i&=[d_i\ge s+28d-2]\land\left[\sum_z B_z\ge M\right],\\[0pt]
A_i&=J_i\land\left[\sum_z x_{iz}J_z\ge1\right],\\[0pt]
Q_i&=\left[\sum_z U_z\ge s\right]\land
        \left[\sum_z x_{iz}A_z\ge22d-2\right].
\end{aligned}
\qquad (10)
```

The omission count makes $`J_i`$ exactly the interval test on this promise. The real remainder vertices see one another even allowing one missing edge. The copies see no member of the interval. Hence $`A_i`$ marks the true remainder. There are exactly $s$ universal vertices, since all residual degrees are at most $`36d`$. Omitting $i$ from the count of universal vertices excludes them. A core vertex sees at least $`22d-2`$ remainder vertices and every other remaining vertex sees at most $`11d`$. Thus $`Q_i`$ identifies $C$.

## Payment and failure on the cube

Take the single bit

```math
R_*=\left[\sum_{i\lt j}x_{ij}Q_i Q_j\ge\binom H2\right].
\qquad (11)
```

The clique calculation makes this the exact promise answer. Provide an always-enabled raw guard named zero at level one and an always-enabled guard named $n$ at level zero. The bit itself certifies its lower cut and is nondecreasing on the entire cube. With positive prefix tables of cost at most $`2k^2`$ on $k$ inputs, the degree table and four further count tables per vertex, masks and final test together cost at most

```math
10v(v-1)^2+2v(v-1)+3v+2n+2n^2
```

binary gates. This test uses population counts and successive row masks beyond the single-pair observations of (5). No ordinary source is assumed for this promise.

Now take an $h$-clique with all other vertices isolated. All degrees are at most $`h-1=s+24d-1`$, so every $`J_i`$ vanishes. The rank is zero with sole name $`n\gt\binom h2`$ on a yes. This is the first failure of the directional condition on the full cube.
