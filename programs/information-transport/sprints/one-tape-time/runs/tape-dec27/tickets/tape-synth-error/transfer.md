# One fixed interval defeats a probability transfer

**Source obligation, SYNTH candidate.** On the [three-block slice at the assigned revision](https://github.com/amcnamara/research-complexity/blob/a0a78e5dec2e25be18dbdce87ee37973d6456c65/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse/separation.md), fix any integer $c\ge1$. A uniform machine on one pausable one-way input and one initially blank two-way work tape has the following guarantees for actual binary length $N$.

* Every run finishes in $`O_c((N+1)\,\mathrm{polylog}(N+2))`$ steps with $`O_c(\log(N+2))`$ work cells and local coin tosses. This includes preparation. There is one answer on the permanent end marker.
* Every member is accepted on every run. Every fixed nonmember of positive length is accepted with probability at most $`N^{-c}`$. Format errors, including empty input, are rejected surely.
* Nevertheless, for every large valid length, fixed mask prefix, coin string and legal donor, there is another legal donor with the **same entire motion record**, including event times if requested. Replacing a **single predetermined interval** of the first donor by the corresponding bits of the second yields an accepted nonmember. The pairing can be an involution preserving the uniform donor law at every seed.

Thus even counting the interval for free and retaining uniform marginals leaves a missing step. One must lower-bound the mass of accepted false words under a distribution chosen independently of the coins. This comparison concerns false acceptance. The [deterministic motion theorem](../tape-reuse/motion.md) still charges $`\Omega(N^2)`$ additional work-head moves on all but a $`2^{-\Omega(N)}`$ fraction of the legal continuations after **each** indicated prefix. Its proof uses soundness of every accepting splice. A deterministic decider of this slice suffices for that proof, since the first zero and total length force three blocks.

## From the stream theorem to the tape

[Rudra and Uurtamo, arXiv:1004.4601v1, Sections 4–5, pp. 7–11](https://arxiv.org/pdf/1004.4601v1#page=7) give the relevant comparison. Their Theorem 6 evaluates a syndrome polynomial once, interchanging the sum over input positions with the sum over parity checks in equation (2). This gives one pass, perfect completeness, polynomially small soundness error and a space bound. Small space for an individual matrix entry alone supplies no fast evaluation of a whole column. [Corollary 7](https://arxiv.org/pdf/1004.4601v1#page=11) gives the general quadratic and constant-dual-multiplier near-linear Reed–Solomon time bounds up to logarithmic factors, stated for error $1/2$. The following translation uses the fast case, with its error recalculated. It also pays for the code parameters assumed known there.

### The exact binary input

Require $`1^m0`$ with $m\ge1$, followed by exactly three blocks of length $m$. Write $`N_0=4m+1`$ for the required length. For $m\lt4$ require $`x,\mathrm{rev}(x),x`$ exactly. Otherwise choose the largest $b\ge1$ with $`L=2b2^b\le m`$, and put $`Q=2^b,\ r=Q/2,\ t=rb=L/4`$. Let $`F_0=\mathbb F_Q`$ use the first monic irreducible of degree $b$ in increasing binary order of lower coefficients, constant bit least significant. Field indices are those integers in increasing order. Each value is written most significant bit first in the polynomial basis.

Write the received blocks as $`x=fu,\ \mathrm{rev}(Fv),\ y`$, with $`|u|=|v|=t`$. The required second block before reversal is

```math
\bigl(f\oplus(0^{m-L}P(u))\bigr)\,u,\qquad
uP(u)=(p(a))_{a\in F_0}\ \Vert\ (a p(a))_{a\in F_0}.
```

Here $p$ of degree below $r$ interpolates the first $r$ values specified by $u$. Require $y=x$. For any received data form the following list of checks over $F_0$, numbering entries from zero. Bits embed as zero and one.

1. Take the bits of $`x\oplus y`$ in **reverse** index order. This order of checks will help measure the error below.
2. Take $`u\oplus v`$, then the first $m-L$ bits of $`f\oplus F`$, each in forward logical order.
3. Split $`u\,\Vert\,(f\oplus F)_{[m-L,m-t)}`$ in half into arrays $V,Z$, each containing $Q$ consecutive field values. Append $`Z_a+aV_a`$ in index order.
4. Append $`\sum_{a\in F_0}a^j V_a`$ for $`0\le j\lt r`$, with zeroth power always one.

All entries vanish exactly on members of the right format. Indeed the moments vanish on evaluations of degree below $r$ by summing powers of degrees at most $Q-2$ over the whole field. The constant sum vanishes in characteristic two, and multiplying the points by a suitable nonzero scalar proves the remaining sums vanish. The first $r$ columns form an invertible Vandermonde matrix, so the kernel has dimension $Q-r=r$, exactly the evaluation space. The other checks restore the products, masking and copies. This uses the [published comparator's equations](../tape-reuse/separation.md#the-nondeterministic-control).

### A single evaluation

Let $`R=m+t+(m-L)+Q+r\lt N_0`$ be the number of checks and $S_i$ their values. Take an extension $K$ of $F_0$ of binary dimension $s=bd$ with $d$ the least power of two for which $`bd\ge(c+1)\lceil\log_2 N_0\rceil`$. Then $`s=O_c(\log N_0)`$ and $`d=O_c(1)`$ since $`m\lt4(b+1)2^b`$. Draw $\beta$ uniformly in $K$ using exactly $s$ fresh fair bits before the first data bit. Test

```math
S(\beta)=\sum_{i=0}^{R-1}S_i\beta^i=0.
```

Any fixed false data word gives a nonzero polynomial over $K$. Its acceptance probability is at most $`(R-1)/2^s\le N_0^{-c}`$ by the root bound. There is no field construction failure event. Invalid lengths never rely on this estimate.

Each bit contributes a known coefficient times that bit to one accumulator. Count physical positions from zero within each block. Map position $i$ of block two to $m-1-i$ **before** fitting the logical split and the field bit index. For logical position $i$ in $f$ or $F$ beyond the padding, the array bit offset is $`t+i-(m-L)`$. For position $i$ within $u$ it is $i$, while $v$ contributes only to its equality check. Both masked pieces add their basis vectors separately, since addition is binary XOR. An array offset $e$ represents basis element $`X^{b-1-(e\bmod b)}`$ in field column $`a=\lfloor e/b\rfloor\bmod Q`$, in $V$ if $`e\lt Qb`$ and in $Z$ otherwise. Thus no block needs to be stored, unmasked in memory or reread.

For each $V_a$ the point check has multiplier $a$. With $J=R-r$ the moment contribution per unit of $V_a$ is

```math
\beta^J G_r(a\beta),\qquad G_j(z)=\sum_{i=0}^{j-1}z^i.
```

This is exactly the favorable dual multiplier case since $`\prod_{a\in F_0}(X-a)=X^Q-X`$ has derivative one. The set includes zero. The cost for $G_r$ is logarithmic in $r$ field operations by doubling $`(z^j,G_j)\mapsto(z^{2j},(1+z^j)G_j)`$ starting at $`(z,1)`$, since $r$ is a power of two. In particular $G_r(0)=1$ and $G_r(1)=r\cdot1$. The zero exception printed below equation (2) on p. 10 would drop the constant term. Doubling uses the defining sum at both exceptions. All other weights are individual powers by squaring, with $`\beta^0=1`$ even at zero.

### Preparation, invalid inputs and the clock

Count the initial ones in binary. Reject an empty header or missing delimiter. Once $m$ is known, all counters have $`O(\log(m+2))`$ bits. Reject on any missing or extra data, draining to the marker on failure. Use finite control for the three small positive header lengths. No guess about actual length is needed.

For the prescribed base modulus, try at most $Q$ candidates in order. Test each by polynomial gcd against $`X^{2^j}-X`$ modulo the candidate for $`1\le j\le\lfloor b/2\rfloor`$. A reducible candidate has an irreducible factor of degree at most $b/2$, detected at that degree. An irreducible candidate passes by the finite-field factorization criterion. Degree one also works. Repeated squaring and gcd take polynomial time in $b$ per candidate. Since $Q\le m$, this cost is covered even if the stream ends immediately after the delimiter.

Theorem 4 of the paper permits deterministic characteristic-two preparation. Here is a direct realization for our power-of-two degree. In a field of binary dimension $h$ find a basis vector $a$ with absolute trace one. The trace polynomial $`\sum_{i=0}^{h-1}X^{2^i}`$ is binary linear as a function, takes values in the two-element field by squaring, and has degree below $2^h$, so cannot vanish on the entire basis. Adjoin a root of $`T^2+T+a`$. It has no root in the current field by taking trace. Double the basis and repeat until dimension $s$. This supplies an actual extension of the prescribed field, with deterministic basis order and no probabilistic setup.

Maintain the parameters, $\beta$, position, accumulator and arithmetic scratch space in a single delimited tape segment. The tower has constant depth for fixed $c$. Schoolbook polynomial arithmetic, division with remainder, trace and exponentiation use a constant number of linear-size registers in the bit length of the operands and polynomially many scans of those registers. In particular even addressing individual bits by full sweeps costs only polynomial time in $`\log(N+2)`$. The input pauses during each computation. Compute the coefficient independently of the data bit, XOR into the accumulator or leave it unchanged with identical head movements, clear scratch, and return to a fixed control and head position at the advance. Use a full scan for the final zero test. For fixed length and seed, advance times are independent of data. The seed uses only local choices during preparation. No transition needs to observe a clock. Reading the header, setup, all sweeps, stationary work, the marker test and the possible drain together satisfy the claimed time bound.

## A reversible pairing with one predetermined interval

Fix $`1^m0f`$, let $`n=2m+t`$ be the number of remaining bits and take $`h=\lceil n/1024\rceil`$. For large $m$, $`n\lt33t`$ and the [distance calculation](../tape-reuse/separation.md#an-explicit-code-and-its-distance) gives distance at least $`Qb/32=t/16\gt h`$ on legal suffixes. The legal suffixes are indexed by the $2^t$ equally likely choices of $u$. The last $t$ bits are an exact copy of $u$. The entire third block is uniform before fixing $f$. No independence between different blocks is asserted.

Use the [tile record](../tape-reuse/motion.md#one-record-for-the-run) starting at first entry to $u$. Choose one shift of a tile wide enough to contain the whole work segment, independent of the data. There are no crossings. Mark every $h$ advances. The last part $I$ consists of the last $`\ell=n-1023h`$ bits, with $`h-1024\lt\ell\le h`$ and $`\ell=\Theta(N)`$. This part lies inside the final copy of $u$. If $\ell=h$ there is also a mark at the marker. All of these choices are common to all seeds. The entry configuration can depend on the seed but, for each fixed seed, is common to all donors.

At each of at most 1024 marks, only the accumulator and possibly one paused symbol can depend on $u$. The state, head, tile outside the accumulator, cursor and time are fixed. Encode a marker by a constant at its known position. The vector of these variable entries is affine over the binary field in $u$ for each fixed $\beta$. Indeed interpolation is linear in $u$, multiplication by a known point is linear, and the running sum is linear in the received bits. The mask contributes constants. The same vector therefore fixes the entire record, including any added event times.

Restrict differences of $u$ to its last $\ell$ bits. The linear part of the vector has at most $`1024(s+1)\lt\ell`$ binary outputs eventually. For each seed choose any nonzero vector $`\Delta_\beta`$ in this restricted kernel, padded by zeros elsewhere in $u$. Then

```math
u\longmapsto u\oplus\Delta_\beta
```

is a fixed-point-free involution within each record. Given uniform $u$ independent of $\beta$, each donor separately remains uniform even conditioned on the seed. Splice the other donor only into $I$. The original first block and the changed third block disagree, so the splice is false. It is accepted with the **same seed and timing**. The configurations agree at the preceding mark, including the paused symbol, and the second donor supplies the remaining bits. This also follows by the single-tile instance of the splice argument. It works for every seed and every first donor.

For a fixed nonzero change $\Delta$ in $I$, index its bits from the end by $`0,\ldots,\ell-1`$. Only the third block changes. On any original legal donor the resulting syndrome polynomial is exactly

```math
D_\Delta(X)=\sum_{j=0}^{\ell-1}\Delta_j X^j .
```

Consequently every such **fixed** hybrid is accepted on at most $\ell-1$ of the $2^s$ seeds. The same bound on probability, $`(\ell-1)/2^s`$, holds after averaging any seed-independent distribution on these hybrids. Under the reversible coupling it is one. The gap persists when the first donor itself is fixed.

SOURCE's initial equal-record prediction at 07:03:43 UTC and its revised clock and interval budget at 07:07:35 UTC were recorded before this test. The initial inference fails here. The revised argument needs a quantitative lower bound on the allowed replacement patterns and a charge for choosing among masks. Even with one mask, passing to an independent replacement can cost almost the whole probability. This does not challenge a donor theorem supplying that separate density premise. The language here has exactly three blocks, with no claim about an unknown unbounded block count. No lower bound for general randomized machines or improvement to a circuit-threshold implication follows.
