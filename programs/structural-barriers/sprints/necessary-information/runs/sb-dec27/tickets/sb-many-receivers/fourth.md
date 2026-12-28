# Why the fourth moment must respect the conditioning

The main [log estimate](log.md#fourth-moment-on-the-spanning-event) only uses a fourth moment on the event $G$ that the full matrix spans. There is an actual obstruction to using the corresponding unconditional estimate.

For a centered real function $Z$ on $N$ bits with character coefficients $z_A$, let $v=\mathbb E Z^2$ and, for two independent uniform words $x,y$, put $`M=\mathbb E[Z(x)^2 Z(y) Z(x+y)]`$. With $S=2^K-1$, the exact form of the direction count is

```math
\begin{aligned}
\mathbb E\left(\sum_{u\ne0} Z(Xu)\right)^4
={}& S\mathbb E Z^4+3 S(S-1)v^2\\[0pt]
 &+6 S(S-1)M+S(S-1)(S-3)\sum_A z_A^4 .
\end{aligned}
```

For the two pairs there are three pairings. For three different directions choose the repeated one, its two positions and then the singleton in the first remaining position. The other singleton is forced by the relation. For four different directions choose the first three independent, then use their sum as the fourth. The remaining types give zero as in [the main proof](log.md). In particular $`|M|\le v^2`$ by the support convolution argument, and $M\ge0$ whenever all $z_A$ are nonnegative.

Take $`d=\lfloor N^{1/3}\rfloor`$ and $K=b=N-d$. Then $Z_b(0)=1$ and all its coefficients are nonnegative. The identity gives $`\mathbb E W_b^4\ge S2^{-N}`$. Yet $`V_b=(1+o(1))S2^{-N}`$. Indeed the [near-full count ratio](rank.md#a-count-missing-few-positions) for the case of disjoint omissions is at most one at **every** rank present, since $h\le N-2d$ suffices for the arithmetic-geometric mean argument. This bounds that part by $\delta$. The overlapping omissions contribute at most $`8 S2^{-N}(e^{d^2/N}-1)`$, as there. Thus $`\delta\le V_b\le\delta+o(S2^{-N})`$, and $`S2^{-N}\le\delta\le S2^{-N}/(1-S2^{-N})`$ by the first rank term and the union bound.

Consequently the unconditional fourth moment is not even $o(V_b)$ along this sequence. The proposed extra factor $r_b$ makes the obstruction larger. On $G$ there is no zero word at a nonzero direction, so the removal and recentering in [the one-direction estimate](log.md#the-term-with-one-direction) still lead to the required bound there. This distinction concerns the proof and gives no reversal of the joint spanning inequality.

## Arithmetic control

[fourth.py](fourth.py) evaluates the displayed identity in two ways. For the left side it enumerates every possible image subspace of $X$ across all ranks $h$, giving each subspace the number $`\prod_{i=0}^{h-1}(2^K-2^i)`$ of onto maps. Each nonzero word in that image occurs $`2^{K-h}`$ times, and zero occurs once fewer among the nonzero directions. For the right side the program directly sums word values, signs and the three-factor expression defining $M$. The calculations use a common integer scale and no roundoff. The two routes agree both before and after the centered zero-word removal for every $K\le b\lt N$ at $(N,K)=(5,2),(6,3),(7,4),(8,4)$, giving 26 comparisons. The script uses the subspace iterator from [moments.py](moments.py).
