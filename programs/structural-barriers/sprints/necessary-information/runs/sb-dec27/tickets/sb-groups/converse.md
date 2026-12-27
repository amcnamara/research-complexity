# A converse from disjoint changes in group loss

[Prospective test](prediction.md) · [Paired predecessor](../sb-basis/converse.md)

## Model

Fix a positive integer $g$ and an invertible $`g\times g`$ matrix $M$ over the two-element field. There are $n$ disjoint groups of $g$ physical bits, $`m=ng`$ bits in all. A question asks for one of the $m$ bits obtained by applying $M$ to each group. The observer can repeatedly and adaptively read individual physical bits. Each read is independently correct with probability $`3/4`$. Computation, public coins and independent private coins are free. Only the public coins and a binary report of at most

```math
q=\lfloor m(R+\eta)\rfloor,\qquad R=1-H_2(1/3),\qquad 0\lt\eta\le1/20
```

bits, including all retained control, reach the reader. The question is disclosed only after acquisition. Require error at most $`1/3`$ for each word and question fixed before the coins. Let $`T_{M,n}(\eta)`$ be the least maximum number of reads over all histories, infinite if infeasible. Use $`H_2`$ for binary entropy in bits. Other logs are natural unless the base is indicated.

## The statistic

For an answer error pattern $`e\in\{0,1\}^g`$, its loss is its Hamming weight $`d(e)=|e|`$. A set $S$ of physical positions changes that loss if

```math
d(e\oplus M\mathbf 1_S)\ne d(e).
```

Let $`b_M(e)`$ count the maximum number of pairwise disjoint such sets. This is block sensitivity of the integer-valued loss in physical coordinates. Fix one maximizing family $`\mathcal F(e)`$ for each $e$. Take $Q$ to be the law of $g$ independent error bits of probability $`1/3`$ and set $`B_M=\mathbb E_Q b_M(e)`$. Then

```math
\liminf_{n\to\infty}\frac{T_{M,n}(\eta)}{ng}
\ \ge\ \frac{2 B_M}{g}\log_3(1/\eta)-O_g(1)
\qquad (\eta\downarrow0).
\qquad (1)
```

If every column has odd weight, changing any single physical bit changes the parity of the loss. Then $`B_M=g`$. Joint changes matter when several single flips preserve loss on the same error pattern.

## Two consequences of the report cap

Take a uniform physical input. Preselect the algorithmic random tapes $W$, including tapes for the reader to answer each hypothetical question. The observation noise is separate. For any finite read bound the tapes may be represented by a finite mixture of trees and reader maps. The resulting hypothetical answers form one reproduction word $Y$ with the required marginals. Let $`E_i`$ be its answer error vector in group $i$, $`D_i=d(E_i)`$ and $`Z`$ the full history including $W$. The guarantee gives $`\sum_i\mathbb E D_i\le m/3`$. Pick a uniform independent group index $I$ and put $`E=E_I`$, $`D=D_I`$, $`\gamma=(\eta+1/m)\ln 2`$. We show

```math
D_{\mathrm{KL}}(P_E\Vert Q)\le g\gamma,\qquad
\mathbb E\,\mathrm{Var}(D\mid Z,I)\le C_g\gamma .
\qquad (2)
```

**Error frequencies.** The clean answer word is uniform by invertibility. Given $W$, the report and errors determine the clean answers. Even counting every length through $q$, there are fewer than $`2^{q+1}`$ reports. The joint conditional error entropy is therefore at least $`(m-q-1)\ln 2`$ in nats. Subadditivity and concavity give $`n H(E)\ge (m-q-1)\ln 2`$. The cross entropy of $`P_E`$ against $Q$ is at most $`gH_2(1/3)\ln 2`$ since each additional one adds $`\ln 2`$ to the negative log probability. Subtract to get the first bound. In particular, by total variation and Pinsker's inequality,

```math
K:=\mathbb E b_M(E)\ge B_M-g\sqrt{g\gamma/2}.
\qquad (3)
```

For completeness, group outcomes by whether their probability exceeds the reference probability. The log-sum inequality bounds the original divergence below by the binary divergence on that event. Binary divergence to a fixed probability has second derivative at least four and vanishing slope at equality, so it bounds twice the squared probability difference.

**Uncertainty in loss.** Given $W$, for each possible decoder word the mean of $`2^{-d}`$ for its Hamming distance $d$ from the clean answer word is $`(3/4)^m`$. Bound the term selected by the observer by the sum over the at most $`2^{q+1}`$ possibilities. Given $Z$, the physical posterior factors over all bits. Indeed, choices and stopping are determined on a consistent path, and the likelihood of the replies factors over their physical positions. Since $Y$ is then fixed, the conditional moment factors over groups. With $`\mu_i=\mathbb E[2^{-D_i}\mid Z]`$ this gives

```math
\mathbb E\prod_i\mu_i=\mathbb E\,2^{-\sum_i D_i}\le 2^{q+1}(3/4)^m .
```

Jensen and $`R\ln2=\ln(4/3)-(\ln2)/3`$ imply

```math
\sum_i\mathbb E\left[\ln\mu_i+(\ln2)\mathbb E[D_i\mid Z]\right]\le m\gamma .
```

For any law on losses $`0,\dots,g`$, set $`U=2^{-D/2}`$, $`c_g=2^{-g/2}(\sqrt2-1)`$. The left-hand gap for that law obeys

```math
\ln\mathbb E U^2-2\mathbb E\ln U
\ge -\ln\frac{(\mathbb E U)^2}{\mathbb E U^2}
\ge \frac{\mathrm{Var}(U)}{\mathbb E U^2}
\ge c_g^2\,\mathrm{Var}(D).
```

Use log concavity, $`-\ln u\ge1-u`$ and the variance formula by independent copies. Consecutive values of $U$ differ by at least $`c_g`$, and $`U\le1`$. This proves the second part of (2) with $`C_g=g/c_g^2`$. All products here are over groups or physical bits, allowing arbitrary dependence among answer errors within a group.

## What a change of several bits costs

Work conditionally on $`Z,I`$. Let $`\pi`$ be the posterior law of $E$, and let $`\ell_j`$ be the absolute posterior log odds of physical position $j$ in this group. For fixed $S$ put $`L_S=\sum_{j\in S}\ell_j`$ and $`e'=e\oplus M\mathbf 1_S`$. Invertibility and the physical product law give

```math
\pi(e')\ge \exp(-L_S)\pi(e) .
```

Indeed, with the reproduction word fixed, changing between these two errors flips exactly the indicated physical bits. The probability ratio at each flip is at least the exponential of minus its absolute log odds. With $`u=\mathbb E[D\mid Z,I]`$, a change in integer loss has squared size at least one. Thus

```math
\exp(-L_S)\pi(e)\,\mathbf 1\{d(e')\ne d(e)\}
\le 2\pi(e)(d(e)-u)^2+2\pi(e')(d(e')-u)^2.
```

Summing over $e$ uses that the change is a permutation. Sum next over nonempty $S$, retaining on the left only sets in $`\mathcal F(e)`$. By (2),

```math
\mathbb E\sum_{S\in\mathcal F(E)} \exp(-L_S)
\le 4(2^g-1) C_g\gamma=:A_g\gamma .
\qquad (4)
```

This order matters. The family can depend on the true error, unknown to the observer. No such choice is used in scheduling the reads.

The measure giving one copy of an outcome to each selected set has total mass $K$. It is positive since by invertibility some change moves any error to a different weight. By disjointness and Jensen under this measure normalized by $K$,

```math
\mathbb E\sum_{j=1}^g\ell_j
\ge \mathbb E\sum_{S\in\mathcal F(E)}L_S
\ge K\ln\frac{K}{A_g\gamma}.
\qquad (5)
```

Finally let $`N_j`$ count reads on that physical bit. Sign its log odds towards the true value. A scheduled read adds $`\ln 3`$ if correct and $`-\ln 3`$ otherwise. Conditional on the truth and past replies the expected increment is $`(\ln3)/2`$. Pad halted histories by null steps. Given the full history the expected signed total is $`\ell_j-2\ell_j/(1+\exp(\ell_j))\ge\ell_j-2`$. Thus $`\mathbb E\ell_j\le (\ln3)\mathbb E N_j/2+2`$ under the original law, without conditioning the increments on any future error. The normalized maximum cost is at least

```math
\frac1g\mathbb E\sum_j N_j
\ge \frac{2}{g\ln3}\left(K\ln\frac{K}{A_g\gamma}-2g\right).
\qquad (6)
```

Now $`1\le K\le g`$, and (3) loses only $`O_g(\sqrt{\gamma})`$ in its coefficient. The product $`\sqrt{\gamma}\ln(1/\gamma)`$ stays bounded near zero. Taking length to infinity first proves (1).
