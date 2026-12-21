# Exact subset counts on the paired-word example

VALUE · `j20-value-count-sketch` · 21 December 2026 UTC · start `52517b431`

**The order is $`\Theta(n/\log n)`$ counts per word.** The two known alternatives in [`c1a98c373`](j20-value-count-linear.md), [checked at `cd8f856cf`](j20-check-count-linear.md), take one versus exponentially many visible quadratic labels at whole-word TV $`1/8`$. Identify which holds with success at least $`2/3`$ on each alternative. Permit polynomially many fresh independent words, all consecutive pair totals and the leftover bit free, arbitrary private randomness, and adaptive interleaving. Charge the maximum number of subset counts on any one word. Each query returns exactly the number of ones on a chosen subset. Design time and computation are free.

This is a direct composition. I knew [SYNTH (4)](j20-synth-identify.md) at `7260e93ba`, the [parity corollary](j20-value-linear-sketch.md) at `95842590a` and the supervisor's suggestion to apply modular inversion after exposing the pairs. The parity leaf theorem alone does not concern integer sums.

## An adaptive lower bound

Write $W$ for the free information. It has the same law under both alternatives. Given $W$, each mixed pair is $`(x,1-x)`$ for an orientation bit $x$. On active sections the fair conditional law is uniform on the orientations. The alternative has density $`1+\chi/2`$, where $`\chi`$ is a parity on guard bits times the product of signs $`(-1)^{xyz}`$ on $`m\ge n/32`$ disjoint orientation triples for large $n$. Inactive sections agree exactly.

For $N$ words and cap $q$, transcript TV obeys

```math
 \mathrm{TV}\le \frac N4 (n+1)^q(\sqrt{10}/4)^{n/32}.\qquad (1)
```

Fix coins, $W$, and all words except one. Each count on this word is an affine integer form in the orientations with coefficients in $`\{-1,0,1\}`$. At a leaf, the event is a fixed system of these equations. For each count $C$ and proposed answer $y$ the indicator is the average of $`\exp(2\pi i j(C-y)/(n+1))`$ over $`0\le j\le n`$, since both values lie between zero and $n$. Multiplying the identities gives an average of products of local unit phases, times a constant phase. Each triple then contributes in absolute value at most

```math
 \left|\mathbb E_{x,y,z}(-1)^{xyz}u^x v^y w^z\right|
 \le\frac{3|1+w|+|1-w|}{8}\le\frac{\sqrt{10}}4 .
```

Here $u,v,w$ have unit modulus. Sum over $z$ first, then apply Cauchy using $`|1+w|^2+|1-w|^2=4`$. All remaining independent factors cost at most one. This is the section-specific version of SYNTH's inversion estimate. The leaf probability difference is at most half this product. Sum over at most $`(n+1)^q`$ leaves and halve for TV. Change the words one by one and average to prove (1). The other queries are determined by the fixed words and the current path, even with interleaving.

For $`q\le n/(128\log_2(n+1))`$, the right side is at most $`(N/4)(25/32)^{n/128}`$. Thus polynomial $N$ leaves exponentially small TV.

## Matching count access

[Lindström, 1964, (1.4)](https://real.mtak.hu/189070/1/cut_MATKUTINT_1964_1_-_2_pp195_-_207.pdf#page=2) and [Cantor and Mills, 1966, Section 1 and Lemma 3](https://doi.org/10.4153/CJM-1966-007-2) give the spring-scale reconstruction bound. Their full reconstruction lower bound would not suffice for our two-law question. Here is the construction needed for the upper. Start from the one-entry matrix $`B_0=(1)`$, then take

```math
 B_{j+1}=\begin{pmatrix} B_j & -B_j & I\\[0pt] B_j & B_j & 0\end{pmatrix}.
```

This is the signed matrix of Cantor and Mills. It has $`2^j`$ rows at depth $j$ and $`(j+2)2^{j-1}`$ columns. For a binary input split into the three column groups, add the top and bottom output vectors. Their sum modulo two gives the last group of bits exactly. Subtract that group from the top output. Adding and subtracting the bottom output now recovers twice the two child images up to sign. Induction proves injectivity on binary inputs.

Use the smallest depth fitting all orientations and pad unused columns with zeros. For coefficient one read the first member of a mixed pair, for minus one read the second and subtract one, and for zero read neither. A row costs exactly one allowed subset count. With at most $`n/2`$ columns needed, the number of rows is $`O(n/\log n)`$ by the displayed sizes. Recover the sign and test active positive sign, with probability difference $`(1-b)/4`$ for common inactive probability $`b=o(1)`$. A constant number of independent repetitions suffices by a midpoint test. This proves the order, with no claim on the optimal leading constant.

[Python](j20-value-count-sketch.py) checks all 81 signed forms on one guard and a triple. Optimal TV with zero, one and two adaptive counts is respectively $`0,3/16,1/4`$. It checks the first three matrices on 266 binary inputs in total. [Lean](j20-value-count-sketch.lean) verifies three scalar phase and damping steps at trust zero with standard axioms. Run from the repository root.

```sh
python3.13 -B metrics/information-dec20b/j20-value-count-sketch.py
file="$PWD/metrics/information-dec20b/j20-value-count-sketch.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

The composition is by hand, pending independent review. There is no new discrepancy or search matrix claim.
