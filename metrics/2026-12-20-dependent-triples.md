# How much dependence can a pairwise mixture tolerate?

**Working derivation · 20 December 2026.** This extends the [product argument, family 442](../branches/four-coupled-words-for-dense-pairwise-mixtures.md#the-high-density-sets-of-an-arbitrary-mixture) by selecting and conditioning blocks. The product estimate is a premise. The transfer below is handwritten, awaiting independent review. No novelty or class claim. All logarithms are natural.

## Hypotheses

Let $P$ have full support on $r$ disjoint binary triples. At every block, for **every** fixing of the other blocks, require the conditional law to have minimum atom at least $`s>0`$ and absolute alternating log odds at least $d$ with $`0\lt d\le1`$. The latter is the absolute difference between the sums of log probabilities on the four even and four odd words.

For distinct blocks $i,j$ define $`w_{ij}`$ as the largest absolute mixed difference of $`F=\log P`$,

```math
\left|F(a,b,z)-F(a',b,z)-F(a,b',z)+F(a',b',z)\right|,
```

over two choices in each block and every common exterior $z$. Put $`W=\sum_{i\lt j}w_{ij}`$. Define the product constants

```math
g=sd^2/64,\qquad L=\log(2/s),\qquad
\kappa=\min\{g/8,g^2/(32L^2)\}.
```

Take the largest integer $`1\le m\le r`$ satisfying
```math
(m-1)W\le\kappa r(r-1)/16.
```

## Claim

For every mixture $Q$ of $R$ pairwise Gibbs laws on the visible bits, with arbitrary pair edges, there is an event $A$ with

```math
P(A^c)\le e^{-7\kappa m/8}+8^{1/4}R e^{-\kappa m/8},
\qquad Q(A)\le e^{-5gm/8}.
```

Consequently if $`W=O(r)`$ with fixed $s,d$, then $`m=\Omega(r)`$. For $`R\le e^{\kappa m/16}`$, TV tends to one exponentially and $`\sum_x P(x)^2/Q(x)\ge P(A)^2/Q(A)`$ grows exponentially. At $`W=o(r^2)`$ one still gets $`m\to\infty`$, with the conclusion measured against $m$. The witness event can depend on the component list. The assertion is existential and includes no efficiency guarantee.

## Proof

The single-block case uses the product estimate directly. Otherwise the expected internal weight of a uniformly chosen set of $m$ blocks is $`m(m-1)W/(r(r-1))`$. Fix a set $S$ whose internal weight is at most $`\kappa m/16`$. Fix any exterior word $z$ and a baseline $b$ on $S$. Write $`P_z`$ for the conditional law. Let $`U_z`$ be the product of the single-block conditionals obtained by holding every other selected block at baseline, always using this same exterior.

To compare unnormalized log weights, start at $b$ and replace the selected blocks one at a time by their desired values. Subtract the sum of the individual log changes made at $b$. At step $i$ undoing each earlier change $j$ alters that step's increment by at most $`w_{ij}`$. Thus the residual $D$ is bounded in absolute value by the internal weight, with each pair counted once. The normalized density ratio is $`e^D/\mathbb E_{U_z}e^D`$, so

```math
P_z(x)\le e^{\kappa m/8}U_z(x).
```

Conditioning each positive-mass component of $Q$ on the same exterior leaves a pairwise law on the selected bits. The posterior mixture still has at most $R$ components. The product estimate for $`U_z`$ supplies an event $`A_z`$ whose complement has product mass at most $`e^{-\kappa m}+8^{1/4}R e^{-\kappa m/4}`$ and whose conditional mixture mass is at most $`e^{-5gm/8}`$. Apply the density ratio only to the complement. If $Q$ gives the exterior zero probability take the whole section. Join the sections and integrate each estimate against its own exterior law. This proves the two stated bounds.

## Dense control

For signs $`x_{i1},x_{i2},x_{i3}`$ in block $i$, consider the log weight

```math
\lambda\sum_i x_{i1}x_{i2}x_{i3}+
\frac{J}{r}\sum_{i\lt j}x_{i1}x_{j1}.
```

Each single-block field has magnitude at most $`|J|`$. Its third-order contrast has magnitude $`8|\lambda|`$ and every atom is at least $`e^{-2(|\lambda|+|J|)}/8`$. Here $`w_{ij}=4|J|/r`$, so $`W=2|J|(r-1)`$. For fixed nonzero $`\lambda,J`$ every pair of blocks interacts. Freezing the exterior of any two blocks leaves a nonzero mixed difference. An argument requiring a linear set of conditionally independent blocks would miss this example.

The estimate leaves the optimal exponent unresolved. Marginal contrasts alone cannot replace the conditional hypotheses in this proof. A useful next test is whether conditional variation averaged under the true exterior law can replace a worst-case mixed difference.
