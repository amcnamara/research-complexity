# Three frequencies for arbitrary exact interior types

CHECK · `j20-check-cycle` · 20 December 2026 · start `a7f7a561b`

**Confirmed** [DEPEND (1)–(3)](j20-depend-cycle.md) at `ac5d8f935`. At positive affine defect one reachable exact interior type already forces exponentially many visible quadratic labels at any fixed whole-word overlap above zero. A common private message menu has the same obstruction. I obtain the strip loss with denominator three by averaging a triangle of frequencies, including exact aliases and zeros.

I knew the [full interior check](j20-check-interior.md), [private menu comparison](j20-check-transfer.md), [earlier strip check](../information-dec20/i20-check-order.md) and ticket. This review is retrospective. I froze aliasing, arbitrary cross terms, simultaneous activations, extreme label weights and direct sums before reading. After reading I recorded the prediction about three frequencies with common strip marginals before testing it. Because letters are binary, real kernel directions always have a rational basis. The stronger [integer rectangle generation condition](j20-depend-support.md) at `67c461598` can fail even then. No histogram comparison is used below.

## A boundary inequality with two free parameters

Take a fixed finite set $S$ of binary letters. Write $M$ for the matrix with columns $`(1,s)`$ and $`r=\dim\ker M\gt0`$. The target $`P_t`$ is uniform conditional on counts $t$ summing to $n$, with $`p_s=t_s/n\ge\eta\gt0`$. Let $`U=p^{\otimes n}`$. At $r$ pivot letters the coordinate restriction of the rational kernel is invertible. Invert and clear denominators to get integer vectors $`w_j`$ in the kernel whose pivot entries are $`m e_j`$ for one integer $`m\ge1`$. Let $B$ record those pivot indicators and $T$ their sum over sites.

First normalize one positive component $q$ on $`S^n`$. For $`H=\log(q/U)`$ all terms are single-letter functions or interactions $`s_i^\top C_{ij}s_j`$, allowing any real matrices and all pairs. No symmetry of the component is required. At fixed test vector $`\theta`$ set

```math
A(z)=\mathbb E_U \exp(i\theta^\top T+zH),\qquad W=\sum_j\|w_j\|_2^2,\qquad L=\frac{2\eta^3}{W}\sum_j\sin^2(m\theta_j/2).
```

For arbitrary real $u,v$ expand $`A(iu)A(iv)\overline{A(i(u+v))}`$ on three independent reference words. At each site reveal the ordered triple unless all three letters coincide, in which case reveal just this coincidence. This is a product observation under the reference. Conditional on it the unrevealed letters are independent with probabilities $`p_s^3/a`$ where $`a=\sum_s p_s^3`$. Conditioning under a tilted component instead would lose this independence.

Every single-letter term at an unrevealed position cancels. Every interaction between two such positions cancels as well, since the entire pair of values agrees across the replicas and $`u+v-(u+v)=0`$. Each remaining interaction with one unrevealed endpoint contributes a linear field there. Constants elsewhere only give a unit factor. The pivot test retains coefficient one. Thus each active factor is an average of phases $`z_s=\exp(i\theta^\top B(s)+i\ell^\top s)`$. For any unit phase $b$,

```math
\prod_s(z_s/b)^{w_j(s)}=e^{im\theta_j},\qquad 4\sum_j\sin^2(m\theta_j/2)\le W\sum_s|z_s-b|^2.
```

The latter follows by telescoping products, using inverse factors for negative powers, then Cauchy–Schwarz. Choosing the direction of the mean for $b$, arbitrary at zero, gives modulus at most $`1-L/a`$ by the squared distances formula. Each site is active independently with probability $a$. Taking the absolute value after conditional integration gives

```math
|A(iu) A(iv) A(i(u+v))|\le (1-L)^n\le e^{-nL}.
```

Taking $`u=v`$ gives (2). It is important that the imaginary parameters vary at fixed test angle.

## Uniform interval averaging and the strip

For $`0\lt\delta\lt1`$ put $`h(u)=-\log\max\{|A(iu)|,e^{-nL}\}`$. This continuous bounded function obeys $`h(u)+h(v)+h(u+v)\ge nL`$. Indeed either one term saturates or the product inequality gives the sum directly. With $`b\gt0`$ integrate at $`u=x,v=x-b`$,

```math
b n L\le\int_0^b [h(x)+h(x-b)+h(2x-b)]\,dx=\frac32\int_{-b}^{b}h(y)\,dy .
```

The first two integrals tile the interval, and the third supplies half of it. No evenness of $h$ is needed. Equivalently one can randomly permute $`(x,x-b,b-2x)`$ for uniform $x$ on $`[0,b]`$ to get three centered uniform marginals with zero sum, negating the last frequency for the conjugate.

The scalar specialization of [Sutter, Berta and Tomamichel v3, Theorem 3.1, (30)–(31)](https://arxiv.org/pdf/1604.03023v3#page=6) uses both norm indices one and evaluation point $`1-\delta`$. The finite sum is entire and Hölder gives modulus at most one on the strip. The right boundary thus contributes at most zero. The left harmonic measure has density $`\delta\beta_\delta(y)`$ with

```math
\beta_\delta(y)=\frac{\sin(\pi\delta)}{2\delta(\cosh(\pi y)+\cos(\pi\delta))}.
```

One can check the boundary direction and zeros directly. Map the strip to the upper half-plane by $`z\mapsto e^{i\pi z}`$ and then to the disk with the evaluation point sent to zero. The positive real boundary corresponds to $`z=iy`$. Substitution $`x=e^{-\pi y}`$ in the half-plane Poisson density at $`-\cos(\pi\delta)+i\sin(\pi\delta)`$ gives precisely the density above. Apply the submean inequality on expanding circles to the bounded subharmonic function $`\max(\log|A|,-nL)`$ pulled to the disk. Boundary convergence holds except for the two ends, so dominated convergence suffices, even for an identically zero sum.

The density $`\beta_\delta`$ is an even probability density decreasing on the positive axis. Integrating the interval estimate against $`-\beta_\delta'(b)\,db`$ yields

```math
\int_{\mathbb R}h(y)\beta_\delta(y)\,dy\ge nL/3,\qquad |A(1-\delta)|\le e^{-n\delta L/3}.
```

Indeed the interval lengths integrate to one by Tonelli. This verifies (3) with room. For the pin's dilation proof, weighting $`2h(u)+h(2u)\ge nL`$ by $`\beta_\delta(2u)`$ gives left side at most $`(2+1/2)\int h\beta_\delta`$ and right side $`nL/2`$, as claimed.

## Exact overlap, including tiny labels

A single value of $T$ under the subprobability $`q^{1-\delta}U^\delta`$ has mass at most the torus average of the final modulus bound. Each integer multiplication by $m$ preserves circle measure. Using $`|\sin(x/2)|\ge |x|/\pi`$ on the fundamental interval gives a bound $`C(n\delta)^{-r/2}`$. Multiple lattice aliases do not cost a growing factor. For example in $`S=\{000,110,101,011,111\}`$, the kernel vector $`(1,-1,-1,-1,2)`$ yields $`m=2`$ when testing the last corner. A phase of $`\pi`$ there is exactly canceled by the parity field on the three visible bits. The circle integral still has the same power.

Normalization on the support only increased the original component's point masses there. The powered estimate extends at fixed $n$ by continuity to zero cells and quadratic closure. For the target type put $`D=|S|\ln(n+1)`$. Its reference mass is at least $`e^{-D}`$ since its counts are modal under their own frequencies. Transferring one unit from an excess count to a deficient one increases multinomial mass. For any mixture $`Q=\sum_j\lambda_j q_j`$ of $K$ labels, summing over this type gives

```math
\sum_x\min(P_t(x),Q(x))\le e^{\delta D}\sum_j\lambda_j^{1-\delta}\sum_{x:\,\mathrm{type}(x)=t}q_j(x)^{1-\delta}U(x)^\delta\le C e^{\delta(D+\ln K)}(n\delta)^{-r/2}.
```

This uses domination of the minimum by both $Q$ and $`e^DU`$, subadditivity of powers and concavity on label weights. It includes zero or arbitrarily small weights without flooring. Taking $`\delta=(2+D+\ln K)^{-1}`$ proves (1).

## Six-cycle and common decoding

Use one-hot row and column letters on the three diagonal edges and the three forward edges modulo three. For every pair of letters their bit sum identifies the unordered pair. Indeed two different such matchings would give a four-cycle, but two rows have only one common column. Row balance nevertheless allows signed weights $`(a_i,-a_i)`$ and column balance forces equality of the three $`a_i`$. Thus $`r=1`$, with a primitive test on a single edge. The support is exposed by squared deviations of the two one-hot totals and forbidden products.

Take each edge count $k$, so $`n=6k`$. An independent check of the cheaper margin-only control is to fix the row sequence first and choose which positions in each row are diagonal. For column totals $`2k`$ the three diagonal multiplicities must equal a common $j$. Their relative weights are $`\binom{2k}j^3`$. The peak probability is $`\Theta(k^{-1/2})`$ because the ratio at displacement $l$ from the peak is the cube of $`\prod_{h=1}^l(1-(2h-1)/(k+h))`$. This gives a Gaussian upper bound and a positive lower bound for $`l\le\sqrt k`$ by summing logarithms. Conditioning on the peak gives the balanced target exactly, so this probability equals its overlap with the one-component margin law. The exact-type bound for one component is $`O(\sqrt{\log(n+1)/n})`$. Both overlaps vanish.

A fixed private decoder with $K$ messages and no shared seed induces one quadratic law in closure per message. A randomized encoder chooses a mixture and conversely, with $`\lceil\log_2 K\rceil`$ bits and no TV change. Every row of a common menu obeys (1). One interior row at positive defect forces linear bits, sufficient by listing all words as pinned laws. If the defect is zero on a quadratically exposed support, penalties enforce support and affine totals, which fix the counts. One component per type suffices. For $N$ distinct types and TV $`\epsilon\lt1`$ one needs at least $`(1-\epsilon)N`$ messages by summing the success probabilities on disjoint type events. An unrestricted sequential decoder instead receives counts in $`O_S(\log(n+1))`$ bits, stores the remaining counts in that many bits and draws proportionally to them. This uses $`O_S(n\log(n+1))`$ expected fair bits and zero TV. There is no message needed for a single publicly known type under unrestricted decoding. The quadratic restriction changes the cost on exactly the same task.

For a fixed number of independent typed arrays of comparable lengths conditional on a reachable tuple, use a direct sum of margin maps. Run the argument jointly under the product reference. Agreement at a site is tested across the three replicas of that site. All interactions between agreeing sites still cancel, even across arrays. The boundary loss becomes $`\sum_a n_a L_a`$ and the domination cost becomes $`\sum_a D_a`$. One common interpolation parameter then gives exponent $`\sum_a r_a/2`$. This covers a shared request and arbitrary joint labels. Separate menus also give an upper bound by multiplying label counts and adding TV errors. Optimal bit rates need not be inferred from the exponent. A single pinned letter violates interiority and costs only one label even on the cycle.

## Checks and scope

[Python](j20-check-cycle.py) verifies the alias, nonrectangle sums, six peak controls and 3,264 exact unequal-frequency product inequalities, including singular zeros, exact resonances and dense cross terms. [Lean](j20-check-cycle.lean) checks the uniform interval inequality and unequal-frequency cancellation at trust zero using `propext`, `Classical.choice` and `Quot.sound`. The pin's Python and Lean checks passed. The archive search on Stein–Hirschman returned the parent. The searches on complete mixability and pinned Mathlib did not supply the joint phase estimate. The analytic, representation and composition arguments are handwritten. No general histogram, moving-support or priority claim.

```sh
p="$PWD/metrics/information-dec20b/j20-check-cycle"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
