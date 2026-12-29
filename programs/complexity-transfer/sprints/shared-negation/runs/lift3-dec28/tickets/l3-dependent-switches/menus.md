# One common comparison for prescribed starts

Fix the [physical model and data](laws.md) and $`d_0=\lfloor\delta P\rfloor\le v`$ for a fixed positive $\delta$. At each order choose at most $P$ masks of physical vertices of size at most $`d_0/2`$ each. The masks need never be nested. Let $`q=\delta/16`$ and take an integer $`0\le t\le d_0/10`$ with $`q^{-t}\le P`$. Thus $t$ can grow as a fixed multiple of $`\log_2 P`$, including $`t=\lceil C\sqrt\ell\rceil`$ for any fixed $C$ eventually.

One sufficient monotone vector of size $`O(P^7)`$ has **zero changes** on every fixed-sign chain with the following properties.

* The data $B$ stay fixed. The direction space of the projection $Q$ on omitted vertices $T$ has no nonzero vector supported on at most $d_0$ vertices. The empty projection is also allowed.
* The final set of two-choice vertices of $T$ lies in **any one** of the masks enlarged by at most $t$ arbitrary positions. Subsets, prefix orders and singleton values are unrestricted.

In particular a single test at one data slice can tolerate an exponential number of dense starting masks and arbitrary local extensions of each, under the containment condition. All signals are computed from raw ports, and no advice on the address translation, active mask or enlarged positions is required.

## A test with one retained set

Fix a data slice as in [the triple construction](triples.md#positive-gates-on-a-data-slice). Let $N$ require a nonempty $Q$ and at least one raw choice at every omitted vertex. For a retained set $`R\subseteq T`$ call it valid if restriction of $Q$ to $R$ is injective. This is a rank test entirely on the data. When valid, read both signs of each address bit on $R$ by OR over its matching raw ports. Run the following Boolean test with both signs, using positive gates.

1. Check that these addresses extend to $Q$. If so, find the unique tuple vector extending them.
2. Require the raw port of each selected address on $T$. Use OR over the sixteen ports gated with the corresponding address indicators.

For step 1 use row reduction on the affine equations for $Q$ with the retained equations appended. A fixed output rule in the inconsistent case suffices since the result is ANDed with consistency. Call the positive signal $D_R$. It is exact for feasibility when all retained lists are singletons. On **any** feasible input, including ones with several choices per retained position, it is one. Indeed give the test the exact signs from a feasible point on $R$. The unique completion is that point. The actual input rails dominate those exact signs, so monotonicity gives the claim. Neither the consistency signal nor the selected addresses are used in negative polarity against the raw lookup.

Given a fixed collection of retained sets, take

```math
 D=N\land\bigwedge_{R\ {\rm valid}} D_R,\qquad
 E=N\land\bigwedge_{R\ {\rm valid}}
       \bigvee_{i\in R}[\,|L_i|\ge2\,],
```

with $L_i$ the raw list. Use true for the empty conjunction. Report only $D,E$ and $`E\land x_j`$ for every physical port $j$, together with the data. If $`E=0`$ then $D$ is exact on the promise. Either $N$ failed or some valid retained set is clean, meaning that all its lists are singleton. The latter set's test excludes any false acceptance, and all valid tests accept a witness. If $`E=1`$ use the full raw affine-hull test. These facts use the [covering equations](laws.md#no-height-from-the-original-extreme-laws-at-a-common-baseline) and work on arbitrary physical words in the two closures.

## The common collection

Take $`O(Pq^{-t})`$ fixed blocks of $`\lfloor d_0/4\rfloor`$ vertices each so every set of at most $t$ positions lies in some block. To see existence, a uniform block contains any fixed such set with probability at least $`q^t`$ by sequential exposure for large $P$. The miss probability with $`\lceil2Pq^{-t}\rceil`$ independent blocks is at most $`\exp(-2P)`$ per set, enough for all $`2^v`$ subsets. Freeze the blocks before any input.

For each mask $S$ in the menu and each block $C$ retain $`R=T\setminus(S\cup C)`$. On the stated chains all these projections are injective by the distance condition. At least one retained set stays clean while $N$ holds, so $E$ stays zero. At fixed sign the record is constant. More generally the test works whenever a clean valid retained set exists.

Use the [data clips](laws.md#implementation-and-scope). With $`O(P)`$ slices, $`O(P^2q^{-t})`$ sets per slice and $`O(P^3)`$ gates per set the joint bound is $`O(P^6q^{-t})`$. The decoder by two searches as in that calculation costs $`2\ell+O(1)`$ NOTs within this joint size. On any fixed data value the decision on covered words uses just the monotone signal $D$. On $`O(P/\ell)`$ selected data weights the [refinement](refine.md#one-monotone-score) also works using this test in place of the triple test. Add to the quotient cuts just the two weight guards and the clipped $D,E$ for each such weight. Their signs suffice to select covered acceptance and rejection. The same $`\ell-L+O(1)`$ signed upper follows **on the restriction** at degree seven, or conditionally on a reduced residual with the stated budget. All exponents are independent of the growing widths within these bounds.

## Why this calculation stops at prescribed masks

Fix one nonempty one-bit projection of dimension at least $`\gamma P`$ for fixed positive $\gamma$, with $`m\le P`$ positions. An injective retained set must contain at least $`\gamma P`$ positions. A uniform starting set of $`\lfloor\beta P\rfloor`$ openings for fixed $`0\lt\beta\lt\delta`$ misses such a retained set with probability at most

```math
 (1-\gamma)^{\lfloor\beta P\rfloor}.
```

A polynomial collection cannot supply a clean valid set at **every** start, even if one may move to a larger mask before using it. For starts hitting all valid sets, $E$ is one on all feasible words there and above, and this particular observation exposes every further opening. For example a remaining linear range gives linear variation. This rules out using the prescribed-mask calculation alone to defeat the [simultaneous covering test](overlap.md#the-scale-of-unavoidable-overlap). It places no such restriction on adaptive computations or on arbitrary monotone tests, as [the connected example](connected.md) illustrates.
