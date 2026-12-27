# Colliding lists map to YES at depth exponent one

**LOCAL · local · candidate hand proof.** For positive integers $w$, put $`m=2^w`$, $`b=2w`$, $`N=bm`$ and let $D$ consist of the ordered lists of $m$ distinct $b$-bit words. All lists are inputs. A deterministic fixed-length map $F$ has a separate adaptive affine parity tree of worst-case depth at most $d$ per output. Each query can involve all $N$ input bits. Assume $`F(D)`$ and $`F(D^c)`$ are disjoint, and write
```math
K=|F(D^c)|,\qquad L=\text{number of output bits}.
```
We first allow any separating decoder, free of charge. We then require one table of length $`L=2^n=m^{1+o(1)}`$ accepted at the **exact** De Morgan size threshold $`n^2`$ precisely on $`D^c`$. Thus the small set of tables must contain every image of a colliding list. This reverses the [previous polarity](https://github.com/amcnamara/research-complexity/blob/8d2c5199d2bb239e643176c0c4353a743c1bcb76/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-length/encoding.md).

**Conclusion.** For the table problem the minimum depth has exponent one, and sublinear depth **is possible**. For sufficiently large $w$ the bounds are
```math
\left(\frac{c_*}{2}-o(1)\right)\frac{m}{w\log_2 w}
 \ \le\ d_{\min}\ \le\ O\left(\frac{m}{\sqrt{\log_2 w}}\right),
 \qquad c_*=0.76026\ldots .
```
The lower estimate holds along every schedule $`n=w+o(w)`$. The [nonuniform construction](support.md) works along every such schedule, including $`n=w`$. The upper and lower bounds leave a logarithmic gap. [Gate costs](gates.md) apply to computing the map. The proof gives no ordinary lower bound on a circuit deciding MCSP. See [checks and sources](checks.md) for replay, attribution and the extent of formal verification.

## Quantitative bounds for any decoder

Necessarily $`d\ge1`$. Put $`t=\lceil mw/d\rceil`$. Let $`\mu`$ be the sum of the Hamming weights of the $m$ lightest labels among all $`2^b`$ labels, counting each label once. Then
```math
\begin{aligned}
K+1 &\ \ge\ 2^{\lceil mw/(2d)\rceil},\\[0pt]
L &\ \ge\ \log_2|\mathop{\mathrm{im}}\nolimits F|\ \ge\ t,\\[0pt]
K &\ \ge\ \sum_{i=0}^{\lfloor(\mu-1)/d\rfloor}\binom ti .
\end{aligned}
```
The last inequality holds even on the projection to a suitable set of $t$ output positions. All three bounds allow each bit to have its own partition into affine cells of codimension at most $d$, on each of which it is constant. The number of cells does not enter. The proofs use no randomness in the map.

For comparison, for any $`g\ge1`$ with $`\lfloor m/g\rfloor\ge g+1`$, the [group flags](support.md) give
```math
L=\binom{g+1}{2},\qquad K=2^L-1,\qquad
d\le 2b\lceil m/g\rceil .
```
One can pad with constants. Without a restriction on $K$, near-linear length alone imposes no such depth exponent. For example, the identity with a free decoder uses depth one and length $N$. The threshold supplies a bound on $K$ by counting its witnesses.

## The isolated point and the collision image

Number the slots from zero. In slot $i$, allow all binary submasks of $i$ with leading zeros. The resulting coordinate cube has dimension $`R=mw/2`$ because each of $w$ index bits occurs in half the slots. In a distinct list, slot zero is forced to zero, then slot one to one, and so on. Every available value in slot $i$ other than $i$ is smaller and has already appeared. Thus there is a unique distinct list, and its output $y$ occurs exactly once on the cube.

The supervisor suggested the submask cube and linear separation. The odd-count proof below gives extra information about the fibers.

* **Linear separation.** Translate the output by $y$. At most $K$ nonzero differences remain. On a nonempty family of $k$ nonzero differences there is a binary linear form vanishing on strictly fewer than $`k/2`$ of them. Among the nonzero forms, the vanishing fraction on each difference is $`(2^{L-1}-1)/(2^L-1)`$. Keep the zero side. The new count plus one is at most $`(k+1)/2`$. Repeating isolates zero with at most $`\lfloor\log_2(K+1)\rfloor`$ forms. Multiply one plus each selected form on the translated output. On the cube this is the indicator of the isolated point.
* A bit has binary multilinear degree at most $d$. Indeed a cell indicator is a product of at most $d$ affine literals, and the bit is the sum over its disjoint one-cells. This is the [standard degree comparison](https://arxiv.org/pdf/1810.08668v2#page=2). Substituting the output bits in the isolating product gives degree at most $`d\lfloor\log_2(K+1)\rfloor`$. A point indicator on an $R$-cube has degree $R$. This proves the first bound.

**Odd multiplicities.** There is a direct counting proof that also locates many odd fibers. On any affine cube of dimension $R$ define $A$ to be the output values of odd multiplicity there. For any prescription of fewer than $`u=\lceil R/d\rceil`$ output bits, the number of inputs obeying the prescription is even. Each joint cell is empty or an affine space of positive dimension. The cells are disjoint even for adaptive paths. Reducing counts modulo two, the same prescription holds for an even number of elements of $A$.

If $A$ is nonempty it has at least $`2^u`$ elements. Induct on $u$, starting at zero. For $`u\ge1`$, the empty prescription forces even cardinality, so there are two different members. Split at a coordinate on which they differ. Both nonempty halves satisfy the condition at $`u-1`$ and each contributes at least $`2^{u-1}`$. [Odd.lean](Odd.lean) checks this deduction including the passage to odd fibers. On the isolated cube, $`y\in A`$ and every other element comes from a colliding list.

The dimension $`mw/2`$ is optimal among affine cubes with a unique distinct list, as shown in [the method comparison](degree.md). A larger bound on the collision image uses the full degree and the low-weight inputs together.

## Full degree and the low-weight ball

The binary degree of distinctness on **all** $N$ bits is exactly $mw$. Here is a direct calculation. Sum over all matchings on the slots, including the empty matching. For each matching multiply the equality indicators of its edges. A label occurring $a$ times contributes the number of matchings on $a$ vertices, which equals the number of involutions. This count is one at zero and one, and even thereafter. Indeed the counts start $`1,1,2,4`$ and satisfy $`I_a=I_{a-1}+(a-1)I_{a-2}`$. The sum over matchings therefore equals the distinctness indicator over the binary field.

An equality indicator is $`\prod_{j=1}^b(1+x_{ij}+x_{kj})`$ on slots $`i,k`$. A matching contributes degree at most $`b m/2=mw`$. For the reverse inequality choose $`m/2`$ different complementary pairs of masks in the $b$ bit positions. Assign their $m$ different masks to the slots. In the monomial selecting precisely the bits of each assigned mask, the total degree is $mw$. Only a perfect matching pairing complementary masks can contribute. There is exactly one such matching, and within its product the choice of terms is unique.

Vary just these $mw$ bits and set all others to zero. There are an odd number of distinct lists in the resulting cube because only the full monomial sums to one modulo two. Exact separation gives an output of odd multiplicity there. The odd-fiber proof thus also gives $`|\mathop{\mathrm{im}}\nolimits F|\ge 2^t`$.

A set of output positions is **shattered** if the full image realizes all binary patterns there. The monomials on shattered sets span every function on the image. To see this, a missing pattern on a set gives an identically zero pattern indicator on the image. Its expansion expresses the monomial on the set as a sum of monomials on proper subsets. Induct downwards in degree, starting from a polynomial for the decoder, which exists by point indicators. This is the [shattered-monomial spanning argument](https://arxiv.org/pdf/1511.08245#page=8).

If all shattered sets had size less than $t$, composition with $F$ would give degree less than $mw$. Thus there is a shattered set of size $t$, proving the second bound. Write $G$ for the projection onto these positions and $`r=\lfloor(\mu-1)/d\rfloor`$.

Suppose a multilinear polynomial of degree at most $r$ in these $t$ positions vanishes on $`G(D^c)`$. After composition it vanishes on every input of weight at most $`\mu-1`$, since any distinct list weighs at least $`\mu`$. Its degree after multilinearization is at most $`rd\lt\mu`$. A polynomial of degree at most $a$ vanishing on the radius-$a$ ball about zero vanishes everywhere. Evaluate at the indicator of each monomial support in increasing order to recover all its coefficients as zero. Since $G$ is onto, the original polynomial must vanish everywhere as well. The monomials through degree $r$ are therefore linearly independent on $`G(D^c)`$. This proves the binomial sum bound. [Ball.lean](Ball.lean) checks interpolation and the count given surjectivity, inclusion of the low-weight images and the degree bound on pullbacks.

For its asymptotics let $h$ be binary entropy and let $`p\in(0,1/2)`$ solve $`h(p)=1/2`$. Then $`\mu=(2p+o(1))mw`$. Indeed for any fixed sufficiently small $`\varepsilon\gt0`$, only $`o(m)`$ labels have weight below $`(p-\varepsilon)b`$, while more than $m$ labels lie at or below $`(p+\varepsilon)b`$, by $`\log_2\binom b{\lfloor xb\rfloor}=b h(x)+O(\log b)`$ for fixed $`0\lt x\lt1`$. Consequently when $`mw/d\to\infty`$ we have $`r/t\to2p\lt1/2`$ and
```math
\log_2 K\ \ge\ (c_*-o(1))\,mw/d,
\qquad c_*=h(2p).
```
For the threshold, the [description bound](support.md) gives $`\log_2 K\le(2+o(1))n^2\log_2 n`$. Substituting $`n=w+o(w)`$ proves the displayed depth lower bound. On any subsequence with bounded $`mw/d`$, the depth already exceeds the stated lower scale.
