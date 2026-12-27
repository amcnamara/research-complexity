# A bound through shift one

[Minimum and notation](quadratic.md) · [Checks](checks.md)

**Claim.** With the same $`X,B,N,n,b,s,d,t`$ as in the [small-shift proof](quadratic.md#decision-and-costs), for every sufficiently large $n$,

```math
\mathrm{rank}_+(H_X-\epsilon J)=O(Nb^2)
\qquad(0\lt\epsilon\le1).
```

The quadratic coefficient count was too large for separate charges at shift one. Here a single charged change can replace the coefficients incident to one variable in an entire group. The key is to test whether a directional derivative is close to an affine function. On rows, every direction passing this test gives reliable information about all the low-influence variables. A column can behave arbitrarily.

## The estimates

Put $`C=256`$ and partition the $n$ coordinates into $C$ nearly equal parts of maximum size $`h_0=\lceil n/C\rceil`$. Let $`L=\lfloor n/4\rfloor`$. For each direction $i$ and part $V$ choose an injective linear map $`E_{i,V}`$ from words on $`V\setminus\{i\}`$ to $L$ bits with distance at least $`L/4`$, each bit a nonzero linear functional. For existence, choose each functional uniformly and independently among nonzero ones. On a fixed nonzero difference its one probability is at least $`1/2`$. The probability of fewer than $`L/4`$ ones is at most $`\exp(-L/8)`$. Sum over at most $`2^{h_0}`$ differences. Fix these maps once. Each functional is a dot product with a vector $v$ supported in $`V\setminus\{i\}`$.

For any table $u$ write $`f_i(z)=\Delta_i u(z)`$. Let $`M=\lfloor 2^{-30}N/n\rfloor`$ and $`m=\lfloor M/(CL)\rfloor`$. Take the following XOR samples, with independent uniform $`z,w,r`$ in each original trial law.

1. For the **flag** of direction $i$, take $M$ trials of

```math
f_i(z)\oplus f_i(w)\oplus f_i(r)\oplus f_i(z+w+r).
```

Write $`p_i(u)`$ for the fraction of ones. Call direction $i$ active if $`p_i(u)\lt\tau_i`$, where $`1/64\le\tau_i\le1/32`$. Thresholds will depend only on the row block.

2. For the **linear bit** of direction $i$, take $M$ trials of $`f_i(z)\oplus f_i(w)\oplus f_i(z+w)`$. Estimate by majority.

3. For the **word** of direction $i$ on $V$, take $m$ trials of $`f_i(z)\oplus f_i(z+v)`$ for each of the $L$ functionals. Form a length $L$ string by majority at each position, with ties high as in step 2. Use the word whose image under $`E_{i,V}`$ is closest to that string, fixing ties in advance.

Use the [disjoint schedule](quadratic.md#disjoint-samples) with $`\eta=1/1024`$ for all three types together. Indeed $`8nM+6nM+4nCLm\le18nM`$ addresses suffice, so $`8\rho+64/N\le\eta/2`$ for large $n$. The four points of the flag trial are pairwise independent. Adding the directional partner to each doubles their number with collision probability covered by that rule. Mixed trials have four distinct corners since $`v\ne0,e_i`$. Thus every row has the guaranteed accuracy simultaneously, without any assumption on the rejecting columns.

**One mask.** Retain a direction's linear bit only when active, using zero otherwise. For a pair $`i\lt j`$ choose the estimated coefficient at $i$ for $j$ if $i$ is active. Otherwise use the estimate at $j$ for $i$ if $j$ is active. Use zero if both are inactive. Denote the resulting global quadratic by $`g(u)`$. No choice depends on a tree leaf or on the opposite input.

## Why the correction set stays small

For $`x=T\oplus P\oplus{\bf1}_E`$ write $P$ for its original quadratic including the linear part. Let $`I_j=\Pr[\Delta_jT(z)=1]`$ on uniform addresses. Call $j$ exceptional if $`I_j\gt 1/1024`$. Their number is $`O(b)`$ by the [path bound](quadratic.md#disjoint-samples). For any other $i$, the derivative of $x$ differs from $`\Delta_iP`$ on at most $`1/1024+2t/N`$ of the addresses. The affine function has zero flag trial. The union bound over four points plus the sampling error gives $`p_i(x)\lt 1/128`$. All such directions are active, with room to spare.

Now consider **any** active row direction. Here and below the derivative $`f_i`$ is that of $x$. For $`F=(-1)^{f_i}`$ and uniform Fourier coefficients $`\widehat F(a)=\mathbb E_z F(z)(-1)^{a\cdot z}`$, the original flag probability $p$ satisfies

```math
1-2p
=\mathbb E_{z,w,r}F(z)F(w)F(r)F(z+w+r)
=\sum_a\widehat F(a)^4
\le \max_a|\widehat F(a)|^2 .
```

Expanding and averaging the independent arguments leaves only four equal indices, and Parseval gives the inequality. This is the usual [second Gowers uniformity calculation](https://arxiv.org/pdf/math/0510264#page=12). Since $`p\le1/32+1/1024\lt1/24`$, an affine function agrees with $`f_i`$ except on a fraction at most $`(1-\sqrt{1-2p})/2\le p`$. It is unique at this distance. Its slope in coordinate $i$ is zero by invariance of $`f_i`$ under that flip.

The constant trial disagrees with this affine function's constant bit with probability at most $`3/24`$. Any mixed trial disagrees with the required dot product of its slope with probability at most $`2/24`$. Even after adding $`1/1024`$, each empirical error is below $`1/4`$. Thus on an active **row** the linear estimate is correct for this affine function and each string of $L$ majority decisions is exactly its slope's codeword in that part. Every individual majority has margin at least a quarter of its sample size. At a nonexceptional direction the affine function is $`\Delta_iP`$ itself.

An exceptional active direction poses a compatibility test. If its affine approximation differs from $`\Delta_iP`$ in slope at $j$, the derivative $`\Delta_i T`$ is within $`1/24+2t/N`$ of an affine function with slope one at $j$. Hence

```math
1-2(1/24+2t/N)
\le\Pr[\Delta_j\Delta_i T=1]\le 2I_j .
```

The upper bound uses the two translates of $`\Delta_jT`$. In particular $j$ must be exceptional too. A wrong coefficient at an active endpoint therefore cannot contaminate a pair with a nonexceptional endpoint. This also handles the case where the other endpoint is inactive.

It follows that $`P\oplus g(x)`$ has only linear bits and pairs supported on the exceptional set. For a bound $`k=O(b)`$ on its size, the entire list over all rows and thresholds costs at most

```math
F_*= \sum_{j=0}^k\binom nj 2^{j+\binom j2}=2^{O(b^2)}.
```

Use this list in the [normalized term](quadratic.md#factoring-the-full-rectangle). Its width stays $`2N+o(N)`$ by the same tree action count. In particular $`g(y)`$ plus any correction is one allowed mask, regardless of which estimates the column produced.

## Charging a change of estimate

For fixed thresholds let $D$ be the sum of the following disagreement indicators.

* One per flag.
* For every direction active on **both** sides, one for its linear bit and one per part for unequal estimated words. Each whole word costs at most one.

Let $`R_0=C(C+1)/2`$ count unordered pairs of parts including equal parts. Use

```math
q=R_0N,\qquad \gamma=q/t,\qquad
1+q/\gamma=t+1.
```

We work on any block where $`|p_i(x)-\tau_i|\ge\gamma/M`$ for every row and direction. This assumption applies only to the flags. Since $`\gamma/M=O(1/b)`$ and $`mL\ge M/(2C)`$ for large $n$, we have $`\gamma\le M/4`$ and $`\gamma\le mL/32`$ for all sufficiently large $n$. The absolute constants can be large.

### Vote slack

First remove from $H$ the distances between all raw trial words. The XOR trees and unmatched addresses cost at most $`6N`$ by disjointness. Recover the following slacks from the individual trial distances, using the [two threshold orientations](https://github.com/amcnamara/research-complexity/blob/ba9ede2a25a3908673d35983e00a8fe0a10d6563/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-shared/shared.md#pulling-back-the-subtraction).

* The flag words pay $`\gamma`$ times their decision disagreement with width at most $`6M+4`$ per direction. For a high row use cut $`M\tau_i`$, for a low row use $`M\tau_i-\gamma`$, calling high the inactive side.
* Partition the remaining votes for direction $i$ into the four flag rectangles. Where either side is inactive just factor raw disagreement. On the active-active rectangle the linear trial word pays $`\gamma`$ times the linear disagreement by the same calculation with threshold $`1/2`$ and row margin at least $`M/4`$.
* On the active-active rectangle for a word, write $A_x,A_y$ for the $L$ majority strings and $`d_w`$ for the disagreement of the two estimated words. Charge $`m/4`$ per majority disagreement at width $`L(6m+4)`$. The remaining matrix

```math
(m/4)h(A_x,A_y)-\gamma d_w
```

is nonnegative. If the estimated words differ, the row string is an exact codeword and the column string is at least $`L/8`$ away from it by the nearest choice and the triangle inequality. There is no proximity or margin hypothesis for that column string. The displayed remainder has at most $`2^{h_0}`$ row types, indexed by the active row's word, so it has a factor per type.

Zero-pad all restricted products. The total width for $`S=H-\gamma D`$ is

```math
O\!\left(N+nM+nCL(m+1)+nC2^{h_0}\right)=O(N).
```

### Mask slack

For each unordered pair of parts, collect its cross terms into a polynomial. On the diagonal take internal pairs and the part's linear terms. Call each such polynomial a piece. Write $G_e$ for the distance on **all** $N$ addresses between the two outputs of piece $e$. A piece depends on a set $U$ of at most $`2h_0`$ variables. All distances and agreements on this piece are therefore sums on $`2^{|U|}`$ addresses with multiplicity $`2^{n-|U|}`$.

We claim that $`ND-G_e`$ has width $`o(N)`$ per piece. First restrict $D$ to the flags on $U$, the jointly active words pointing from each part of the piece to the other, and on a diagonal the jointly active linear bits in that part. Denote this sum by $`D_e`$. The omitted indicators have total width $`O(nC2^{h_0})`$ by row types for a word and the two orientations for a bit, restricted to joint activity where relevant.

Partition rows and columns by their flag patterns on $U$, at most $`2^{4h_0}`$ rectangles.

1. If patterns differ, the number of flag disagreements in $`D_e`$ is fixed and positive on the rectangle. Use one to pay $`N-G_e`$ by the two agreement factors per local address, and use nonnegative products for the remaining indicators.
2. With equal patterns both sides use the same endpoint for every pair. Each jointly active word contributes a fixed subset of its coefficients, chosen by the patterns alone. Each active diagonal linear bit is another contribution. For a contribution with disagreement indicator $l$ and output distance $g$, the matrix $`Nl-g`$ is nonnegative and has at most $`2^{h_0}`$ row types, even if some entries of the word are unused. XOR the contributions using the local addresses. At most $`4|U|`$ contributions suffice. The sum of their output distances minus $G_e$ has width at most $`16|U|2^{|U|}`$ by the two-input XOR identity and the common multiplicity. With no contributions the distance is zero.

Thus the width after padding is $`O(nC2^{6h_0})=o(N)`$. In particular a changed flag need not be charged once per rerouted coefficient. Summing $`ND-G_e`$ over pieces, then combining their outputs by XOR on the full address set, pays

```math
qD-h(g(x),g(y))
```

at width at most $`4(R_0-1)N+o(N)`$. One more XOR with the input table on each side gives $`Q=H+qD-H'`$ at width at most $`4R_0N+o(N)`$. In [identity (2)](quadratic.md#factoring-the-full-rectangle) these costs give width $`O(N)`$ on this block at every shift through one.

## Choosing row blocks

Take an absolute constant $K$ with $`\gamma/M\le K/b`$ for large $n$. Use $`J_0=\lfloor b/(512K)\rfloor`$ equally spaced thresholds on $`[1/64,1/32]`$, including endpoints. Their spacing exceeds $`2K/b`$. Each direction forbids at most one grid value on a row. Every nonexceptional direction forbids none since $`p_i(x)\lt 1/128`$.

For at most $`k=O(b)`$ forbidden pairs of a direction and value, with distinct directions, an independent uniform threshold vector avoids all of them with probability at least $`(1-1/J_0)^k=\Omega(1)`$. There are at most $`(1+nJ_0)^k`$ patterns. A union bound gives a fixed family of $`O(k\log(1+nJ_0))=O(b^2)`$ vectors such that every row can use one. Assign each row to its first successful vector. Apply the block proof with **every column** using that same vector and stack by padding row factors with zeros.

This pays the stated uniform width. The smaller linear bound for the minimum uses the direct mixed faces instead. The argument imposes no matching restriction and no efficiency condition on the real factors. It does not bound the rank on the remaining accepted rows.
