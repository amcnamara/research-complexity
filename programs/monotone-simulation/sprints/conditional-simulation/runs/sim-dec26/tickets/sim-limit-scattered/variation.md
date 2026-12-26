# Total variation of the output averaged on weight layers

**LIMIT · candidate lemma.** Take $`N`$ input bits and leave $`F=\Theta(N)`$ arbitrary coordinates free, pinning the rest to constants. Write $`\ell=\log_2 N`$, $`q=\lfloor\ell\rfloor`$ and $`R=\ell^{3/2}`$. Use one input-independent law of binary AND, OR and unary NOT circuits. Count every NOT including input inversions, with at most $`q`$ per draw. For every prefix of earlier NOT answers in a fixed topological ordering, the next NOT input has a positive unbounded-fan-in description of depth at most two. The mean binary size and mean total description size over all prefixes, including unreachable ones, are polynomial. Constants, wires, sharing and fan-out are free. The continuation after the NOT outputs are fixed is positive with unrestricted depth.

Let $`g(k)`$ be the mean output under this law and an independent uniform subset of size $`k`$ of the free coordinates. Fix $`0\lt\sigma\lt1/2`$. Uniformly in the pins,

```math
\sum_{\lceil\sigma F\rceil\le k\lt\lfloor(1-\sigma)F\rfloor}
       |g(k+1)-g(k)|=O_\sigma(R). \qquad (1)
```

Constants can depend on the size bounds and the linear fraction of coordinates. The pins and circuit law remain fixed throughout the sum. The distinction between the variation of a slice mean and the number of changes along a random chain matters. An unsigned charge for all guard pivots gives only $`O(\ell^2)`$ here.

## Reading the guards

Replace draws of combined cost above $`N^A`$ by zero for a fixed $`A`$ large enough that this costs at most $`N^{-6}`$ in probability. The left side of (1) changes by at most $`2FN^{-6}`$. Fix one surviving draw with output $`y`$ and transcript $`T`$ of successive NOT inputs. All estimates below are uniform in this draw.

Generate $`X`$ by independent bits on the $`F`$ positions, with common bias $`p\in[\rho,1-\rho]`$, $`\rho=\sigma/2`$. Independently retain each position with final probability $`\theta=\Theta_\sigma(1/\ell)`$. Reveal the other bits and compute $`T`$ by adaptively querying a set $`Q`$ of distinct retained positions. Write $`\mathbb E_p`$ for averaging bits and masks. The [stopped procedure (3)](../sim-limit-raw/reads.md#which-positions-to-charge) at `4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d` gives

```math
\Pr_p(|Q|\gt C\ell)=O(N^{-6}),\qquad \mathbb E_p |Q|=O(\ell). \qquad (2)
```

Here is the adjustment for this bias range. In the [adaptive switching code (14)](../sim-limit-adaptive/influence.md#switching-along-the-path) at `dc9018452b80c90e65647525126fa18dd97fe2f2` each newly fixed bit has likelihood ratio at least $`\rho/(2t)`$ for retention $`t\le1/2`$. The record count $`4^q(8w)^r`$ at $`r`$ queries of width-$`w`$ tests therefore gives base $`16tw/\rho`$. Use $`t=\rho/512`$ at width one to turn all bottom gates into decision trees of depth at most $`w=C_A\lceil\ell\rceil`$ by a union bound, with failure probability $`O(N^{-6})`$. Convert the parent tests to width-$`w`$ DNFs or CNFs and use a second mask with $`t=\rho/(512w)`$. The final depth tail on first-stage success is bounded by $`4^q\sum_{r\ge j}32^{-r}`$ from depth $`j`$ onwards. Always sample both masks. On first-stage failure read every remaining live bit. This proves (2). No limit is imposed on the number of unread bits used by the output.

Put $`r_e=\Pr(e\in Q\mid X)/\theta`$, and let $`\Delta_e y`$ denote the value at setting one minus the value at setting zero. With masks fixed, membership in $`Q`$ is unchanged when only $`X_e`$ changes. If $`e`$ is live, the two paths agree up to the first query there or terminate together. Otherwise membership is false. Thus $`r_e`$ is independent of its own bit, lies in $`[0,1]`$ and equals one whenever toggling $`e`$ changes $`T`$. It follows that

```math
(1-r_e)\Delta_e y\ge0. \qquad (3)
```

The continuation can depend arbitrarily on the transcript.

## Moving the multiplier past a read

For **any** function $`f`$ of weight with $`|f|\le1`$, even alternating at every step, we claim

```math
\left|\mathbb E_p\sum_e r_e f(|X|-X_e)\Delta_e y\right|=O_\sigma(R). \qquad (4)
```

The same holds with $`f(|X|)`$ since averaging over $`X_e`$ on the left then replaces $`f(k)`$ by $`(1-p)f(k)+pf(k+1)`$. The estimate is pointwise in $`p`$.

Pair the two settings at each position, writing $`K=|X|`$. Own-bit invariance gives

```math
\theta p(1-p)\mathbb E_p\sum_e r_e f(K-X_e)\Delta_e y
=\mathbb E_p\left[y(X)\sum_{e\in Q}(X_e-p) f(K-X_e)\right]. \qquad (5)
```

If all multipliers on the right were $`f(K)`$, the absolute value would be at most $`\sqrt{p(1-p)\mathbb E_p|Q|}=O(\sqrt\ell)`$. Indeed each newly read bit is fresh, and the centered read sum has that second moment before the square root by conditioning at each step. The actual correction to this common multiplier is

```math
(1-p)\mathbb E_p\left[y(X)\left(\sum_{e\in Q}X_e\right)
                                (f(K-1)-f(K))\right]. \qquad (6)
```

A pointwise bound on the last difference would lose the square root. Instead condition on the masks, fixed bits and **leaf of the query tree**. This fixes the number of read ones and leaves $`a`$ unread live bits with the original product Bernoulli law at bias $`p`$. The transcript is fixed. Hence the conditional output mean $`u_j`$ given $`j`$ unread ones is increasing in $`j`$, by the coupling that adds a uniformly chosen zero. It lies in $`[0,1]`$.

Write $`b_j=\Pr(\mathrm{Bin}(a,p)=j)`$ extended by zero, and extend $`u`$ constantly past each endpoint. With $`c`$ revealed or read ones, summation by parts gives

```math
\begin{aligned}
\left|\sum_j b_j u_j(f(c+j-1)-f(c+j))\right|
&\le\sum_j |b_j u_j-b_{j-1}u_{j-1}|\\[0pt]
&\le\sum_j |b_j-b_{j-1}|
\le\frac1{\sqrt{(a+1)p(1-p)}} .
\end{aligned} \qquad (7)
```

The function $`f`$ can be extended arbitrarily in $`[-1,1]`$. Every decrease of the product is at most the positive part of the corresponding decrease of $`b`$, and both sequences have zero outer endpoints. Thus twice the sum of decreases equals the full variation for each. For the last inequality use

```math
b_j-b_{j-1}=\frac{(a+1)p-j}{(a+1)p(1-p)}
            \Pr(\mathrm{Bin}(a+1,p)=j)
```

and Cauchy–Schwarz. Parity on the unread bits instead gives variation one for the tilted masses at $`p=1/2`$ and $`a\ge1`$, so a general bounded response cannot justify this step.

Except with probability $`O(N^{-6})`$, at least $`F\theta/2`$ bits survive by a binomial tail and at most $`C\ell`$ are read by (2). Both conditions are determined at the leaf. Then $`a\ge F\theta/3`$ eventually. Hence (6) costs at most $`O_\sigma(\ell/\sqrt{F\theta}+FN^{-6})=o(1)`$ before division. Combining with (5) proves (4) since $`1/\theta=O_\sigma(\ell)`$.

## From a signed sum to layer variation

Take $`g`$ for this draw. Let $`D`$ be the indices in (1) with $`\delta_k=g(k+1)-g(k)\lt0`$ and set $`f(k)=[k\in D]`$. By (3) and (4),

```math
-O_\sigma(R)\ \le\ \mathbb E_p\sum_e f(K-X_e)\Delta_e y
    =F\sum_{k\in D}\Pr(\mathrm{Bin}(F-1,p)=k)\delta_k . \qquad (8)
```

For the equality, take a uniform distinguished position, then a uniform subset of size $`k`$ of the others. Adding the distinguished position couples uniform layers $`k`$ and $`k+1`$. The factor $`F`$ accounts for summing over all positions.

For each such $`k`$ the integral of its coefficient over $`[\rho,1-\rho]`$ is at least $`1/2`$ for large $`F`$. The coefficient is the density of the point of rank $`k+1`$ in increasing order among $`F`$ independent uniform points on the unit interval. Each excluded tail would require a binomial count to deviate from its mean by a fixed fraction of $`F`$. All terms on the right have one sign, so integrating (8) bounds the sum of decreases by $`O_\sigma(R)`$. The net change over the interval is at most one. This proves (1) for each surviving draw, hence for the mixture by the triangle inequality and the truncation bound.

## Checks and scope

[Variation.lean](Variation.lean) checks the product decrease, finite weighted shift (7) through its second inequality with zero-sum differences, the scalar pairing in (5) and the last variation deduction conditional on the integrated bound. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero with warnings fatal reported only propext, Classical.choice and Quot.sound. [variation.py](variation.py) checks 1,024 mask and input pairs of an adaptive two-test example. Among 192 bias and selector tests, 180 required a nonzero shift correction. It also checks 8,840 threshold responses on unread bits, the binomial identity and the parity control. The probability estimates, query-tree analysis and application to circuits are hand proofs.

Compare [Boppana, 1997](https://www.sciencedirect.com/science/article/pii/S0020019097001312) on average sensitivity with bounded depth for the entire circuit, and [Rossman, Lemmas 4.1–4.2](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=3) on restriction estimates. The present proof uses the adaptive query bound only on the tests. It needs both the signed read estimate and the shift on unread bits for arbitrary choices of decreasing steps. Priority and independent review remain open.
