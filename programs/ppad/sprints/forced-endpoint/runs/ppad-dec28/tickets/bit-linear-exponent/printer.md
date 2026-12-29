# Equal upper catalog sizes and one seed across levels

Use the [statement and conventions](../bit-fixed-arity-names/evidence.md#claim) of `bit-fixed-arity-names` at `62cb4d100fced7d15f63f8a51d2d73ed7563e3a0`. References to the parent in these notes use this commit. This note constructs legal, distinct copies and counts all trials. The cleanliness proof has separate name and affine parts.

## Parameters

Fix $`0\lt\epsilon\lt1`$, integers $`d\gt1/\epsilon,\ a\ge0,\ w\ge1,\ h\ge3`$. Eventually at $`n=2^b`$, let $`m=n^d=2^\ell,\ k=m-n,\ M=m^a`$. Use base-two logs. Put

```math
\begin{aligned}
A&=1000,\qquad H_h=(A+100)h,\qquad H_{r-1}=H_r+3\quad (2\le r\le h),\\[0pt]
L_0&=4(H_1+10),\qquad \tau=d L_0,\qquad g=\lfloor b/L_0\rfloor,\qquad z=2^g,\\[0pt]
P&=2\tau(a+20),\qquad D_0=10P .
\end{aligned}
```

In particular $`z^\tau\le m\lt 2^\tau z^\tau`$, $`z^{-P}=O(m^{-2a-40})`$ and $`P=O_{a,d}(h)`$. Constants in estimates can depend on the fixed parameters. A bound uniform in length at each fixed arity suffices.

For the joint affine tests use

```math
\begin{aligned}
l&=\lceil\log_2(16M)\rceil,\quad L=l\ (w=1),\quad L=2^w l\ (w\ge2),\qquad B=wL,\\[0pt]
R&=\lfloor g/2\rfloor,\quad K=8\tau(a(1+2^{w+1}w)+2),\quad
 Z=\lfloor B/(R-w+1)\rfloor,\\[0pt]
C&=Z+2K,\qquad G=\max(C,10P),\qquad e=5\ell .
\end{aligned}
```

Eventually $`R-w+1\ge g/4`$ and $`\ell/g\le 2\tau`$. Thus $`C,G=O_{a,w,d}(h)`$. The charge of $Z$ **records** in place of the parent's $`KZ`$ uses a change of the rank test.

## Catalogs and levels

Retain the [parent's anchor maps](../bit-fixed-arity-names/printer.md#entry-supply) with these parameters. In slot $j$ take the first $`\ell`$ bits of $`v,xv,x^2v,\ldots`$ over the binary field of size $z$, translated by the low bits of $n+j$. The first two blocks recover $`v,x`$ for $`v\ne0`$, untouched by translation since $`\ell-2g\ge b+2`$. These names exceed $n$, and for $v=0$ the name is $n+j$. The three slot unions are disjoint. Write $H$ for their union with $m$, and $`p=3(1+z(z-1))+1`$ for its size. Use the same binary word order and polynomial bases as the parent.

Start with **one** size $`r_*=m/z^6`$, divide downwards by $`z^8`$ while the result is at least $`z^8`$, then include $h-1$ additional copies of $`r_*`$. Number in nondecreasing order, with separate indices for equal sizes. Then

```math
z^8\le r_1\lt z^{16},\qquad h\le T\le \tau+h,\qquad
\sum_{i=1}^T r_i\le(h+2)r_*\lt m .
```

Use $`s_0=1,\ s_i=zr_i`$ for catalog levels, and $`s_{T+1}=m`$. Thus the top $h$ catalogs have the same scale $`m/z^5`$.

Enumerate the coefficients of just **two** polynomials of degree below $`D_0`$ over the binary field of size $m$. Evaluate both at distinct points in binary order across the concatenation of all catalogs. As in the parent the entry with pair $`(\alpha,\beta)`$ consists of $`\alpha\iota(v)+\beta`$ with $`\iota`$ appending zeros to the $g$ index bits. Treat it as empty unless $`\alpha\ne0`$ and all names lie in $`\{n+1,\ldots,m-1\}\setminus H`$. Call nonempty entries usable. Any $`D_0`$ different pairs are independent uniform before checks, including pairs from different catalogs, by interpolation.

Apply all three [parent checks](../bit-fixed-arity-names/printer.md#entry-supply) separately to each size $r$. Require at least $9r/10$ usable entries, multiplicities at most $z$ and at most $3r/z$ usable entries annihilated on their linear part by each nonzero low-bit mask. The rejection fraction is $`O(m z^{-6P})`$. Indeed the unusability probability is at most $`1/m+(n+1+p)z/m=o(1)`$, and a given mask vanishes with probability $1/z$ before requiring usability. The parent's centered moment of order $2P$ costs $`O(r^{-P}+m(z/r)^P)`$ for the usability and mask tests. The falling factorial of order $P$ of a fixed multiplicity has expectation at most $`(rz/m)^P\le z^{-5P}`$ and is at least $`(z/2)^P`$ on failure. Sum over labels and the bounded number of levels.

Use level zero on $H$ and otherwise the first usable occurrence of a position, taking level $T+1$ if absent. Independently of the catalog tuple, use a polynomial of degree below $G$ over the binary field of size $`2^e`$, evaluated at $2k$ distinct points in binary order, to give one selector per record. Any $G$ selectors are independent uniform.

## Choices at one record

The three slot indices are disjoint blocks of $g$ coordinates each in the inner parameter cube. At levels zero and one use the anchor maps with selectors from the first $3g$ selector bits. At level $`i\ge2`$ use

```math
\mathcal I_i=\{j:1\le j\lt i,\ s_i/s_j\le z^8\}.
```

This always includes $i-1$. Reduce the first $`\ell`$ selector bits modulo $`|\mathcal I_i|^3`$ to choose the catalog triple, allowing repetitions. Reduce the other $`4\ell`$ bits modulo the number of **ordered pairwise disjoint usable** entry triples in these catalogs. Use lexicographic orders and read each entry at its own index.

Each catalog triple costs probability at least $`1/(2T^3)`$. Given that triple, prescribing disjoint usable entries in any subset of its slots has probability between $1/16$ and $16$ times the product of their reciprocal catalog sizes. Indeed each remaining slot has between $r/2$ and $r$ completions when chosen, since each earlier entry rules out at most $`z^2`$ by multiplicity. The modulo counts are at most the ranges, costing at most a factor two either way.

With uniform index bits, the probability of $`t'`$ specified names at a record of level $i$ is at most

```math
(z^{20}/s_i)^{t'} . \qquad (1)
```

For a slot using $j$ there are at most $z$ choices for its entry and one index each, giving a factor $`1/r_j=z/s_j\le z^9/s_i`$ before the constant. At the bottom levels $`s_i\lt z^{17}`$ suffices. Each arrow has target scale at most its source scale even if the actual target occurs earlier. Thus either endpoint can pay its denominator.

For an acyclic prescription of at most $h$ arrows, place roots at $T+1$ and each distinct target at $`T+1-d'`$ for the length $d'$ of a longest path ending there. Require unique occurrences in pairwise disjoint entries for those targets and no occurrence for roots. Every requested input level belongs to the proper $`\mathcal I_i`$ since depth increases and the scale ratio is either $1$ or $`z^5`$. In particular a path of length $h-1$ from a root and a direct arrow from a second slot there to its endpoint use actual catalog numbers $T$ and $T+2-h$ at that record. The mass of any $`t'`$ requested slots of a placed record, assuming legal distinct names there, is between fixed positive multiples of

```math
\rho^{t'},\qquad \rho=1/(zr_*)=z^5/m . \qquad (2)
```

This uses the actual choice of a triple as well as the entries and indices. Only the designated occurrences can realize those names.

Set all initial table bits and the successor tables on $H$ to zero. Every record has three distinct names. On $H$ the vanishing successor forces the predecessor output on a mutual tail to vanish there too. Induct upwards to force a zero tail. Any $j$ pinned positions close under both maps' names in at most $`p+j\sum_{i=0}^{T+1}6^i`$ positions including $H$. The same proof forces zero on this closed block.

## Copies and all trials

Keep the [truth-first enumeration and proof of distinctness](../bit-fixed-arity-names/printer.md#one-explicit-enumeration), with

```math
N'=7(2k-p)+6kg,\quad
t=\lceil\log_2(64N'Mw^L m^{100P+10})\rceil,\quad Q=2^t .
```

For every degree-$`t`$ monic irreducible binary polynomial $f$ and nonzero binary linear form $y$ on its quotient field use $`y(X^i\bmod f)`$ for $`0\le i\lt N'`$. Fill free truth bits first, then indices, in print order. Translate the truth bits immediately after the first $2t$ by the $`2D_0\ell+Ge`$ outer coefficient bits. These fit eventually. The prefix distinguishes the inner pair and the translated bits then recover all outer seeds. For fixed outer choices the absolute error on any affine region of the cube is at most

```math
\beta_*=4N'/Q\le 1/(16 M w^L m^{100P+10}).
```

Both properties use the [inner argument](../bit-variable-names/sample.md#counting-and-bias) at `a017ae3f7c75cb615388f07117d32f3dc6c78da5`. Thus the exact number of distinct products per fixed core is

```math
J=A_*2^{Ge}(Q-1) I_t,\qquad
A_*=(1-O(m z^{-6P}))m^{2D_0},\qquad Q/(2t)\le I_t\le Q/t ,
```

where $`A_*`$ counts retained tuples and $`I_t`$ counts the moduli. Here $`Q=O_w(m^{100P+11+a(1+2^w\log_2 w)}\log m)`$ and $`J\le m^{2D_0+5G}Q^2/t=m^{O_{a,w,d}(h)}`$.

Use the [parent's full canonical normalization, split and bit charges](../bit-fixed-arity-names/clock.md). Let $N$ count the full instance including its readout circuit and wiring. Schedule $n$ as the least power of two above or equal to $`\max(c(N+1),n_0)`$ for the inherited normalization constant $c$ and one sufficiently late fixed onset $`n_0`$. Each print has exactly $`N_m=m+1+2m(2+3(\ell+1)+8)`$ bits. This includes the widened core with readout in every product, the unary header, both maps, arity, all ordered padded names and all truth slots. For an assumed bit clock $`T_0`$ the all-input time including the majority is bounded by

```math
O_{a,w,d,h}\left((N+1)^4+2^{3e/2}e^2+Q^{3/2}t^2+
 m^{2D_0+8}+J(m^8+N't^2+N_m+T_0(N_m))\right).
```

The two field preparation terms pay monic divisor trials through half degrees, enumerating all inner moduli. Scan **every** one of $`m^{2D_0}`$ outer catalog tuples, including rejections. The parent's $`O(m^8)`$ scans per tuple suffice with at most $`(T+1)T^3`$ catalog combinations, bounded at fixed parameters. Each menu has at most $`m^3`$ triples and all labels, masks, intersections and usability can be tested exhaustively. The same scan allowance per print plus $`O(N't^2)`$ for inner powers includes evaluating the record polynomial, replaying the menu, translating and generating all fields. All counters for the prints and majority have logarithmic length at fixed parameters. Nothing depends on a term, error set or advice at a particular length. For a fixed polynomial $`T_0`$ the degree cost of the list and all printing is linear in $h$, plus the cost exponent of that computation for calls.
