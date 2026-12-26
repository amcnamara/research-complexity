# Locality losses and the linear endpoint

Use the [binary model](tables.md), $`r=\log_2 N`$, $`B=\Theta(N^3r)`$ and $`K_0=D+3=N/4+3`$. Here $`K_0`$ is a cutoff on the number of logical positions, unrelated to a field of coefficient scalars. This note separates a lower bound on a class of projections from what existing explicit expansion theorems certify.

## A necessary condition directly from correlation

Consider any map from an unrestricted product of binary strings to the $B$ logical bits $z$. It can be the map **after** any public restriction to a smaller product of free bits. Suppose it satisfies the character bound used in [the proof of (7)](ledger.md), even just for indicator rectangles $C$ under the uniform product law,

```math
 |\mathbb E 1_C\chi_T(z)|\le2^{-20rt}
 \qquad (1\le t=|T|\le K_0).
\qquad (10)
```

Suppose further that each logical bit is deterministically determined by at most $q$ probes of physical cells, out of $R_0$ cells of $w$ bits each. Cells are disjoint and can straddle the two inputs. The next address may depend on all previously probed values. Fixed data and the name of the logical bit are free. No unseen physical data may be used in choosing a probe.

Fix **any** input. Each of its $B$ probe paths defines a set of cells. For any $t$ positions as in (10), their union of cells has size at least $`20rt/w`$. Indeed, fixing the union to its values at this input forces all $t$ computations, including adaptive choices, and hence the sign. This is a rectangle of measure $`2^{-w|\text{union}|}`$, proving the claim. Full uniformity of the projected words is unnecessary. Compare [Dodis, Lovett and Wichs, March version, Theorem 4.5](https://eprint.iacr.asia/2026/622.pdf#page=9) on converting perfect independence to expansion even with adaptive probes. Here a lower bound on the number of fixed bits follows just from rectangle correlation.

Take $`s=\lfloor 10rK_0/w\rfloor`$. For $`1\le q\le s/2`$, sample $s$ cells without replacement. This is possible since the preceding union bound gives $`R_0\ge20rK_0/w`$. Fewer than $`K_0`$ of the $B$ paths can be contained in the sample. Each specified path is contained with probability at least $`(s/(2R_0))^q`$ by the falling factorial ratio for its distinct addresses. Taking expectations forces

```math
 B\left(\frac{s}{2R_0}\right)^q\lt K_0,\qquad
 R_0 w\gt \frac{sw}{2}\left(\frac{B}{K_0}\right)^{1/q}.
\qquad (11)
```

Consequently, with words of $`\Theta(r)`$ bits and **any fixed** $q$, the physical length must be at least $`\Omega(Nr(N^2r)^{1/q})`$. This is a power loss from linear directed cost for this method, since the [directed upper graph](ledger.md) still costs $`m+O(\log L)`$ with $m=Nr$. At length $`O(Nr)`$, even cell probes with $`1\le w\le O(r)`$ require $`q=\Omega(r)`$ or else (11) fails. The case $`q\gt s/2`$ already satisfies this last bound.

This identifies a limitation of treating a constant number of whole words as units, including (5). With $w=1$ a logarithmic probe budget is compatible with (11). Nor does (11) apply to all communication relations with narrow answers, since they need not arise via (10). For the charged routing construction after restriction, each logical position uses at most $3d$ words, so (11) applies even with all routing computation free. In (6) increasing $a$ also increases the charged number of probes. At fixed $a$ the quantity $`(c-1)d^2h`$ alone is of order $`a^3r`$ with absolute comparison constants. Letting $a$ grow in that implementation is not a uniform logarithmic bound.

## Explicit expansion with the required dimensions

For the [overlapping parity map](../ge-lift-sparse/masks.md) at `65a6042a454007e52b70f0a897d02b78c4a2b5ce` write $d_0$ for the degree and $M$ for right size. A sufficient target is an explicit graph on $B$ left vertices with $`d_0=O(r)`$, $`M=O(Nr)`$ and at least $`40rt`$ odd neighbors for each $t$-set through $`K_0`$. Indeed, the binary Index contraction on $u$ surviving coordinates is $`2^{-u/2}`$. Expansion by a factor $`(1-\epsilon)d_0`$ for fixed $`\epsilon\lt1/2`$ supplies at least $`(1-2\epsilon)d_0t`$ unique neighbors. A constant number of disjoint right copies adjusts constant factors when $`d_0=\Theta(r)`$. This is precisely where the nonuniform proof uses $`d_0=80r`$ and $`M=64d_0N`$.

Let $`n=\lceil\log_2 B\rceil`$, $`u=\lceil\log_2 K_0\rceil`$, both $`\Theta(r)`$. Use fixed loss below one half. The following are *guarantees*, so a larger upper bound alone cannot disprove a better property of an actual graph.

| Construction | Degree supplied | Right side supplied | Missing step for these masks |
|---|---|---|---|
| [Guruswami, Umans and Vadhan, conference Theorem 1.1](https://people.seas.harvard.edu/~salil/research/PVcondenser-ccc.pdf#page=2) | $`O_\alpha((nu)^{1+1/\alpha})`$ | $`d_0^2 K_0^{1+\alpha}`$ as upper bound | Both scales exceed the budget at fixed $`\alpha\gt0`$ |
| [Kalev and Ta-Shma, Theorem 20](https://drops.dagstuhl.de/storage/00lipics/lipics-vol245-approx-random2022/LIPIcs.APPROX-RANDOM.2022.12/LIPIcs.APPROX-RANDOM.2022.12.pdf#page=12) | $`O_\alpha((nu)^{1+1/\alpha})`$ | $`d_0 K_0^{1+\alpha}`$ as upper bound | Saves a degree factor on the right, still superlinear at fixed allowed $`0\lt\alpha\le1`$ |
| [Lu, Oliveira and Zimand, Theorem 18](https://arxiv.org/pdf/2204.08312v1#page=17) | $`2^{O(\log n+\log^2 u)}`$ | $`2^{u+O(\log n+\log^2 u)}`$ | Near-linear right side in the exponent, insufficient probe bound |
| [Bauwens and Zimand, v2, Proposition 4.9](https://arxiv.org/pdf/2609.14587v2#page=10) | $`n^2\,\mathrm{poly}(\log n)`$ | $`(1+o(1))nK_0`$ | Supplies $n$ neighbors per left vertex on average over each set, without the needed guarantee on odd multiplicity |

The last result has the right order of right size. Merely counting neighbors leaves open the possibility of even multiplicities throughout a set. For two identical lists with $`2n`$ distinct entries each, even their union meets the $n$-expansion requirement for that pair and the XOR vanishes. This is a test of the inequality, with no assertion that those lists occur in the published graph. In [the two-sided extension, v3, Theorem 4.1](https://arxiv.org/pdf/2409.04549v3#page=9) the left bound is still the multiplicity-code bound below. [Constant-imbalance lossless graphs](https://arxiv.org/pdf/2504.15087v1#page=1) do not on their own furnish the polynomial imbalance $`B/M=\Theta(N^2)`$. All these comparisons allow computation of the named graph or individual neighborhoods in polynomial time in $L$. They do not require reading a stored nonuniform table of graph edges.

### Checking the raw parameters

The following rules out just retuning the two raw expansion estimates at linear right size. Use field order $Q$ for the graph, input dimension $b_0$ with $`Q^{b_0}\ge B`$, and logarithmic degree $`Q=\Theta(r)`$. Hence $`b_0=\Omega(r/\log r)`$. This field is internal to an indexing construction and does not restrict the partition field.

For [GUV Theorem 3.2](https://people.seas.harvard.edu/~salil/research/PVcondenser-ccc.pdf#page=6) write $j$ for the number of value symbols and $h_0$ for its integer parameter. The right size is $`Q^{j+1}`$, the cutoff is $`h_0^j`$ and the supplied expansion factor is

```math
 Q-(b_0-1)(h_0-1)j.
```

For the required cutoff $`h_0\ge2`$. To certify even positive expansion we need $`h_0=O(Q)`$, hence $`j=\Omega(r/\log r)`$. Already $`(b_0-1)j=\Omega(r^2/\log^2 r)`$ exceeds $Q$. Independently, if the deficit were at most $`\epsilon Q`$, then $`Q/h_0\ge(b_0-1)j/(2\epsilon)`$, forcing right size at least $`Q K_0((b_0-1)j/(2\epsilon))^j`$.

For [Kalev and Ta-Shma Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol245-approx-random2022/LIPIcs.APPROX-RANDOM.2022.12/LIPIcs.APPROX-RANDOM.2022.12.pdf#page=3) write $j$ for the full right dimension. The right size is $`Q^j`$ and the supplied expansion factor is

```math
 Q-\frac{b_0 j}{2}(QK_0)^{1/j}.
```

To have positive expansion the root factor must be at most $`2Q`$, again requiring $`j=\Omega(r/\log r)`$ with the same contradiction. A deficit at most $`\epsilon Q`$ would require $`Q^j\ge QK_0(b_0j/(2\epsilon))^j`$. These are obstructions to the stated estimates. An independent analysis of the masks, a different projection, or a proof without the full character requirement could change the outcome.

### Statistical independence

[Dodis, Lovett and Wichs, §5.2, Lemmas 5.4–5.6](https://eprint.iacr.asia/2026/622.pdf#page=12) give an especially relevant bit-local statistical construction. The stated small per-set error at word length proportional to $r$ is only polynomially small in $N$. Simply replacing exact uniformity by that additive bound does not justify (7). Already at $`t=D`$ the requested correlation factor is $`N^{-20D}`$. To see the distinction independently of estimates, mix a fully independent address list with probability $`N^{-C}`$ of an all-zero address list, keeping Bob's tables independent and uniform. Every tested marginal is within $`N^{-C}`$ of uniform in total variation. Take the column factor equal to the sign for the all-zero address string on $T$ and row factor one. Orthogonality gives correlation $`N^{-C}+(1-N^{-C})2^{-kt}`$, violating (10) for sufficiently large $t$. This is a counterexample to the implication from statistical error alone. It does not preclude a suitable restriction of a particular construction.

**Decision.** The power exponents in (1) have supremum one. The trivial upper bound from exchanging the inputs forbids a larger exponent for these polynomial answer sets. This does not decide attainment at one with fixed-support logarithmic predicates and uniformity.
