# Repeated products give a linear error bound

DEPEND · `cr-flat-hierarchy` · [reuse](../../../../../../OBLIGATIONS.md) · candidate hand proof.

Use the [same whole-word model](diffuse.md) and the same notation for affine hull distance. Fix $`2\le s\lt m`$. For any sequence, including subsequences, at whole-word TV at most $`\epsilon`$ with $`K=o(n^{(m-s+1)/2})`$,

```math
 \limsup_n D_s(p)\le \epsilon+\frac{2^s-4}{3}\xi
 \le\frac{2^s-1}{3}\epsilon,\qquad
 \xi=\lim_{H\to\infty}\limsup_n\sum_x(Q(x)-H2^{-mn})_+ . \qquad (12)
```

In particular **$`D_3(p)\gt7\epsilon/3`$ forces $`\Omega(n^{(m-2)/2})`$ labels for fixed profiles**. This improves [the first estimate](diffuse.md) at `7eb33709b74c69c36505fed332d18d57fd357953` and carries the same test to every higher dimension. Vanishing $`\xi`$ suffices for the exact strict threshold. The [verified construction including equality](../cr-equality/review.md) at `5194c2325487c7e91bbd3a5c85b8e251bddfebc4` uses $`O_{m,\epsilon}((n\log(2n))^{(m-s)/2})`$ finite labels at $`D_s(p)\le\epsilon`$. The argument below leaves a gap between these criteria for unrestricted lists.

## Allow every fixed finite number of factors

Use the class in [the repeated comparison](six.md#make-the-comparison-repeatable) at `031ccd1f9bb6fcdb44410e3a69e11e4fa42eed96` with $m$ blocks and exponent $`a=(m-s+1)/2`$. A product of $k$ normalized visible exponential quadratics on disjoint sites has its labels added in $`G=\mathbb F_2^m`$. In factor $j$ let $`N_j`$ be the number of signs and $`b_j`$ the shortest block length, possibly zero. Write

```math
 D=\prod_{j=1}^k \frac{2^{N_j}}{(1+b_j)^a},\quad
 F_i=\sum_{\pi(x)=i}f(x),\quad A_i=\sum_{\pi(x)=i}\min(f(x),t),
 \quad E_i=F_i-A_i,\quad e=\sum_i E_i.
```

For a score $`0\le w\le1`$, let $`\beta_s(w)`$ be its largest average on an affine space of dimension $s$. We will show, uniformly for each fixed $`m,s,k`$,

```math
 w\cdot A-\beta_s(w)\le c_s e+o(1),\qquad
 c_s=\frac{2^s-4}{3},\qquad Dt\to0. \qquad (13)
```

The argument uses three facts.

**Cutoffs.** The [dyadic cutoff and product rule](../cr-dyadic/hierarchy.md#capped-tests) at `aaabbdc977f00eb62b9914c37165222975d143b7` with [independent proof](../cr-thresholds/proof.md) at `da940943257207aec5d2839e593d6920dd0b27ca` apply at cost $`O_{m,s,k}(D)`$, including the tests with ignored cells. In each factor fix the surplus signs to leave every block of length $`b_j`$. Translations of the labels preserve the tests. The cost after summing restrictions is at most

```math
 2^{N_j-mb_j} B_{b_j}^{m}\max(1,mb_j-1)^{(s-1)/2}
 \le C_{m,s}\frac{2^{N_j}}{(1+b_j)^a}
```

by the central binomial estimate. Multiply the costs with a fixed factor $`2^{s-1}`$ per multiplication. In particular $`(2^s-1)A_i\le1-F_i+O_{m,s,k}(Dt)`$, or

```math
 2^s A_i+E_i\le1+O_{m,s,k}(Dt). \qquad (14)
```

**Masks.** Pair all words by their set $U$ of differing sites. The normalized positive-mass products $`W_U/Z_U`$, where $`W_U(x)=f(x)f(x^U)`$ and $`Z_U=\sum_x W_U(x)`$, have $`2k`$ factors by the [doubled energy identity (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7). Their profiles are invariant under translation by the label difference $`d=\partial U`$. Their masses $`Z_U`$ sum to one. For the split scales $`D_U`$ and caps $`T_U=t^2/Z_U`$,

```math
 \sum_{U:Z_U\gt0} Z_U D_U T_U \le C_{m,s,k}(Dt)^2. \qquad (15)
```

Indeed for a uniform cut in a factor with shortest block $b$, both sides have shortest length at least $`b/4`$ except with probability at most $`2m\exp(-b/8)`$. The expected reciprocal product of the two denominators is at most $`4^{2a}/(1+b)^{2a}+2m\exp(-b/8)=O_{m,s}((1+b)^{-2a})`$. Count the cuts and multiply over factors as in [bound (8)](six.md#a-scale-closed-under-products-and-cuts). Consequently errors uniform as $`D_U T_U\to0`$ integrate to $`o(1)`$ for bounded tests, discarding the vanishing weight with $`D_U T_U\gt Dt`$. Zero masses can be dropped. All limiting components can equivalently be handled by finite approximation on each word space.

**Suprema.** At a fixed $`m,s`$, take the supremum $L$ of the positive part of the limiting violation of a stated bound over all limit points with $`Dt\to0`$, taking the union over **fixed** finite $k$. All score and profile coordinates are bounded. Thus the bound with additive $`L+o(1)`$ is uniform at each fixed $k$ by compactness. We will apply it at $`2k`$ and force $`L=0`$. This never takes a limit with $k$ growing inside the estimates.

## Base case for products at the plane scale

Here $`s=2`$. For clarity the following argument gives the product extension directly using the nonrecursive algebra of [the plane candidate](../cr-affine-converse/planes.md) at `1462f6e2146ad1230b9eaa1e7ff5383674aeb706`. Normalize a nonzero score by its maximum plane average, so the average is one. Denote the normalized score by $v$. Each entry is at most four. First take $`v\le2`$ and apply the supremum convention to $`r=v\cdot A-1`$.

For each difference $`d\ne0`$, any two pairs of this difference make a plane. There is at most one pair with $`v_i+v_j\gt2`$. If it exists, set $`\lambda_d=v_i+v_j-2`$, and write

```math
 Y_d=A_i A_j-\sum_{\{k,l\}\ne\{i,j\},\ k+l=d}F_kF_l.
```

Count unordered pairs once. Put $`\lambda_d=Y_d=0`$ if no such pair exists. The clipped multiplication inequality is

```math
 r\le\sum_i(v_i A_i^2-F_i^2)+\sum_{d\ne0}\lambda_d Y_d+o(1). \qquad (16)
```

Here are details to verify the exact input used. Expand $`r=(v\cdot F-1)\sum_i F_i-v\cdot E`$. For each difference with a positive pair, all other pair coefficients are at most $`-\lambda_d`$. Drop the differences with none. Replacing products as in (16), the excess of the left side is bounded by

```math
 \sum_i E_i\left[v_i A_i-\sum_{j\ne i}\min(v_i,2-v_j) F_j\right].
```

This uses $`F_iF_j-A_iA_j\le E_i F_j+F_i E_j`$. For the quarter cutoff let $u$ be the least remaining mass divided by $`4-|T|`$ after excluding any set $T$ of at most three cells. Trimming $F$ at $u$ leaves $`4u`$, and each $`A_i\le u+O_{m,k}(Dt)`$ by the cutoffs above. Indeed if a minimizing set contains $i$ use its other points as ignored, and otherwise $`F_i\le u`$ by minimality. The trimmed masses outside $i$ sum to at least $`3u`$. Any three distinct coefficients in that inner sum total at least $`v_i`$. Before truncation their sum is at least two since any triple extends to a plane, and one truncation already supplies $`v_i`$. Filling the three cheapest positions first proves (16).

At a mask with nonzero difference apply the quarter cutoff on the product to the chosen cell, ignoring its mate. The other cosets have two equal full masses each, so half the mass outside the pair counts one representative per other coset. Summing over masks of that difference, with the cap $`t^2`$ before normalizing, gives $`Y_d\le o(1)`$ by (15). For zero difference the first sum in (16) is at most $`L\sum F_i^2+o(1)`$ by the supremum convention and (15). In both steps the clipped pair product covers the product of the two clipped atoms.

Thus at any limit with $`r\gt0`$ we have $`r\le L\sum F_i^2`$. By (14) and $`v\le2`$, $`e\le1/2`$ and $`\max_i F_i\le(1+3e)/4\le5/8`$ there. Hence $`L\le5L/8`$, proving the bounded case. A singleton score $`4e_i`$ passes by (14) and $`A_i\le F_i`$. If $`2\lt v_i\lt4`$, write $`v=(1-b)4e_i+b v'`$ with $`b=(4-v_i)/2`$. Then $`v'_i=2`$ and every pair outside $i$ sums to at most two in $`v'`$ by the triple bound. Planes avoiding $i$ pass by pairing, planes containing it by the decomposition. The case $`v_i=4`$ is a singleton. This proves (13) at $`s=2`$.

## Raise the dimension

Take $`s\ge3`$. Use the supremum convention for $`w\cdot A-\beta_s(w)-c_s e`$, with $`0\le w\le1`$. Write $`\beta=\beta_s(w)`$. For each mask let $`A^U`$ be the conditional product profile clipped at $`T_U`$, and $`e_U`$ its lost mass. Then

```math
 (1-e)w\cdot A\le\sum_U Z_U w\cdot A^U,\qquad
 \sum_U Z_U e_U\le 2e-e^2 .
```

This follows by multiplying clipped atoms and summing over ordered pairs. For $`d\ne0`$, $`A^U`$ is invariant under adding $d$. Project along $d$ and replace $w$ by its average within each two-point fiber. Each affine space of dimension $`s-1`$ downstairs lifts to one of dimension $s$, so the projected maximum average is at most $`\beta`$.

To apply (13) downstairs, in each of the $`2k`$ factors fix every sign in a pivot block with $`d_i=1`$. Deleting that bit after adding $d$ times the pivot parity gives the quotient labels on the other blocks up to a fixed translation. Each restriction has the same number of factors and its exponent is unchanged since $`(m-1)-(s-1)=m-s`$. Its shortest remaining block in each factor is no shorter. If $b$ signs altogether were fixed, the new scale is at most $`2^{-b}D_U`$. Normalize restrictions of positive mass and divide the cap by the restriction probability. The weighted mean of the new scale times cap is at most $`D_U T_U`$ since there are $`2^b`$ restrictions. Their weighted clipping losses sum to $`e_U`$ because words partition before clipping. Thus (15) allows the inductive bound after averaging. For zero difference use the current bound with additive $L$.

Write $`s_0=\sum_i F_i^2`$ for the weight of masks of zero difference. The total clipping loss on these masks satisfies, by (14),

```math
 \begin{aligned}
 \delta_0&=\sum_{\partial U=0}Z_U e_U
 \le \sum_i(F_i^2-A_i^2)=\sum_i E_i(2A_i+E_i)\\[0pt]
 &\le h e+(1-h)e^2+o(1),\qquad h=2^{1-s}.
 \end{aligned}
```

Consequently, using $`w\cdot A\le1-e`$,

```math
 \begin{aligned}
 w\cdot A-\beta
 &\le e(1-e)+c_{s-1}(2e-e^2)+(c_s-c_{s-1})\delta_0+Ls_0+o(1)\\[0pt]
 &\le c_s e+Ls_0+o(1).
 \end{aligned}
```

The scalar terms cancel exactly because $`(1-h)(c_s-c_{s-1})=1+c_{s-1}`$. At a limit with positive violation, $`1-e\ge c_s e`$ implies $`e\le3/7`$. By (14) we have $`s_0\le\max_i F_i\le2^{-s}+(1-2^{-s})e\le1/2`$. Hence $`L\le L/2`$, proving (13).

## Return to whole-word TV

Let $`u_i`$ denote the mass of $`\min(P,Q)`$ in cell $i$ of the actual list. Use the cap $`H2^{-mn}`$ on weighted components, where $`H\ge2^m`$ is fixed. This dominates all target atoms. Thus the summed clipped profiles dominate $u$. Normalize each positive component by dividing both the weight function and cap by its mixing probability. Their mean parameter $`Dt`$ is at most $`KH/(1+n)^a=o(1)`$. The sum of losses weighted by mixing probabilities is at most $`\sum_x(Q(x)-H2^{-mn})_+`$ by pointwise subadditivity of clipping. Discard a vanishing weight of large parameters as in (15), and apply (13) at $`k=1`$. For every $`0\le w\le1`$,

```math
 w\cdot p-\beta_s(w)
 \le \epsilon+w\cdot u-\beta_s(w)
 \le \epsilon+c_s\sum_x (Q(x)-H2^{-mn})_++o(1).
```

The maximum of the left side over these scores is $`D_s(p)`$. Indeed TV between probabilities is the maximum of their scored difference over the unit cube. Interchange the minimum over the finite convex hull and maximum over the cube by finite minimax, equivalently the duality of finite linear programs. The same word overlap is used throughout. Taking the upper limit and then letting $H$ grow proves (12), since each excess sum is at most the TV to the target.

**Remaining loss.** The mask identity controls $`(1-e)w\cdot A`$. Restoring the missing factor costs $`e\,w\cdot A`$ in this proof. A positive amount can remain even when the whole-word overlap has already spent the allowed error. The [aggregate obstruction](obstruction.md) shows why the unmodified projected comparisons cannot simply be used with zero loss.

[Recursion.lean](Recursion.lean) verifies the diagonal loss, coefficient identity, scalar dimension step and collision bound in the recurrence, and the scalar square and ratio closure for the six-cell argument. It takes the finite cutoff, the paired estimates and the limiting premises as hypotheses where relevant. It does not formalize the mask construction, the geometry, the limiting passage or the list transfer.
