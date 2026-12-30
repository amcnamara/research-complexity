# Why a varying linear test still loses the perturbation

This is a comparison with the [signed table](comparison.md) at `ff6899888e36814958d2dd2fe5b50cc579904cb4`. The issue is uniformity over **all** sufficiently small positive parameters at each fixed size.

## A bound even for a test chosen after seeing the parameter

[Fawzi and Parrilo, v1, Definition 2, equation (8) and Theorem 2](https://arxiv.org/pdf/1404.3240v1#page=6) define $`\tau_+(M)`$ by maximizing a real linear functional $`\Lambda(M)`$ subject to $`\Lambda(R)\le1`$ on every nonnegative matrix of rank at most one with $`R\le M`$ entrywise. Their bound is at most nonnegative rank. [Theorem 3](https://arxiv.org/pdf/1404.3240v1#page=9) includes subadditivity and monotonicity under nonnegative matrix multiplication. The size of the perturbation matters here, so use the definition directly.

Write $`b=tp`$, $`H=K_0`$ including the duplicated signs, $`E=K_{1/q}`$ and $`\alpha=q\rho`$. For all $`0\lt\alpha\lt1`$ and all nonnegative matrices $L,R$ of compatible shapes, even depending on the parameter,

```math
 \tau_+(LK_\rho R)
 \le \tau_+(H)+\frac{2\alpha}{1-\alpha}\tau_+(E)
 \le 2b+\frac{8\alpha bq}{1-\alpha}.                                 \qquad (10)
```

Indeed $`K_\rho=(1-\alpha)H+\alpha E`$ and $`0\le E\le2H`$. Put $`M=LK_\rho R`$ and take any feasible functional for $M$. Composing with $`Z\mapsto(1-\alpha)LZR`$ gives a feasible functional for $H$. Composing instead with $`Z\mapsto(1-\alpha)LZR/2`$ gives one for $E$. In either case a permitted rank-one term maps to a term dominated by $M$. Add the two inequalities with the coefficient in (10). The distance uses two orientations per bit. At the endpoint each mismatched bit of orientation $`\sigma=\pm1`$ contributes $`q^{-1}\sum_j(1+\sigma X_{aj}Y_{ij})`$. Each parenthesis is twice a sign equality test up to a sign flip, hence two products. Thus $`\mathrm{rank}_+ E\le4bq`$.

In fact $`\lim_{\rho\downarrow0}\tau_+(K_\rho)=\tau_+(H)`$. Since $`K_\rho\le(1+\alpha)H`$, any fixed feasible functional at $H$ divided by $`1+\alpha`$ is feasible at $`K_\rho`$. Pass to the limit and then the supremum. The reverse inequality is (10). This loss is specific to the certificate class. The [code bound](codes.md) for actual nonnegative rank stays strictly above $`2b`$ at balanced large sizes.

## Recent shifted Hamming and bounded independence

[Pelleriti and Pokutta, 21 December v1, Theorem 3.1](https://arxiv.org/pdf/2612.35578v1#page=14) use two sign encodings of length $w$, each $`2d`$-wise uniform under the respective uniform index. Repetitions are allowed. The matrix $`M_{xy}=F_y(\phi(x))`$ must be in $`[0,1]`$ with each $`F_y`$ of degree at most $`d\ge1`$. A noisy evaluation $`\mathbb E_y(T_{\theta^2}F_y)(\psi(y))\le-\delta`$, $`0\lt\theta\lt1`$, $`\delta\gt0`$, yields

```math
 \delta\,\exp(c_1d(1-\theta)^{3/2})
 \le c_2\min\{\mathrm{rank}_+ M,\mathrm{rank}_{\mathrm{psd}}(M)^2\}.
```

Their [Corollary 3.6](https://arxiv.org/pdf/2612.35578v1#page=17) for $`d_H(u_x,v_y)/w-\eta`$ with all distances at least $`\eta w`$ and $`0\lt\eta\le1`$ gives the left side $`\eta\exp(c_1d\eta^{3/2})`$ with absolute constants. It can be exponential at fixed shift and large independence. It degenerates when the shift vanishes at fixed size. The natural polynomial of a signed column on the full row cube is nonnegative everywhere, so its noisy average cannot be negative.

A different encoding does not avoid (10) through this theorem alone. [Proposition 3.5 and the proof of Theorem 3.1](https://arxiv.org/pdf/2612.35578v1#page=16) bound the negative pairing with the separating matrix on **every** matrix in $`[0,1]`$ by $`c_2\exp(-c_1d(1-\theta)^{3/2})`$ times its nonnegative rank. Divide by that prefactor. This gives a feasible linear functional for the self-scaled bound on any such target. Therefore even after re-encoding, restriction, duplication, positive averaging or rescaling through $L,R$, this particular certificate is capped by (10). This deduction uses the universal pairing estimate, without assuming continuity of the chosen encodings.

## Other nearby perturbations

* [Bocci, Carlini and Rapallo, v3, Theorem 3.1 and Proposition 4.1](https://arxiv.org/pdf/1010.3566v3#page=4) give a local lower bound by the base nonnegative rank when there are no zero columns. Their local equality criterion assumes a positive parametrization point with maximal differential rank and preservation of ordinary rank. The base here has zero blocks and the ordinary rank jumps by $`q(t+p)`$. [Krone and Kubjas, v3, §3, (3.1) and Definition 3.1](https://arxiv.org/pdf/1902.02868v3#page=8) study first-order motions with product fixed at full factor rank. In (3) the factors may have excess width and the change is a specified bilinear term.
* [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 5](https://arxiv.org/pdf/1204.0957v3#page=16) prescribe values $`r,r-1`$ at intersections zero and one on the entire subset domain of $n$ elements. The bounds are exponential in $n$ at constant $`r\ge1`$ and $`2^{\Omega(n^{1-2\beta})}`$ at $`r=O(n^\beta)`$ for fixed $`\beta\lt1/2`$. Even on fixed weights $u,v$, ordinary distance divided by two has shift $`(u+v)/2`$, linear on dense layers. The signed term can vary within each level. The direct identification supplies neither the prescribed gap throughout nor the favorable shift range.
* [Fleming, Göös, Grosser and Robere, ITCS 2022, Theorem 9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol215-itcs2022/LIPIcs.ITCS.2022.69/LIPIcs.ITCS.2022.69.pdf#page=9) separate **unit-shift directed** disagreement from monotone separation. Generation has polynomial-size monotone circuits but $`\mathrm{msep}_1=2^{\Omega(n^\delta)}`$ for some $`\delta\gt0`$. [Part, v1, Theorem 4.6](https://arxiv.org/pdf/2611.01055v1#page=53) gives $`K^{\Omega(\log K)}`$ on a DNF flattening for every $`K^{-\gamma_0}\le\epsilon\lt1`$ at fixed $`0\lt\gamma_0\lt1/4`$ for large family members. Both the table and the quantifiers matter.
* [Bergamo, 29 December v1, Theorem 1.1](https://hexagonmath.org/pdf/2612.11143v1#page=2) is genuinely uniform. With his parameters $`k\ge128`$, $`q=2^k`$, $`2^{kq}\le N\le2^{20000kq}`$, the matrix $`F_{R,y}=|R\setminus H_y|`$ has both ranks $N$. A positive outer product plus $r$ nonnegative products forces $`r\gt2^{kq^2/2}`$, hence the same bound on nonnegative rank after every admissible positive constant subtraction.

**Check the tempting last restriction.** Take the actual basis and hyperplane incidence vectors as binary strings. Write $m$ for their matroid rank, so each basis has size $m$. Then

```math
 d_H(R,H_y)=2F_{R,y}+|H_y|-m.
```

Every vector supported on two coordinates belongs to the ground set. If $y$ has weight $w$, then $`|H_y|\ge\binom w2+\binom{m-w}2\ge m(m-2)/4\gt m`$ in this family, by counting equal bit pairs. The last two terms of the displayed identity therefore supply a strictly positive column payment. The ordinary distance restriction has a positive summand at width $`N+1`$, and so does its sufficiently small constant subtraction. Dropping the reverse disagreements would discard this payment. The preprint's separate statement on supports is treated [here](parity.md#sharpness-and-scope).
