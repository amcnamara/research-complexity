# A size bound without a consistency assumption on the changes

**TENSOR · signed · author deduction.** Here the [destination errors](destinations.md) can be arbitrary. The price is based on a second moment of a gate's **whole** contribution together with the distribution of the subspaces used. Both factors can change. In contrast to the [one-order projection bound](https://github.com/amcnamara/research-complexity/blob/9087907f83b202199f596ee833d80ce5690688dc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/order-span/metric.md), the mixed scalar test can have exponential tails on the scale of the test itself. An entropy-only projection estimate fails even on lines.

## Simultaneous inequality

Use independent uniform binary banks in [the comparison table](crossed.md). The graph is deterministic. The distribution tests its behavior without giving it random inputs besides the specified bank settings. Let $Z$ have entry

```math
   Z_{ij,ab}=\sigma_{ia}\tau_{jb},\qquad
   \sigma=2A-\mathbf1,\quad \tau=2C-\mathbf1 .
```

For matrices in these coordinates let $`W(T)`$ be the rearrangement with row $ia$ and column $jb$. Write $`N_0=tqm^2=de`$. The mixed sign test kills **every** additive function of the individual banks in expectation. Direct multiplication gives

```math
   \mathbb E\langle Z,M\rangle=N_0/4,\qquad
   \|Z\|_F^2=N_0,\qquad
   \mathbb E\langle Z,T\rangle^2=\|T\|_F^2                                  \qquad (24)
```

for fixed $T$. In the last identity only equal left and equal right bits survive.

Allow $`\widehat M=F(A)+H(C)+\sum_g T_g`$ with error $`\rho^2=\mathbb E\|\widehat M-M\|_F^2`$. Each physical label has its own finite list of fixed linear subspaces of the entire matrix space. At each setting let it choose one containing $`T_g`$, with no limitation on its dependence on the banks, other choices or tie resolutions. For each used entry $S$ of a list write $`\pi`$ for its selection probability at that label and set

```math
 \begin{aligned}
 k&=\dim S,\qquad
 \lambda=\sup_{T\in S,\ \|T\|_F\le1}\|W(T)\|_{\rm op}\le1,\\[0pt]
 B(S,\pi)&=\min\left\{N_0,\inf_{p=1,2,\ldots}
     \left[\pi^{-1}\prod_{i=0}^{p-1}(k+2i)(1+2i\lambda^2)\right]^{1/p}\right\},\\[0pt]
 a_g^2&=\mathbb E\|T_g\|_F^2,\qquad
 b_g^2=\sum_{\text{entries at }g}\pi B(S,\pi).
 \end{aligned}
```

Zero probability entries are omitted. The case of no restriction is one entry equal to the full space. With these definitions

```math
 \boxed{\displaystyle
       N_0/4-\sqrt{N_0}\,\rho\ \le\ \sum_g a_g b_g .}                       \qquad (25)
```

One can also use the square root of the dimension of any fixed space containing all the contributions of label $g$ in place of $`b_g`$, taking the smaller bound separately at each label. This includes one fixed unit input row with arbitrary output, at cost $`\sqrt d`$.

## Projection proof

Let $`\gamma_p`$ be the $`2p`$ moment of a scalar standard normal. For a unit Frobenius matrix $T$ in $S$ write $`W=W(T)`$. In the scalar test $`\sigma^\top W\tau`$ the signs are flattened. Replacing them individually by independent standard normals only increases the even moment. Indeed conditional on all other factors one expands $`(a+bx)^{2p}`$, with nonnegative even coefficients, zero odd moments and normal even moments at least those of a sign. Integrating one Gaussian bank gives

```math
      \mathbb E\langle Z,T\rangle^{2p}
       \ \le\ \gamma_p\,\mathbb E\|W Y\|^{2p}
       \ \le\ \gamma_p\prod_{i=0}^{p-1}(1+2i\lambda^2)
```

for a fresh standard Gaussian vector $Y$. Indeed diagonalize the squared norm as $`R=\sum_j c_j Y_j^2`$, with $`\sum c_j=1`$ and $`0\le c_j\le\lambda^2`$. Integrating by parts against the normal density gives, for $`i\ge1`$,

```math
    \mathbb E R^{i+1}
     =\mathbb E R^i+2i\,\mathbb E\Big[R^{i-1}\sum_j c_j^2 Y_j^2\Big]
     \le(1+2i\lambda^2)\mathbb E R^i .
```

For $`i=0`$ the base moment is one. Compare the general two-scale tail in [Rudelson and Vershynin, Theorem 1.1](https://arxiv.org/pdf/1306.2872#page=2) on the symmetric block matrix with off-diagonal blocks $`W/2,W^\top/2`$ and zero diagonal blocks. We use the elementary product estimate above to keep its normalization.

Let $`P_S`$ denote orthogonal projection and $U$ an independent standard Gaussian in $S$. For nonzero $k$, average the scalar bound at $`T=U/\|U\|`$, with weight $`\|U\|^{2p}`$. Conditioning in the reverse order gives

```math
  \gamma_p\mathbb E\|P_S Z\|_F^{2p}
  =\mathbb E\langle Z,U\rangle^{2p}
  \le\gamma_p\prod_{i=0}^{p-1}(k+2i)(1+2i\lambda^2).                       \qquad (26)
```

The radial moment follows from the same integration by parts with $k$ coefficients equal to one. The zero space is immediate. On the event of choosing $S$ the conditional second moment of the projection is bounded by $`B(S,\pi)`$ by taking roots of order $p$ and using (24). Thus the unconditional second moment of the selected projection is at most $`b_g^2`$. A fixed larger space uses (24) on any orthonormal basis. Cauchy–Schwarz applied to $`\langle P_S Z,T_g\rangle`$ and to the approximation error proves (25).

For a menu of at most $K$ spaces, all of dimension at most $k$ and parameter at most $`\lambda`$, one may instead bound the $`2p`$ moment of the largest projection by $K$ times the bound in (26) after dividing out $`\gamma_p`$. With $`p=\max(1,\lceil\ln K\rceil)`$ this gives

```math
              b_g^2\ \le\ \exp(1)(k+2p)(1+2p\lambda^2).                   \qquad (27)
```

Indeed the definition itself permits this estimate by summing $`\pi^{1-1/p}`$ over the menu and using concavity, with the count bound for $`p=1`$.

## Physical consequences

These tests on one graph use $`\rho=0`$.

* With a fixed backward reference in (4) of [the physical table](crossed.md), take $`T_g`$ to be the **sum** of the two slot products at label $g$. With a fixed forward reference take the negative of the other pairing, so at most one slot contributes per label. The constant reference matrix goes into $F$. The two estimates are simultaneous, and one must not add their gate counts.
* Alternatively eliminate raw pivots as in (6) there. The same elimination before taking mixed differences contributes only functions of one bank at a time from the other raw columns, by (3). Take $`T_g`$ equal to the outer product of the actual backward row and the fixed remaining raw row. For all these applications one may first move any additive single-bank terms per gate into the free functions. In particular one may center each contribution by subtracting its two conditional means and adding its overall mean, then cost the spaces containing the resulting contributions.
* If a gate uses a fixed unit input row $b$ and an output subspace of dimension $k$, its matrix subspace has dimension $k$ and $`\lambda\le\|\mathop{\mathrm{mat}}\nolimits(b)\|_{\rm op}`$ where the row is written as an $m$ by $m$ matrix. Indeed the rearrangement of an outer product is a Kronecker product of the two reshaped factors. Reciprocal rescaling of factors changes none of the charges.

For the fixed forward reference, the fixed-space bound gives $`\sum_g a_g\ge m^2\sqrt{tq}/4`$ without any restriction on sizes or menus. In balanced sizes this forces average contribution of order at least $`n/\log n`$ on a graph of counting-scale size. More sharply, for polynomially many lines per gate, (27) gives $`\sum_g a_g=\Omega(n^4/\log n)`$. Thus average $`a_g=O(n)`$ already implies $`G=\Omega(n^3/\log n)`$, regardless of interference. If the relevant $`\lambda`$ are $`O(1/\sqrt{\log n})`$, the logarithm in the last denominator improves to its square root. These conclusions still hold for coefficient error $`\rho\le(1-\epsilon)\sqrt{N_0}/4`$ for fixed $`\epsilon\gt0`$. A bounded scalar error on all real prices gives exact homogeneous support. No transfer from a finite price box alone is claimed.

## Why ordinary entropy can lose

Choose $l$ bits in each sign bank and take a unit test with rearrangement equal to the product of those sign vectors divided by $l$ on that square and zero elsewhere. It is chosen from at most $`2^{2l}`$ fixed lines. Its inner product with $Z$ is $l$ identically. Even the fixed all-positive choice achieves $l$ with probability at least $`4^{-l}`$, by taking these signs positive. Hence dimension one and a logarithm of the count do not suffice to bound the **squared** projection. Taking bits in fixed left and right rows also makes the test an outer product in the original coordinates. For powers of two $l$ one can activate this choice only when $`\log_2 l`$ independent unused bits have a designated pattern, choosing the zero space otherwise. Entropy is at most $`\ln 2+2\ln 2`$, yet the expected squared projection is $l$. This concerns the projection step with both factors allowed to change. It does not give a small signed graph for the target.

In the [tractable product](control.md), a data row can record $d$ independently varying coordinates in its mixed response. A full-dimensional fixed space already gives cost $`\sqrt d`$ there. Conversely a supplied signed graph can inflate cancelling terms, as in the [square control](https://github.com/amcnamara/research-complexity/blob/9087907f83b202199f596ee833d80ce5690688dc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/order-span/controls.md#a-change-of-continuation-with-identical-winning-vertices). No theorem here bounds either the response sizes or the menus of a minimum redesign.
