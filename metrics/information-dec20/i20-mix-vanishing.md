# The first component transition for vanishing parity bias

MIX · i20-mix-vanishing · [Two-copy inequality](i20-mix-positive.md) · [Fixed-bias slope](i20-mix-weak.md) · [Envelope](../../branches/pairwise-menus-for-positive-triples.md). Handwritten proof. All components are visible pairwise Gibbs laws on all $3n$ signs with unrestricted real parameters. Charge the number of mixture labels with arbitrary nonnegative weights summing to one. The target $P$ has iid triples, parity mean $`\rho>0`$ and uniform conditional on parity. Use nats and global cost $`C(P,Q)=\sum P^2/Q`$.

Set $`\ell=\log(1+\rho^2)`$, $`\Delta=n\ell-\log2`$ and $`t=2\mathrm{arctanh}(\rho)`$. Let $M$ be the least count for cost at most two. The following bounds are uniform for $`0\lt\rho\le1/50`$.

- If $`\Delta\le0`$, then $`M=1`$. If $`0\lt\Delta\le\ell`$, then $`M=2`$ exactly.
- For all $`\Delta>0`$,

```math
 \max\{\log2,\Delta/(8t)\}\le\log M
 \le O\big(1+\Delta/\rho+\log(1+\Delta/\rho^2)\big).
```

Thus for $`\rho\to0`$ the order is $`n\rho`$ in log count when $`n\rho^2\to\infty`$. It is $`\sqrt n`$ when $`n\rho^2`$ tends to any fixed value strictly above $`\log2`$. More generally the order is $`\Delta/\rho`$ for $`\Delta\ge\rho\log(1/\rho)`$, and constant for $`0\lt\Delta=O(\rho^2)`$. The bounds leave a logarithmic factor in part of the shrinking interval between those regimes.

## A fractional moment converse with no asymptotic remainder

Write $T$ for the sum of parity signs and $U$ for uniform. For $`0\le h\le1/20`$ write $`P_h\propto U\exp(hT)`$, with bias $`b=\tanh h`$. We will prove for every positive pairwise $q$

```math
 \mathbb E_{P_h}(q/U)^{1/(1+8h)}\le1. \qquad (1)
```

This gives a particularly simple test for the mixture. The normalized law proportional to $`P^2/U`$ is $`P_t`$ and the normalizer is $`e^{n\ell}`$. At $`\alpha=1/(1+8t)`$, subadditivity of the power gives $`\mathbb E_{P_t}(Q/U)^\alpha\le\sum_j w_j^\alpha\le M^{1-\alpha}`$. Jensen for the negative power yields

```math
 C(P,Q)=e^{n\ell}\mathbb E_{P_t}(U/Q)\ge e^{n\ell}M^{-8t}. \qquad (2)
```

Uniform attains the one-law optimum. For one law the same lower bound follows for all biases by Jensen because $`P_t`$ and $U$ match all unary and pair means of signs. One can remove one factor of $`e^\ell`$ from the cost exactly by simulating a single triple with two components and using uniform elsewhere. Indeed the average over $`\sigma=\pm1`$ of the density ratios $`(1+\sigma\sqrt\rho\,x)(1+\sigma\sqrt\rho\,yz)`$ on the three signs is $`1+\rho xyz`$, and each product is positive pairwise. This proves both exact count statements.

## A conditional correlation estimate

Consider two sectors of signs and a reference law $R$ proportional to uniform times $`\prod_{i=1}^k(1+\lambda A_i B_i)`$ for $`0\le\lambda\lt1`$. Each $`A_i`$ is a sign in the first sector and each $`B_i`$ a product of two signs in the second, on disjoint triples. A law $L$ is obtained by multiplying $R$ by a function of the first sector times a function of the second and normalizing. Then

```math
 \left|\sum_i\mathbb E_L A_iB_i-k\lambda\right|
 \le\frac{1+\lambda}{1-\lambda} D(L\Vert R). \qquad (3)
```

To see this put $`r=\sqrt\lambda`$ and introduce independent fair signs $`C_i`$ under the reference. Given them, draw $`A_i,B_i`$ independently with means $`rC_i`$ and otherwise use uniform conditional on these outputs. This realizes $R$ and makes the two sectors independent given $C$. Extend $L$ by the same two multiplying functions. Its divergence is unchanged, its sectors are still conditionally independent, and the conditional law of $C$ given both sectors is unchanged. In particular $`\mathbb E[C_i\mid A,B]=r(A_i+B_i)/(1+\lambda)`$. Expansion gives

```math
 \mathbb E_L (A_i-rC_i)(B_i-rC_i)
 =\frac{1-\lambda}{1+\lambda}(\mathbb E_L A_i B_i-\lambda).
```

Given $C$, the left side before averaging factors into the product of two conditional mean shifts. Half their summed squares bounds the absolute product and is at most the sum of the two binary divergences by Pinsker. Sum over $i$, using conditional product structure of the reference outputs, data processing and the divergence chain rule. This proves (3). These extra signs are a proof device only.

## The tilted entropy estimate

Let $u$ be any law proportional to $`P_h`$ times a positive visible pairwise law, and put $`D=D(u\Vert P_h)`$. We claim

```math
 |\mathbb E_u T-nb|\le5D. \qquad (4)
```

Use two independent copies from $u$ with agreement mask $Z$ as in [the zero-tilt proof](i20-mix-positive.md#two-independent-copies-and-their-agreement-mask). Compare with the corresponding pair of independent copies from $`P_h`$. At a fixed mask the ratio of conditional laws is proportional to a function on agreeing bits times one on disagreeing bits, by cancellation of the crossing terms. The expected conditional divergence is at most $2D$ by the chain rule.

Odd disagreement counts on a triple still contribute zero by swapping the copies. All-agree triples under the conditional reference are tilted by $2h$ entirely in the first sector. Absorb this factor into the common reference on the first sector for the latent-sign argument of (3). It uses disjoint sites, so it changes none of the reference output or conditional independence properties. Two-disagreement triples have exactly the interactions in (3) with $`\lambda=\tanh(2h)=2b/(1+b^2)`$. Thus their total contribution differs from $`\lambda`$ times their expected number by at most $`2D(1+\lambda)/(1-\lambda)`$.

For a single triple let $p$ be its marginal under $u$, let $`a(x)=(1+bs(x))/8`$ be its reference marginal, write $`d=p-a`$ and $`m=\sum s p`$. The all-agree contribution and the probability of two disagreements respectively are

```math
 \begin{aligned}
 \sum_x s(x)p(x)^2
 &=m/4+\sum_x s(x)d(x)^2,\\[0pt]
 \sum_{x,y:\,\mathrm{dist}(x,y)=2}p(x)p(y)
 &=3(1+b^2)/8+(3b/4)(m-b)
 +\sum_{x,y:\,\mathrm{dist}(x,y)=2}d(x)d(y).
 \end{aligned}
```

The second expansion uses the three neighbors of the same parity. The first error is at most $`\|d\|_1^2/2`$ because $d$ sums to zero, and the second at most $`\|d\|_1^2`$. These are bounded by $`D(p\Vert a)`$ and $`2D(p\Vert a)`$ respectively. The marginal divergences sum to at most $D$. Combining all masks and subtracting the exact reference equality yields

```math
 \tfrac34(1-\lambda b)|\mathbb E_u T-nb|
 \le\left(1+2\lambda+2\frac{1+\lambda}{1-\lambda}\right)D .
```

Since $`\lambda\le1/10`$ and $`b\le1/20`$, this proves (4).

## Integration

For $`A=1+8h`$ define $`\Phi(h)=A\log\mathbb E_{P_h}(q/U)^{1/A}`$. Normalize the integrand against $`P_h`$ to obtain $u$. This law has exactly the form needed for (4). Differentiation gives

```math
 \Phi'(h)=A(\mathbb E_u T-nb)-8D(u\Vert P_h)\le0
```

since $`5A\le7`$. At zero $`\Phi=0`$, proving (1).

## Upper bound just above the first transition

Suppose $`0\lt\Delta\le1/1000`$. Put $`k=\lceil4\Delta/\rho^2\rceil`$ and $`d=k\rho^2\le0.005`$. Then $`k\le n`$ since $`n\rho^2\ge\log2`$. Use uniform on the last $`n-k`$ triples.

On the first $k$ triples draw independent uniform $`\sigma_i=\pm1`$ and take the product of the two-component factors used above, denoting the resulting ratio to uniform by $`V_\sigma`$. Average each draw with the opposite signs $`-\sigma`$ on all $k$ triples, and average $N$ such independent pairs to form $V$. At fixed word put $`a_i=1+\rho x_iy_iz_i`$ and $`b_i=\sqrt\rho(x_i+y_iz_i)`$. Then $`V_\sigma=\prod_i(a_i+\sigma_i b_i)`$ and $`\mathbb E V=W=\prod_i a_i`$. Opposite draws cancel every term with odd label degree. Orthogonality of distinct monomials gives

```math
 \mathrm{Var}(V)\le\frac{1}{N}
 \sum_{j=2}^k\binom{k}{j}(4\rho)^j(1+\rho)^{2(k-j)}
 \le\frac{8(k\rho)^2 e^{6k\rho}}{N}.
```

Take $`N=\lceil80 k e^{6k\rho}\rceil`$ to make this at most $`d/10`$. With $`b=\tanh t=2\rho/(1+\rho^2)`$, the following estimates hold on the first $k$ triples under $`P_t`$.

```math
 \begin{aligned}
 \mathbb E_{P_t}W&=(1+b\rho)^k\ge1+1.99d,\\[0pt]
 \mathbb E_{P_t}(W-1)^2
 &=(1+2b\rho+\rho^2)^k-2(1+b\rho)^k+1
 \le e^{5d}-1-3.98d\le1.2d .
 \end{aligned}
```

For the last step use $`e^{5d}\le1/(1-5d)`$. Add uniform with weight one half, giving ratio $`(1+V)/2`$. For $`V\ge0`$, $`2/(1+V)\le1-(V-1)/2+(V-1)^2/2`$. Averaging over the random list and $`P_t`$ gives a cost ratio to $`e^{n\ell}`$ at most $`1-0.345d\le e^{-\Delta}`$. Some list thus achieves cost at most two with at most $`2N+1`$ components. Its log count is $`O(1+k\rho+\log k)`$.

If $`\Delta>1/1000`$, use the [archived envelope construction](../../branches/pairwise-menus-for-positive-triples.md#sampling-a-finite-menu-and-normalizing-its-weights) on all triples. The log count is $`O(\log n+n\rho)`$ since $`1-((1-\rho)/(1+\rho))^4\le8\rho`$. Here $`n\rho=O(\Delta/\rho)`$ and $`\log n=O(n\rho)`$, as required.

## Scope

The agreement proof at zero tilt alone permits an additive error of order $`\sqrt n`$ under a constant posterior divergence, obscuring the critical coefficient. Centering the two-copy identity at the tilted product removes this loss. Formula (2) holds for arbitrary mixtures including limits by continuity whenever the final proposal has full support. The upper construction uses only components that factor by triple. A sharper count inside the remaining transition interval would require an upper construction avoiding the list size proportional to $k$ or a converse beyond the fractional moment bound.

## Formal coverage

[MatchedSigns](i20-mix-vanishing.lean) checks the common-sign residual identity after substitution of its conditional mean, the weighted shift estimate given the residual and binary entropy inputs, and the constants in (4) given the preceding charge. The probability constructions, entropy and conditional mean premises, integration and list construction remain handwritten. Lean 4.19.0 with prebuilt Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only `propext`, `Classical.choice` and `Quot.sound` for all three declarations. Replay with `lake env lean --trust=0 -DwarningAsError=true` and the absolute file path in that environment.
