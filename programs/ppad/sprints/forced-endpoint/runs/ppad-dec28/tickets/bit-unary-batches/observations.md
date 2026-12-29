# What changes with uniqueness or a different observation?

Keep deterministic exact success, free computation, worst-case totals and arbitrary behaviour on mixed inputs for the bit problem. These are consequences and a one-layer specialization of the [same batch argument](batches.md). A whole observation here returns **both maps** at one supplied vertex. Reading just one complete map changes costs by at most a factor of two within the same batch. Printed-bit access in the last column is a separate comparison in the [fixed-width format](../bit-partition/partition.md#partition-and-costs) at `6579feed7ae7e5db0e347673b9cee6129c5e1043`.

| Promise on other endpoints | Tables | First batch count $T$ allowing linear map-bit cost | One map bit below / from $T$ | Whole observation below / from $T$ | One printed bit at any batch count |
|---|---|---:|---|---|---|
| Common colour | Hidden | 4 | $`\Theta(m\log m)`$ / $`\Theta(m)`$ | $`\Theta(\log m)`$ / $`\Theta(1)`$ | $`\Theta(m\log m)`$ |
| Common colour | Public | 3 | $`\Theta(m\log m)`$ / $`\Theta(m)`$ | $`\Theta(\log m)`$ / $`\Theta(1)`$ | $`\Theta(m\log m)`$ |
| Exactly one | Hidden | 3 | $`\Theta(m\log m)`$ / $`\Theta(m)`$ | $`\Theta(\log m)`$ / $`\Theta(1)`$ | $`\Theta(m\log m)`$ |
| Exactly one | Public | 2 | $`\Theta(m\log m)`$ / $`\Theta(m)`$ | $`\Theta(\log m)`$ / $`\Theta(1)`$ | $`\Theta(m\log m)`$ |

Batch counts are positive. The full-promise lower bounds already use **at most three** other endpoints. They compare three blue answers with one red answer. The table makes no claim for a promise of **exactly** three on every input.

## Returning one full endpoint

The costs in the table apply both to the single bit and to finding one whole other endpoint on the indicated promise. Finding an endpoint gives its colour for free there. In the other direction, the upper bound actually identifies a vertex. This is a separate property of the unary upper bound. There is no conversion here of an arbitrary decision procedure into a search procedure. The full-promise costs for **search** also hold on all source-valid unary inputs without colour agreement. Its upper bound works regardless of the colours on other components, and the common-colour inputs still give the lower bound.

In the one-answer case, $`u=S(0)`$ either is a sink or continues to $`v=S(u)`$. The latter must be a sink. Otherwise the affine argument gives another source $`u\oplus v`$, while the known source path must end in a sink. These would be two distinct answers. Thus $`S(0),S(u),P(v)`$ suffice in three batches, with the first omitted for public tables. Querying just the colour wires of $u$ and $v$ would still leave the continuation test unresolved.

## Shortening the construction

Keep $C,B$, the anchor $o$, the signs, $`Z=C\times\{0,1\}`$, $`\ell_z`$ and $`\delta`$ from [the layout](layers.md). Now use

```math
C\xrightarrow{\gamma}B\xrightarrow{\beta}Z,\qquad h=\delta\beta\gamma.
```

Write $`z_*=(o,\sigma_o)`$. Use $`m=3+2n+|B|`$ bits. The following records all have fixed essential arity.

| Output | $S$ | $P$ |
|---|---|---|
| $c$ | $`\neg r_{z_*}`$ | $t$ |
| $d$ | $0$ | $0$ |
| $t$ | $`r_{z_*}`$ | $0$ |
| $`r_z`$ for $`z=(i,j)`$ | $`\ell_z\oplus d`$ | $`w_{\gamma(i)}`$ if live, $d$ otherwise |
| $`w_b`$ | $`r_{\beta(b)}`$ | $0$ |

The source is valid with $`U=S(0)`$ supported on $c$ and all live $r$ positions. Indeed $`P(0)=P(U)=0`$. At a tail, $`d=t=w_b=0`$, $`c=r_{z_*}`$, the dead $r$ positions vanish and

```math
r_{(i,\sigma_i)}=r_{\beta(\gamma(i))}.
```

All these conditions are sufficient by substitution. In the intact case the live positions have one common free bit and the tails are zero and $U$. In the broken case the live positions vanish and the only tail is zero. Thus the entire graph apart from isolates is respectively $`0\to U\to S(U)`$ with a blue sink, or $`0\to U`$ with a red sink. In the first case $`S(U)`$ has $t=1$ and $c=0$. These are single paths on both sides.

### Two hidden batches

Take $`|B|=Ln`$ for the same sufficiently large fixed $L$ as in the [three-batch proof](batches.md). Fix a two-batch tree truncated to the same budget $Q$ on every path. Sign-dependent predecessor records require care. Before fixing the signs, **only** the successor $`w_b`$ rows depend on $`\beta`$. The first list therefore gives a partition of $Z$ for each $b$ independent of the signs. Choose signs hitting every large first-list class with a dead label, by the same union bound. After fixing the signs, every map-bit probe is fixed or a predicate of one $`\beta`$ or $`\gamma`$ row. In particular $`P_{r_z}`$ reads the supplied $d$ for a dead row and tests $`\gamma(i)`$ for a live row. This argument needs no claim that the record depends on just one parameter **before** fixing the signs.

Draw $`\beta`$ independently into the live labels and $`\gamma`$ independently into $B$, uniformly in both cases. As before, the chance of a single full cycle is at least $`2^{-n}(n-1)!/n^n\ge e^{-3n}`$ for large $n$. With failure probability at most $`e^{-5n}`$, fewer than $n/4$ first-list $`\beta`$ cells are thin on the live alphabet. Let $F$ be these rows. Conditional on fixed $`\beta`$, apply the [row estimate](cells.md) to $`\gamma`$ for two lists, or pad with an empty third. With failure probability at most $`e^{-5n}`$, fewer than $n/2$ rows have their two-list cell confined to $`F\cup\gamma(C)`$ whenever this set has size at most $2n$. These good events intersect the intact event by subtraction.

Take $i$ and $`b\notin F\cup\gamma(C)`$ agreeing with $`\gamma(i)`$ on both lists. In row $b$ change $`\beta(b)`$ to a dead label preserving its first replies. The second list remains fixed, and the composition remains intact. Compare against the further change $`\gamma(i)=b`$. This breaks just one arrow and preserves every reply of the two final inputs. Once again both inputs share any altered second-list replies on the middle table.

The varying public data can be learned with $n$ queries to $`S_{r_{(i,1)}}(0)`$. This gives the one-list public lower bound by simulation. The adaptive linear lower bound follows by reserving a spare $b$ with a dead target and changing any one $`\gamma(i)`$ to it on an intact instance. Padding by zero outputs gives all sufficiently large lengths.

## Whole observations and printed bits

Expanding a whole observation into $2m$ map-bit tests preserves the batch schedule. Conversely the fixed masks used to identify all unary outputs cost $`2+\lceil\log_2 m\rceil`$ whole observations in parallel, and the prefix tests above and in [the full proof](batches.md) use only constantly many whole observations. These facts prove the middle comparison with exactly the same hard inputs.

For the printed column, use **one path on both sides**. Names are one-based strings of $`\lceil\log_2(m+1)\rceil`$ bits. Take $n$ a power of two at least four and use $`|B|=2n`$ in the short layout. For $`m\ge6n`$ give $`w_b`$, indexed from $b=0$ to $2n-1$, the aligned name $`4n+b`$. The other $`2n+3`$ coordinates fit strictly before that interval, preserving colour at position one. Set both maps' extra outputs to zero. Fix every sign to zero.

Map $C$ bijectively under $`\gamma`$ onto the $n$ offsets of even Hamming weight. Send those offsets via $`\beta`$ to live labels realizing a fixed cycle on $C$. Send every odd offset to one dead label. On this intact input, changing any one of the low $`\log_2(2n)`$ bits of the sole active $`w_{\gamma(i)}`$ name for any $i$ changes the offset to an odd one. This is a legal record at the same width. Only that one printed bit changes. The new graph has the unique red sink. Hence all $`n\log_2(2n)`$ distinct printed positions must be read on the intact path, even with public tables and unlimited adaptation. For all large $m$ take the largest such $`n\le m/6`$. Reading all $`N=2m(3+\lceil\log_2(m+1)\rceil)`$ printed bits in one batch gives the matching upper bound.

Thus the printed lower bound uses free choices of the **layout** of names and individual printed-bit probes. A semantic test at one supplied vertex can simultaneously inspect the parity of all bits of a selected offset by putting those parities at the $w$ positions. The sensitivity argument for printed bits would therefore fail for semantic probes. Conversely, simulating an arbitrary semantic test by reading a unary record can cost logarithmically many printed bits. Neither direction gives a superpolynomial obstruction.

## Reproduction

Run `python3 -B unique.py` in this directory. [The check](unique.py) scans every vertex for every intact or broken input at $`(n,|B|)=(1,2),(2,2),(2,3)`$. The respective blue and red counts are $`(8,8),(8,32),(96,384)`$. At $`(3,3)`$ it restricts to possible tails by the forced zeros and checks $96$ intact and $864$ broken instances. At $`n=4,8`$ the printed tests confirm $12$ and $32$ distinct one-bit changes with opposite colours in $384$ and $864$ bits respectively. [Short.lean](Short.lean) also proves the two source, tail and uniqueness claims for the shorter layout, assuming the corresponding equations for $h$. Its batch reduction, whole observations and printed-record comparisons are hand arguments. See [coverage](coverage.md) for replay.
