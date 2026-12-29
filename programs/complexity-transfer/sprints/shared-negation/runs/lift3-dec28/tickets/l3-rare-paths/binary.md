# A nullity cost at every connected table

Here the source can be the [actual four-regular ordered host](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), with $`n=v`$ vertices, $`M=2v`$ edges, a binary address at each incidence and the prescribed charge. The source is being mapped to a **fixed** affine switch system with $N$ permissions as in [the rank split](splitting.md). It can be a restriction of a proposed height argument inside $Z$. These tests concern the map into that system. No assumption on the computation of an observation after the map is used.

More generally use a simple connected graph with $n$ vertices and $M$ edges. Write the two bits on an edge as $`b_e,b_e+s_e`$. Call a negative connected if the edges with $`s_e=1`$ connect all vertices. Every such table has a nonempty allowed list at every vertex. Require feasibility of all coherent row images. Fix one feasible witness per row. For a tested negative require infeasibility of its image. Let $`\nu(Y)`$ be the nullity on its enabled switches.

## Deterministic bound, including an arbitrarily rare choice

Suppose the map works on **all** connected negatives. For wires, constants or arbitrary conjunctions of raw ports, at **each** such $Y$,

```math
 \nu(Y)\ \ge\ M-n+2-\lfloor N/n\rfloor.
 \qquad (1)
```

For $`M=2n`$ and linear $N$ this is $`n-O(1)`$ uniformly, including tables chosen after the map. For $`N=o(n^2)`$ the loss from $`M-n+1`$ is still sublinear. The conditional density of small-nullity exceptions is exactly zero in this range.

A more general bound uses for each vertex $u$ the number $`w_u`$ of disabled coordinates at $Y$ appearing in **any** of the chosen row witnesses with sole violation at $u$. Write $`W=\sum_u w_u`$. The same disabled coordinate may be counted at many vertices. For an AND, fix one failed conjunct. Only a row violating at that conjunct's vertex can use the coordinate, so $`W\le N`$. More generally any [certificates](adaptive.md) at $Y$ bound $W$ by the sum of their sizes. In (1) replace $N$ by $W$ and subtract the number of failed splits below. The hypotheses on the certificates at $Y$ and on the splits at the other tables are distinct.

**One common cube.** Fix a spanning tree of the active edges of $Y$. Choose a root $r$ with $`w_r\le W/n`$. Use all $`M-n+1`$ cotree addresses as free bits of a row. For each bit pattern choose the tree addresses to make the only violation against $Y$ occur at $r$. Indeed the desired difference from the fixed values on nontree edges and the offsets has even parity. Every tree slope is one, so solve by elimination from the leaves. All the resulting rows are coherent. Importantly the tree addresses may depend on the entire pattern.

For a cotree edge $`e=uv`$ complement the table offsets on the tree path from $r$ to $u$, then toggle the slope on $e$ by changing just the value at address one. Call this new negative $`Y_e`$. Its active edges still contain the tree. On the **same row cube**, the offset changes move the violation to $u$. The slope change moves it to $v$ exactly when the row bit for $e$ is one. No other bit influences this answer. The allowed raw lists at all vertices outside the root and the two endpoints stay unchanged, even on long paths, by cancellation. The two classes have disjoint possible disabled coordinates for wires and conjunctions by the [one failed port argument](splitting.md#one-bit-of-a-row-per-edge). For the more general statement, count a failed split whenever the actual witnesses of the two classes share some coordinate disabled at $`Y_e`$. This condition is separate from the certificate size at $Y$.

**Count at the original table.** Freeze all bits with failed splits. If $k$ bits remain there must be $`2^k`$ distinct witnesses. For two different rows use a bit where they differ. Each witness must use a coordinate disabled at its tested negative, since that negative image is infeasible. The two classes have disjoint sets of such coordinates. This proves distinctness. No bound on those negatives' nullities has been used.

On the other hand at $Y$ every row of this cube has sole violation at $r$. Its witness must use some nonempty subset of the same $`w_r`$ disabled coordinates. Two witnesses with identical restriction to the disabled coordinates differ by a homogeneous word supported inside the enabled mask of $Y$. Hence each such restriction allows at most $`2^{\nu(Y)}`$ different witnesses. This gives

```math
 2^k\le (2^{w_r}-1)2^{\nu(Y)}\lt 2^{w_r+\nu(Y)} .
```

In particular $`w_r\ge1`$ and $`\nu(Y)\ge k+1-w_r`$. This proves (1) and its extension. Equivalently, with all splits available for all roots, the total budget must satisfy $`W\ge n(M-n+2-\nu(Y))`$. Independence at even one such table would require a quadratic number of wires or conjunctions on the actual host. A map with just linearly many outputs would instead need many of them usable at **linearly many** different sole violations or many failed splits.

**Larger fixed alphabets.** The proof works for every negative whose nonconstant edge tables contain a spanning tree when all such negatives are tested. Choose two addresses with opposite values on tree edges and any two distinct addresses elsewhere. Change the second chosen entry on the tested edge. If only balanced tables are required and $`q\ge4`$ is even, swap that entry with an opposite-valued entry outside the chosen pair. Such an entry exists even when the chosen two originally disagree. Offset flips complement entire tables and preserve balance. Hence (1) also holds at every balanced table in this comparison. For binary tables the proof needs the requirement on connected slopes, which can include some constant tables.

For balanced tables at power-of-two $`q\ge4`$ the bound for wires and conjunctions improves to

```math
 \nu(Y)\ge M\log_2 q-n+2-\lfloor N/n\rfloor .
```

Indeed any two distinct coherent rows can be separated by one balanced test. On an edge where they differ prescribe opposite values. On every other edge use equal values at their two addresses, including when the addresses coincide. Choose the values for the first row by solving for sole violation at the first endpoint. The second row then violates only at the other endpoint. Complete the tables by balance. Hence the witnesses of all rows are distinct. At a given balanced $Y$ there are exactly $`q^M 2^{1-n}`$ rows violating only at $r$, since independent uniform addresses produce independent fair edge values and the incidence image is the even subspace. Apply the same count at $Y$ with this many rows. For arbitrary even $`q\ge4`$ keep the unfloored inequality $`M\log_2 q+1-n\lt w_r+\nu(Y)`$.

The premise doing work here is preservation of nearby negatives. A nullity guarantee is **not** required on them. More precisely, loss of infeasibility at any $`Y_e`$ can be charged as one additional failed split. Thus to realize even one independent connected negative with a near-linear wire map, a linear number of its nearby tests must be allowed to miss the negative answer.

## If only a selected subfamily must be infeasible

Take a uniform connected slope set, then independent fair offsets on all edges, at the binary source. For each selected $Y$ with infeasible image of nullity at most $d$, count the present nonbridge edges $e$ whose endpoints form a usable pair in the sense of [the witness test](adaptive.md). Let $`B(Y)`$ be this number, zero elsewhere. There is no requirement on the omitted negatives. Then

```math
 \mathbb E_Y B(Y)\le d+\log_2(N+1).
 \qquad (2)
```

To see this, fix any connected parent slope set $S$. On the edges of $S$ fix independent uniform row addresses. Use the missing edges as free row bits. For each missing $`e=uv`$ take slope set $`S\cup\{e\}`$. Choose offsets uniformly among those giving sole violation at $u$ when the tested bit is zero. The boundary of the fixed row values on $S$ is uniform on the even vectors by connectivity. Consequently the required boundary of the offsets is also uniform on even vectors, and the offsets themselves are marginally uniform. For each realization the number of selected usable tests is at most $`d+\log_2(N+1)`$ by the same cube split. Average first over this experiment and then uniformly over connected parents. Each child occurs once for every removable edge in it. The number of possible parent and child slope sets is the same. This proves (2) with the stated normalization.

On the four-regular host all but an exponentially small fraction of connected slope sets have at least $`n/75`$ nonbridge edges. To check this without assuming independent edges under connectivity, take a greedy independent vertex set of size $`m\ge n/5`$. Its incident four-edge stars are disjoint as edge sets. Before conditioning on connectivity require just that none of those stars is empty. The $m$ star sizes are independent binomial counts conditioned positive, of mean $`32/15`$. Other edges are still independent fair bits. Their total together with the star counts has expectation

```math
 n+(2/15)m\ge n+2n/75 .
```

The probability of fewer than $`n+n/75`$ edges is exponentially small by the bounded independent sum estimate. For instance a variable of range $b$ has centered moment generating function at most $`\exp(t^2 b^2/8)`$ by integrating the tilted variance bound. The sum of squared ranges is at most $`18n`$ here.

Further conditioning on connectivity cannot increase that lower tail. Given the counts and remaining bits, connectivity has increasing conditional probability in those independent quantities. Couple larger counts by taking longer prefixes in a random ordering of each star. Two increasing functions of independent ordered variables have nonnegative covariance by the independent-copy difference identity in one variable and induction by conditioning. Apply this to the conditional connectivity probability and the upper tail. Connectivity implies the preliminary nonempty conditions, so the resulting law is precisely the required connected law. The excess over $`n-1`$ lower bounds the number of nonbridges by deleting the edges outside any spanning tree one at a time from the original graph.

For one-vertex certificates on each selected negative, all the nonbridges are usable. Thus the selected density is at most

```math
 \frac{75(d+\log_2(N+1))}{n}+\exp(-\Omega(n)).
```

This addresses selective correctness separately from (1). It neither proves hardness on the exceptional tables nor assumes a probability lower bound on a final independent path. [Finite controls](binary.py) exhaust all offsets at four vertices, all connected slopes on four and five vertices, and the balanced swap at alphabet sizes four and six.
