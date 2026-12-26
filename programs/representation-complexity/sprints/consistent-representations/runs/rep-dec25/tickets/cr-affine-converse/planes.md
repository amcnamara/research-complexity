# A converse for mixtures of affine planes in any number of parity blocks

DEPEND · `cr-affine-converse` · [reuse](../../../../../../OBLIGATIONS.md) · candidate hand proof.

## Statement

Fix $`m\ge3`$. On $m$ disjoint blocks of $n$ signs each, let $`\pi(x)\in G=\mathbb F_2^m`$ be the parities of their negative counts. Write $`g=2^m`$. Lift any probability vector $p$ on $G$ to a target $P$ by using uniform words in each cell. Let $`\mathcal A`$ be the convex hull of uniform laws on affine subspaces of **dimension two** in $G$. Thus every generator has four cells, even when $m$ is large. Put

```math
 D=\min_{q\in\mathcal A}\mathrm{TV}(p,q),\qquad
 \rho=\max_i p_i,\qquad B_j=\binom j{\lfloor j/2\rfloor},\qquad b_j=2^{-j}B_j .
```

One label with fixed probabilities on a prechosen list of size $K$ selects a normalized exponential of a real quadratic on all visible signs, or a limit. Each label can redesign every field and interaction, including all cross interactions. There are no auxiliary signs, observations or free seeds. If the resulting law $Q$ has whole-word TV at most $`\epsilon`$ from $P$, then

```math
 D\le \epsilon + g^2\rho K\, b_n^m\sqrt{mn-1}. \qquad (1)
```

Consequently $`D\ge\epsilon+\gamma`$ for fixed $`\gamma\gt0`$ forces $`K=\Omega_{m,\gamma}(n^{(m-1)/2})`$. The finite bound permits $p$ to vary with $n$. For fixed $`0\lt\epsilon\lt1`$, the [independently checked construction](../cr-equality/review.md) at `5194c2325487c7e91bbd3a5c85b8e251bddfebc4` gives $`O_{m,\epsilon}((n\log(2n))^{(m-2)/2})=o(n^{(m-1)/2})`$ labels when $`D\le\epsilon`$, including equality. Thus for a **fixed profile** this distance decides the transition.

The [three-block argument](../cr-plane-gap/distance.md#which-nonnegative-tests-are-needed) at `285da5eeba7da651a4e5906768f022721da355f6` classified the vertices of a polytope with eight coordinates. Here we work with all its analogues directly. The key is to multiply the signed test by full mass and group the off-diagonal terms by their binary difference. A separate estimate pays for the resulting clipping losses.

## Test all plane averages at once

Let

```math
 \mathcal W=\{w\in\mathbb R_{\ge0}^{G}:\ \sum_{i\in H}w_i\le4
                      \text{ for every affine plane }H\}.
```

Use arbitrary block sizes $`\mathbf r=(r_1,\ldots,r_m)`$ including zeros, and define

```math
 N=\sum_j r_j,\qquad B(\mathbf r)=\prod_j B_{r_j},\qquad
 h(N)=\sqrt{\max(1,N-1)},\qquad M(\mathbf r)=B(\mathbf r)h(N).
```

For a nonnegative weight $f$ on labeled words, let $`F_i`$ be its full mass at label $i$, $`F=\sum_i F_i`$ and $`A_i=\sum_{\pi(x)=i}\min(f(x),t)`$ at cap $`t\gt0`$. Use the signed test

```math
 J_w(f,t)=\sum_i w_i A_i-F .
```

For every unnormalized $`f=\exp(q)`$ with $q$ a quadratic including a constant, we will prove

```math
 J_w(f,t)\le g M(\mathbf r)t\qquad(w\in\mathcal W). \qquad (2)
```

To derive (1), absorb the mixing probabilities into the components. Zero weights and component limits follow by continuity. Use $`t=g\rho\,2^{-mn}`$ throughout, at least the largest target atom. Write $`u_i`$ for the mass of $`\min(P,Q)`$ in cell $i$. Summing the clipped component profiles dominates $u$ coordinatewise, since the sum of clipped atoms dominates the clipped sum. Thus $`w\cdot u\le1+\delta`$ for all $`w\in\mathcal W`$, where $`\delta=gKM(\mathbf r)t`$ at equal lengths.

Some $`q\in\mathcal A`$ has $`u\le(1+\delta)q`$ coordinatewise. Otherwise strictly separate $u$ from the closed convex set $`(1+\delta)\mathcal A-\mathbb R_{\ge0}^G`$. Any separating vector scoring $u$ higher is nonnegative by the downward rays. Its maximum plane average is positive because every point belongs to a plane. Normalize this average to one to contradict the bound on $`w\cdot u`$. Since $`u\le p`$ and $`\sum_i u_i\ge1-\epsilon`$, the profile overlap of $p$ and $q$ is at least $`(1-\epsilon)/(1+\delta)`$. This proves (1). The same word overlap serves every score.

## The two earlier cutoff estimates

Use [the dyadic bounds](../cr-dyadic/hierarchy.md#capped-tests) at `aaabbdc977f00eb62b9914c37165222975d143b7` with [independent proof](../cr-thresholds/proof.md) at `da940943257207aec5d2839e593d6920dd0b27ca`. For $`p_0=2,4`$ write $`D_2=B(\mathbf r)`$, $`D_4=M(\mathbf r)`$ and

```math
 u_{p_0}=\min_{\substack{S\subseteq G\\[0pt]|S|\lt p_0}}
 \frac{\sum_{i\notin S}F_i}{p_0-|S|}.
```

The following statements are the inputs.

1. At every cell $i$, $`A_i\le u_{p_0}+D_{p_0}t`$. Also $`\sum_i\min(F_i,u_{p_0})=p_0 u_{p_0}`$.
2. Trimming cells to $`u_{p_0}`$ by removing largest atoms first affects at most $`p_0-1`$ cells. The sum of removed fractions in each is at most $`D_{p_0}`$, with at most one partial atom there. We call the resulting profile half or quarter balanced, respectively. Every cell is at most the corresponding fraction of its new total.
3. For a product on disjoint words with labels added, the quarter cost is at most twice the product of the factors' quarter costs. In particular, for a fixed cell $i$ we may ignore one other cell $j$ and charge half the full mass outside those two, plus this product cost times the cap. Use $`S=\{i,j\}`$ in the cutoff.

## Reduce to scores at most two

Any three distinct points extend to a plane by adding their sum, so their scores sum to at most four. In particular at most one entry can exceed two. The test for $`w=4e_i`$ has cost $`3M`$, where $`M=M(\mathbf r)`$. Indeed $`A_i\le (F-F_i)/3+Mt`$ and $`A_i\le F_i`$.

If $`2\lt w_i\lt4`$, take $`s=(4-w_i)/2`$ and write $`w=(1-s)4e_i+s v`$ with $`v_i=2`$, $`v_j=w_j/s`$ elsewhere. Each pair of distinct entries outside $i$ sums to at most two in $v$ by the triple bound in $w$. Thus $`v\le2`$, and any plane avoiding $i$ passes by pairing its points. For planes through $i$ use the decomposition and the equality of the singleton score's sum to four. So $`v\in\mathcal W`$. If $`w_i=4`$, all other entries are zero. By linearity on convex combinations, it remains to prove (2) when $`0\le w_i\le2`$ for all $i$. This restriction is preserved by translations.

## Products require only one recursive bound

Give two weights $f$ and $k$ on disjoint words product weights $`f(x)k(y)`$ with the labels added. They are exponential quadratics with sizes $`\mathbf r_1,\mathbf r_2`$. Write $`M_i=M(\mathbf r_i)`$. Suppose for all scores in $`\mathcal W`$ bounded by two and all caps the two factors pass (2) at costs $`R_i\le\lambda M_i`$ in place of $`g M_i`$. Then

```math
 J_w(fk,t)\le(3\lambda+16)M_1M_2t . \qquad (3)
```

**Half-balanced right factor.** First suppose $k$ is half balanced. Trim fractions from $f$ for quarter balance. On the retained fractions drop the positive caps, scaling each original row's contribution by its retained fraction. The resulting signed contribution is nonpositive, because the convolution of a quarter-balanced profile and a half-balanced profile, after normalization, belongs to $`\mathcal A`$.

To see this, omit zero totals. Any half-balanced probability is a mixture of uniform pairs. Partition a unit circle into intervals of its cell masses. A uniform point and its antipode lie in distinct cells almost surely and give the required pair mixture. For a fixed pair with difference $`d\ne0`$, convolution with a quarter-balanced probability gives equal masses within each coset of $`\{0,d\}`$, each point having mass at most one quarter. Coset masses are therefore half balanced. Mix pairs of distinct cosets by the same argument. Each such pair gives the uniform law on a plane.

A row at a left word of weight $`a\gt0`$ and label $i$ originally contributes $`a J_{w'}(k,t/a)`$, where $`w'_j=w_{i+j}`$. This is at most $`R_2 t`$. Zero rows contribute zero. The removed fractions sum to at most $`3M_1`$, so the cost is at most $`3M_1R_2`$. This argument only needs half balance and the test bound on the right. It splits the signed row contribution linearly before dropping any caps.

**Dominant right cell.** Otherwise trim the unique dominant cell $j$ to equal the sum of the others, writing $`k=k_0+k_1`$ for retained and removed weights. At most $`B(\mathbf r_2)`$ words have positive removed weight, since the bound on removed fractions is integral and at most one atom is partial. Testing these columns separately costs at most $`B(\mathbf r_2) R_1`$.

Write $U$ for the retained total. Every clipped cell of $`k_0`$ is bounded by

```math
 v=U/6+M_2 t .
```

Indeed the original quarter cutoff uses $`S=\{j\}`$ as a candidate and the original mass outside $j$ is $`U/2`$. Trimming only decreases the clipped masses. Together they sum to at most $`U/2+v\le4v`$, since $j$ contributes at most $v$. Thus their score is at most $v$ times the sum of the four largest entries of $w$. This follows by filling the highest scores first. Adding the four triple bounds on these entries gives a sum of at most $`16/3`$. Consequently

```math
 J_w(k_0,t)\le(16/3)v-U\le(16/3)M_2t .
```

This checks the test again after trimming, even though $`k_0`$ need not be a quadratic exponential. Apply the first case to $`fk_0`$ and add the removed-column estimate by subadditivity of clipping. Since $`B(\mathbf r_2)\le M_2`$, this proves (3).

## Paying for clipping

Write $`E_i=F_i-A_i\ge0`$ for mass above the cap. For distinct $i,j$ let $`\ell_{ij}=(w_i+w_j-2)_+`$, with $`x_+=\max(x,0)`$. We first show, for each $i$,

```math
 w_i A_i\le\sum_{j\ne i}(w_i-\ell_{ij})F_j+w_i Mt . \qquad (4)
```

The coefficient $`w_i-\ell_{ij}=\min(w_i,2-w_j)`$ is nonnegative. On any three distinct indices $j$ outside $i$, the three untruncated values $`2-w_j`$ sum to at least two by the triple bound. Truncating each at $`w_i\le2`$ leaves sum at least $`w_i`$, whether or not any truncation occurs.

Put $`u=u_4`$. The masses $`\min(F_j,u)`$ outside $i$ total at least $`3u`$, and each is at most $u$. Multiplying them by the coefficients above gives at least $u$ times the sum of the three smallest coefficients. Indeed any mass short of $u$ at those three places is covered by mass at no smaller coefficient elsewhere. Thus the full weighted sum in (4) is at least $`w_i u`$. Apply the quarter cutoff $`A_i\le u+Mt`$. This argument also covers $`u=0`$.

## Multiplication by full mass

For $`d\ne0`$ the unordered pairs of difference $d$ partition $G$. Any two distinct such pairs form a plane. Consequently at most one pair has $`w_i+w_j\gt2`$. If there is one, call it $`P_d=\{i,j\}`$, put $`\lambda_d=\ell_{ij}`$, and let $`\mathcal D`$ collect these differences. For every other pair $`\{k,l\}`$ of the same difference,

```math
 w_k+w_l-2\le-\lambda_d .
```

Define the following expressions, counting each unordered pair once.

```math
 \begin{aligned}
 Y_0&=\sum_i(w_i A_i^2-F_i^2),\\[0pt]
 Y_d&=A_i A_j-\sum_{\substack{\{k,l\}\ne P_d\\[0pt]k+l=d}}F_kF_l
             \qquad(P_d=\{i,j\},\ d\in\mathcal D),\\[0pt]
 Y&=Y_0+\sum_{d\in\mathcal D}\lambda_d Y_d .
 \end{aligned}
```

With $`r=J_w(f,t)`$ we claim

```math
 (r-2Mt)F\le Y . \qquad (5)
```

Expand the product with the full mass first.

```math
 rF=\sum_i(w_i-1)F_i^2+
       \sum_{\{i,j\},\,i\ne j}(w_i+w_j-2)F_iF_j-F\sum_i w_i E_i .
```

In the off-diagonal sum, discard differences without a positive pair. For each remaining difference keep the positive coefficient and upper bound all other coefficients by its negative. To obtain $Y$ we still have to replace $`F_i^2`$ by $`A_i^2`$ on the terms with coefficient $`w_i`$, and $`F_iF_j`$ by $`A_iA_j`$ on positive pairs. The first loss per cell before weighting is $`E_i(F_i+A_i)`$. The second loss per pair before weighting is at most $`E_i F_j+E_j F_i`$. Including the last term of the expansion, this gives

```math
 \begin{aligned}
 rF-Y
 &\le\sum_i E_i\left[w_i(F_i+A_i-F)+\sum_{j\ne i}\ell_{ij}F_j\right]\\[0pt]
 &=\sum_i E_i\left[w_i A_i-\sum_{j\ne i}(w_i-\ell_{ij})F_j\right]\\[0pt]
 &\le Mt\sum_i w_i E_i\le 2MtF .
 \end{aligned}
```

The last line uses (4), proving (5). In particular, if $`r\gt2Mt`$, then $`r(r-2Mt)\le Y`$ since $`w\le2`$ implies $`r\le F`$. No bound on the number of large atoms in the original list is assumed.

## Fixed differences and quadratic products

For a subset $S$ of the sites write $`x^S`$ for $x$ flipped on $S$, $`\mathbf s`$ for its block sizes and $`\partial S`$ for those sizes modulo two. Set

```math
 W_S(x)=f(x)f(x^S),\qquad M_S=M(\mathbf s)M(\mathbf r-\mathbf s).
```

For each fixed $S$, the quadratic $`q(x)+q(x^S)`$ has no terms crossing the cut. Indeed products of signs on opposite sides change sign, and terms on the same side double. Thus $`W_S`$ is a product as in (3). The label of $x$ is the sum of its two part labels. This cancellation is classical doubled-energy algebra, as in [Chayes, Machta and Redner, equation (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7). Only the equality of energies is needed.

For any oriented $`i,j`$ with $`i+j=d`$, the ordered pairs from those cells are exactly $`(x,x^S)`$ with $`\pi(x)=i`$ and $`\partial S=d`$. Products of two clipped weights are at most the corresponding product clipped at $`t^2`$. For $`d=0`$, provided the two part costs in (3) are bounded by $`\lambda`$ times their scales,

```math
 Y_0\le\sum_{\partial S=0}J_w(W_S,t^2)
 \le(3\lambda+16)t^2\sum_{\partial S=0} M_S . \qquad (6)
```

For $`d\in\mathcal D`$, orient the chosen pair as $`i,j`$. At each $`\partial S=d`$ use the quarter product bound on $`W_S`$ for cell $i$ ignoring $j$. Since $`W_S(x^S)=W_S(x)`$ and flipping $S$ translates the label by $d$, the two full masses in every comparison pair coincide. Half of their sum is exactly the mass at one chosen representative. Summing over those masks gives one full product $`F_kF_l`$ per unordered comparison pair. The clipped positive mass covers $`A_i A_j`$ in the chosen orientation. Thus

```math
 Y_d\le2t^2\sum_{\partial S=d} M_S . \qquad (7)
```

These are just reorganizations of weighted word pairs. The sampler is never given an extra sample or a mask.

## Closing the bound

For every $`d\in G`$ the [central subset count](../cr-plane-gap/reverse.md#counting-cuts-and-closing-the-induction) gives

```math
 \sum_{\partial S=d}B(\mathbf s)B(\mathbf r-\mathbf s)\le B(\mathbf r)^2 .
```

In a block of length $a$, specify the symmetric difference of size $k$ of two ordered subsets. Give $`\lfloor k/2\rfloor`$ sites in it to the first subset and select $`\lfloor(a-k)/2\rfloor`$ common sites outside. This gives $`B_k B_{a-k}`$ choices. For prescribed parity of $k$ the two subset sizes are fixed, so the count over these differences is at most $`B_a^2`$. Multiply over blocks.

For $`N\ge5`$, $`2h(j)h(N-j)\le h(N)^2`$. With positive part sizes use the sum of the two squares, at most $`N-1`$. At the endpoints use $`2\sqrt{N-1}\le N-1`$. Each mask sum in (6) and (7) is therefore at most $`M^2/2`$.

Induct on $N$. Through size four a cell contains at most $M$ words. Each nonempty block contributes $`2^{r_i-1}`$ choices, equal to $`B_{r_i}`$ through size two. At most one block can have length three or four, contributing ratio $`4/3\le h(N)`$. The empty system has one word. Since $`w_i\le2`$, $`r\le\sum_i A_i\le g Mt`$ in the base cases.

Otherwise take $`\lambda`$ to be the larger of $g$ and the supremum of $`r/(Mt)`$ at the current block lengths over the restricted scores, all quadratics and all positive caps. This is finite by cardinality. Smaller parts pass with $g$ by induction, and the full or empty cut can use $`\lambda`$ on the original sizes. If $`\lambda\gt g`$, take the supremum along tests approaching it, with $`r\gt2Mt`$. From (5)–(7), $`\lambda_d\le2`$ and $`|\mathcal D|\le g-1`$,

```math
 \lambda(\lambda-2)
 \le (3\lambda+16)/2+2(g-1)
 =3\lambda/2+6+2g . \qquad (8)
```

This is impossible for $`\lambda\gt g\ge8`$, since it implies $`\lambda^2\le(11/2)\lambda+6`$. This proves (2) for the restricted scores. The singleton reduction completes (2) and hence (1).
