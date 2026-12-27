# Splitting the table saves one more logarithm

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate hand proof for the total stream in [sb-random-cover](../sb-random-cover/comparison.md#every-split-of-a-total-bit-stream). The assignment suggested a count at interval boundaries and a partition into radius-one stars. Encoding the complete action of each interval gives a single prediction problem for every order.

## Model and answer

Let $`h=2^n`$ and $`N=h+2n`$. The inputs are two $n$-bit strings $`x,i`$ and a binary table $V$ indexed by all $n$-bit strings. Every input is legal. The required output is

```math
F(x,V,i)=[x=i]\,V_i.
```

For each length and public seed choose a permutation of the $N$ individual bits before seeing any of them. Read exactly one bit per layer, each bit once. Layer, order and public coins are free. The layer transitions may depend on all three. Charge the peak bits $s$ of retained state including control, so each layer has at most $`2^s`$ states. Require success at least $`2/3`$ on every input chosen before the coins. A fixed order still permits randomized transitions.

A **table interval** is a maximal consecutive run of table reads. Its count $J$ lies between one and $`2n+1`$. For any $`1\le K\le2n+1`$, the following two optima agree up to an absolute additive constant.

* Choose a single order with $`J\le K`$.
* Allow public mixtures of orders with just $`\mathbb E J\le K`$.

Both have optimal cost

```math
s=n-\log_2 n-\log_2 K+O(1).
\qquad (1)
```

The bounds are uniform in $K$. In particular the original order $`x,V,i`$ costs $`n-\log_2 n+O(1)`$, and the best permutation and the best public mixture both cost

```math
n-2\log_2 n+O(1)
=\log_2 N-2\log_2\log_2 N+O(1).
```

The gap from the original order's separate one-bit protocols therefore remains logarithmic in input length. The comparison uses the original cuts for that benchmark. It assumes no cheap protocols at the new cuts.

## One report for all diagonal queries

Choose a uniform index $i$, set $`x=i`$ and independently choose a uniform table. This single law is fixed before the seed. On the diagonal the answer is $`V_i`$.

Fix the seed. Pad each state space to a common set $S$ of size $`W=2^s`$. Include the answer as a final state, increasing $s$ to one if necessary. For each of the $J$ intervals store its entire map from entering states to exit states on the given table. The map depends on the table and seed alone. Define unused transitions arbitrarily. The resulting report $`B(V)`$ has at most

```math
M=W^{JW}
\qquad (2)
```

possible values. Given this report and $i$, a decoder $D$ runs all address transitions using the bits of $i$ for **both** addresses. It applies the saved map in place of each table interval. Induction over the intervals gives exactly the machine's output. The decoder needs no table bits outside the report. In particular it can deal with an entering state that depends on all earlier intervals.

Here is the one-row bias count for this report. Put

```math
g_i=\mathbb E_V\big[2[D(B(V),i)=V_i]-1\big],
\qquad U=\sum_i g_i^2 .
```

For a fixed possible report $w$, the signs $`\sigma_i(w,V)=2[D(w,i)=V_i]-1`$ are independent fair signs. Therefore

```math
\mathbb E_V\exp\left(\sum_i g_i\sigma_i(w,V)\right)
=\prod_i\cosh g_i\le e^{U/2}.
```

The last inequality follows by comparing power series. The actual report may be chosen from the whole table. Its mean exponent is $U$. Jensen's inequality followed by summing the nonnegative exponentials over all possible reports gives $`e^U\le M e^{U/2}`$. Thus

```math
U\le 2\ln M=2JW\ln W.
\qquad (3)
```

For each fixed seed, $`6g_i-1\le9g_i^2`$ by squaring $`3g_i-1`$. Summing and using (3) yields

```math
6\sum_i g_i-h\le18JW\ln W.
```

Now average over seeds. The pointwise guarantee implies $`\mathbb E\sum_i g_i\ge h/3`$. This proves

```math
2^n\le18(\ln 2)\,s\,2^s\,\mathbb E J .
\qquad (4)
```

There is no need to select a long interval and then choose a hard input for that seed. For $`s\le n`$, take binary logs and use $`\log_2 s\le\log_2 n`$. Larger $s$ already satisfies the lower bound in (1).

## A single order attaining the bound

Take $`n\ge8`$. The finitely many smaller lengths can use direct storage. Choose

```math
\ell=\lfloor\log_2 n\rfloor-1,\quad b=2^\ell,\quad
r=\lfloor\log_2\min(K,b)\rfloor,\quad
a=2^r,\quad k=a-1,\quad m=n-\ell-r.
\qquad (5)
```

Split an address into a head of $k$ bits, a middle string $u$ of $`n-k-\ell`$ bits and an offset of $\ell$ bits. Each head and middle string specifies a block of $b$ table cells in offset order. We have $`k\lt b\le n/2\le m`$, since $`2\ell\le2^\ell`$ for $`\ell\ge2`$. Both a raw head and an entire block fit separately in the $m$ data bits.

### Name a block by a center, a middle string and a turn

Number the head coordinates by the nonzero $r$-bit vectors, equivalently the integers $`1,\ldots,k`$. The syndrome of a head is the bitwise XOR of the labels of its one positions. A center has syndrome zero. For $`j\ne0`$ write $`e_j`$ for the unit head at label $j$, and let $`e_0=0`$.

If a head $y$ has syndrome $j$, then $`c=y\oplus e_j`$ is a center. Conversely the syndrome of $`c\oplus e_j`$ is $j$, so this representation is unique. The centers use exactly $`k-r`$ bits. Store all but the coordinates labelled by powers of two. The omitted coordinates are uniquely forced by the zero syndrome. This is the binary Hamming partition. At $`r=0`$ use the empty head and the sole turn zero.

For each $`j=1,\ldots,k`$ in order, followed by $`j=0`$, make a table interval listing all blocks

```math
(c\oplus e_j,u)
```

in lexicographic order of the stored center bits and $u$. Each interval has $`2^m`$ blocks, since $`(k-r)+(n-k-\ell)=m`$. The intervals visit all $`a\,2^m b=2^n`$ table cells exactly once. The layer identifies the turn, the current block name and the offset.

### Run the order with one data register

1. Read the head of $x$ into the register. At the transition consuming its last bit replace the head by the stored bits of its center. Read the middle of $x$ and append it. The register now contains the $m$-bit block name. Read the offset of $x$ for the equality test alone.
2. Before each nonzero interval $j$, read head bit $`i_j`$. While waiting, compare it with $`c_j`$, reconstructed from the stored center. A discrepancy activates this interval. A match leaves the machine waiting through the whole interval. When $k$ is positive, read the first middle bit of $i$ just before turn zero, solely for equality. This separates the last two intervals. A middle bit exists since $`n-k-\ell\ge n/2-\ell+1\ge1`$. If still waiting at the start of interval zero, activate it unconditionally.
3. While active, keep the name until the first cell of the named block. Compare the name with the layer's block number **before** consuming that cell. On this transition replace the name by the first payload bit. Fill the register with the rest of that block and retain it thereafter. Ignore later table bits and use any further head reads only for equality. For the zero interval the activation test and the first cell test can be made in the same transition.
4. Read the remaining middle bits of $i$ for equality alone, then its offset most significant bit first. Each offset bit selects the corresponding half of the remaining block. Return the surviving bit if equality passes and zero otherwise.

The four modes are waiting, active, filling and saved. The layer supplies the within-block position when filling and the remaining width during halving. No turn index, copy of the name or counter is retained. Even off the diagonal a discrepancy activates at most one interval, and the fallback ensures a block is saved.

For equality use independent public two-bit vectors, one per address position. Maintain their two-bit XOR over all one bits read in either address, reusing the same vector for both copies. Accept equality when this sum is zero. This update occurs on every address read regardless of mode.

If $`x=i`$, either the head differs from its center in exactly one position $j$ and activates precisely there, or it equals its center and uses turn zero. The block name stays available until its first cell. The chosen offset is correct and equality always passes. If $`x\ne i`$, a differing position contributes an independent uniform vector, so the chance of an erroneous one is at most $`1/4`$.

The order is data independent and uses $a$ intervals. At most $`m+4`$ bits are retained. Since $`b\gt n/4`$ and $`a\gt\min(K,b)/2`$, we have $`\ell=\log_2 n+O(1)`$ and $`r=\log_2 K+O(1)`$ throughout the stated range. This proves (1). At $`K=1`$ the head is empty and the order is exactly $`x,V,i`$.
