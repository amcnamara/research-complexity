# Allowing parity information before the flags

The [change test](changes.md) can also handle arbitrary affine parity queries of the original ports, including adaptive choices before applying the shallow tests. This strengthening uses the freedom to choose the physical test **after** seeing the proposed observation. It applies with both fixed signs, exact weights and ranks, and the same adaptive bypass budget. No parity or rank computation is supplied for free to the original circuit.

## One common choice of test

Fix a dictionary of at most $`2^{o(P)}`$ binary masks on the raw ports before choosing the local equations in [the installation](installation.md#a-subspace-and-its-dual-on-the-routes). A mask specifies a parity, with additive constants immaterial. A fixed mask evaluated on either endpoint of a switch edge becomes a constant plus a linear form on $y$. The constant may vary with the endpoint and the installation. We can arrange that its linear part is fixed **before** the local equations. Reserve the transmission routes, all parameter equation indices, tree leaves and one parity interior per equation first. Each $`y_j`$ enters only there, in an equation whose variable slots are defined independently of the chosen local spaces. Room for all optional switches and the maximum number of other local equations can be reserved in advance. The incidence mask at a parity interior uses all its tree incidences, with unused inputs fixed to zero at their leaves. Thus the ports reading either sign of each parameter are fixed. All later wiring choices affect just constants and switch ports on a fixed edge. The same holds after a fixed baseline translation. A parity using both endpoints is covered by summing its two masks.

Write $R$ for the number of routed representatives, $`n\le 2^{51}R`$ for the number of coordinates, and $`a=\lfloor R/128\rfloor`$. For the resulting set $D$ of restricted masks one can require

```math
 c\in C\setminus\{0\},\quad w\in D\quad\Longrightarrow\quad
 |c+w|\gt a .\qquad (5)
```

Indeed the small-support exclusions are unchanged. Each remaining candidate touches more than $`R/2`$ vertices. At each touched vertex it passes at least $`2^{11}-4`$ independent random linear tests with probability at most $`2^{-(2^{11}-4)}`$. Its total survival probability is at most $`2^{-1022R}`$ even before pinning. A ball of radius $a$ has size at most $`(en/a)^a\le 2^R`$ eventually, using $`a\ge R/256`$ and the displayed dimension bound. The union probability is at most $`|D|2^{-1021R}`$. We can simultaneously choose an outcome with fewer than $`R/4`$ bad small connected words since the expected number in the installation proof is less than $`R/8`$. Pinning shrinks the space. This even allows $`2^R`$ predeclared masks. The independence order for the unconditioned argument stays linear in $P$.

## Exact comparison for parity expansions

For each pair $`S,i`$ in (4), the data may specify **any** real linear combination of the dictionary characters $`(-1)^{w\cdot y}`$, including endpoint-dependent signs. If this gives the change indicator, its mean is exactly the same on every coset and the full cube. A nonzero frequency outside $C$ averages to zero on each coset of $`U=C^\perp`$, by pairing points differing by a vector on which the frequency is one. A zero frequency is constant. Sandwiching by such combinations with uniform mean gap $`\delta`$ also suffices. Compare [the earlier Fourier support test](../../../../../shared-computation/runs/lift-dec27/tickets/lift-linear/fourier.md) at `e641e4d04916179b8d32497e0cf31eded25a1612`. Here we choose the equations to exclude the given spectra. The earlier test charges for fixing a set of coordinates.

This covers arbitrary functions of a common $`o(P)`$ parity sketch with fixed masks. Include the entire span in the dictionary. With a polynomial-size menu and at most $`q=o(P/\log P)`$ queries even adaptive paths work. Include sums of at most $q$ menu entries. An accepting path indicator is a product of the queried parity-value indicators, each a half-sum or half-difference of two characters. Expand and add over accepting paths. The menu must cover every permitted choice, even those based on the rank data. The polynomial in the menu bound need not be the physical size exponent. A fixed binary parity decision tree common to all data can instead use $q$ up to a small constant times $P$, since there are at most $`4^q`$ path subsets in total.

## Queries followed by a shallow computation

Allow a preliminary tree of at most $q$ parity reads, followed at each leaf by an arbitrary Boolean change test fooled within $`\delta`$ by $k$-wise independence **after any fixing of coordinates**. Take $`k\ge1`$. Include in the predeclared dictionary all sums of masks on each possible path. It suffices that

```math
 (q+1)k\le a .\qquad (6)
```

The same conclusion (4) holds. For example, for fixed-depth polynomial-size leaves one can use $`k=\log^{O(1)}P`$ for $`\delta=1/P`$ by the [cited bounded-independence results](changes.md#independence-estimates). Thus a common tree from a polynomial-size menu can first read as many as $`\lfloor P/\log^K P\rfloor`$ parities for a sufficiently large fixed $K$. The postprocessing may use every read result. The reads are a description of the **change event**, separate from the decoder's direct raw reads.

Fix the two endpoints and one path. Let $L$ be the span of the restricted masks of the path, of dimension at most $q$. On any coset the path answers have the same probabilities as on the full cube by (5) and the character calculation. Conditioning on a positive-probability path alone can lose independence even if it reveals just one coordinate.

Select an auxiliary coordinate set $J$ from $L$, beginning empty. As long as a word of $L$ has between one and $k$ nonzero positions outside $J$, add those positions. Each time the dimension of the subspace of $L$ supported on $J$ increases by at least one. Thus $`|J|\le qk`$, and no word of $L$ has between one and $k$ positions left. By (5) no nonzero element of $C$ belongs to $`L+\mathbb F_2^J`$, using the coordinate subspace convention. Hence the joint law of the path parities and the bits in $J$ agrees on every coset with its full-cube law. This follows by expanding each joint pattern in characters.

Condition on these values under either law. On a coset the remaining uniform affine distribution has a space of annihilating linear forms on differences equal, before deleting the fixed coordinates, to

```math
 C+L+\mathbb F_2^J .
```

Indeed the homogeneous restrictions intersect three kernels, so their orthogonals add. No word of this sum has between one and $k$ nonzero coordinates outside $J$. For a zero $C$ component this is the stopping condition. For a nonzero component it contradicts (5), since adding the corresponding word of $L$ would leave that component supported up to $`|J|+k\le a`$ positions after cancellation. Under the full-cube law omit $C$ and use the same argument. Both remaining distributions are therefore $k$-wise independent on the remaining bits. At each leaf and fixing of $J$ each mean is within $`\delta`$ of the same uniform mean on those bits. Averaging shows that **two cosets differ by at most** $`2\delta`$, exactly the loss used in (4).

This argument does not apply when the parity dictionary itself may be inferred arbitrarily from the installation. For example, on a single known installation the dual-rail escape in [the change test](changes.md#why-the-test-stops-at-this-hypothesis) computes parity masks aligned to its particular space. A common small dictionary across every physical placement and choice of local equations is a substantive hypothesis.
