# One setting can choose both the cell and its reciprocal

## Claim and quantifiers

Use the [lifted first link and its local changes](../bit-logarithmic-helpers/normalize.md#rules-and-local-changes) at `f1042abec81a545675a1af3423c3d1340807ba59`. The position count is $`M=2^m`$ for $`m=\lceil\log_2(8n)\rceil`$. There are $`R=512(2m-1)`$ switch rows, hence $`S=RM/2`$ switches. The initial word has $`2n+1`$ ones followed by zeros. The final word is compared with consecutive pairs of copies of the $`2n`$ independent activity bits, padded by zeros. Every variable raw bit is the XOR of a private pair of original bits. Each local change is the integer input count minus output count, with the comparison target as output.

Fix any partition of the switches and final comparison pairs into $G$ nonempty cells. Keep both comparisons in each pair together. Write $`D_i`$ for the sum of **all** local changes in cell $i$. Let $L$ be any binary affine readings on the original bits of joint rank $r$. Let $z$ be any deterministic function of these same input bits with at most $K$ settings. Arbitrary computation of both outputs below is allowed. Require fixed functions $B,f$ such that on every lifted assignment $x$, evaluating $L,z$ consistently,

```math
i=B(L(x),z(x)),\qquad
D_i(x)\text{ is odd},\qquad
D_i(x) f(L(x),z(x))=1 .
\qquad (4)
```

**Theorem.** At $`K=\lceil\log_2 n\rceil`$, (4) implies

```math
r=\Omega\!\left(\frac{S}{K\log_2 K}\right).
\qquad (5)
```

No mass or circuit bound is needed for this direction. [A matching list](paired.md) has absolute mass $`O(S)`$. The [preceding converse (7)](../bit-logarithmic-helpers/cells.md) required $B$ to depend on $L$ alone. Now, even if only cell $i$ is odd at one input, $i$ need not stay odd or be selected throughout that fiber of $L$. We pay for possible choices jointly.

## Parities and offers

Restrict the private pair of each intercell wire and each variable target to $`(0,x_e)`$. Fix all other variable sites to zero. This leaves all crossing wires free, including wires to comparison pairs, and does not alter initial constants. Let $H$ be these free coordinates, $`h=|H|`$, and $`H_i`$ the coordinates occurring in $`D_i`$, of count $`h_i`$. Internal wires cancel. Each crossing wire occurs twice, with coefficients $`-1,+1`$. Each variable target occurs just once with coefficient $`-2`$. Thus $`H=\bigcup_i H_i`$ and $`\sum_i h_i\le 2h`$.

Write the cell parities as $`p(x)=a+Ax`$ over $`\mathbb F_2`$. The columns for wires are the incidences of the quotient graph with one vertex per cell. It is connected. Before identification, the first complete sweep connects any starting position to any position after the sweep by successive choices of output label bits. Straight continuations can reach every final position. Every switch and comparison pair lies on some through path. Identifying steps in a cell preserves connectivity, including for disconnected cells. Thus sums of columns along paths give every pair of unit vectors added together. The targets have zero parity coefficients, and the initial sum is odd. Consequently

```math
\mathop{\mathrm{rank}}\nolimits A=G-1,\qquad
\{p(x):x\in\mathbb F_2^H\}
=\{p:\textstyle\sum_i p_i=1\text{ in }\mathbb F_2\}.
\qquad (6)
```

In particular every unit vector occurs.

Let $V$ be the space spanned by the linear parts of the restricted readings, of dimension at most $r$. Use [the common coordinate set (1)](avoidance.md#one-set-of-coordinates-for-all-translates) for $`Q=V+\mathop{\mathrm{im}}\nolimits A^\top`$, of dimension $`d\le r+G-1`$. Write $`t_i=|T\cap H_i|`$.

At any reachable $`L=y`$ consider all settings of $z$, allowing even those unrealizable there. A setting offers the single cell $`i=B(y,z)`$ and the single odd integer $`1/f(y,z)`$, discarding zero scalars and reciprocals that are not odd integers. Let $`F_i(y)`$ be its set of distinct offers at cell $i$ over these settings, of size $`k_i(y)`$. By (4) every input in the fiber hits at least one offer. Suppress $y$ on the sizes. Put

```math
J_y=\{i:k_i\gt0,\ t_i\lt 4k_i\},\qquad
\sum_i k_i\le K,\quad |J_y|\le K,\quad \sum_{i\in J_y}t_i\le4K .
\qquad (7)
```

Every parity vector on this fiber has a one in $`J_y`$. Otherwise fix such a parity vector with all those coordinates zero. The simultaneous fiber of the readings and parities is a nonempty translate of $`Q^\perp`$. Discard offers on even cells, since none can be hit. Each remaining row has $`t_i\ge4k_i`$. [Simultaneous avoidance (2)](avoidance.md#simultaneous-avoidance) gives an input on that same translate missing every remaining offer. This contradicts (4).

## Share the cost across all readings

The parity vectors at $y$ form a translate $`p_0+W`$ with $`W=A(V^\perp)`$ independent of $y$. Projection onto $`J_y`$ misses zero. Thus the projected $`p_0`$ lies outside the projected linear space. Take a linear functional zero on that space and one on the projected $`p_0`$, by extending a basis. Extending it by zero gives $`q_y\in W^\perp`$ supported on $`J_y`$ with $`q_y\cdot p=1`$ for every parity vector at $y$. Also

```math
W^\perp=\{q:A^\top q\in V\},\qquad
\dim W^\perp\le r+1
\qquad (8)
```

by the one-dimensional kernel of $`A^\top`$ from (6).

Take a basis **from the vectors** $`q_y`$ for their span. For each $i$, realize the unit vector at $i$ by (6). At its readings $y$, $`(q_y)_i=1`$, so at least one basis vector also has a one there. The supports of at most $`r+1`$ basis vectors therefore cover all cells. Charging (7) just for their readings yields

```math
G\le K(r+1),\qquad
|T|\le\sum_i t_i\le4K(r+1),\qquad
h\le 8(d+|T|)\le48K(r+1).
\qquad (9)
```

This uses one budget of $K$ for all cells at a given reading. Allowing each possible cell a fresh $K$ would lose a factor here.

## Large individual boundaries

Equation (9) controls the sum of boundary sizes. The number of switches can also contain a logarithm of the individual boundary size, so we need a second bound. Define

```math
\rho_i=\dim(V\cap\mathbb F_2^{H_i}),
\qquad h_i\le8(2K+\rho_i),\qquad
\sum_i \rho_i\le2r .
\qquad (10)
```

The coordinate subspace here is extended by zero. To prove the first inequality, again realize the unit vector at $i$ and fix its reading $y$. Cell $i$ has an offer. Impose even parity on **only the other cells with offers** at $y$. This adds at most $`K-1`$ equations, leaving the unit witness in the slice. Throughout it, only $i$ can be selected. Hence $`D_i`$ takes at most $K$ values there.

Projection of the original fiber to $`H_i`$ has codimension $`\rho_i`$. Indeed a form annihilates its direction precisely if its zero extension belongs to $V$. Adding the parity equations increases projected codimension by at most $`K-1`$, since adjoining that many rows increases the dimension of the intersection with any fixed subspace by at most that amount. Apply the [single-row bound](avoidance.md#simultaneous-avoidance) to the projected slice. Finally fix pivot positions distinguishing all of $V$. At most the number of pivots in $`H_i`$ can contribute to $`\rho_i`$, and every pivot belongs to at most two supports. This proves (10).

## Switches per boundary

If some $`h_i\ge n`$, (10) gives $`r\ge n/8-2K`$, sufficient for (5). Otherwise use the [sweep bound](../bit-logarithmic-helpers/cells.md#a-bound-on-the-number-of-switches-per-cell) at the pinned revision above. Its hypotheses involve the partition alone. Here is the count for completeness.

A path starts uniformly and chooses a fair output at every switch. Its final position is uniform independently of the start, since the first complete sweep resamples every label bit. Each wire is visited with probability $`1/M`$. If $`u_i`$ initial positions enter the cell, and more than $n$ variable target pairs are omitted there as follows from $`h_i\lt n`$, crossing a boundary is necessary with probability at least $`(u_i/M)(2n/M)`$. Thus $`u_i\le8h_i`$ since $`M\lt16n`$. The switches in the cell have at most $`u_i+h_i\le9h_i`$ entries. Pair inputs with outputs arbitrarily at each such switch to trace routes from entry to exit. Each route meets any one monotone sweep in at most one interval. The switches of the cell in that sweep consequently have $`q\le9h_i`$ entries and equally many exits.

For $`q\gt0`$ split one unit from each entry equally at every visited switch. Each input edge receives one unit in total. From a fixed entry, the exit edge determines the binary choices, as the directions in a sweep are distinct. A path of length $j$ has probability $`2^{-j}`$. Thus its expected length equals the entropy of the exit distribution, at most $`\log_2 q`$. Each switch consumes two units of expected length summed over entries. The sweep contains at most $`q\log_2 q/2`$ such switches, or none for $`q=0`$. Summing over 1024 sweeps gives $`s_i=O(h_i\log_2(2+h_i))`$ switches in cell $i$.

For $`\rho_i\le K`$ we have $`h_i\le24K`$ by (10) and use $`\sum_i h_i\le96K(r+1)`$ by (9). For the rest use $`h_i\le24\rho_i`$ and $`h_i\lt n`$. Therefore

```math
S=\sum_i s_i=O\!\left((r+1)K\log_2(K+1)+r\log_2 n\right).
\qquad (11)
```

Since $`K=\lceil\log_2 n\rceil`$ and $`S=\Theta(n\log_2 n)`$, this proves (5). The proof uses oddness twice, to remove offers at fixed parities and to isolate a single cell cheaply in (10). It does not cover selection of arbitrary nonzero even totals or lists with different weights on different sources within a cell.
