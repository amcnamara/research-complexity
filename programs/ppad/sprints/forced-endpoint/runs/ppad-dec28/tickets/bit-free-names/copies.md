# How few errors would suffice for worst-case nonuniform circuits?

Let $B_m$ count all promised [locality-three prints](count.md) at dimension $m$. Write $C_n$ for the exact full-promise circuit cost at dimension $n$. Consider any circuit of size $s$ at dimension $m$ whose ordinary answer is wrong on a fraction $e_m$ of the promised prints. For $`1\le n\le m/2`$ and large $m$, **either $C_n\le s$ or**

```math
e_m\ \ge\ 2^{-\gamma m-6n\log_2 m-O(n+\log m)}. \qquad (6)
```

The hidden constant is absolute. The claim also applies when a circuit must be correct outside any prescribed deletion, taking the deletion fraction in place of $e_m$.

* An error fraction at most $`2^{-\epsilon N}`$ for fixed $`\epsilon\gt0`$ preserves a full problem of linear vertex dimension. This includes the scale of the [linear robust union](count.md).
* Even $`e_m\le 2^{-\gamma m-m^\epsilon}`$ for any fixed $`0\lt\epsilon\lt1`$ suffices at $`n=\lfloor m^\epsilon/(12\log_2 m)\rfloor`$. If a family of polynomial size meets this estimate at every sufficiently large $m$, there are polynomial-size exact nonuniform circuits on the full promise. For each desired smaller dimension one may choose polynomially larger $m$ with the displayed $n$ at least that dimension, or use (6) directly there.
* The first truth entry already achieves $`2^{-\gamma m+o(m)}`$ error by [the preceding count](../bit-dense-control/evidence.md) at `c0a9c8eb85f81d324927fd94c2f9cb32b14ff05e`. Thus the **leading exponent** agrees. We do not settle the subleading loss needed for an arbitrary circuit, or obtain a lower bound on $C_n$.

These implications are nonuniform. The proof chooses one entire surviving copy, which may depend on the circuit and the length. There is a separate [uniform projection](padding.md) for removing the specified high-width faces.

## Disjoint copies of every smaller instance

A background with $m-n$ coordinates, predecessor fixing zero and only the loop at zero as mutual edge can be combined with an arbitrary smaller print by taking a product. Keep the smaller coordinates first and reprint the names of the background at offset $n$. Each mutual edge extends uniquely, including in components away from the source. This preserves the whole promise and both answers by [the product calculation](../bit-dense-control/robust.md#a-matching-order-of-loss-from-a-product). Only constants, individual bits and leading zeros are needed to embed the smaller print, since the offset applies just to the fixed background.

Distinct backgrounds give disjoint images. If $s\lt C_n$, every image must contain a wrong answer. Otherwise fixing the background in the circuit and substituting the variable print positions would give a size-$`s`$ separator on the full smaller promise. This counts at least one error **per background**, with no sampling assumption on the errors. In particular, using ordered triples of dummy names with zero tables gives $`((m-n)_3)^{2(m-n)}`$ disjoint images for the first bullet. We next improve the count to reach (6).

## A bounded number of guards suffices for a planted loop

Sample the rows of a background on $k$ coordinates conditioned on $S(0)=P(0)=0$. This conditioning costs exactly $`4^{-k}`$ of its syntax. On input of weight $i$, an output of either map is one with probability

```math
p_i=\frac{1-W_{k-i}/W_k}{2}.
```

The row either uses the same address as zero or reads a fresh fair bit. Outputs within a word are independent. Define the weight transition matrix for one application by

```math
K_{ij}={k\choose j}p_i^j(1-p_i)^{k-j},\qquad 0\le i,j\le k .
```

For each fixed pair of words of weights $i,j$, independence between the two maps gives probability $`K_{ij}K_{ji}/({k\choose i}{k\choose j})`$ that this is a mutual edge in the specified order. Summing over words, the expected number of mutual tails is $`\mathrm{tr}(K^2)`$. The sequence $`p_i`$ is increasing. For $`i\le j`$ the cross product $`K_{ij}K_{ji}`$ is bounded by $`K_{ii}K_{jj}`$. After extracting common nonnegative factors this follows from

```math
(p_i(1-p_j))^{j-i}\le(p_j(1-p_i))^{j-i}.
```

This comparison works at zero too. Therefore $`\mathrm{tr}(K^2)\le(\mathrm{tr}\,K)^2`$. [Trace.lean](Trace.lean) checks the product inequality and summation.

**Diagonal estimate.** The trace is bounded independently of $k$. Write $x=i/k$ and $`b(x)=(1-(1-x)^3)/2`$. From $`W_k=256k^3-752k^2+500k+2`$,

```math
p_i=b(x)+O(x/k),\qquad b(x)-x=\tfrac12 x(x-\alpha)(x-\beta),
\quad \alpha=(3-\sqrt5)/2,\quad\beta=(3+\sqrt5)/2 .
```

The error is uniform since each difference of positive powers contributing to the numerator has a factor $x$. The diagonal contribution at zero is one.

1. For $`0\lt x\le1/8`$, $`p_i\ge5x/4`$ for all sufficiently large $k$. For $`Y\sim\mathrm{Bin}(k,p_i)`$, Markov applied to $`(4/5)^Y`$ gives $`\Pr[Y\le i]\le(5/4)^i(1-p_i/5)^k\le\exp(-i(1/4-\ln(5/4)))`$. These terms are summable.
2. On $`1/8\le x\le3/4`$, the binomial point mass at $i$ equals its value for bias $x$ times $`\exp(-kD(x\Vert p_i))`$, with $D$ the binary relative entropy using natural logs. The first factor is $`O(k^{-1/2})`$ by Stirling. The divergence is at least $`2(x-p_i)^2`$ by the second derivative in $x$. The factorization gives $`|x-b(x)|\ge c|x-\alpha|`$ here with $`c\gt0`$. Using $`(u+v)^2\ge u^2/2-v^2`$, the diagonal terms are bounded by $`C k^{-1/2}\exp(-c' (i-\alpha k)^2/k)`$ for absolute positive constants. Grouping indices by intervals of width $`\sqrt k`$ bounds the sum by a constant.
3. For $`x\gt3/4`$, $`p_i\le1/2`$. The same divergence estimate with the first factor bounded by one gives at most $`e^{-k/8}`$ per term, including the endpoint by continuity.

Consequently some absolute integer $h$ bounds the number of stray mutual tails for at least half the conditioned prints, by Markov. Fix $k=m-n-h$. For each nonzero tail $u$ choose one of its set positions $j$. Append a guard bit $z$ with successor $`u_j\land\neg z`$ on a general argument $u,z$, and predecessor copying $z$. Use one guard per stray tail, padding to $h$ by arbitrary coordinate tests. All base rows ignore the guards. Each new fixed-tail equation forces $`z=0`$ and the tested coordinate zero. Only the all-zero tail remains, with its loop. Reprinting preserves the base bits, so there are at least $`A_k4^{-k}/2`$ disjoint images. This sharpens the sublinear guard allowance in the earlier construction for **this loop conditioning only**.

## Comparing to the promised domain

The [source-valid upper bound](../bit-dense-control/density.md#counting-the-first-and-second-steps) gives $`B_m\le A_m2^{(-2+\gamma)m+O(\log m)}`$. For $`k=m-n-h`$ with $n\le m/2$ we have

```math
\log_2(A_m/A_k)=6(n+h)\log_2 m+O(n+h).
```

Indeed $`\log_2 W_j=3\log_2 j+8+O(1/j)`$ and $`k\log_2(m/k)=O(m-k)`$. Divide the image count by $B_m$ to get (6). The same comparison permits adversarial deletions. Even knowing their fraction, the argument supplies no efficient way of selecting an untouched background.
