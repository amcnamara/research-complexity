# How much can a count say about the cost of a reply?

SYNTH · Structural candidate for ONLINE · All logs binary

For the actual catalogue, a count gives an upper bound with leading exponent **one quarter**. Even the exact size, both smaller catalogues, the diagonal, the selector test and the number of accepted completions at every prefix of half length leave that exponent possible. This is a limitation on inference. The actual factorization norm remains open.

## Statement and scope

Write $`M=2^m`$, $`s=m^2`$ or $`s=\lfloor M^\nu\rfloor`$ for fixed $`0\lt\nu\lt1`$, and $`L=s\log s`$. Use increasing binary order, binary AND and OR and unary NOT at one gate each, with inputs, constants, fan-out and output wire free. Write $`Y_k(u)`$ for all tables on $k$ bits of cost at most $u$ and $`c(f)`$ for minimum cost at the indicated arity. Set $`a=|Y_m(s)|`$. Split the positions on the leading address bit $t$, giving two complete words $`f,g`$ on $`z\in\{0,1\}^{m-1}`$. Let $`A(f,g)`$ indicate membership of their concatenation. A **coordinate split** uses either side of any one address bit, with the same conventions on the remaining bits.

For a real matrix $B$, write $`\gamma_2(B)`$ for the infimum of $`\max_x\|u_x\|_2\max_y\|v_y\|_2`$ over $`B_{xy}=\langle u_x,v_y\rangle`$. The two prices are those of $B$ and $`J-B`$, with $J$ all ones on the entire split, including impossible halves. All assertions below hold for sufficiently large $m$.

* **Actual.** On every partition of the positions both prices are at most $`1+2a^{1/4}\le 2^{L/4+O(s)}`$. On each coordinate split both halves of a YES belong to $`Y_{m-1}(s)`$. Unequal halves each cost at most $`s-1`$. All pairs with $`c(f)+c(g)+4\le s`$ are YES. The diagonal is exactly $`f=g\in Y_{m-1}(s)`$.
* **Adversary preserving actual margins.** There is a different catalogue $`A_*`$ satisfying those restriction, selector and duplication tests **simultaneously on all coordinate splits**. It has size $a$. On the leading split it preserves every actual row and column sum, even broken down by the opposite minimum cost. It changes at most $`2^{-\Omega(s\sqrt{\log s})}a`$ entries. Both prices on that split are at least $`2^{L/4-O(s\sqrt{\log s})}`$.
* **Matched comparison on the leading split.** There are also two catalogues $`B_0,B_1`$ satisfying all the leading-split tests with the exact size $a$, the true number of YES pairs at each pair of costs, and identical row and column sums **to each other**. Both prices of $`B_0`$ are polynomial in $M$. Both prices of $`B_1`$ have the same lower bound as for $`A_*`$. We make no assumption on the other splits of this pair or claim that their individual margins equal the actual ones.

One may specify any extra set of at most $`M^b`$ entries per **row** on the leading split, for any fixed $`b\ge0`$. All three examples agree with the truth there, even on specified NO entries. One can thus preserve every complementary pair, along with any polynomial list of additional tests per half. The examples need only exist. They are arbitrary Boolean predicates, with no assertion of circuit realizability.

## Genuine upper bounds

Fixing an address bit and propagating constants gives the restrictions. When the halves differ the bit is essential, so in a pruned nontrivial circuit at least one incident gate disappears on either fixing. An output wire alone gives cost zero on restriction. Ignoring a bit gives duplication. A selector costs at most four gates, including the negation. Hence the two projections are exactly the smaller catalogue. These arguments apply after permuting the inputs too.

The [tree count used in SCALE](../tape-scale-stream/cut.md#model) gives

```math
\log |Y_k(u)|\le\min\{2^k,(u+1)\log(k+u+2)+O(u+1)\}. \qquad (1)
```

Indeed, prune to the output cone. Choosing a parent pin for each nonroot gate gives an ordered tree with two slots per node. At size $v$ the slots and types cost at most $`12^v`$ choices and at most $`v+1`$ loose pins can refer to gates, inputs or constants. Sum through $u$ including outputs without gates. In particular $`\log a\le L+O(s)`$, and $`\log|Y_{m-1}(\lfloor s/2\rfloor)|\le L/2+O(s)`$.

A matrix with $a$ ones has at most $`\sqrt a`$ rows of degree greater than $`\sqrt a`$. On this part use unit row vectors and column incidence. On the remaining rows use row incidence and unit columns. Each piece costs at most $`a^{1/4}`$. The triangle inequality follows by balancing the two maximum norms in each factorization and using orthogonal direct sums. Since $`\gamma_2(J)=1`$, the two prices differ by at most one. This specializes [Tomon v2, Claim 2.1](https://arxiv.org/pdf/2502.18429v2#page=7), since degeneracy is at most $`\sqrt a`$. A diagonal alone has price at most one by unit vectors, regardless of rank.

## Packing data with balanced restrictions

We need genuine YES pairs whose inclusion the elementary tests leave undetermined. The following explicit packing uses a shared function of the address, with independent data on the two sides. Set

```math
\ell=\log s,\quad T=\lfloor s/\sqrt\ell\rfloor,\quad
U=\lfloor(s-T-8)/2\rfloor .
```

For either gate budget $`V=T,U`$, use $`v=V-20m`$, $`h=\log v`$ and take

```math
R=2^{\lfloor h-3\log h\rfloor},\quad
G=\lfloor v/R\rfloor-16\lceil h\rceil,\quad
d=2\lfloor(h-9\log h)/2\rfloor .
```

These are positive eventually. Use $`\log R`$ row bits and $`\lceil\log(Gd)\rceil`$ column bits. Select $`Gd`$ column strings in complementary pairs, and partition them into $G$ groups of $d$. On this grid all $`RGd`$ bits are arbitrary and the rest are zero. There are $`\log s+O(\log\log s)`$ input bits, and

```math
RGd=V\log s-O(s\log\log s).
```

In fact $`R=\Theta(v/h^3)`$, $`G=\Theta(h^3)`$, $`RG=v-O(v/h^2)`$ and $`h=\ell-O(\log\ell)`$. The $`20m`$ reserve fits within the stated loss in both regimes.

Compute all row and selected column tests by conjunctions of literals, at most $`2(h+O(\log h))(R+Gd)`$ gates. Prepare every subset indicator in each group by ORs, at most $`Gd2^d=O(v/h^5)`$ gates. Per row OR the $G$ chosen indicators and mask by the row. Then OR over rows. This costs at most $`RG+R`$ further gates. The savings $`16\lceil h\rceil R`$ cover all overhead for large $h$, so the total is at most $v$. Keeping only half the rows in the last stage costs at most $`v/2+o(v)`$ overall.

Let $W$ be the number of arbitrary bits for budget $T$ and $P$ that for budget $U$. Thus

```math
W=s\sqrt\ell+O(s\log\ell),\qquad
P=(L-s\sqrt\ell)/2+O(s\log\ell). \qquad (2)
```

Use three fixed spare coordinates of $z$ outside all grids below. This is possible since $`m-\log s`$ dominates $`\log\log s`$. Different grids may reuse coordinates.

1. **Shared function.** If the smaller grid uses $k$ inputs, choose $`k+1`$ distinct nonspare coordinates. Supply its $k$ bits by XOR of the first $k$ with the last one individually. This map stays onto after fixing any single coordinate of $z$. Write $`w(z)`$ for the result of the grid with its $W$ chosen bits. XOR costs four gates by $`(a\lor b)\land\neg(a\land b)`$, so the function costs at most $T$.
2. **Private functions.** Use the larger grid twice with disjoint sets of **column** coordinates. This is possible as each column set has size $`O(\log\log s)`$ and the row choices for either grid can reuse the other grid's columns. For each grid, mask the output to zero unless every coordinate outside that grid equals its first row bit. These equalities and the mask use fewer than $`20m`$ gates. Each grid now has one physical address per data bit. Write $`p(z),q(z)`$ for the two independent choices of $P$ bits each. They cost at most $U$ apiece. Every physical coordinate bisects each data set exactly by the row labels, paired columns or equality mask. Fixing any noncolumn coordinate of a grid allows half its rows to be omitted, for cost $`U/2+o(s)`$. For an outside coordinate this uses its equality to the first row bit on the support.

After **any** fixing of one coordinate of $z$, setting two remaining spare coordinates oppositely makes both private functions zero while still realizing every shared input. Consequently $`w\oplus p`$ reveals the whole shared table and all its private bits on the available addresses, even after that fixing. The same holds for $`w\oplus q`$. This observation is about recovery from truth tables and costs no gates in the constructed circuits.

## Where the exact slack comes from

For each choice of shared data $w$, take the $`2^P`$ rows $`f_{w,p}=w\oplus p`$ and $`2^P`$ columns $`g_{w,q}=w\oplus q`$. Recovery gives distinct row labels across all $`(w,p)`$, and likewise distinct columns across $`(w,q)`$. For the same $w$ the entire rectangle is YES. Use one selector on $t$ between $p$ and $q$, then XOR with $w$, costing at most $`T+2U+8\le s`$. In particular

```math
a\ge 2^{W+2P}. \qquad (3)
```

For different shared data the word still passes every smaller-catalogue restriction test. Fixing $t$ costs at most $`T+U+4\lt s`$ on either half. Fixing any other bit saves half of one private computation because the column sets are disjoint. Even with two separate shared functions, two XORs and a selector this costs at most $`2T+3U/2+o(s)\lt s`$.

For a uniformly chosen triple with common shared data $`(w,p,q)`$ call the entry bad if **some** one-coordinate split has a half of cost at most $`s/2`$ or has identical halves. Each fixed half carries $`W+P`$ independent visible bits, by recovery and bisection. Its distribution is uniform on $`2^{W+P}`$ words since the remaining $P$ private bits have no effect there. Conditional on that half the other half has $`2^P`$ equally likely possibilities. This includes the split on $t$. Thus the bad fraction is at most

```math
2m\left(2^{L/2+O(s)-W-P}+2^{-P}\right)
=2^{-\Omega(s\sqrt\ell)} . \qquad (4)
```

Every good entry is a genuine YES beyond all the specified selector and diagonal obligations. This proves exponential slack directly, without subtracting two estimates of comparable leading order.

Merge the extra tests and the full diagonal into a protected set $E$ of at most $`d_E=1+M^b`$ entries per row. We next choose equal-cost subrectangles so that the switches will preserve cost counts.

* For each $w$ choose a most frequent row cost and a most frequent column cost. Both are at most $s$. Keep $`D=2^{\lfloor P-\log(s+1)\rfloor}`$ rows and $D$ columns of those costs for each $w$. By pigeonhole retain $`K\ge 2^W/(s+1)^2`$ choices of $w$ with the **same ordered pair** of selected costs $`(i,j)`$.
* Among the $`KD^2`$ entries with matching shared data the bad fraction stays $`o(1)`$ by (4), since we lost at most a polynomial factor in $s$. In particular $`i,j\gt s/2`$. The protected fraction is at most $`d_E/D=o(1)`$.
* Over ordered **distinct** choices of shared data the fraction of actual YES entries is at most

```math
\frac{a}{K(K-1)D^2}\le 2^{-s\sqrt\ell+O(s\log\ell)}=o(1). \qquad (5)
```

Here the numerator counts distinct full words, and (1) and (2) apply. Protected positions again have fraction at most $`d_E/D`$.

By averaging choose two distinct shared data strings labelled $0,1$ so that in the corresponding $`2D`$ by $`2D`$ square the following total is $`o(D^2)`$. Count the bad positions in its two diagonal blocks, the actual ones in its two off-diagonal blocks, and every protected position in the square. The diagonal blocks are all ones. This step does not assume that either off-diagonal block vanishes.

## Matching the exact count at low price

Partition the entire row set by minimum cost through $s$ and one overflow class. Refine it by separating the two selected row groups. Do the same on columns. In every resulting rectangular cell keep the truth on $E$ and keep the exact total number of ones. To supply the remaining ones take the first required number of unprotected pairs in row-major order. Call the resulting matrix $`B_0`$. Empty and full cells stay unchanged, so all leading-split selector and restriction tests hold. A pair with one cost exactly $s$ can only be accepted on the protected diagonal. The unprotected count in such a cell is zero. Hence this stronger restriction holds too.

Within each cell the fill is the restriction of an initial segment to the unprotected positions. An initial segment is a sum of at most two disjoint rectangles. Across all cells the correction supported on $E$ has entries in $`\{-1,0,1\}`$ and costs at most $`\sqrt{d_E}`$ by row vectors against unit columns. Consequently

```math
\gamma_2(B_0)\le 2(s+4)^2+\sqrt{d_E} .
```

The selected diagonal blocks are still full, and the selected off-diagonal blocks of $`B_0`$ have only $`o(D^2)`$ ones by the preserved totals. The exact full count $a$ and the numbers in **every** cost cell hold without rounding errors.

## A switch preserving each margin

Index each group separately by $`1,\ldots,D`$. Pair rows with the same index across groups, and likewise columns. A tile $`(r,c)`$ consists of the four entries of a paired row and paired column. Call it eligible if both diagonals are good, all four positions avoid $E$, and both off-diagonals vanish in **both** matrices $`A,B_0`$. At most $`e=o(D^2)`$ tiles fail. Each eligible tile is the two by two identity in both matrices.

Take a Sylvester sign matrix $H$ of order $D$, starting at $`[1]`$ and iterating $`H\mapsto\left(\begin{smallmatrix}H&H\\ H&-H\end{smallmatrix}\right)`$, so $`HH^\top=DI`$. In **each** starting matrix switch every eligible tile with $`H_{rc}=-1`$ from identity to the exchange matrix. Denote the results from $A$ and $`B_0`$ by $`A_*`$ and $`B_1`$ respectively. All switches are disjoint. Each preserves both row sums and both column sums, within the same cost pair $`(i,j)`$. This proves the stated margin guarantees. At most $`4D^2/a\le 4\cdot 2^{-W}`$ of the count could be affected by editing this square, by (3).

For $`A_*`$ each deletion was good, so no coordinate loses a required selector or duplicate. Each insertion passes every restriction by the two-function construction. A newly added duplicate on any coordinate would already have belonged to $A$ by its restricted cost, contradicting eligibility. For $`B_1`$ the leading-split claims follow since $`i,j\gt s/2`$, the diagonal is protected and the separate halves cost strictly less than $s$. In both examples changes occur only at unprotected positions.

## Testing the two replies

Write $`S=\left(\begin{smallmatrix}H&-H\\-H&H\end{smallmatrix}\right)`$. On any eligible tile the switched matrix agrees with $`(J+S)/2`$. Its pairing with $S$ on that tile is $2$, and the pairing on an ineligible tile is at least $`-2`$. Since the entries of $S$ sum to zero, for **either** reply $C$ restricted to this square we have

```math
2D^2-4e\le |\langle S,C\rangle|
\le 4D^{3/2}\gamma_2(C). \qquad (6)
```

For the upper inequality write $`C=XY^\top`$ with rows the factor vectors. The operator norm of $S$ is $`2\sqrt D`$ by orthogonality of $H$ and the two by two sign factor. Thus the pairing is at most $`2\sqrt D\|X\|_F\|Y\|_F`$ by Cauchy–Schwarz, giving (6) by taking the infimum. Restricting rows and columns can only reduce price. The full prices are at least $`(1/2-o(1))\sqrt D`$, as claimed by (2). A rule using only the tested information therefore cannot certify polynomial price even on the first split. The argument leaves the structure of true joint circuits beyond those tests as the missing input.
