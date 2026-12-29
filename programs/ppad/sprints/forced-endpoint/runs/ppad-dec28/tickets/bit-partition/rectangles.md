# Which rectangles survive merging endpoints?

Use the [same split and printed lengths](partition.md) throughout. The answer changes between the full domain and an individual product. One product has an exponential gap between endpoint labels and colours. On the full problem both require exponential signed mass in vertex length, with a lower bound on **each** colour using only promised cells.

## The support condition

A leaf is a rectangle of pairs of half-descriptions. A colour $b$ is legal on it if every promised cell it contains has answer $b$. A vertex label $a$ instead requires that $a$ be a genuine nonzero endpoint at every promised cell in the rectangle. Rectangles with no promised cells have no label constraint. Restricting a transcript to its promised cells need not leave a rectangle. It is the full transcript rectangle that has the product property.

For a quantitative comparison represent one on the promise as a finite pointwise sum of terms, each supported on a rectangle with one legal label of the chosen kind. The sum off promise is unrestricted. Compare two prices.

* $U$ counts signed unit rectangle indicators, repetitions charged.
* $R$ is the infimum of the sum of maximum absolute entries of real rank-one terms. Their nonzero supports are themselves rectangles. Every unit term is allowed, so $`R\le U`$.

The [review of a different communication relation](https://github.com/amcnamara/research-complexity/blob/0907c77504439d80291de3e4d25020154f0e0651/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-eleven/review.md#arbitrary-subrectangles-inside-a-label) inserts one local failure predicate $a$ throughout a rectangle before bounding its correlation, between (6) and (7). An indicator of the union may replace $a$ pointwise on that support. The earlier bound uses dependence on at most three logical positions and small residuals for one fixed predicate. Neither property is supplied for the union. Likewise a bit transcript supplies no common vertex name in the counting step (9). This locates the failed transfer. The reviewed relation and its conclusions under its own label rule are unchanged.

## Exact failure on a unary product

Use $`m=n+3`$ and vertices $`(c,t,z,r)`$ with $n$ bits in $z$. Alice has one row per $`(b,x)\in\{0,1\}\times\{0,1\}^n`$, and Bob has three columns. The maps are

```math
S_{b,x}=(b,1,x,r),\qquad P_*=(0,0,\mathbf0,0),\qquad
P_j=(jr,0,\mathbf0,r)\quad(j=0,1).
```

Each record is a constant or copy. Printing and local decoding take $`O(N)`$ bit work. In every column the only edge with $`r=0`$ is $`s\to u_{b,x}=(b,1,x,0)`$. The source conditions hold. Column $`\ast`$ has no further edge. Column $j$ has exactly one additional edge

```math
(j,0,\mathbf0,1)\longrightarrow(b,1,x,1).
```

These lists follow by substituting the successor into the predecessor, whose output fixes all the tail coordinates. Column $j=b$ therefore has **three** legal endpoints of colour $b$. Column $`j\ne b`$ is mixed.

For each $b$, all its rows times all three columns form a legal colour rectangle, including the free cells. Even restricted to column $`\ast`$, no single vertex works across two distinct rows. Sending $b$ suffices and one bit is necessary. In a public vertex-labelled tree the distinct forced answers in column $`\ast`$ require $`2^{n+1}`$ leaves and $`n+1`$ bits, attained by sending $(b,x)$ and using $`u_{b,x}`$.

The same column gives exact prices. Each vertex term touches at most one tested entry, each colour term at most $`2^n`$, and each entry must sum to one. The triangle inequality forces the corresponding total masses. Unit indicators for individual rows or for the two colour rectangles attain them.

```math
 R_{\rm vertex}=U_{\rm vertex}=2^{n+1},\qquad
 R_{\rm colour}=U_{\rm colour}=2.
```

This comparison does not charge an endpoint name to a leaf allowed to return only the bit. In particular the displayed gap is for public labels, even if Alice privately knows an endpoint.

## A lower bound on the full promise

Use two orientations indexed by a public constant $a$. For $a=0$ the disjoint cells will be red and for $a=1$ blue. For each orientation the rows and columns are constructed independently. No promise is needed on pairs crossing the two orientations.

For $K=1$ take the [cyclic product](partition.md). Replace the first output of $S$ by $`t_0\oplus a`$ and that of $P$ by $`a\land q_0`$ using the same chosen wire as its next output. In a fixed tail only the first coordinate condition changes, to $`c=a\land t_0`$. Thus the zero tail is unchanged and the optional all-ones tail is exactly $`S(s)=(a,\mathbf1,\mathbf0,\mathbf0)`$. Its successor has colour $`1-a`$. The predecessor of zero and of $`S(s)`$ is zero.

Changing only the first successor output would fail. For $`n=1`$, $`x=y=0`$ and $`a=1`$ it leaves edges $`0000\to1100`$ and $`0100\to0111`$ with both endpoint colours. The predecessor correction is essential.

For $`K\ge2`$ a more compact product takes $`m=n+2`$ with vertices $`(c,t,z)`$. Put

```math
\begin{aligned}
S_x(c,t,z)&=(t\oplus a,1,(x_i\land t\land\neg z_i)_i),\\[0pt]
h&=t\land(c\oplus a),\\[0pt]
P_y(c,t,z)&=(a\land h,h,(y_i\land z_i)_i).
\end{aligned}
```

The first two predecessor tables both name $(c,t)$. The formula for $h$ abbreviates their truth values, with no helper wire. In each orientation the complete wiring is public. In the last block just one printed entry per table varies, at $`(t,z_i)=(1,0)`$ for Alice and $`z_i=1`$ for Bob. Both encoding and local decoding again cost $`O(N)`$ bit work.

Here $`S_x(s)=(a,1,\mathbf0)`$, a nonzero vertex, and the predecessor sends both it and $s$ to $s$. A tail satisfies

```math
 c=a\land t,\qquad z_i=y_i\land x_i\land t\land\neg z_i .
```

For $`t=0`$ this gives only $s$. For $`t=1`$ an overlap requires $`z_i=\neg z_i`$, which is impossible. Without overlap the unique solution is $`S_x(s)`$, whose successor is $`(1-a,1,x)`$. This proves the complete graph claim in both orientations. Thus the exact interactive cost on each compact product is $`n+1=m-1`$ by the same crossed-pair test and shared reply.

Set $`d=\lfloor(m-1)/3\rfloor`$ for $K=1$, with zero padding as needed, and $`d=m-2`$ for $`K\ge2`$. Assume $`d\ge1`$. For each orientation use just its $`2^d`$ disjoint pairs $`(x,\neg x)`$. Any colour term hits at most one tested pair in that orientation because two distinct ones have a promised cross of the opposite colour. It cannot hit the other orientation's test set at all if it hits the first. A nonzero signed term on each tested entry must respect the forced colour there. Summing the absolute entry bounds costs at least $`2^d`$ per colour. The argument allows arbitrary refinements, negative coefficients and arbitrary values off promise. It even works if the maximum absolute entry is charged only on promised inputs.

## Matching exponential order and the first missing transfer

An explicit upper bound works at every locality. For each public nonzero vertex $v$, split into transcripts by Alice's $`S(v)`$, Bob's $`P(v)`$, and the two bits for $`S(P(v))=v`$ and $`P(S(v))=v`$. Each report uses $`2m+2`$ bits. A fixed transcript is a rectangle. Give an incoming-only transcript weight $+1$ and an outgoing-only one $-1$. Drop all others. Every kept term has the single valid endpoint $v$. At most two transcripts per ordered pair of transmitted vertices survive. Summing over $v$ gives one because the total incoming minus outgoing degree is zero and the omitted source contributes $-1$. The same identity shows that either colour separately represents its indicator on promise. The expansion is a signed sum, with no claim that a protocol can select a term at that report cost.

```math
 2^{d+1}\le R_{\rm colour}\le U_{\rm colour}\le U_{\rm vertex}
 \le (2^m-1)2^{2m+1}.
```

Also $`R_{\rm colour}\le R_{\rm vertex}\le U_{\rm vertex}`$. Thus the logs of all four full-domain prices are $`\Theta(m)`$. The vertex transcript accounting parallels [Göös, Kamath, Robere and Sokolov, ITCS 2019, Remark 9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=12). Here the source is proper by hypothesis and isolates get zero.

For the ordinary rank test there is an even shorter ceiling on the minimum rank over field-valued completions. Sum the outer products $`[S(u)=v][P(v)=u]`$ over ordered opposite-colour pairs, with sign positive into red and negative out of red. This gives a completion of rank at most $`2^{2m-1}`$ by edge cancellation. Malformed halves can first be mapped locally to default tables. Its values need not be Boolean off promise over the reals. Over the binary field this is a Boolean completion. A crossing rectangle alone need not certify a colour, so this rank estimate is separate from the supported mass estimates.

A public communication tree of depth $c$ gives $`U_{\rm colour}\le2^c`$ by its leaves. The reverse conversion is absent. Moreover sending a complete half and one answer bit always costs at most $`N/2+1`$ bits with free local processing. Even an ordinary polynomial-time separator could inspect both halves in full. To contradict it here one would need an implication giving communication below the proved bound, for example $`o(m)`$ on the hard products for **every** such separator. The disjointness products themselves admit a direct linear scan of the relevant records and still require linear communication in $m$. This rules out treating that communication cost alone as a time obstruction.
