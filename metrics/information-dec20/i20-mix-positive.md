# A linear weak-bias obstruction for unrestricted visible pairwise mixtures

MIX · i20-mix-positive · Parent [weak-bias slope reduction](i20-mix-weak.md) at `1596672cf`. [Bounded interactions](i20-mix-small.md) required small cross terms for the sharp initial slope. Here every interaction is arbitrary. Handwritten proof with [partial Lean verification](i20-mix-positive.lean). No change to any class obligation or priority claim.

## Result

Let $q$ be any Gibbs law on $`N=3n`$ signs with arbitrary unary fields and pair interactions on the complete graph. All sites are visible. For disjoint triples let $`s_i`$ be the product of their three signs and let $U$ be uniform. In nats,

```math
 \frac{3}{8}\sum_{i=1}^n |\mathbb E_q s_i|
 \le D(q\Vert U). \qquad (1)
```

The inequality extends to limits of positive laws. The [slope reduction](i20-mix-weak.md#turning-small-divergence-per-triple-into-exact-gibbs-comparisons) now gives $`c_\infty\ge3/8`$. With target parity mean $`\rho>0`$, independent triples uniform within each parity and total reverse second moment at most two, the minimum mixture count $`M_n`$ therefore satisfies

```math
 \liminf_{n\to\infty}\frac{\log M_n}{n}
 \ge \frac{3}{8}\rho-
 D\left(\mathrm{Ber}((1+\rho)/2)\Vert\mathrm{Ber}(1/2)\right).
```

In particular the lower bound is at least $`\rho/4`$ for $`0\lt\rho\le1/5`$, since the subtracted term is at most $`\rho^2/(2(1-\rho^2))`$ by integrating its second derivative. This answers the positive-slope question. The exact dense slope between $`3/8`$ and $`c_1`$ remains unknown.

## Why exposing the entire complement can overcharge

Take even $n$, write $`N=3n`$, and use log weight $`-N(\sum_j x_j)^2`$. All interactions are pairwise. The balanced slice has at least $`2^N/(N+1)`$ configurations and is conditionally uniform. Its complement has probability at most $`(N+1)e^{-4N}`$, so the entropy deficit is $`O(\log N)`$. Nevertheless knowing all other bits predicts a given bit except on the rare complement. Even knowing the other triples predicts the **sum** on the last triple. At most three patterns give any fixed sum. Thus the sum of full conditional triple deficits is linear, by conditioning additionally on the balance indicator at cost at most its binary entropy per triple. A random exposure pays only the total $`O(\log N)`$ by the chain rule but does not leave pairwise marginals at every step. This example has zero odd moments by symmetry. The next argument exposes a different object and retains pairwise structure.

## Two independent copies and their agreement mask

Draw $`X,X'`$ independently from $q$ and set $`Z_j=X_j X'_j`$. At fixed $`Z=z`$, the log weight of $X$ up to a constant is

```math
 \sum_j h_j(1+z_j)x_j+\sum_{j\lt k}J_{jk}(1+z_jz_k)x_jx_k .
```

The agreeing and disagreeing coordinates are conditionally independent. The disagreeing coordinates are invariant under simultaneous sign reversal because their fields vanish. Also $`(X,X')\leftrightarrow(X,Z)`$ is bijective. Consequently, writing $`\mu`$ for the uniform law on **three bits**,

```math
 \sum_i\mathbb E_Z D(\mathcal L(X_i\mid Z)\Vert \mu)
 \le N\log2-H(X\mid Z)
 =2D(q\Vert U)-D(\mathcal L(Z)\Vert U)
 \le2D(q\Vert U). \qquad (2)
```

Here $`X_i`$ in the divergence denotes the entire triple. The first step is conditional subadditivity.

This split is related to the two-replica overlap domains in [Houdayer, arXiv:cond-mat/0101116v3, 28 May 2001, section 2.1](https://arxiv.org/pdf/cond-mat/0101116v3#page=2). That construction uses energy-preserving cluster moves. Our proof uses the elementary conditional law directly and derives a signed entropy bound. The source is background only.

## Charging one triple

Fix a triple and orient its parity sign $s$ by an optional overall minus sign so $`m=\mathbb E s\ge0`$. Write $p$ for its marginal. Partition the mask outcomes by the number of disagreements on the triple.

**One or three.** The conditional expectation of $s$ vanishes by reversal of all disagreeing signs.

**Two.** At fixed mask the conditional mean factors up to sign as $ab$, where $a$ is the mean agreeing sign and $b$ is the mean product of the two disagreeing signs. Under uniform these two statistics are independent fair signs. Under the conditional law they are independent by the split. Thus by data processing the local conditional divergence is at least $`g(a)+g(b)\ge(a^2+b^2)/2\ge|ab|`$, where $g$ is the binary divergence to a fair sign at the indicated mean. The middle inequality follows from $`g''\ge1`$ and $`g(0)=g'(0)=0`$.

**Zero.** Let $A$ be the event of agreement on all three coordinates. Then $`w=\Pr(A)=\sum_x p(x)^2`$ and the conditional law on the triple given only $A$ is $`r(x)=p(x)^2/w`$. Its signed contribution is

```math
 \mathbb E[s\mathbf1_A]
 =\sum_x s(x)p(x)^2
 =m/4+\sum_x s(x)(p(x)-1/8)^2
 \le m/4+w-1/8 .
```

The excess is paid for entirely on this event. Indeed

```math
 wD(r\Vert \mu)=w\log(8w)+2wD(r\Vert p)
 \ge w\log(8w)\ge w-1/8 .
```

By convexity $`wD(r\Vert \mu)`$ is at most the expected local divergence on $A$ when conditioning on the full mask, including the weight of $A$. Thus the two charges use disjoint events. Adding all cases gives $`3m/4`$ at most the expected local conditional divergence. Sum and use (2) to prove (1).

## Verification boundary

[PairwiseCollision.parity_collision](i20-mix-positive.lean) proves the signed all-agree inequality for a positive normalized eight-point vector, balanced signs bounded above by one, and a positive supplied sum of squares. It calls `collision_entropy` for the weighted divergence lower bound. This does not formalize the mask decomposition, entropy chain rules, two-disagreement bound or operational slope reduction. Both declarations reported only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, prebuilt imports and `lean --trust=0 -DwarningAsError=true`. Replay using `lake env lean` with those flags and the absolute source path from the pinned Mathlib environment.
