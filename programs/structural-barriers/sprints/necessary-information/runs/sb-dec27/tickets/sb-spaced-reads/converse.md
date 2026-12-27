# Evidence required inside the gaps

Let $`0\lt\eta\le1/20`$, $`B=\lceil1/\eta\rceil`$, $`m=nB`$ and $`L=\log_3(1/\eta)`$. Each adaptive read of the fixed line costs one and is independently correct with probability $3/4$. Every adjacent parity is available. Only position one in each consecutive block of size $B$ can be read as a singleton. Work and coins are free. One fixed report of at most $`q=\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control, public coins and a late index reach the reader. For every fixed input and index the error before coins and noise is at most $1/3$.

We also test a restriction deleting the parity between each block and the next. Write $d=2$ for the original line and $d=1$ for this restriction. If the maximum read count over paths is $T$, we prove

```math
\frac{T}{m}\ \ge\ \frac{2(d+1)}{d}L-O(1). \qquad (1)
```

All constants are uniform in $n$ and $`\eta`$. The [construction](construction.md) matches both bounds after taking length to infinity first. We use natural logs, entropy and divergence in nats except for $`H_2`$ and explicitly marked bases.

## How much freedom the report leaves

Test a uniform input $X$. Put the algorithmic tapes, including the public coins and a coupling of reader tapes across all indices with correct marginals, in $W$, independent of $X$ and the read noise. Fixing $W$ and the report $C$ yields a single vector of potential reader answers $Y$. Let $`F=X\oplus Y`$. Then $`\mathbb E|F|\le m/3`$ and $`H(F)\ge H(F\mid C,W)=H(X\mid C,W)\ge(m-q)\ln 2`$. Against the product of $m$ Bernoulli variables of parameter $1/3$, the cross entropy is at most $`m H_2(1/3)\ln 2`$. Hence the divergence to that law is at most $`m\eta\ln2`$.

Sample a uniform independent block and write $E$ for its $B$ errors, $P$ for their law and $`\mu=\mathrm{Bernoulli}(1/3)^{\otimes B}`$. The sum of block marginal divergences is at most the full divergence, by entropy subadditivity. By convexity under mixing the blocks,

```math
D(P\Vert\mu)\le B\eta\ln2\le(21/20)\ln2 . \qquad (2)
```

This is a bounded divergence, which need not tend to zero. We will transfer logarithmic moment bounds. We make no independence assumption on the actual errors and no assumption of private recovery by the observer.

## Which alternative words to test

Number sites $`1,\ldots,B`$ in the sampled block, with internal edge $i$ between sites $i$ and $`i+1`$. Independently choose a uniform $d$-element subset of the $`B-1`$ internal edges. It specifies an interval $I$.

* For $d=2$ with $`i\lt j`$, flip sites $`i+1,\ldots,j`$. This changes the answers just on edges $i$ and $j$, even if the observer reads through a boundary.
* For $d=1$ with chosen edge $i$, flip the suffix $`i+1,\ldots,B`$. Only edge $i$ changes because the departing edge is unavailable.

No flip touches a singleton location. These assertions concern noiseless replies, even for paths selected adaptively. Put $`M=\binom{B-1}{d}`$ and $`t=|I|`$. Each length has probability at most $`3/B`$ by counting intervals. In particular

```math
H(I)=\ln M=d\ln B+O(1),\qquad \mathbb E\ln t\ge\ln B-3 . \qquad (3)
```

For the second bound sum $`\ln(B/j)`$ over $`1\le j\le B`$ and use the integral from zero to $B$, equal to $B$.

Let $`\mathcal P`$ be the joint law of the truth, tapes, terminal transcript, sampled block and interval. Form $`\mathcal Q`$ by flipping the chosen interval in the truth only, keeping all other entries the same. Write $`Z=E\oplus{\bf1}_I`$ in the original experiment and $Q$ for its law. On projecting to the chosen interval and the error vector of the sampled block, $`\mathcal Q`$ gives the law of $`(I,Z)`$, while $`\mathcal P`$ gives the product of the uniform interval law and $P$.

At a realized transcript the choices, report and stop are fixed by the tapes and reply prefixes. The likelihood ratio of the original truth to the flipped truth is $`3^S`$, where $S$ is the number of correct minus incorrect replies on the selected edges, counting repeats. All other likelihood factors cancel, including the uniform prior. Because the flip is an involution,

```math
D(\mathcal Q\Vert\mathcal P)=(\ln3)\mathbb E_{\mathcal P} S\ \ge\ \mathsf I(I;Z)+D(Q\Vert P). \qquad (4)
```

The inequality is data processing followed by the divergence chain rule. Here $`\mathsf I`$ denotes mutual information. In the original law the sampled edges are independent of the observer. Each internal read is selected with probability $`d/(n(B-1))`$ and, given the word and past, its fresh correctness sign has mean $1/2$. Summing to the hard cap with zeros after stopping gives

```math
\mathbb E_{\mathcal P} S=\frac{d\,\mathbb E N_{\mathrm{int}}}{2n(B-1)}\le\frac{dT}{2n(B-1)}, \qquad (5)
```

where $`N_{\mathrm{int}}`$ counts internal parity reads over the entire word. Boundary reads and singleton reads are paid in $T$.

## Locating the changed interval costs information

For each $z$, rank the $M$ candidate intervals $J$ by increasing $`|z\oplus{\bf1}_J|`$, with deterministic tie breaking. Let $R$ be the rank of $I$ starting at one. We show $`H(I\mid Z)=O(1)`$.

First keep the uniform interval but take independent reference errors of law $`\mu`$. For a fixed $I$, a competitor $J$ can rank as well only if at least half the sites of $`I\mathbin{\triangle}J`$ have errors. By the exponential moment at $`\ln2`$, its probability is at most $`\rho^{|I\mathbin{\triangle}J|}`$, where $`\rho=2\sqrt{2}/3\lt1`$. For overlapping intervals the symmetric difference size is the sum of absolute displacements of the two endpoints. Summing over all integer displacements bounds their contribution to expected rank by $`C_0=((1+\rho)/(1-\rho))^2`$, including $I$ itself. For disjoint intervals the size is at least $t$. Thus

```math
\mathbb E_\mu[R\mid I]\le C_0+B^2\rho^t,\qquad \mathbb E_\mu\sqrt R\le\sqrt{C_0}+3\sum_{j\ge1}\rho^{j/2}=O(1). \qquad (6)
```

The second inequality uses concavity conditional on $I$ and the length bound from (3). Taking the square root before averaging avoids charging a large rank for every interval just because some are short.

For laws $U,V$ and positive $g$ use $`\mathbb E_U\ln g\le D(U\Vert V)+\ln\mathbb E_V g`$, by Jensen on the likelihood ratio. Applied to the product laws of $`(I,E)`$ with the same interval marginal, (2) and (6) give $`\mathbb E\ln R=O(1)`$. Given $Z$, the rank determines the interval. Comparing the rank distribution to masses $`1/(r(r+1))`$ on positive integers gives

```math
H(I\mid Z)\le H(R)\le \ln2+2\mathbb E\ln R=O(1),\qquad \mathsf I(I;Z)\ge d\ln B-O(1). \qquad (7)
```

## A changed block is itself atypical

Define $`a(z)=(|z|-B/3)/\sqrt B`$, $`f(z)=1+a(z)^2`$ and $`U=a(Z)-t/(3\sqrt B)`$. With reference errors, $`|Z|`$ conditional on $I$ is a sum of independent bits with mean $`B/3+t/3`$. Thus for either $`V=a(E)`$ or $V=U$, Hoeffding gives $`\Pr_\mu(V^2\gt u)\le 2e^{-2u}`$ for $`u\ge0`$. Integration yields $`\mathbb E_\mu\exp(V^2)\le3`$. Transfer each moment using (2) as in (6). In the actual experiment,

```math
\mathbb E_P f(E)=O(1),\qquad \mathbb E U^2=O(1).
```

The deterministic bound $`t^2/(9B)=(a(Z)-U)^2\le2 f(Z)(1+U^2)`$ now implies

```math
D(Q\Vert P)\ge\mathbb E_Q\ln f(Z)-\ln\mathbb E_P f(E)\ge 2\mathbb E\ln t-\ln(18B)-O(1)\ge \ln B-O(1). \qquad (8)
```

Here $`\ln(1+U^2)\le U^2`$. This second term in (4) persists even after forgetting which interval was flipped. A calculation using only the number of possible flips would miss it.

Combining (4), (5), (7) and (8) gives

```math
\frac Tm\ge\frac{2(B-1)}{dB}\bigl((d+1)\log_3 B-O(1)\bigr).
```

Since $`\log_3 B=L+O(\eta)`$ and $`L/B=O(1)`$, this proves (1).
