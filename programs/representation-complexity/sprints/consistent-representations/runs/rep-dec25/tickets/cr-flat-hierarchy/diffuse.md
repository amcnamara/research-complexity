# A converse with explicit dependence on concentrated mass

DEPEND · `cr-flat-hierarchy` · [reuse](../../../../../../OBLIGATIONS.md) · candidate hand proof.

Let $`m\ge4`$ be fixed, $`G=\mathbb F_2^m`$ and $`g=2^m`$. The labels of words on disjoint blocks of signs are the negative-count parities, one bit per block. Write $`\mathcal C_s`$ for the convex hull of uniform laws on affine subspaces of dimension $s$ in the label space and $`D_s`$ for TV distance to this hull. Use the same notation in quotients of $G$.

Let $P$ have profile $p$ on the blocks of length $n$ and be uniform within each parity cell. A prechosen list with fixed probabilities $`a_j`$ selects one of $K$ normalized exponentials of real quadratics on all $mn$ visible signs, including limits. All fields and interactions can depend on the label, including interactions between blocks. No extra signs, observations or free randomness are supplied. Write $`Q=\sum_j a_j f_j`$. Take a sequence of such laws, or a subsequence of lengths tending to infinity, with

```math
 K=o(n^{(m-2)/2}),\qquad \mathrm{TV}(P,Q)\le\epsilon.
```

Define the mass remaining above arbitrarily large multiples of the uniform density by

```math
 \xi=\lim_{H\to\infty}\limsup_{n\to\infty}
        \sum_x (Q(x)-H2^{-mn})_+ .
```

Then $`0\le\xi\le\epsilon`$, since $`P(x)\le g2^{-mn}`$. We prove

```math
 \limsup_n D_3(p)\le \epsilon+2\sqrt{\xi}. \qquad (1)
```

In particular, $`D_3(p)\gt\epsilon+2\sqrt{\epsilon}`$ for a fixed profile forces $`K=\Omega(n^{(m-2)/2})`$ without any extra premise. Indeed a failure of the lower order supplies a subsequence as above. For uniformly integrable densities relative to the uniform laws, $`\xi=0`$, so the strict test $`D_3(p)\gt\epsilon`$ suffices. The same conclusion holds if the densities have that property on every putative short subsequence. Separating heavy words from diffuse words in (1) does not by itself prove the latter test for arbitrary lists.

## One component and projections

Allow arbitrary block sizes $`\mathbf r=(r_i)_{i=1}^m`$ including zeros. Set

```math
 N=\sum_i r_i,\quad B_a=\binom a{\lfloor a/2\rfloor},\quad B(\mathbf r)=\prod_i B_{r_i},
 \quad h(N)=\max(1,N-1),\qquad M(\mathbf r)=B(\mathbf r)h(N).
```

For a single normalized quadratic exponential $f$ at cap $`t\gt0`$ let $F$ be its probability profile, $A$ the profile of $`\min(f,t)`$ and $`e=1-\sum_i A_i`$. Every finite inequality used here passes to limits by continuity. The [eighth cutoff (4)](../cr-dyadic/hierarchy.md#capped-tests) at `aaabbdc977f00eb62b9914c37165222975d143b7` with [independent proof](../cr-thresholds/proof.md) at `da940943257207aec5d2839e593d6920dd0b27ca` gives

```math
 A_i\le (1-F_i)/7+M t,\qquad A_i\le 1/8+M t,\qquad
 F_i\le(1+7e)/8+M t. \qquad (2)
```

Here $`M=M(\mathbf r)`$. The last two bounds use $`A_i\le F_i\le A_i+e`$.

For $`d\ne0`$ write $`\pi_d`$ for projection along $d$. For two independent factors on disjoint sites, add labels and denote the probability profile by $`F_1*F_2`$, the convolution. Let $`M_i`$ be their scales, $T$ a product cap and $`e_{12}=\sum_{x,y}(f_1(x)f_2(y)-T)_+`$. With constants depending only on $m$, we have

```math
 \begin{aligned}
 D_2(\pi_d F)&\le e+C_m M t,\\[0pt]
 D_2(\pi_d(F_1*F_2))&\le e_{12}+C_m M_1M_2 T. \qquad (3)
 \end{aligned}
```

Use [the plane estimates (2) and (3)](../cr-affine-converse/planes.md) at `1462f6e2146ad1230b9eaa1e7ff5383674aeb706`, an input of candidate status. They bound the score of a clipped profile minus the full mass for all nonnegative scores with plane averages at most one. For a single factor the cost multiplying the cap is $`2^{m-1}B(\mathbf r')\sqrt{h(N')}`$ on the remaining $`m-1`$ blocks. For products, (3) there applies with $`\lambda=2^{m-1}`$ to scores bounded by two. Its [singleton reduction](../cr-affine-converse/planes.md#reduce-to-scores-at-most-two) extends this to all such scores. Indeed the quarter product cutoff costs twice the product of the two scales $`B(\mathbf r')\sqrt{h(N')}`$, and the singleton score costs at most three times that. All these estimates allow unnormalized weights.

Choose a block $j$ with $`d_j=1`$. Model the quotient by adding the $j$th bit times $d$ and deleting bit $j$. Fix the signs of this block in each factor. Each restriction is a quadratic on the remaining signs and projection adds a fixed translation to the remaining label. Translate the score and sum the bounds, using in each factor

```math
 2^{r_j}B(\mathbf r')\sqrt{h(N-r_j)}
 \le C B(\mathbf r)\sqrt{r_j+1}\sqrt{h(N)}
 \le C' M(\mathbf r).
```

The first inequality uses the central binomial estimate. Thus the projected clipped profile is dominated coordinatewise by a plane mixture times one plus the cost times the cap. Otherwise separation from this scaled hull minus the nonnegative orthant gives a nonnegative score, which we can normalize by its largest plane average. The dominated overlap after rescaling is at least the clipped total divided by one plus the cost times the cap. This proves (3).

A probability invariant under translation by $d$ is the uniform lift of its projection. The lift of a plane is a three-dimensional affine space, and the lift preserves TV. In particular if $U$ is uniform on any pair of difference $d$, then

```math
 D_3(F*U)\le D_2(\pi_d F).
```

A translation does not affect either distance. The projection trick works even when many pairs of difference $d$ have positive excess in the same score.

## A product estimate when the two labels need not differ

Let $L$ be the limit, as $`\eta\downarrow0`$, of the supremum of $`(D_3(F)-2\sqrt e)_+`$ over all single components, block sizes and caps with $`M t\le\eta`$. This limit exists by monotonicity and boundedness. For products with $`M_1 M_2 T\to0`$ we claim, uniformly,

```math
 D_3(F_1*F_2)\le L+2\sqrt{e_{12}}+o(1). \qquad (4)
```

Use caps $`t_i=\sqrt{M_1 M_2 T}/M_i`$ with losses $`e_i`$ on the factors. Since $`t_1t_2=T`$, we have $`e_1e_2\le e_{12}`$ by multiplying the positive parts pointwise. A profile with maximum at most one half is a mixture of uniform pairs. To see this, divide a unit circle into successive arcs of those masses, then take the two arcs containing a uniform point and its antipode. They differ almost surely. If both factors have this property, the pair lift and (3) give distance at most $`\min(e_1,e_2)+o(1)\le\sqrt{e_{12}}+o(1)`$.

Otherwise suppose the second factor has maximum $`b\gt1/2`$. It is a mixture with weight $`\lambda=2b-1`$ at a single point and the rest on uniform pairs, by subtracting this mass at a maximizer and normalizing any remainder. By (2),

```math
 0\lt\lambda\le(7e_2-3)/4+o(1).
```

The definition of $L$ controls the singleton branch and (3) the pair branch. By convexity of distance to the hull,

```math
 \begin{aligned}
 D_3(F_1*F_2)
 &\le\lambda(L+2\sqrt{e_1})+(1-\lambda)e_1+o(1)\\[0pt]
 &\le L+(1+\lambda)\sqrt{e_1}+o(1)
 \le L+2\sqrt{e_{12}}+o(1).
 \end{aligned}
```

Indeed $`(1+7x)/4\le2\sqrt{x}`$ for $`3/7\le x\le1`$ by factoring in $`\sqrt{x}`$, and $`e_2\ge3/7-o(1)`$. The first factor can take the same role. This establishes (4) without any balance assumption on the two factors.

## The collision term contracts

Suppose $`L\gt0`$. Take a sequence with $`Mt\to0`$ and $`D_3(F)-2\sqrt e\to L`$. We may assume $`e\le1/4`$, since distance is at most one. For every mask $S$ of sites, let $`x^S`$ flip the signs there, $`\mathbf s`$ be its vector of block sizes and $`d=\partial S`$ those sizes modulo two. Use

```math
 W_S(x)=f(x)f(x^S),\quad Z_S=\sum_x W_S(x),\quad T_S=t^2/Z_S.
```

Omit zero masses. The $`Z_S`$ sum to one, and the mixture of $`W_S/Z_S`$ with these weights is $f$, by pairing each word with every possible second word. Every conditional law is a product of normalized quadratics across the cut, since the two energies cancel the terms crossing it. This is [the doubled energy of Chayes, Machta and Redner, (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7). The identity extends to component limits by convergence of conditional laws with positive limiting mass and their marginals. The profile of this product is invariant under $d$ by the flip.

Put $`M_S=M(\mathbf s)M(\mathbf r-\mathbf s)`$. We have

```math
 \sum_S Z_S M_S T_S\le g(Mt)^2.
```

Indeed $`h(|S|)h(N-|S|)\le h(N)^2`$. For each prescribed $d$, the [central subset count](../cr-affine-converse/planes.md#closing-the-bound) gives $`\sum_{\partial S=d} B(\mathbf s)B(\mathbf r-\mathbf s)\le B(\mathbf r)^2`$. In each block of length $a$ with $k$ marked positions, choose $`\lfloor k/2\rfloor`$ marked positions for the first subset, the rest for the second, and $`\lfloor(a-k)/2\rfloor`$ unmarked positions common to both. The marks are recovered from the symmetric difference, and the two subset sizes are fixed given the parity of $k$. Hence at most $`B_a^2`$ choices including the marks. Multiply over blocks.

Let $`e_S`$ be the loss at $`T_S`$ for the conditional product. The product of two clipped atoms is bounded by their product clipped at $`t^2`$. Thus

```math
 \begin{aligned}
 \sum_S Z_S e_S&\le 1-(1-e)^2\le2e,\\[0pt]
 \delta_0=\sum_{\partial S=0} Z_S e_S
 &\le \sum_i(F_i^2-A_i^2)\le e/4+e^2+o(1),\\[0pt]
 s_0=\sum_{\partial S=0} Z_S
 &=\sum_i F_i^2\le (1+e)/8+e^2+o(1).
 \end{aligned}
```

The last two inequalities expand $`F=A+(F-A)`$ using (2), $`\sum_i A_i=1-e`$ and $`\sum_i(F_i-A_i)^2\le e^2`$.

On nonzero differences use the product estimate in (3) and lift. On zero differences use (4). Its uniform error integrates to $`o(1)`$, since masks with $`M_S T_S\gt Mt`$ have total weight at most $`gMt`$ and distance at most one. Convexity followed by Cauchy gives

```math
 \begin{aligned}
 D_3(F)&\le 2e+s_0 L+2\sqrt{s_0\delta_0}+o(1)\\[0pt]
 &\le (7/32)L+(1+\sqrt{7/16})\sqrt e+o(1).
 \end{aligned}
```

We used $`s_0\le7/32+o(1)`$, $`\delta_0\le e/2+o(1)`$ and $`2e\le\sqrt e`$. Subtracting $`2\sqrt e`$ and taking upper limits contradicts $`L\gt0`$. Thus $`L=0`$.

## The one list and its error

For fixed $`H\ge g`$ choose caps $`t_j=H2^{-mn}/a_j`$ on positive-weight components and omit zero weights. Then

```math
 \sum_j a_j M t_j\le K H 2^{-mn} M=o(1),\qquad
 \sum_j a_j e_j\le\sum_x(Q(x)-H2^{-mn})_+ .
```

The first estimate uses $`2^{-mn}M=O_m(n^{-(m-2)/2})`$. The second holds pointwise because the sum of excesses at a common cap on weighted atoms is at most the excess of their sum. By $`L=0`$, convexity and Cauchy, the distance of the profile of $Q$ is at most $`2\sqrt{\sum_j a_j e_j}+o(1)`$. The average of the uniform remainder tends to zero by discarding the vanishing weight of indices with $`Mt_j`$ above the square root of its mean. The profile of $P$ is within $`\epsilon`$ by contraction under taking parities. Pass first to the upper limit in $n$, then let $H$ grow, proving (1).

When $`D_3(p)\le\epsilon`$, [the checked boundary construction](../cr-equality/review.md) at `5194c2325487c7e91bbd3a5c85b8e251bddfebc4` gives $`O_{m,\epsilon}((n\log(2n))^{(m-3)/2})`$ finite labels at the stated tolerance, including equality. Equation (1) alone leaves a gap when positive mass can concentrate above every fixed multiple of the uniform density.
