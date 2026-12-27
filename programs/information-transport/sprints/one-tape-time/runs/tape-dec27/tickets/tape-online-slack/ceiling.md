# Which ceilings survive better rank estimates?

ONLINE · [Simultaneous estimate](joint.md) · [Separate cuts](boundary.md) · Candidate hand proof

Write $`p=\lceil\log_2 n\rceil`$ and restrict to $`0\le\Delta\le n`$. There are three distinct issues. The numerical estimate can be optimized exactly up to constants. The underlying rank minimum can be larger than its proved lower bound. Finally, an arbitrary partition need not be the partition encountered on a cheap computation.

## Optimizing the stated estimate

Use precisely $K_h$ from [equation (5)](projections.md#the-product-for-an-arbitrary-partition) and the price $`L_0=\lambda(c+s+1)+2gws`$ of [equation (12)](joint.md#record-cost-and-movement) in (13). Define
$`\eta=(1-\Delta/n)p`$.
For a nontrivial tail estimate at $wc$ moves we need $`K_h-\Delta\gt 2L_0`$. Set $`x=\eta-\log_2 h`$. Since $`s=\lfloor n/h\rfloor\ge n/(2h)`$,

```math
0\lt \lambda c+gwn/h
\le L_0\lt\frac{nx}{2p}.
```

By the arithmetic and geometric mean inequality applied to the two terms on the left,

```math
wc \lt \frac{nhx^2}{16g\lambda p^2}
=\frac{n2^\eta}{16g\lambda p^2}\,\frac{x^2}{2^x}
=O\!\left(\frac{n2^\eta}{p^3}\right).
\qquad (14)
```

Indeed $`x^2/2^x`$ is bounded on $`x\ge0`$, with its maximum at $`2/\ln 2`$, and $`\lambda\ge 4p`$. This bounds the largest threshold even if one can select the parameters after seeing $n$ and the slack. The [sufficient parameters](joint.md#record-cost-and-movement) give this order when $`2^\eta/p^3\to\infty`$. Thus for a fixed machine this **specific inequality** gives a superlinear lower bound exactly in the regime

```math
\frac{n^{1-\Delta/n}}{(\log_2 n)^3}\ \longrightarrow\ \infty.
```

The ceiling in (14) does not apply to the [single-boundary and strip estimate](boundary.md#price-the-two-cases-separately), which is stronger for small slack. It could also change with a better partition bound, a cheaper record or additional properties of actual paths.

## A partition obstruction independent of (5)

Let $`R_{\min}(h)`$ be the minimum of $`R(\mathcal P)=\sum_S b(S)`$ over all partitions into sets of size at most $h$. For $`h\ge p+1`$ we have

```math
R_{\min}(h)\le n-\lceil n/m\rceil,\qquad
m=3^e,\qquad e=\min\{a\ge1:2\cdot3^{a-1}\ge p\},\qquad m\le 9p/2 .
\qquad (15)
```

To see this, the $`p+1`$ integers $`0,1,2,4,\ldots,2^{p-1}`$ are distinct modulo $m$. For completeness, $`4^{3^k}=1+3^{k+1}u`$ with $`3\nmid u`$ by induction from $`k=0`$ and cubing. Raising that expression to a positive power prime to three keeps the same exact power of three in the difference from one, by the binomial expansion. If $`2^d`$ is one modulo $m$ for a positive $d$, reducing modulo three forces $d$ even. Applying the calculation to $`d/2`$ gives $`d\ge 2\cdot3^{e-1}\ge p`$. No two exponents from zero through $`p-1`$ can have such a positive gap. The size bound on $m$ follows from minimality, with $`e=1`$ immediate.

Take as centres all multiples $i$ of $m$ in $`[0,n)`$. Use the parts

```math
T_i=\{i\}\cup\{i-2^j:0\le j\lt p,\ 2^j\le i\}
```

and singleton parts on the remaining positions. The parts are disjoint. An overlap of two displayed sets would give equal offsets modulo $m$, hence equal offsets and equal centres. Each centre contributes a zero row to $`A[T_i,\overline{T_i}]`$ because its entire claim depends on data in its own part. There are $`\lceil n/m\rceil`$ centres, proving (15).

The full product of the honest projections onto these parts is a **single** enlargement of size at most $`2^{2n-\lceil n/m\rceil}`$. Even repeated independent pasting of its own members at all cuts respecting the parts stays inside it. Those cuts can include different and incompatible unions of the parts. Thus a proof using only a uniform lower bound for $`R_{\min}(h)`$ and the stated local charge cannot force a nontrivial estimate at

```math
\Delta\ge n-\lceil n/m\rceil .
```

For $`h\ge p+1`$ the full product already fits for this partition. For $`h\le p`$ the charge $`\lambda(s+1)\ge 4n`$ alone exceeds the available rank. A universal assertion about arbitrary small parts cannot rule out this example by sharpening (5) alone. The exhibited parts need not be realized by any particular machine, much less on every cheap path. Exploiting the order of visits or several **different** refinements of one computation could give another test.

For comparison, the sufficient condition in (14) allows remaining room $`n-\Delta=(3+\varepsilon)n\log_2 p/p`$ for each fixed $`\varepsilon\gt0`$. The obstruction (15) works with room of order $`n/p`$. The gap concerns the true partition minimum with the given prices. At $`\Delta=n-1`$ even the [full singleton product](boundary.md#a-ceiling-for-separate-tests-even-with-one-shared-enlargement) fits. No combination of whole-pair substitutions from honest inputs can leave it.

## Finite controls

Run `python3 -B packing.py` here, using [the dimension calculation](projections.py). [The check](packing.py) verifies distinct offsets for 256 digit lengths and disjoint complete partitions for 277 word lengths, including neighbours of powers of two through $`2^{15}`$. It computes the sum of the actual projection ranks for 264 of those lengths. These are checks on supports and cardinalities. No construction of accepting paths is assumed.
