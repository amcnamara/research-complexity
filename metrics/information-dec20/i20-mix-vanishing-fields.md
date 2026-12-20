# Two components with arbitrary fields and common dense pair interactions

MIX · i20-mix-vanishing · Handwritten theorem using [the halfspace estimate](i20-mix-vanishing-halfspace.md). Let $P$ be the independent parity target and $U$ uniform as in [the transition problem](i20-mix-vanishing.md). Assume $`n\rho^2`$ bounded and $`\rho\downarrow0`$. For a two-component visible mixture $Q$ with identical pair coefficients in the sign basis but arbitrary fields and weights,

```math
 \log\frac{(1+\rho^2)^n}{C(P,Q)}\le O(\rho^2).
```

There are no coefficient bounds. The order is attained already by the [one-triple simulation](i20-mix-vanishing.md#a-fractional-moment-converse-with-no-asymptotic-remainder). The proof uses that the two log densities differ by an affine function. Distinct unrestricted pair coefficients remain outside this result.

Put $`b=2\rho/(1+\rho^2)`$, $`R=R_b`$ the product law of parity mean $b$, $`F=Q/U`$, and $`D=D(U\Vert Q)`$. Jensen bounds the improvement by $`\mathbb E_R\log F`$. Write

```math
 \log F=g+H,\qquad H=A(c+L),\quad A(s)=\log(1+e^s),
 \quad L=\sum_i a_i x_i,\qquad \sigma=\|a\|_2 .
```

Here $g$ is an arbitrary quadratic and indices denote individual bits. Relabel so $`c\le0`$, allowing either orientation after conditioning. The one-component case follows directly from Jensen. Norms below are under uniform. We will establish $`\mathbb E_R\log F\le C b^2`$ on suitable leaves of an adaptive tree. The constants are uniform in the parameters, allowing dependence on the bound for $`n\rho^2`$.

## A leaf criterion

Whenever $`\|H\|_{4/3}\le C_0(\sqrt D+D)`$, apply (2) of the halfspace estimate. Since $`\mathbb E_R g=\mathbb E_U g`$,

```math
 \mathbb E_R\log F\le -D+C b(\sqrt D+D)\le C' b^2.
```

This criterion holds if $H$ is sufficiently concentrated, in the sense that $`\|H\|_1\le\epsilon\|H\|_{4/3}`$ for a sufficiently small absolute $`\epsilon`$. Indeed

```math
 \|\log F\|_1\le D+2\sqrt{2D},\quad
 \|g\|_{4/3}\le C\|g\|_1,\quad
 \|(\log F)^+\|_{4/3}\le C\sqrt D.
```

The first is Pinsker and $`\log^+ F\le|F-1|`$. For the second use fixed-degree norm comparison. For the third use $`(\log^+ x)^2\le2(x-1-\log x)`$ and $`\mathbb E_U F=1`$. Combine $`H\le(\log F)^++|g|`$ and $`\|g\|_1\le\|\log F\|_1+\|H\|_1`$, absorbing $`C\epsilon\|H\|_{4/3}`$.

## Small remaining field norm

There is an absolute $`s_0>0`$ for which $`\sigma\le s_0`$ suffices for the desired leaf bound, regardless of $c$. We give details to allow even one or two dominant coordinates. Write $`B(u)=(A(c+u)-A(c-u))/2`$ and $`\lambda=|A'''(c)|`$. Then the odd part of $`\log F`$ is linear plus $`B(L)`$. For all real $u$,

```math
 |B'''(u)-A'''(c)|\le C\lambda u^2 e^{2|u|}.
```

For $`c\le-1`$ this follows by symmetric Taylor expansion using $`|A^{(5)}(v)|\le C e^v`$ and $`\lambda\asymp e^c`$. On $`[-1,0]`$ differentiate the difference with respect to $c$, use the bounded sixth derivative and integrate from zero, where the difference vanishes. Here $`\lambda\asymp |c|`$.

For each three-element set $S$ of bits, the discrete derivative $`D_S B(L)`$ is $`\prod_{i\in S}a_i`$ times the average of $`B'''`$ with those three signs replaced by independent uniform values in $`[-1,1]`$, by the fundamental theorem of calculus. By the estimate above and subgaussian moments of linear sign sums, its second norm is at most $`C\lambda\prod_{i\in S}|a_i|`$ and its mean has absolute value at least $`(\lambda/2)\prod_{i\in S}|a_i|`$ for sufficiently small $`s_0`$. Indeed the second norm of the error in the averaged derivative is at most $`C\lambda\sigma^2`$.

Let $V$ denote the odd part of $`\log F`$ and $`e_3=\sum_{|S|=3}\prod_{i\in S}a_i^2`$. By Parseval the preceding derivative upper bounds imply that the squared norm of degrees at least three of $V$ is at most $`C\lambda^2 e_3`$, since each such coefficient is counted at least once. Degree three alone has squared norm at least $`\lambda^2 e_3/4`$. Thus the projection of $V$ on degrees one and three has second norm comparable to $`\|V\|_2`$. Its fourth norm is bounded by a constant times its second norm. Testing $V$ against that projection and interpolating $`\|V\|_{4/3}`$ between $`\|V\|_1`$ and $`\|V\|_2`$ gives $`\|V\|_2\le C\|V\|_1`$.

For the sum $T$ of disjoint triple signs this yields

```math
 |\mathbb E_U T H|
 \le C\lambda\sum_{\text{triples }S}\prod_{i\in S}|a_i|
 \le C\lambda\sqrt{e_3}\le C\|\log F\|_1.
```

The middle inequality follows by splitting into the three positions, using Hölder with exponent three on each list and bounding third norms by second norms. The product of the three squared norms is a sub-sum of $`e_3`$. The [two-triple derivative estimate](i20-mix-vanishing-contrast.md#second-derivative-in-the-common-parity-bias) applies directly since the second through fourth derivatives of $A$ are uniformly bounded and $`\sigma`$ is bounded. Hence $`\mathbb E_R\log F\le-D+C b\|\log F\|_1+O(b^2)\le O(b^2)`$.

## Large intercept and concentration

Fix the small $`\epsilon`$ in the leaf criterion. There exist fixed $`C_1,W>0`$ and $`p_0>0`$ so that if $`|c|\ge C_1\sigma`$, $`\sigma>0`$ and the probability that $L$ lies in any interval of length $W$ is at most $`p_0`$, then $`\|H\|_1\le\epsilon\|H\|_{4/3}`$. Choose an upper quantile $v$ with $`\Pr(L\ge v)\ge p_0`$ and $`\Pr(L>v)\le p_0`$. By Chebyshev choose $`C_1`$ so $`\Pr(L\ge C_1\sigma)\lt p_0`$, whence $`c+v\le0`$. On $`L\ge v-W`$ the probability is at most $`2p_0`$ and the first moment on this event is at most $`(2p_0)^{1/4}\|H\|_{4/3}`$. On its complement $`H\le 2e^{-W} A(c+v)`$, while $`\|H\|_{4/3}\ge p_0^{3/4}A(c+v)`$. Choose first $`p_0`$ small and then $W$ large.

Otherwise, if some interval of length $W$ has probability greater than $`p_0`$, a bounded number of triple queries reduces $`\sigma`$ to a bounded value $K$. Indeed there are boundedly many $`|a_i|>W`$. Conditional on the other signs and orienting the large terms positively, the assignments landing in the interval form an antichain under inclusion of positive positions. With $m$ large terms their mass is at most $`\binom m{\lfloor m/2\rfloor}2^{-m}`$ by counting random maximal chains, so $m$ is bounded. After removing those terms the remaining norm must also be bounded. Otherwise along a sequence the normalized remainder converges to a standard Gaussian by the Lindeberg theorem since the coefficients are bounded by $W$ before normalization. Uniform convergence of distribution functions to the continuous limit precludes probability $`p_0`$ on any interval of fixed unnormalized width. Adding independent removed terms cannot increase the maximum interval probability. Query triples containing the large terms. Removing extra coordinates only reduces the norm further.

## Diffuse fields

For fixed $`s_0,K,C_1`$, the leaf criterion holds with some constant whenever $`\sigma\ge s_0`$, $`\max |a_i|\le\eta\sigma`$ for a sufficiently small fixed $`\eta>0`$ and either $`\sigma\le K`$ or $`|c|\le C_1\sigma`$.

To prove this, we show $`\inf_q\|H-q\|_1\ge c_0\|H\|_{4/3}`$ for a positive constant, over all quadratic functions $q$. Take a countersequence with normalized maximum coefficient tending to zero and relative error tending to zero. Write $`Y=L/\sigma`$, so $Y$ tends to standard normal $G$ by Lindeberg. Pass to subsequences. For bounded $`\sigma`$ and bounded $c$ the functions of $Y$ converge locally uniformly to $`A(c_*+\sigma_*Y)`$ with $`\sigma_*\ge s_0`$. For bounded $`\sigma`$ and $`c\to-\infty`$ divide by $`e^c`$ to get limit $`e^{\sigma_*Y}`$. For unbounded $`\sigma`$ divide by $`\sigma`$ to get limit $`(Y+c_*)^+`$ with $`c_*=\lim c/\sigma`$ finite. In each case all fixed moments converge by uniform subgaussian tails. The limiting function $J$ is not quadratic.

The rescaled approximating quadratics have bounded first norms and hence bounded fourth norms. The rescaled errors therefore converge to zero in second norm by interpolation. To see the impossibility explicitly, use the coefficients $`v_i=a_i/\sigma`$. The two conditional projections onto a sign and onto a pair have asymptotics

```math
 \mathbb E x_i H_{\rm scaled}=v_i(\mathbb E J'(G)+o(1)),\qquad
 \mathbb E x_i x_j H_{\rm scaled}=v_i v_j(\mathbb E J''(G)+o(1))
```

for smooth limits with bounded scales, uniformly in distinct indices by integrating the derivatives as in the small-norm argument. For the kink case replace the scaled function by a fixed smooth approximation of $J$ with bounded derivatives before taking limits. This costs arbitrarily little in second norm since the scaled functions are uniformly close to $J$ and $J$ admits smooth uniform approximation. For a fixed smooth approximant the same derivative argument applies. Since $`\sum v_i^2=1`$ and $`\sum_{i\lt j}v_i^2v_j^2\to1/2`$, Gaussian integration by parts gives exactly the squared second norm of the Gaussian projection on $`1,G,G^2-1`$ in the limit, including the constant term. Passing to the limit in smooth approximation by contraction of projections yields the same for the kink. The residual norm is positive, a contradiction. Apply the resulting lower bound with $`q=-g`$ and use $`\|\log F\|_1\le D+2\sqrt{2D}`$.

## Expected depth under the tilted product

Use these leaf rules, querying the triple containing a largest coefficient when $`\sigma>s_0`$ and the diffuse test fails because of a dominant coefficient. More explicitly, at $`\sigma\le K`$ keep using the small or diffuse test and otherwise remove a dominant coefficient. This takes boundedly many steps since each multiplies the norm by at most $`r=\sqrt{1-\eta^2}<1`$. At $`\sigma>K`$ and $`|c|\ge C_1\sigma`$ use the large-intercept test or its bounded reduction. In all remaining cases use the diffuse test or remove a dominant coefficient.

The only potentially long sequence consists of consecutive dominant removals. With deterministic tie breaking the removed sets are fixed until a leaf test succeeds, irrespective of the values observed, because restriction only adds a constant to the affine contrast. One may track the original orientation throughout, using relabeling just for leaf estimates. Choose a fixed $m$ with $`C_1r^m\lt\eta/2`$. If a run survives $m$ steps into another such step, its new intercept must lie in an interval of length $`2C_1r^m\sigma`$ centered at zero, where $`\sigma`$ is the starting norm. Conditional on all other signs of those scheduled $m$ triples, the first removed dominant bit has two values of the intercept separated by at least $`2\eta\sigma`$, so at most one qualifies. Under $R$ its conditional point probabilities are at most $`(1+b)/2\le3/4`$. Here the scheduled observations may be sampled even if a test would have stopped sooner, since survival implies the interval condition. The expected number of queries under $R$ is thus bounded by a geometric sum plus a constant.

Finally split $`\log F`$ at the leaf into the log ratio of leaf probabilities and that of conditional laws. The first expectation is at most the divergence of the leaf distribution under $R$ to that under $U$, bounded by $`O(b^2)`$ times the expected depth by the chain rule. Conditioning preserves the common pair assumption. The second expectation is at most $`O(b^2)`$ by the leaf bounds. This proves the claim.
