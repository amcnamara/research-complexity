# A shorter stage bound by interpolation

**Second calculation for the same claim.** One may replace $M$ in the [choice of exponent](proof.md#choosing-the-exponent-before-the-walk) by $`2^{96K}`$ with $`K=10^{10}`$. This improves the exponent but leaves it far below the [square-root limit](controls.md). The [original argument](tails.md#a-bounded-number-of-stages) suffices for existence and does not use this section.

We bound the gains of **all** alternating forecasts by considering one power series. The projections can change arbitrarily at each stage, subject to nesting on both sides. No estimate here depends on how the additional messages are selected.

## Nested spaces

Take the direct sum of two copies of the space of square-integrable vector functions on the underlying input law. Put $`v=(f,0)`$ with $`\|v\|\le1`$. Write $S$ for the self-adjoint isometry interchanging the two components. At transcript $t$, let $`\Pi_t`$ be orthogonal projection onto the direct sum of functions of the supplier variable in the first component and of the observer variable in the second. These subspaces are nested as $t$ increases. They all contain $v$.

Put $`v_{t,j}=(\Pi_t S)^j v`$. Its occupied component is exactly the old forecast $`F_j`$ at stage $t$. Consequently

```math
g_{t,j}=(\Pi_{t+1}-\Pi_t)S v_{t,j},\qquad
\|g_{t,j}\|^2=a_{t,j},
```

where $`a_{t,j}`$ is the squared change when the old forecast is projected onto the new opposite information. In particular $`\|g_{t,j}\|\le1`$.

Use real $`|z|\le r=2^{-12}`$ and $`B_z=I-zS`$. This operator defines an inner product with squared norm between $`1-r`$ and $`1+r`$ times the original squared norm. The convergent series

```math
u_t(z)=\sum_{j\ge0} z^j v_{t,j}
```

lies in the current subspace and satisfies $`\Pi_t B_z u_t=v`$. Thus $`u_{t+1}-u_t`$ is orthogonal to the old subspace in this inner product. This is the usual nested Galerkin identity, as in [Carstensen, Feischl, Page and Praetorius, v1, equations (3.13) and (3.14)](https://arxiv.org/pdf/1312.1171v1#page=16). For any $m$ stages, Pythagoras and $`\|u_m\|\le1/(1-r)`$ give

```math
(1-r)\sum_{t=0}^{m-1}\|u_{t+1}-u_t\|^2
\le\langle u_m,B_z u_m\rangle=\langle u_m,v\rangle\le(1-r)^{-1}.
```

Projection onto the new space gives a second identity,

```math
\Pi_{t+1} B_z(u_{t+1}-u_t)
=z(\Pi_{t+1}-\Pi_t)S u_t
=\sum_{j\ge0}z^{j+1}g_{t,j}.
```

Use the root mean square norm over $`0\le t\lt m`$ on the arrays $`G_j=(g_{t,j})_t`$. The last two displays imply

```math
\left\|\sum_{j\ge0} z^{j+1}G_j\right\|_{\mathrm{rms}}
\le\frac{1+r}{(1-r)\sqrt m}\le\frac{2}{\sqrt m}.
\qquad (1)
```

Each $`G_j`$ has norm at most one in this space. The same array is used for every real $z$. The series parameter plays no role in constructing the transcripts.

## Extracting coefficients

Truncate after degree $`d=4K`$ and substitute $`z=rx`$. By (1) the vector polynomial

```math
p(x)=\sum_{0\le j\lt d} r^{j+1}x^{j+1}G_j
```

has norm at most $`2/\sqrt m+2r^{d+1}`$ for $`-1\le x\le1`$. At nodes $`x_i=2i/d-1`$, $`0\le i\le d`$, the numerator of each Lagrange basis polynomial has sum of absolute coefficients at most $`2^d`$. Its denominator has magnitude $`(2/d)^d i!(d-i)!`$. The sum over all nodes of the resulting coefficient bounds is at most

```math
\frac{2^d d^d}{d!}\le(2e)^d\le6^d,
```

using the degree $d$ term in the series for $`e^d`$. Applying the triangle inequality to the interpolation formula, for every $`0\le j\lt2K`$,

```math
\left(\frac1m\sum_{t=0}^{m-1}a_{t,j}\right)^{1/2}
=\|G_j\|_{\mathrm{rms}}
\le 6^d r^{-2K}\left(\frac{2}{\sqrt m}+2r^{d+1}\right).
```

Take $`m=2^{96K}`$. The right side is at most $`2^{36K}\cdot4\cdot2^{-48K}=2^{2-12K}`$. Thus the average over stages of the sum of gains is at most $`2K\cdot2^{4-24K}\lt10^{-100}`$ for the specified $K$. Some stage meets the original stopping criterion. This proves the substitution with no change to the reverse communication charged per move.

This is a hand proof and a second derivation by the same researcher. The [budget formalization](Costs.lean) accepts any stage bound satisfying its hypotheses. It does not verify this estimate.
