# A cubic ceiling with adaptive coordinates and replacement of witnesses

**Candidate barrier for the gadget obligation.** The coordinate may be chosen after seeing the rectangle. For each desired output the proof may switch to **any** parent input pair giving that output. Even with both freedoms, a uniform multiplicative induction on one rectangle of projected tails gives at most a cubic exponent in the codimension fraction. This leaves the quadratic probability question open.

## Law, target and control

Alice has a fair bit string $x$. Bob independently has a uniform $t$-subset $C$ and a fair orientation string $b$, independent of $C$. The output at $i$ is $`b_i`$ on $C$ and $`b_i\oplus x_i`$ elsewhere. Call these tables constant and mixed respectively. Write $`\mu_t`$ for this law, $`Z(R)`$ for the output set of a nonempty rectangle $`R=A\times B`$ and $`k(R)`$ for the least number of coordinates fixed by a face contained in $`Z(R)`$. We can cut down to the prescribed layer on Bob's side first. All logs are natural.

Take $`t=\lfloor\gamma n/3\rfloor`$ with $`\gamma\gt0`$ small and fixed. For $`k(R)\ge\gamma n`$ the existing [hand proof](../lift-masks/proof.md), equation (1), gives

```math
\mu_t(R)\le(n+1)(1-(t/n)^2)^{\gamma n-t}.
```

This gives a rate per coordinate of $`(2/27+o(1))\gamma^3`$ as $`n\to\infty`$ and then $`\gamma\to0`$. Could the true rate be at least $`c\gamma^2`$ for some absolute $`c\gt0`$?

The supervisor's control takes both $x$ and $b$ of weight at most $`H=\lfloor(1-\gamma)n/2\rfloor`$, with every mask on the layer allowed. The image is exactly the ball of radius $`2H`$. Split the support of any such word between $x$ and $b$ and choose the mask outside the support of $x$, possible since $`t\le n-H`$. Conversely, output ones require input ones. Hence $`k=n-2H`$. The rate by the binomial estimate is

```math
\lim_{n\to\infty}-n^{-1}\ln\mu_t(R)
=2\left(\ln 2-\mathcal H((1-\gamma)/2)\right)
=\gamma^2+O(\gamma^4),
\qquad
\mathcal H(u)=-u\ln u-(1-u)\ln(1-u).
```

Thus a quadratic guarantee would have optimal order. The construction below tests a proof method.

## Which induction is limited

For $`0\lt p,s\lt1`$ use the normalized product law $`\nu_p`$ with independent constant flags of probability $p$, keeping the two fair strings. At any nonempty parent of positive dimension choose the best of all the following steps.

* Choose any coordinate $i$. Take a nonempty rectangle $`R'=X\times Y`$ on the other coordinates, with $`X\subseteq\pi_{-i}A`$ and $`Y\subseteq\pi_{-i}B`$. Projection on Bob's side deletes the entire table.
* Either require both values at $i$ for every word of $`Z(R')`$ and put $`e=0`$, or require one common bit at $i$ for every word and put $`e=1`$. The sole extension requirement is containment of the resulting words in $`Z(R)`$. The representing pair may change completely, even between two extensions of the same word.
* Score the step by $`s^e\nu_p(R')`$. Write $M$ for the maximum score and $`D=D(p,s)`$ for the least dimension-independent factor with $`\nu_p(R)\le DM`$ at all parents.

Here $M$ is positive by taking one pair, and fixing a row prefix and a table prefix of largest section mass on each side gives $`D\le1/s`$. This enlarges the operation of the [earlier rate calculation](../lift-masks/rate.md), which prescribes the coordinate and keeps each pair when prefixing. Since $`k(R)\le k(R')+e`$, iteration gives

```math
\nu_p(R)\le D^n s^{k(R)}. \qquad (1)
```

Write $`\lambda=-\ln s`$ and $`\delta=h/n`$ for a target $`k(R)\ge h`$. For the full law the rate from (1) is $`E=\delta\lambda-\ln D`$. For the exact layer it is $`E_t=E+n^{-1}\ln\Pr_p[|C|=t]`$ by conditioning. Bias and charge may be optimized separately for each target and dimension.

**Barrier.** Put $`L=(5+\sqrt{13})/4`$. Uniformly over the bias and charge as $`\delta\downarrow0`$, we have

```math
E\le (L+o(1))\frac4{27}\delta^3,\qquad
E_t\le L(\delta-t/n)(t/n)^2+o(\delta^3)
\quad (0\lt t/n\lt\delta). \qquad (2)
```

In particular the leading coefficient at the requested layer with $`\delta=\gamma`$, first taking large dimension, is at most $`2L/27`$. The previous induction attains at least $`2/27`$ there. The ceiling concerns the bound from (1) using a common factor for **all** parents. A step keeping multiple rectangles, using extra tail inputs outside the projections, exploiting the remaining mask count, or charging different costs at different parents could escape it.

## Two global tests

First take every row and, for a given mask count $t$, columns with that count and exactly $`\lfloor t/2\rfloor`$ constant ones. Every face in the image has to fix at least that many ones and at least $`t-\lfloor t/2\rfloor`$ zeros, by considering its two extreme completions. Thus $`k\ge t`$. At least a fraction $`1/(t+1)`$ of that layer is retained. Applying (1) for each count and summing with weight $`s^{-t}`$ gives

```math
(1-p+p/s)^n\le(n+1)^2 D^n .
```

Second, use even row parity, no constants and even orientation parity. The image has only even words so $`k=n`$ and the mass is $`(1-p)^n/4`$. Taking roots and limits in the two tests gives

```math
D\ge 1-p+p/s\ge s^{-p},\qquad D\ge (1-p)/s . \qquad (3)
```

If $`E\gt0`$ then $`p\lt\delta`$ and $`(1-\delta)\lambda\lt-\ln(1-p)`$. In particular both $p$ and $`\lambda`$ tend to zero with $`\delta`$.

## A parent hard at every position

Let $`0\lt p\le1/16`$. Use $N$ disjoint pairs of positions. Call a row block defective if it has odd parity. For Bob exclude blocks with two equal constant tables, and call a remaining block good if both tables are mixed with even orientation parity. Every other allowed block is defective. In particular two opposite constants are retained as a defect. Take the rectangle of rows with at most $K$ defects and columns with at most $J$ defects and no excluded block.

The image consists of all words with at most $`K+J`$ odd blocks. An odd output needs at least one defect. Conversely split the odd blocks between the parties and use only mixed tables, choosing orientations to realize the desired bits. If $`K+J\le N`$ the minimum codimension is $`2(N-K-J)`$, since each block with a free bit can be made odd independently. The rectangle is invariant under permutations of blocks and swaps within blocks.

Delete an arbitrary position $i$ with mate $j$. There are $`\ell=N-1`$ other blocks. Work in the original product measures on tails.

* Row tails of mass $`F_A`$ have fewer than $K$ defects on the other blocks and allow either prefix. Tails of mass $`R_A`$ have exactly $K$ and force $`x_i=x_j`$. Call the latter rigid and split them by $`u=x_j`$.
* Require all other column blocks allowed. Tails of mass $`F_B`$ have fewer than $J$ defects there, with arbitrary mate, so both mixed prefixes are available. Tails of mass $`R_B`$ have exactly $J$ defects and a mixed mate. These rigid tails require a mixed prefix with $`b_i=b_j`$. Split them by $`v=b_j`$. No other tails occur in the projection.

Divide the two tail masses by $`\alpha=F_A+R_A/2`$ and $`\beta=F_B+R_B/2`$, respectively. Put $`a=R_A/(2\alpha)`$ and $`b_*=R_B/(2\beta)`$. The normalized masses of the flexible class and the two rigid signs are $`1-a,a,a`$ and $`1-b_*,b_*,b_*`$. A constant prefix of a specified sign has tail mass $`(1-p/2)F_B`$, since on flexible tails only the equal constant at the mate is forbidden. Thus the normalized parent mass is

```math
\frac{\nu_p(R)}{\alpha\beta}=(1-p)+p(1-p/2)(1-b_*) .
```

Choose a parameter $`0\lt r\le1/2`$, independent of $s$ for now. Given that a column block is allowed, its defect probability is $`\eta`$ below. Set

```math
\eta=\frac{1+2p-2p^2}{2-p^2},\qquad
\kappa=\frac{1-r}{2},\qquad
\zeta=\frac{\eta(1-r)(1-p)}{(1-r)(1-p)+2r(1-\eta)},\qquad
K=\lfloor\kappa\ell\rfloor,\quad J=\lfloor\zeta\ell\rfloor .
```

We use these parameters when $`\kappa+\zeta\lt1`$. They satisfy $`a,b_*\to r`$ as $`\ell\to\infty`$. Indeed for $`W\sim\mathrm{Bin}(\ell,q)`$ and $`m=\lfloor\xi\ell\rfloor`$ with $`0\lt\xi\lt q`$,

```math
\frac{\Pr[W\lt m]}{\Pr[W=m]}\longrightarrow \frac{\xi(1-q)}{q-\xi}.
```

Successive ratios going down from $m$ converge at each fixed offset to $`\xi(1-q)/((1-\xi)q)\lt1`$ and are bounded above by it, so one may sum the geometric limit. Use $`(q,\xi)=(1/2,\kappa)`$ on rows and $`(\eta,\zeta)`$ on columns, dividing the latter ratio by $`1-p`$ for the mixed mate. Both flexible to rigid ratios tend to $`(1-r)/(2r)`$. In particular the parent in these units tends to

```math
P=1-pr-\tfrac12p^2(1-r). \qquad (4)
```

## Forcing the prefix after arbitrary changes of representatives

Couple the two conditional laws of rigid tails, first with fixed mate signs $`u,v`$. Choose the two defect sets $`S,T`$ uniformly among disjoint sets of respective sizes $`K,J`$ on the other blocks. Each set alone has its required uniform law. Given them, draw blocks independently.

* Outside $T$, draw the row uniformly of its required parity and the column independently with mixed tables and a uniform even orientation.
* On $T$, the row is even, so draw it as $`(d,d)`$ for a fair bit $d$. Draw the table kinds under Bob's conditional defect law. With no constants or with two, take a uniform odd orientation independent of $d$. With just one, take a uniform orientation of parity $`1\oplus d`$. This is uniform on all four orientations after averaging over $d$, and the output is odd because just one copy of $d$ contributes.

This produces the required marginals and exactly $`K+J`$ odd output blocks away from the deleted block. In **every** parent representation of the resulting tail word we must have

```math
z_i=z_j=u\oplus v . \qquad (5)
```

Indeed a different bit would add one more odd block. Thus the paired construction gives a constraint on the decoded word itself.

For a child rectangle let $`x_u,y_v`$ denote the conditional fractions of rigid tails retained on the two sides at each sign. Write $`x=(x_0+x_1)/2`$, $`y=(y_0+y_1)/2`$ in the rest of the argument. Its mass in the chosen units is at most

```math
(1-a+2ax)(1-b_*+2b_*y)=(1-r+2rx)(1-r+2ry)+o(1), \qquad (6)
```

uniformly over the children. For a fixed bit extension, (5) prohibits joint retention for each of the two sign pairs of the opposite sum. By the marginals $`x_u+y_v\le1`$ for those pairs. Therefore $`x+y\le1`$ and the product on the right in (6) is at most one by arithmetic-geometric mean. The fixed score is at most $`s+o(1)`$.

For a free extension all four sign pairs prohibit joint retention. Take independent fair mate signs in the coupling. The two retained events have probabilities $x$ and $y$ and joint probability zero. We need a quantitative gain over $`x+y\le1`$.

### Correlation of the coupling

The absolute correlation of any two nonconstant real functions of the respective rigid tails is at most $`\rho`$, where

```math
\rho^2=\max\left\{\frac{\kappa\zeta}{(1-\kappa)(1-\zeta)},\ \theta\right\}\lt1,\qquad
\theta=\frac{2p(1-p)}{1/2+p-p^2}.
\qquad (7)
```

Here $`\theta`$ is the conditional probability of just one constant given an allowed defective column block.

First consider functions of the sets $`S,T`$ alone. Between adjacent $K$-sets, differing by one swap, couple their uniform disjoint $J$-sets by applying that same swap. The $J$-sets are identical except with probability $`J/(\ell-K)`$, and then adjacent. Thus conditional averaging from the $J$-slice to the $K$-slice contracts the maximum difference along one swap by that factor. The reverse factor is $`K/(\ell-J)`$. These operators are adjoints for uniform probabilities. Their composition is positive semidefinite and preserves centered functions. Each nonzero centered eigenfunction has positive maximum difference by connectivity. Its eigenvalue is at most the product of the two factors. By the finite spectral theorem this bounds the **squared** norm of conditional averaging on centered functions. The product is at most the first term of (7), including the effect of the floors. It suffices to take $`\ell`$ large enough that both slices are nontrivial.

Now condition on $`S,T`$. Each row block has one fair bit left, independent across blocks and of the fair row mate. Conditional expectation of its centered sign given the column has squared norm zero outside $T$. On $T$ it has squared norm $`\theta`$, since just the case of one constant reveals the bit. The independent mate contributes zero. Products of the centered signs on subsets of these bits are an orthonormal basis. Under conditional expectation their images are orthogonal by independence and centering, with squared norm at most $`\theta`$ for every nonempty subset. This proves the conditional bound.

Finally the conditional row marginal depends only on $S$, and the conditional column marginal only on $T$. Decompose the covariance into covariance of conditional means and average conditional covariance. The first term is bounded in absolute value by $`\rho`$ times the product of standard deviations of those means. The second is bounded by $`\rho`$ times the geometric mean of the two expected conditional variances by Cauchy-Schwarz. A second Cauchy-Schwarz and total variance give the stated bound.

### Free score

Apply (7) to the event indicators. From zero joint probability we get $`xy\le\rho^2(1-x)(1-y)`$ by squaring and cancelling when $`xy\gt0`$, and trivially otherwise. Thus with $`d=\rho^{-2}-1`$,

```math
1-x-y\ge dxy,\qquad xy\le1/4 .
```

Expanding (6) without its error term gives

```math
\begin{aligned}
(1-r+2rx)(1-r+2ry)
&=1-r^2-2r(1-r)(1-x-y)+4r^2xy\\[0pt]
&\le 1-r^2+\max\{0,r^2-r(1-r)d/2\}=:U .
\end{aligned}
```

The free score is at most $`U+o(1)`$. This holds at every coordinate. By (4) and the fixed score bound, taking $`N\to\infty`$ at fixed parameters gives the necessary cost

```math
D(p,s)\ge\frac{1-pr-p^2(1-r)/2}{\max\{s,U\}} . \qquad (8)
```

## Rate calculation

It suffices to consider sequences with $`\delta\downarrow0`$ and $`E\gt0`$. We show

```math
\lambda\le (L+o(1))p^2 . \qquad (9)
```

By (3), $`p,\lambda\to0`$. As $`p,r\to0`$ in the range $`\kappa+\zeta\lt1`$, expansion of the displayed rational functions gives

```math
\zeta=\tfrac12+p-r/2+O((p+r)^2),\qquad
d=\frac{1-\kappa-\zeta}{\kappa\zeta}=4(r-p)+O((p+r)^2).
```

Indeed $`\theta\to0`$ while the first term in (7) tends to one.

If $`\lambda/p^2`$ were unbounded, pass to a subsequence tending to infinity and take $`r=\sqrt{1-s}`$. Then $`r^2\sim\lambda`$, $`p=o(r)`$, and $`\kappa+\zeta=1-r+o(r)\lt1`$. Since $`d\sim4r`$, we have $`U=1-r^2=s`$. In (8) the numerator is $`1-o(r^2)`$, so $`\ln D\ge(1-o(1))\lambda`$, contradicting $`E\gt0`$.

Now suppose along a subsequence $`\lambda/p^2\to w\gt L`$ finite. Choose $c$ with

```math
c_0=\frac{3+\sqrt{13}}4\lt c\lt 2,\qquad c+1/2\lt w.
```

This is possible since $`L=c_0+1/2`$. Put $`r=cp`$. Then $`\kappa+\zeta=1-(c-1)p+O(p^2)\lt1`$. We have

```math
P=1-(c+1/2)p^2+O(p^3),\qquad
U=1-2c(c-1)p^2+O(p^3),\qquad
s=1-wp^2+o(p^2).
```

The second term of the maximum in $U$ is positive for small $p$ since $`c\lt2`$. Both $`2c(c-1)`$ and $w$ exceed $`c+1/2`$ by the choice of $c$. Thus (8) forces $`\ln D\ge\Omega(p^2)`$, whereas $`\delta\lambda=o(p^2)`$. This proves (9).

From (3) and (9),

```math
E\le(\delta-p)\lambda\le(L+o(1))(\delta-p)p^2 .
```

Maximizing at $`p=2\delta/3`$ gives the first bound of (2). Put $`q=t/n\in(0,\delta)`$. If $`E_t\gt0`$, the loss in conditioning satisfies

```math
E\ge -n^{-1}\ln\Pr_p[|C|=t]
\ge q\ln(q/p)+(1-q)\ln((1-q)/(1-p))
\ge \frac{(q-p)^2}{2\delta}.
```

Compare the atom to the same one at bias $q$, then use the second derivative $`1/(x(1-x))\ge1/\delta`$ between $p$ and $q$ and the zero value and derivative at $p$. Hence $`|p-q|=O(\delta^2)`$. Replacing $p$ by $q$ in the cubic costs $`O(\delta^4)`$, proving (2).

## Terminal accounting and remaining question

If every face with one common valid label fixes at least $h$ letters, each nonempty rectangle with a single valid label has $`k\ge h`$. On the unrestricted product, (1) and the union bound give a lower bound $`nE`$ on the log number of such covering rectangles, even with overlap. The [existing bound](../lift-masks/proof.md), equation (6), gives at least $`4h^3/(27n^2)`$. Equation (2) limits the improvement from this particular deduction. It gives no upper bound on the actual cover size. It also supplies no width-to-size transfer for labels admitting short certificates.

The paired parent controls a uniform local cost. For instance, its row restriction alone has exponentially small mass in $`r^2 N`$ for fixed $r$ by the binomial tail bound. There is no assertion that iterating on these examples keeps incurring the same loss. A remaining test is whether tracking how many nearly tight steps can coexist on a single path gives a quadratic rate on the prescribed layer. Neither the control nor the local obstruction decides this.

## Source comparison

The set part of (7) concerns the complete bipartite Kneser walk of [Alev, Jeronimo and Tulsiani, arXiv v1](https://arxiv.org/pdf/1907.07833v1#page=32), Definition 5.36 and Section 5.5, also indexed under the [FOCS 2019 DOI](https://doi.org/10.1109/FOCS.2019.00021). For clarity the swap proof derives the two-step bound directly and takes a square root for correlation. For $`\ell=3`$ and $`K=J=1`$ the two-step centered norm is $`1/4`$ and the one-step norm is $`1/2`$. The paired parent, the coupling of the actual tables and the score bound here require additional arguments beyond the set walk.

For the earlier lifting comparisons and the distinction between the full uniform law, the all-mixed control and an exact layer see the [parent record](../lift-masks/proof.md). Local semantic searches and the academic graph search for the disjoint-set estimate included S2AG CS v2 dated 2026-11-10, arXiv snapshot 316 with metadata through 2026-12-25 and Crossref links through 2026-07. Reference coverage was incomplete. No priority or version-equivalence claim relies on these searches.
