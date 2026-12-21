# The total and a linear number of bits can hide exponential quadratic mixture cost

VALUE · `j20-value-count-linear` · 21 December 2026 UTC · start `312e3a587`

**Result.** Let $U$ be uniform on $`\{0,1\}^n`$. There is a uniformly specified law $P$ with a linear time sampler using at most $`n+2`$ independent fair bits and with $`1/2\le P/U\le3/2`$. For every set $S$ of at most $`\lfloor n/100\rfloor`$ sites, the joint laws under $P$ and $U$ of the total number of ones and the bits on $S$ agree exactly. Yet the minimum whole-word TV error of approximating $P$ by any subexponential number of visible quadratic labels tends to $`1/4`$. At TV $`1/8`$, $U$ takes one label and $P$ takes exponentially many.

A label generates a word with probability proportional to the exponential of a real multilinear polynomial of degree at most two on those visible bits. Allow limits, arbitrary graphs, weights and strengths, free computation and private sampling. A $K$-label proposal is any mixture of at most $K$ such laws. This counts components, or $`\lceil\log_2 K\rceil`$ bits to specify an index with fixed length. Point masses are limits of product laws, so $`2^n`$ labels always suffice. Auxiliary sites inside a component are outside the claim.

## A sign on mixed pairs

Pair consecutive bits. Record all pair totals and any leftover bit as $W$. Given $W$ under $U$, the $M$ pairs with total one have independent fair first bits $`x_1,\ldots,x_M`$ in order. Write $`U_M`$ for this uniform orientation law. Set $`k=\lfloor n/100\rfloor`$ and $`h=k+1`$. Use active sections where $`M\ge\max(n/8,h+3)`$. The inactive mass $b$ under $U$ is exponentially small for large $n$ by the binomial law with $`\lfloor n/2\rfloor`$ trials and probability $`1/2`$.

In active sections put $`m=\lfloor(M-h)/3\rfloor`$, at least $`n/32`$ for large $n$. Let $`\mathcal T`$ be the consecutive disjoint triples on the next $`3m`$ positions after the first $h$. Set

```math
 \chi(x)=(-1)^{\sum_{j=1}^h x_j+\sum_{(a,b,c)\in\mathcal T}x_ax_bx_c},
 \qquad P/U=1+\chi/2 . \qquad (1)
```

On inactive sections take $`P/U=1`$. In an active section at least one of the first $h$ mixed pairs is untouched by $S$. Swapping its bits preserves the observation and reverses the sign. This proves normalization and exact agreement even for $W$ jointly with the selected bits. The total is a function of $W$. The equality also covers adaptive observation within the same cap by fixing the observer's coins and considering each transcript separately. With fresh words at each trial no number of these observations distinguishes the laws. Repeated access to more than $k$ distinct bits of the same word is a different experiment.

For sampling, start from a fair word. If active, keep all orientations except the first and set that one to make the sign positive with probability $`3/4`$ and negative otherwise. This is exact since the other orientations remain uniform and either sign determines the first orientation uniquely. A constant number of passes through the word suffices.

## A finite bound against one quadratic law

Fix an active section. Conditioning any positive quadratic law on $W$ produces another quadratic law on the orientations by substituting constants and the pairs $`(x_j,1-x_j)`$. For every such orientation law $q$ and $`0\lt\tau\le1/2`$ we claim

```math
 \left|C\right|
 =\left|\sum_x\chi(x)q(x)^{1-\tau}U_M(x)^\tau\right|
 \le (13/16)^{m\tau/2}. \qquad (2)
```

Square and group the two words by their bitwise difference $s$ modulo two. Put

```math
 p_s=\sum_x q(x)q(x\oplus s),\qquad
 q_s(x)=q(x)q(x\oplus s)/p_s,\qquad
 D_s(x)=\chi(x)\chi(x\oplus s).
```

The agreeing coordinates $L$ and flipped coordinates $R$ are independent under $`q_s`$. Indeed in spin variables each crossing interaction cancels between the two real log weights. All remaining terms belong to a single side. This is the split used in [CHECK (A)](j20-check-linear-support.md) at `28b3a8adf`. The two factors may have unrestricted interactions internally.

Up to signs depending separately on $L$ and $R$, the kernel $`D_s`$ is $`(-1)^{x_L^\top Bx_R}`$ with binary matrix rank $`r(s)`$ equal to the number of triples with exactly two flipped bits. The initial parity contributes a constant. With zero or three flips a triple lies on one side. With just one flip the two agreeing bits give a product on $L$ alone. With two flips, writing $x$ for the agreeing bit, the exponent contributed is

```math
 xyz+x(1-y)(1-z)=x-x(y+z)+2xyz .
```

Modulo two this gives a single nonzero crossing row. Disjoint triples contribute independent rows.

On the two uniform probability spaces let $T$ average against this kernel from $R$ to $L$. Its $`L^1\to L^\infty`$ norm is at most one. Its $`L^2\to L^2`$ norm is at most $`2^{-r(s)/2}`$. Indeed after removing the side signs the output consists of Fourier coefficients at $`B^\top x_L`$, uniform over an image of size $`2^{r(s)}`$. Parseval bounds the sum of their squared magnitudes over that image by the squared input norm. By [Riesz–Thorin, Tao 247A notes 2, Theorem 1.1](https://www.math.ucla.edu/~tao/247a.1.06f/notes2.pdf#page=1) at parameter $`2\tau`$, the $`L^{1/(1-\tau)}\to L^{1/\tau}`$ norm is at most $`2^{-r(s)\tau}`$. The two marginal densities of $`q_s`$ relative to uniform raised to $`1-\tau`$ each have unit $`L^{1/(1-\tau)}`$ norm. Applying the operator bound and Hölder therefore gives

```math
 \left|\sum_x D_s(x)q_s(x)^{1-\tau}U_M(x)^\tau\right|\le 2^{-r(s)\tau}.
```

The uniform pair weight is $`U_M(s)U_M(x)`$. Thus applying Hölder once more to the grouped square gives

```math
 C^2\le\sum_s p_s^{1-\tau}\big(U_M(s)2^{-r(s)}\big)^\tau
 \le\left(\mathbb E_{s\sim U_M}2^{-r(s)}\right)^\tau
 =(13/16)^{m\tau}.
```

Under the uniform difference each triple contributes to the rank independently with probability $`3/8`$. This proves (2) even when the actual differences under $q$ concentrate on masks with tiny rank.

## Allowing the proposal to move between sections

Write $`Q=\sum_{i=1}^K\pi_i q_i`$ on whole words. Let $A$ be the active positive-sign event. The overlap on its complement is at most $`P(A^c)=b+(1-b)/4`$. On $A$ use

```math
 \min(P,Q)\le P^\tau Q^{1-\tau}
 \le (3/2)^\tau U^\tau\sum_i \pi_i^{1-\tau}q_i^{1-\tau}.
```

Within one active section the sum of the conditional tilted weights on positive signs is at most $`(1+(13/16)^{m\tau/2})/2`$ by (2) and the unit bound on the total tilted mass by Hölder. For each component the section weights satisfy $`\sum_w U(W=w)^\tau q_i(W=w)^{1-\tau}\le1`$, regardless of how the component redistributes mass among the totals. Also $`\sum_i\pi_i^{1-\tau}\le K^\tau`$. For all sufficiently large $n$ this proves

```math
 1-\mathrm{TV}(P,Q)
 \le \tfrac14+b+(3K/2)^\tau\frac{1+(13/16)^{n\tau/64}}2 . \qquad (3)
```

Continuity on the finite word space extends (3) to limits, without conditioning on null sections. If $`\ln K=o(n)`$, choose $`\tau=1/\sqrt{n(1+\ln K)}`$. Then $`n\tau\to\infty`$ and $`\tau\ln(3K/2)\to0`$. Uniform itself has TV $`(1-b)/4`$, proving the sharp limiting error. Explicitly, when $`\ln K\le n/16384`$ take $`\tau=1024/n`$. Eventually $`(3K/2)^\tau\le9/8`$, $`(13/16)^{16}\lt1/16`$ and $`b\le1/64`$, giving overlap strictly below $`7/8`$.

## Separate support control

The supervisor's proposed linear space route also works with a smaller observed fraction and a larger peak density. Use [SYNTH (1)–(2)](j20-synth-intersecting.md) at `cf1f03e48` for each active $M$. Given $W$ from the uniform word, replace its active orientations by a uniform word from a space $C$ of dimension $`\lfloor M/5\rfloor`$ with dual distance above $`M/64`$ and intersecting nonzero supports. Keep the inactive sections unchanged. This law $`P_0`$ matches $W$ jointly with every $`\lfloor n/1024\rfloor`$ bits by uniform projection.

For a nonzero $`s\in C`$, the space shortened to its support consists of $`0,s`$, and the complementary shortening is trivial. A proper nonzero subword would split $s$ into two disjoint nonzero words. Thus in [CHECK (A)](j20-check-linear-support.md) at depth one we have $`V_1(C)^2=|C|+2(|C|-1)`$. The affinity of uniform on $C$ with any conditional quadratic proposal is at most $`\sqrt{V_1(C)/|C|}\le(3/|C|)^{1/4}`$. As above, summing over sections by Cauchy and then components bounds whole overlap by $`b+\sqrt K\,(3/2^{\lfloor n/40\rfloor})^{1/4}`$. Adding one quarter uniform mass costs at most $`1/4`$ TV and gives positivity while retaining exponential hardness at $`1/8`$. The generator matrices cost $`O(n^3)`$ advice bits across the lengths and permit polynomial sampling given successful matrices. The active density before dilution reaches $`2^M/|C|`$. Construction (1) eliminates both the advice and this growing peak.

## Scope and verification

I recorded the prediction of hidden sign modulation and the leakage test before computing the bound. [Uniform projections](j20-value-dependent-sampling.md) at `5364e1dd9` motivated the observation model. [Count and triple matching](j20-check-matched.md) at `e798c0977` permits three positions per block and gives stronger guarantees on interaction degree. Here even concentrating a linear observation budget in one region is allowed. There is no fixed quartic promise on $P$ and the competitor degree is two. [DEPEND on adjacent levels](j20-depend-sharing.md) at `33bdc1065` gives an alternation threshold for a disjoint block count. The step here is the finite signed bound (2) with a parity mask on variable orientation sections and its use in (3). The cited interpolation theorem supplies only the operator estimate. The conclusion is a failure of identification from the stated observations even with unlimited draws. The sampler makes no claim of general efficient sampling from an arbitrary quadratic proposal.

[Python controls](j20-value-count-linear.py) use $`(n,k)=(10,1),(13,2)`$ to activate small examples. Exact sampler and joint observation checks cover 9,216 words and 88 sets. Another 160 masks check splitting and row orthogonality exactly, with 50 floating point checks of (2). [Lean](j20-value-count-linear.lean) checks the crossing identity, spin cancellation, orientation balance, one-triple moment and final numerical inequality with trust zero and standard axioms. Run from the repository root with the sibling math checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-value-count-linear.py
file="$PWD/metrics/information-dec20b/j20-value-count-linear.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

The general proof is by hand. Independent review and priority remain open.
