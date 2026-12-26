# Absolute marginals on the routed chain

**Conditional transfer.** Use the raw signed law $`\mu`$ of [the routed calculation](../ge-unary-sparse-cost/transfer.md) at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e`, before parity and high-character completion. Assume the [integer-slice estimates](../ge-unary-sparse-cost/slice.md) and the physical squared-norm and mismatch estimates there. Review of this input is separate. For all sufficiently large $n$, on every set $T$ of $`s\le 2^{-240}n`$ raw bits I get

```math
 \|\mu_T\|_1=\sum_{w\in\{0,1\}^T}|\mu[T=w]|
     \le 2\exp(2^{-25}s).
 \qquad (1)
```

The number of bits and the law are unchanged. The cutoff in (1) is much smaller than the sign cutoff in the cited result. A normalized law can have every sign moment bounded by one and still have exponentially large variation. For example the four weights $`(1,1,1,-1)/2`$ have sign moments $(1,1,1,-1)$. Independent repetitions multiply the variation by two per pair. Thus a direct use of the sign estimate would leave a gap.

## Terms needed from the routed law

There are $n$ activity layers of $2n$ bits with independent signed slice laws at counts $`c_i=n+2^{-i}`$. Their moments on $a$ specified ones are $`(c_i)_{\underline a}/(2n)_{\underline a}`$, using falling products. The main links compare $n$ ones plus layer $i-1$ on the left to two copies of layer $i$ on the right. Layer zero consists of $n+1$ ones. The terminal compares layer $n$ to $n$ ones. Denote padded lists by $X,Y$ of length $M$, the least power of two at least $8n$. Each link uses 512 independent uniform permutations with fixed Beneš routings. Let $`\widehat Y`$ be the result of routing $X$. For each link put

```math
 D=\lfloor n/(64\cdot4097)\rfloor,\qquad
 \alpha_j(z)=\frac{(z)_{\underline j}(M-z)_{\underline j}}{(M)_{\underline{2j}}},
 \qquad K_j(z;x,y)=B_j(x,y)/\alpha_j(z).
```

Here $`B_j`$ is the numerator in (3) of [the slice proof](../ge-unary-sparse-cost/slice.md), harmonic homogeneous of degree $j$ in each word on the full cube. The kernel parameter $z$ equals $`n+c_{i-1}`$ on a main link and is frozen at $n$ on the terminal. The law multiplies the signed weights by $`\sum_{j=0}^D K_j(z;\widehat Y,Y)`$ per link. Unobserved links average to one at every pair of endpoints.

Assign only wire observations to their links. Keep the activity observations separate. For a link with $`k\ge1`$ observed wires, write $`g_j(z;X,Y)`$ for the **vector** indexed by their $`2^k`$ words, with each entry the permutation average of the word indicator times $`K_j(z;\widehat Y,Y)`$. Write $`G_l=\sum_{j=0}^l g_j`$. The averaged vector for one link is $`G_D`$. Conditional on the endpoint data the joint vector is the tensor product of these vectors and the point mass at the observed activity values. With signed laws this means first integrating over the independent permutation experiments, then applying the layer functionals. There is no conditioning on a signed event of weight zero.

We use two specific estimates.

1. On integer words of equal weight $`u\le M/4`$ with $z=u$, the sum of the $`g_j`$ through $u$ is a probability vector, the observations conditioned on $`\widehat Y=Y`$. For $`j\ge8k`$ through $u$, each entry of $`g_j`$ has magnitude at most $`2^{-250j}`$ by (8) of the slice proof.
2. Under the physical layer parameters, each entry of $`G_{8k}`$ has seminorm at most $`2^{k/2}`$ and each entry of $`g_j`$ for $`8k\lt j\le D`$ has seminorm at most $`2^{-249j}`$. The seminorm is the square root of the signed expectation of the square under incident layers. For main links these are the intermediate estimates in [the original transfer, (6) and the following paragraph](../ge-unary-sparse-cost/transfer.md). For the terminal use the first estimate at $n$ and the perturbation there of at most $`2^{-500D}`$ on the square. Its bound (7) applies to each shorter sum and single component by the same absolute estimate. The square root costs at most an additional $`2^{-250D}`$.

## First discard only a joint tail

The case $s=0$ is normalization. For $`s\ge1`$ put $`k_i`$ equal to the wire count on touched link $i$. Expand each $`G_D`$ as a low sum $`G_{8k_i}`$ with index $`d_i=8k_i`$ or a single higher $`g_{d_i}`$ through $D$. Use a tuple of such choices across the touched links. For one fixed word of all observations the absolute physical expectation of its tuple is bounded by the product of the seminorms in item 2. Indeed separate the consecutive links into odd and even groups, with the terminal last. The incident layers inside a group are disjoint, so squared norms factor. The activity cell indicator $I$ can be put on the odd side at no loss since for its product $F$ of link entries,

```math
 E[F^2]-E[(IF)^2]=E[((1-I)F)^2]\ge0.
```

Cauchy between the groups and this inequality use the signed slice positivity from [the slice proof, (1)–(2)](../ge-unary-sparse-cost/slice.md). In each layer the degree before squaring is at most $`D+s\le n-1`$, including all activity observations. This step is at physical parameters only, without a random layer zero.

Discard tuples with $`\sum_i d_i\gt16s`$. Their high components have index sum $`J\gt8s`$. For each word the product bound is $`2^{s/2-249J}`$. Even summing over all words, the discarded variation is at most

```math
 2^{3s/2-1600s}\prod_{i:k_i\gt0}
   \left(1+\sum_{j\gt8k_i}2^{-49j}\right)\le 2^{-1500s}.
 \qquad (2)
```

Here we paid $`2^{-200J}`$ first and used at most $s$ factors each below two. A separate truncation error per link followed by the same $`2^s`$ word count would fail for a one-bit observation in a large joint test.

## Interpolate each surviving tuple

Vary the layer parameters $`c_0,\ldots,c_n`$ independently. Realize layer zero on $n+1$ fictitious bits with parameter $`c_0`$. At $`c_0=n+1`$ they are all ones. In each main link keep $`z=n+c_{i-1}`$ and leave the terminal kernel fixed. Clear the common denominator

```math
 \prod_i (z_i)_{\underline{d_i}}(M-z_i)_{\underline{d_i}}
```

over touched links, including only a constant factor at the terminal. Every coordinate of the integrated vector times this product is polynomial in the counts. For each link, charge $`2d_i`$ in its left parameter for coefficients after clearing and at most $`d_i+k_i`$ there for the left bits. Charge $`d_i`$ for the right bits when present. This follows from the bidegree of $`B_j`$, since every wire copies one left bit at fixed permutations. Count each activity observation once in its layer. Coincidences after Boolean multiplication only reduce these bounds. The falling moments turn these bit degrees into count degrees. The resulting individual degree budgets $`h_a`$ are independent of the observed word and satisfy

```math
 \sum_{a=0}^n h_a\le4\sum_i d_i+s\le65s.
 \qquad (3)
```

At degree $`h=h_a\gt0`$ use $h+1$ nodes $`c=n-x_j`$ where $`x_j=j+\lfloor A j^2/h\rfloor`$, $`0\le j\le h`$, and $`A=2^{40}`$. At degree zero use just $n$. The physical evaluation in $x$ coordinates is $-t$, $`t=2^{-a}\le1`$, including the first layer. The absolute sum of Lagrange weights is at most

```math
 \exp((\log A+8)h/A).
 \qquad (4)
```

Indeed take $`b=h/A`$. The spacing is at least $`|j^2-l^2|/b`$ on indices $j,l$ and $`\sum_{j=1}^h1/x_j\le2b`$. The central weight is at most $`e^{2b}`$. Relative to it each other absolute weight is at most $`2e^{b(\log A+2)}/x_j`$, using the factorial product and integral in [the rounded-grid calculation, (5)](../ge-unary-sparse-cost/transfer.md). This gives (4) by $`1+4b\le e^{4b}`$. Every denominator at a node is positive and at most its physical counterpart since each paired factor increases up to $`M/2`$. Tensor interpolation and triangle inequality thus bound the physical vector norm by the maximum grid norm times at most $`\exp(2^{-28}s)`$ by (3). In particular no factor for the number of observed words appears here.

## A grid point with unequal sides

At all nodes $`0\le n-c_a\le(A+1)65s\le2^{-192}n`$. Fix any activity assignment on these integer slices, now genuine probabilities. The left and right weights $u,v$ on a touched link lie between $`n/2`$ and $`M/4`$ and differ by at most $`2^{-160}n`$. The kernel has parameter $u$ on main links and $n=v$ on the terminal. There is no assumption of exchangeability of the padded or repeated port lists.

For a fixed $X$ and the low sum of index $L=8k$, let the target vary over all Boolean words of length $M$, temporarily using kernel parameter $u$. The vector $`G_L(u;X,\cdot)`$ is a sum of homogeneous harmonics in that word. On its $`u`$-slice its maximum sum of absolute entries is at most $`1+2^{k-250L}`$ by item 1 and geometric summation. This uses **all** possible targets at that weight. The harmonic extension can then be evaluated at the actual repeated target.

Apply [the transfer lemma (1)](across.md), since $`L\le2^{-200}n`$. On a main link it applies directly with inverse subset or superset factors. On the terminal $`u\le v=n`$, the kernel parameter also changes. The combined factor on degree $j$ before averaging over $`u`$-subsets of the target is

```math
 \frac{(v)_{\underline j}}{(u)_{\underline j}}
 \frac{\alpha_j(u)}{\alpha_j(v)}
 =\frac{(M-u)_{\underline j}}{(M-v)_{\underline j}}.
```

This is again a product allowed in (1) of that lemma. The low vector therefore costs at most $`\exp(2^{-37}\cdot8k)(1+2^{-1999k})`$. For a single higher component $j$ through $D$ no near-unit estimate is needed. The same inverse factors now cost at most $`4^j`$ in total, since each falling ratio has factors at most four at these weights and $`j\le n/4`$. By item 1 its vector costs at most $`2^{k-250j}4^j\le 2^{-247j}`$.

The point mass of the activity observations costs one. Tensor absolute sums multiply, and averaging over assignments on the integer slices cannot increase this bound. After interpolation, sum the surviving tuple estimates by allowing all choices independently in the nonnegative bound. Together with (2) the total is at most

```math
 2^{-1500s}+\exp(2^{-28}s)
 \prod_{i:k_i\gt0}
 \left(\exp(2^{-34}k_i)(1+2^{-1999k_i})
       +\sum_{j\gt8k_i}2^{-247j}\right)
 \le 2\exp(2^{-25}s).
```

Indeed the two tiny excesses per factor sum to less than $`2^{-1000}`$, and $`\sum k_i\le s`$. This proves (1) for arbitrary joint masks, without any restriction on how many neighboring links are touched.

## Reproduction and scope

[variation.py](variation.py) checks the sign control and a small two-main-link chain with a terminal. It enumerates all 40,320 permutations of a single eight-wire block, retaining an internal bit and a final bit per link, and compares direct expectations with separately interpolated layer coefficients for all 64 joint cells. There are 17 negative cells and the variation is $`30480407431/23410114560`$. This tests the polynomial calculation with deliberately short routings and truncation at degree one, outside the asymptotic estimates. [Variation.lean](Variation.lean) checks terminal cancellation, inserting an indicator into a signed square, product variation and the vector interpolation triangle inequality. All four print `propext`, `Classical.choice` and `Quot.sound`. The joint cutoff, grid degree and estimate (1) are hand arguments.

```sh
python3 -B variation.py
file="$PWD/Variation.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
