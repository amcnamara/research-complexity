# A layered list allowing shortcuts

Use the [parent split](../bit-paired-exclusions/clock.md) at `5f6cba3b3760eef17c89f1a0002e2fb7c4fa29a7`. The fixed arity bound on **relations** is $`h\ge3`$. A record still has three ordered distinct names and an eight-bit table zero at zero. Identify the $k$ background positions with $`n+1,\ldots,m`$. The two records at a position give the successor and predecessor outputs there. A slot specifies one of the three fields in a particular record.

To see why shortcuts matter, consider three prescribed fields giving arrows $`c\to j,\ j\to y,\ c\to y`$. With unique catalog occurrences, using only adjacent levels would require inconsistent levels for $y$. We let a record choose different distances for its three slots. All its arrows still descend until they reach the anchors.

## Scales

Take $`0\lt\epsilon\lt1`$, integer $`d\gt1/\epsilon`$ and fixed integers $`a\ge0,\ w\ge1`$ for the term count and affine predicate width. For all sufficiently large $`n=2^b`$ put $`m=n^d=2^\ell,\ k=m-n,\ M=m^a`$. Use the following constants and parameters.

```math
\begin{aligned}
A&=1000(h+1)^2,\quad H_h=A(h+1),\quad H_{r-1}=H_r+3\quad(2\le r\le h),\\[0pt]
L_0&=4(H_1+10),\quad \tau=dL_0,\quad g=\lfloor b/L_0\rfloor,\quad z=2^g,\\[0pt]
p_*&=\tau(a+4h+10),\qquad D_0=2(h+1)p_*+1 .
\end{aligned}
```

Thus $`z^\tau\le m\lt 2^\tau z^\tau`$ and $`z^{-p_*}=O_{a,d,h}(m^{-a-4h-10})`$. Moment orders below are fixed at each choice of parameters. The constants $`H_r`$ pay for [reducing the arity of sparse constraints](completion.md). All probabilities for seeds refer to uniform enumeration. Use polynomial bases of the binary fields, interpreting words as unsigned binary strings in the chosen order. Logs here are base two.

## Entry supply

Use the [anchor maps](../bit-name-exclusions/printer.md#fixed-anchors) at `08640bbcb545680505fe123c19ff1e2015314e63` with index length $g$. In slot $j$ use selector $x$ and index $v$ from the field of size $z$. Take the first $`\ell`$ bits of the blocks $`v,xv,x^2v,\ldots`$ and add the word for $n+j$ bitwise modulo two. The first two blocks are unchanged by the translation since $`\ell-2g\ge b+2`$. At nonzero $v$ they identify $v,x$ and the word exceeds $n$. At zero the name is $n+j$. Hence the three slot unions are disjoint. Let $H$ be their union together with $m$, and $`p=|H|=3(1+z(z-1))+1`$. This includes the first three background positions. No input field will use name $m$, so its separate leading bit is zero.

Start with $`r_T=m/z^6`$ and divide successively by $z^8$ while the result is at least $z^8$. Number these sizes in increasing order. Thus $`z^8\le r_1\lt z^{16}`$ and eventually $`h\lt T\le\tau`$. Put

```math
s_0=1,\qquad s_i=zr_i\quad(1\le i\le T),\qquad s_{T+1}=m .
```

Catalog $i$ consists of $`r_i`$ entries. Use two independent polynomials of degree below $`D_0`$ over the field of size $m$, independent also between catalogs. Each evaluation pair $`(\alpha,\beta)`$ at the first $`r_i`$ field elements in binary order gives the entry

```math
\{\alpha\iota(v)+\beta:v\in\{0,1\}^g\},
```

where $`\iota`$ appends zeros. An entry is usable if $`\alpha\ne0`$ and all names are in $`\Omega=\{n+1,\ldots,m-1\}\setminus H`$. Otherwise treat it as empty. Within each catalog up to $`D_0`$ evaluation pairs are mutually independent and uniform by interpolation.

Retain a coefficient tuple only if in **each** catalog of size $r$ the following checks pass.

1. At least $9r/10$ entries are usable.
2. Every label belongs to at most $z$ usable entries.
3. For each nonzero binary linear mask on the low $`\ell`$ bits, at most $3r/z$ usable entries have linear parts annihilated by that mask.

The rejected fraction is $`O_{a,d,h}(m^{-a-4h-9})`$. In detail, a single entry is unusable with probability at most $`1/m+(n+1+p)z/m=o(1)`$. The unfiltered annihilation probability for a fixed mask is $1/z$ because multiplication followed by the mask identifies the full field with its binary dual, whose restriction to the index subspace is onto. The [elementary centered moment estimate](../bit-name-exclusions/exclusions.md#moment-estimate) of order $`2p_*`$ bounds the failure probabilities for checks one and three together by $`O(r^{-p_*}+m(z/r)^{p_*})`$. For a given label its multiplicity has mean at most $`rz/m\le z^{-5}`$. The expected falling factorial of order $`p_*`$ is at most $`(rz/m)^{p_*}`$ by independence. Thus a multiplicity above $z$ costs $`O_{p_*}(z^{-6p_*})`$ for that label. Union over labels and catalogs proves the estimate. We use independence before filtering, dividing by the retained probability when needed.

## Choosing names

Assign level zero to $H$. For every other position use the least index of a catalog with a usable entry containing it, or $T+1$ if there is none. Each record uses an $`e=5\ell`$ bit selector and three independent coordinates of $g$ index bits apiece in the parameter cube.

* At levels zero and one use the anchor maps with the first $3g$ selector bits for their three selectors.
* At level $`i\ge2`$ choose an ordered triple of input catalog numbers from $`\{\max(1,i-h),\ldots,i-1\}`$, with repetitions. Reduce the first $`\ell`$ selector bits modulo the number of triples in lexicographic order. For these three catalogs enumerate all ordered triples of pairwise disjoint usable entries, one from each, in lexicographic order. Reduce the last $`4\ell`$ bits modulo this count to select the entries. Apply their individual index maps in the three slots.

For any one prescribed usable entry the number of entries intersecting it in **any** catalog is at most $z^2$ by check two. For a fixed catalog triple and any disjoint usable entries prescribed on a subset of its slots, fill the others one after another. Each has at least $`9r/10-2z^2\ge r/2`$ options in its catalog of size $r$. The total menu thus has size between one eighth of the product of the three sizes and that product. Reduction modulo a count no larger than the range gives each option between half and twice its uniform probability.

Under a uniform selector, conditional on the input catalog numbers, the probability of prescribing entries on any subset of slots is therefore between $1/16$ and $16$ times the product of the reciprocal sizes, provided they are usable and disjoint. Each catalog triple has probability at least $`1/(2h^3)`$. In particular a given entry in one slot has conditional probability at most $`16/r`$. These statements allow dependence within the record.

With uniform independent index bits, requiring $t$ particular names at a record at level $i$ has probability at most

```math
(z^{20h}/s_i)^t . \qquad (1)
```

For $`i\ge2`$ and input level $l$ a label occurs in at most $z$ entries, each with one index for it. Thus the bound follows from $`s_i/s_l\le z^{8h}`$ and the entry probabilities. For levels zero and one use the trivial bound, since $`s_1\lt z^{17}`$. Every target has actual level no higher than the source, even when it occurs in more than one catalog. Consequently in (1) one can replace a source denominator separately for any arrow by its target's $s$ value.

Set successor tables on $H$ identically zero. All other noninitial table bits are free. For $P(S(v))=v$ the coordinates on $H$ vanish since both maps read only $H$ there. The same holds at each higher level by induction. Thus every parameter choice gives exactly the zero loop. Closing any $j$ positions under all six printed names, also including $H$, uses at most

```math
p+j\sum_{l=0}^{T+1}6^l . \qquad (2)
```

The closed block alone has the same loop property. Its size multiplier is constant in the length.

## One explicit enumeration

Take the following rank parameters from [the adaptive partition](partition.md).

```math
\begin{aligned}
l&=\lceil\log_2(16M)\rceil,\quad L=l\ (w=1),\quad L=2^w l\ (w\ge2),\\[0pt]
B&=wL,\quad R=\lfloor g/2\rfloor,\quad K=8\tau(a(1+2^{w+1}w)+2),\\[0pt]
Z&=\lfloor B/(R-w+1)\rfloor,\quad C=KZ+2K,\quad G=\max(C,2hp_*).
\end{aligned}
```

Eventually $`R\ge 2w`$. Generate record selectors by one additional independent polynomial of degree below $G$ over the binary field of size $`2^e`$, evaluated at the first $2k$ distinct field elements in binary order. Conditional on any retained catalog tuple the selectors on up to $G$ different records are independent uniform.

Use the [truth-first sample](../bit-paired-exclusions/layers.md#independence-and-truth-supply) with

```math
N'=7(2k-p)+6kg,\qquad
t=\lceil\log_2(64N'Mw^L m^{10hp_*+10})\rceil,\qquad Q=2^t .
```

For each monic irreducible binary polynomial $f$ of degree $t$ and each nonzero binary linear form $y$ on its quotient field, take $`y(X^j\bmod f)`$ for $`0\le j\lt N'`$. Use the first $`7(2k-p)`$ bits for the free table slots in print order, followed by the name indices in slot order. Translate the truth bits just after the first $2t$ by adding the $`2TD_0\ell+Ge`$ outer coefficient bits modulo two. There is room for these bits eventually.

For fixed outer choices the absolute probability error from the uniform cube on any affine region is at most

```math
\beta_*=4N'/Q\le1/(16Mw^L m^{10hp_*+10}).
```

This is [the inner calculation](../bit-variable-names/sample.md#counting-and-bias) at `a017ae3f7c75cb615388f07117d32f3dc6c78da5`. A nonzero parity polynomial is divisible by at most $`(N'-1)/t`$ of the enumerated polynomials. Otherwise the average sign over nonzero functionals is $`-1/(Q-1)`$ before translation. Averaging parity signs of equation combinations gives the affine bound.

The first $2t$ truth bits distinguish the inner seeds. Agreement for two different moduli would force a nonzero functional to vanish on all multiples of the other modulus by monomials of degree below $t$, a basis modulo its own modulus. With the modulus known, $t$ bits suffice to identify the form. The translated block then distinguishes all outer coefficients. Thus the **exact** number of distinct legal prints, and of products at each fixed core, is

```math
J=A_*2^{Ge}(Q-1)I_t,\qquad
A_*=(1-O_{a,d,h}(m^{-a-4h-9}))m^{2TD_0},\qquad Q/(2t)\le I_t\le Q/t .
```

Here $`A_*`$ is the number of retained catalog tuples and $`I_t`$ the number of enumerated moduli. The latter bounds follow by counting elements of degree $t$ and bounding the union of all proper subfields by $`\sum_{i=1}^{\lfloor t/2\rfloor}2^i`$. Each uniform enumeration has equal weight per print. The printer never needs the terms or certificates.
