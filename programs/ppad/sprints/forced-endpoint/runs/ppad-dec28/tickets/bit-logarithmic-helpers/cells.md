# A matching bound when affine readings choose an odd cell

This bound is for a restricted way to use the [construction](normalize.md). It allows arbitrary partitions, including disconnected cells and cuts across sweeps, and arbitrary extra affine readings. It does not assume a balanced selection tree.

Partition the switches and final comparison **pairs** of the first link into $G$ nonempty cells. Keep each consecutive pair with a common target together. For each cell $B$ let $`D_B`$ be the integer sum of the local changes from (2). On every lifted input $x$ impose these two conditions.

1. The affine readings $`L(x)`$ alone select a cell $`B(L(x))`$ with odd $`D_B`$. All readings together have rank $r$.
2. A single shared value $`z(x)`$ with at most $K$ settings supplies a normalization. For some fixed function $f$,

```math
D_{B(L(x))}(x)\, f(L(x),z(x))=1 . \qquad (7)
```

Even giving $f$ arbitrary dependence on all the affine readings and charging no mass, at $`K=\lceil\log_2 n\rceil`$ one has

```math
r=\Omega\!\left(\frac{S}{K\log_2 K}\right).
\qquad (8)
```

The [upper bound (1)](normalize.md) attains this order with a legal literal expansion at linear absolute mass. The lower bound does not apply when different terms can be reweighted separately without (7), or when the unrestricted value is needed to choose the cell itself.

## Few values on an affine slice

Let a real function $`D=c+\sum_{i=1}^h w_i x_i`$ with all $`w_i\ne0`$ take at most $K$ values on a nonempty binary affine subspace of codimension $`\rho`$. Then

```math
h\le 8(K+\rho). \qquad (9)
```

Only $`h\gt0`$ and $`\rho\le h/8`$ need proof. Write the subspace as $`a+U^\perp`$ with $`\dim U=\rho`$. We identify masks with subsets. For uniform $y$,

```math
\mathbb E_y\sum_{u\in U}2^{-|y+u|}
=2^\rho(3/4)^h\lt 2^{-h/4},
```

since $`2^{3/8}(3/4)\lt1`$. Thus there is a coset of $U$ whose shortest member $R$ has size greater than $`h/4`$. By minimality $`2|R\cap u|\le |u|`$ for every $`u\in U`$. Delete from $R$ a set of at most $`\rho`$ pivot coordinates identifying the projections of $U$ onto $R$. In the remainder $T$,

```math
2|T\cap u|\lt |u|\qquad(0\ne u\in U).
```

Indeed any nonzero projection loses at least one position. Every subset $Y$ of $T$ is consequently the unique minimum-weight member of $`Y+U`$.

If $D$ has just $j$ values $`d_1,\ldots,d_j`$ on the slice with $`j\le |T|`$, choose $`Y\subseteq T`$ of size $j$. Form $`\prod_{i=1}^j(D-d_i)`$ on the entire cube. It has Walsh degree at most $j$ and the coefficient of the sign character on $Y$ is

```math
j!\,(-1/2)^j\prod_{i\in Y}w_i\ne0 .
```

Each factor must supply a different one of the $j$ singleton signs to reach this degree. No other frequency in $`Y+U`$ can have degree at most $j$. Multiplying by the character on $Y$ and averaging over the slice therefore returns this nonzero coefficient, since characters outside $U$ average to zero on the slice. This contradicts vanishing there. Thus $`K\ge j\gt |T|\gt h/4-\rho`$, proving (9). This argument permits arbitrary real signs and repeated coefficient values.

## All cells can be forced

Restrict each original pair to $`(0,x_i)`$, leaving its raw bit free. The linear span $V$ of the restricted readings has dimension at most $r$. This restriction can be imposed also on unused links. Activities remain independent raw variables.

Take one vertex per step, where a comparison pair is one step. The nonconstant wire between consecutive rows gives an edge, including the wires to comparison pairs. This graph is connected. The first full sweep can connect any input position to any position after it by choosing one output label bit per direction. Subsequent straight choices reach every final position. Each step lies on a through path. Identifying all vertices of each cell preserves connectivity. In this quotient graph the variable part of the vector of cell parities is the binary incidence map on the wires. Initial bits are constants and each activity cancels in its pair. The image is the even-sum subspace, since paths give every pair of endpoints. The affine image is therefore all odd vectors.

In particular for each $B$ some input has just $B$ odd. At its value of $L$ the selection is forced to $B$. Throughout that affine fiber $`D_B`$ is odd, so its linear part modulo two vanishes on the kernel of the readings. It belongs to $V$. The parity parts of all cells have rank $`G-1`$ by connectivity. Therefore

```math
G\le r+1 . \qquad (10)
```

## Charge a shared wire at most twice

For each $B$ let $`H_B`$ consist of the wires crossing its cell boundary and the variable activity targets of its comparison pairs. In $`D_B`$ these variables have coefficients $`\pm1`$ and $`-2`$ respectively, and all others have zero coefficient. Write

```math
h_B=|H_B|,\qquad
\rho_B=\dim\{v\in V:\mathop{\mathrm{supp}}\nolimits(v)\subseteq H_B\}.
```

The chosen fiber of $L$ projects to an affine space on $`H_B`$ of codimension $`\rho_B`$. A linear form annihilates the projected translation space precisely when its extension by zero belongs to $V$. By (7) on this fiber, $`D_B`$ has at most $K$ possible values, because the scalar depends only on $z$ there. Thus

```math
h_B\le 8(K+\rho_B),\qquad \sum_B\rho_B\le 2r . \qquad (11)
```

The first inequality is (9). For the second, choose one set of pivot coordinates identifying the whole space $V$. Each local dimension is at most the number of these pivots in $`H_B`$. A wire enters at most two such sets and a target at most one. This pays for the same affine information across the cells even when the readings use all the wires.

## A bound on the number of switches per cell

If some $`h_B\ge n`$, (11) gives $`r\ge n/8-K`$, sufficient at the specified $K$. Otherwise each cell omits more than $n$ variable target pairs. Let $`p_B`$ count initial input positions whose switch belongs to $B$. A random through path starts at a uniform input position and chooses a uniform outgoing label at each switch. It ends uniformly and independently of the start because the first sweep resets all label bits and later rows preserve uniformity. Each wire has traversal probability $`1/M`$. When it starts at one of the $`p_B`$ positions and ends at an omitted comparison it must cross a boundary wire. Hence

```math
\frac{p_B}{M}\frac{2n}{M}\le\frac{h_B}{M},
\qquad p_B\le8h_B ,
```

as $`M\lt16n`$. This handles even a cell containing many constant ports.

Consider just the switches of $B$. Their input edges from outside this set, including the initial positions, number at most $`p_B+h_B\le9h_B`$. Pair inputs with outputs in any fixed way at each of these switches. The resulting paths run forward and partition the edges into routes from an entry to an exit. In a single monotone sweep a route meets a contiguous interval of rows or none. After restricting to the cell's switches in that sweep, the number $q$ of entries thus still satisfies $`q\le9h_B`$. There are equally many exits.

For $`q\gt0`$ give each entry one unit of flow. At each visited switch split each arriving portion equally between the two outputs. Every input and output edge carries one unit in total, by induction over rows. For a fixed entry, the successive binary choices up to exit are determined by the exit edge. Each label direction occurs at most once in the sweep, and the exit records the final label and row. The path to an exit reached after $j$ choices has probability $`2^{-j}`$ under this splitting. The expected number of choices from the entry equals the base-two entropy of its exit probabilities, at most $`\log_2 q`$. Equivalently use concavity of the logarithm on the reciprocal probabilities. Each switch contributes two units to the sum of expected path lengths over entries. There are therefore at most $`q\log_2 q/2`$ switches of the cell in this sweep, with zero switches if $`q=0`$.

Apply this in all 1024 sweeps, charging repeated visits in different sweeps separately. If $`s_B`$ counts all switches in the cell, we obtain

```math
s_B=O(h_B\log_2(2+h_B)).
```

The entropy bound deals with arbitrary cuts between dense regions. It uses the distinct directions within each sweep and allows the cell to leave and reenter the same set of position labels.

## Sum the costs

For cells with $`\rho_B\le K`$ use $`h_B\le16K`$. For the rest use $`h_B\le16\rho_B`$ and $`h_B\lt n`$. Equations (10) and (11) give

```math
S=\sum_B s_B
=O\!\left((r+1)K\log_2(K+1)+r\log_2 n\right).
```

Now $`K=\lceil\log_2 n\rceil`$ and $`S/(K\log_2 K)`$ tends to infinity. This proves (8). No condition on the circuit generating the joint setting was used. The two conditions preceding (7) are the scope of this converse.
