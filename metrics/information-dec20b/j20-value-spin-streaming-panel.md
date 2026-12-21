# Immediate sign feedback leaves the three-spin detection order unchanged

VALUE · `j20-value-spin-streaming-panel` · 21 December 2026 UTC · start `f8b8c65a5`. Hand proof with partial checks. Independent review and priority open.

## Experiment

Use the [panel detection experiment](j20-value-spin-panel-detection.md), pinned at `9c3b21297`. Let $U$ be uniform on $n$ signs, $`\phi_e`$ the products indexed by $`d=\binom n3`$ unordered triples of distinct sites, $G$ a vector of $d$ independent standard Gaussians, $`0\lt\beta\le1/16`$ fixed and known, $`\kappa=\beta/n`$ and $`\alpha=\kappa^2`$. Set

```math
 W_G=\exp(\kappa G^\top\phi-d\alpha/2),\quad
 Z_G=\mathbb E_U W_G,\qquad P_G=U W_G/Z_G .
```

Test fair words against words drawn independently from $`P_G`$ given one shared hidden $G$. Charge fresh words. Within each word query at most $`k=\lfloor\sqrt n\rfloor`$ distinct sites, seeing each sign before choosing the next site. Past records, arbitrary computation and randomness are free. Finish each word before moving to the next. Both errors must be at most $`1/3`$, averaging the second over the disorder.

**The least number of words remains $`\Theta_\beta(n^{5/4})`$.** One fixed panel suffices by the parent result. For $`t=o(n^{5/4})`$ every such adaptive policy has transcript TV tending to zero. We keep the same reference and Gaussian comparison as in that result. Below we prove the required changes. In particular its two separate matrix identities in (8) cannot simply be assumed.

I knew the parent calculation, the supervisor's concern about loss of orthogonality, and the Gaussian coordinate comparison before predicting unchanged order. The first new difficulty is bounding an approximation on the actual answer tree. The second is that the quadratic term from triples reaching outside the tree's selected set has drift. That drift cancels only after the score and Gaussian entropy terms are combined.

## A fair tree

Fix the seed and earlier records. Pad to exactly $k$ distinct queries, ignoring unneeded answers. A leaf fixes $k$ signs on its realized set $S$ and imposes no condition on the other signs. For a fair full word $X$ write $`\mathcal L`$ for the leaf and $`\chi_I`$ for any sign product. Then

```math
 \mathbb E[\chi_I(X)\mid\mathcal L]
 =\mathbf1_{\{I\subseteq S\}}\chi_I(X). \qquad (1)
```

This also holds at intermediate nodes. In particular the right side is a contraction of the original polynomial in every $`L^p`$ norm for $`p\ge1`$ when applied linearly. We also need a bound that charges the number of signs read.

**Tree estimate.** For even $`p\ge2`$ and coefficients $`|c_I|\le1`$,

```math
 \left\|\sum_{|I|=q,\ I\subseteq S} c_I\chi_I\right\|_{L^p}^2
 \le ((p-1)n^{2/p})^q\binom{k}{q}. \qquad (2)
```

In the fair walk, inserting a newly queried site $i$ gives its fresh sign times the preceding sum at level $`q-1`$ for coefficients $`c_{J\cup\{i\}}`$ with $`i\notin J`$, set to zero otherwise. At time $s$ the squared $`L^p`$ norm of this predictable coefficient is bounded by $`n^{2/p}`$ times the maximum squared norm of the $n$ fixed-index versions at time $`s-1`$. For a fair new sign $`\epsilon`$ and predictable $a,b$,

```math
 \|a+\epsilon b\|_p^2\le\|a\|_p^2+(p-1)\|b\|_p^2 .
```

Indeed expand the even power, use Hölder for each surviving term and use $`\binom p{2j}\le\binom{p/2}j(p-1)^j`$ by successive ratios. Sum in time and use $`\sum_{s=1}^k\binom{s-1}{q-1}=\binom{k}q`$. Induction from constants proves (2). Keeping the binomial factor is useful for growing degrees.

This uses the level-by-level random path method in [Girish, Tal and Wu, standard decision tree overview and Lemma 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol200-ccc2021/LIPIcs.CCC.2021.39/LIPIcs.CCC.2021.39.pdf#page=6). We need the moments of a projected polynomial along the path, with the binomial dependence explicit. We give the short argument to fix the cost and make no novelty claim for this tree estimate.

## Approximation on leaves

As in [parent (1)–(4)](j20-value-spin-panel-detection.md), let $P_S$ be the diagonal projector onto contained triples and define

```math
 \begin{aligned}
 u_e&=\kappa\mathbf1_{\{e\subseteq S\}}\phi_e(X),\\[0pt]
 A_{ef}&=\alpha\mathbf1_{\{e\ne f,\ e\setminus S=f\setminus S\ne\varnothing\}}
 \chi_{e\triangle f}(X),\\[0pt]
 h&=u^\top G,\quad j=G^\top A G/2,\quad
 v=\|u\|^2,\quad w=\mathrm{tr}(A^2)/2,\quad
 \delta=\alpha(\|P_S G\|^2-\mathrm{tr}P_S)/2 .
 \end{aligned}
```

The surrogate density on leaves relative to fair is

```math
 f=1+h+(h^2-v)/2+j-\delta .\qquad (3)
```

It is the constant one plus the nonconstant sign terms of the first two Gaussian Hermite degrees of $`W_G`$ projected by (1). Consequently it integrates to one for every tree. More explicitly,

```math
 C=A+uu^\top-\alpha P_S
 =\alpha\mathbb E[\phi(X)\phi(X)^\top-I_d\mid\mathcal L] .\qquad (4)
```

The degree-two term is $`G^\top C G/2`$. The deterministic and exceptional-event bounds of the parent hold leafwise. Namely $`A u=0`$, $A$ has zero diagonal, $`v=\alpha\binom k3\asymp n^{-1/2}`$, $`w=O(n^{-1})`$ is deterministic, and $`\|A\|_{\rm op}=O(n^{-1})`$. Both $`|j|`$ and $`|\delta|`$ are at most $`1/16`$ simultaneously on all leaves except on a prior event of probability $`e^{-\Omega(n)}`$. Use the uniform surrogate on that exceptional disorder event. Everywhere the resulting density is at least $`1/4`$.

We verify that with high probability in $G$, uniformly over every coordinate tree of depth $k$,

```math
 \left\|\mathbb E_U[W_G\mid\mathcal L]/Z_G-f\right\|_{L^2(U)}^2
 =o(n^{-5/4}). \qquad (5)
```

Use the unprojected degree $r$ Gaussian Hermite term with its constant in the signs removed. A Walsh coefficient indexed by $I$ has second moment $`b_{r,q}`$ depending only on $`q=|I|\le3r`$ by permutation symmetry. For a fixed set of $k$ sites the expected squared norm of its projection is $`\sum_{q=1}^{3r}\binom kq b_{r,q}`$. By the covariance and tail calculation in parent (4), the sum of these expectations from $`r=R`$ onward is at most $`(C_0\sqrt{R/n})^R`$. At $`R=\lceil100\sqrt n\rceil`$ this makes the squared norm of the tail at most $`2^{-k}n^{-3}`$ simultaneously for all fixed sets with high probability by orthogonality in $G$, Markov and a union bound. Hence even the squared **value** on every leaf is at most $`n^{-3}`$ since a leaf has mass $`2^{-k}`$ in its fixed panel. The leaf projection equals the fixed-set projection at that answer.

For $`1\le r\lt R`$ use the same simultaneous Gaussian coefficient bound as in parent (4). With high probability every coefficient squared is at most $`(C_1\log n)^r b_{r,q}`$. At each degree $r$ apply (2) with $`p=2\lceil\log n\rceil`$ and sum over $`1\le q\le3r`$. By Cauchy–Schwarz the squared norm on the tree is at most

```math
 3r(C_1\log n)^r(C_2\log n)^{3r}
 \sum_{q=1}^{3r}\binom kq b_{r,q}
 \le \left(C_3\log^4(n)\sqrt{r/n}\right)^r .
```

The ratios of successive bounds tend uniformly to zero through $R$. Starting at $`r=3`$ gives a summed norm $`\widetilde O(n^{-3/4})`$, allowing fixed logarithmic powers. The first two degrees give norm $`\widetilde O(n^{-1/4})`$ together. The exact constant term is $`Z_G=1+\widetilde O(n^{-1/2})`$ with high probability by [the partition estimate](j20-value-spin-denoising.md). Division by it on the nonconstant part proves (5). Thus by the parent affinity argument the true and surrogate transcript laws differ by $o(1)$ in TV for $`t=O(n^{5/4})`$. All the estimates were simultaneous over trees and allow the choice of a new tree from past records.

## Conditional estimates with feedback

Use the fair transcript and write $`E_a`$ for expectation conditional on the past before word $a$. Index the variables in (3)–(4) by the word. By (1) and (4),

```math
 E_a u_a=0,\qquad E_a C_a=0,\qquad
 D_a=E_a A_a=\alpha E_a P_{S_a}-E_a u_a u_a^\top . \qquad (6)
```

Both matrices subtracted on the right are positive semidefinite of trace $v$ and norm at most $`\alpha`$. For the second use conditional Jensen on the full vector $`\kappa\phi(X)`$ with covariance $`\alpha I_d`$. Thus $`\|D_a\|_{\rm op}\le\alpha`$, $`\|D_a\|_F\le2\sqrt{\alpha v}`$. The drift can be real. Query sites 1,2 first, then include 3,4 if their signs agree, using 5,6 instead if they differ. For the two triples sharing 3,4 with remaining sites 1 and 2, the off-diagonal entry of $`E_a u_a u_a^\top`$ is $`\alpha/2`$. The corresponding entry of $`D_a`$ is negative.

For any fixed even $`p\ge2`$ the following bounds hold in conditional $`L^p`$ for vectors $z$ and matrices $B$ fixed given the past. We omit the word index.

```math
 \begin{aligned}
 \|u^\top z\|_p&\le C_p\kappa\|z\|,\qquad
 \|\mathrm{tr}(CB)\|_p+\|\mathrm{tr}(AB)\|_p\le C_p n^{-1}\|B\|_F,\\[0pt]
 \|z^\top A z\|_p&\le C_p n^{-2}\|z\|^2,\qquad
 \big\|\,\|A z\|\,\big\|_p\le C_p n^{-3/2}\|z\| .\qquad (7)
 \end{aligned}
```

The first bound follows from conditional projection and the fair fixed-degree moment bound of the parent. The trace against $C$ follows by the same argument for the full off-diagonal form, where each nonempty triple difference appears $`O(n^2)`$ times. Hence the fair second norm is at most $`O(\alpha n\|B\|_F)`$ by grouping equal characters and Cauchy–Schwarz. To pass to $A$ subtract $`uu^\top-\alpha P_S`$, whose Frobenius norm is at most $`2v`$. This last direct cost is too large, so use the stronger estimate

```math
 \|\mathrm{tr}((uu^\top-\alpha P_S)B)\|_p
 \le C_p\kappa\sqrt v\,\|B\|_F+
 \alpha\sqrt{\binom k3}\|B\|_F .
```

Indeed $`|u^\top B u|\le\sqrt v\|Bu\|`$, and the first inequality of (7) applied rowwise gives the bound by Minkowski for sums of squares. For $`z^\top A z`$ use (4) and the conditional projection of the full squared cubic polynomial. Its $`L^p`$ norm is bounded by $`C_p\alpha\|z\|^2`$ before centering. Both subtracted terms satisfy the same bound by the first inequality and the projector norm.

For the vector bound in (7), index the blocks of $A$ by the nonempty outside part $F$ of a triple, of size one or two. For **every** such fixed candidate $F$ define

```math
 L_F=\sum_{I\subseteq S\setminus F,\ |I|=3-|F|}
 z_{F\cup I}\chi_I(X).
```

This is the projection of a fixed polynomial by (1), so $`\|L_F\|_p^2\le C_p\sum_I z_{F\cup I}^2`$ with the sum on all disjoint sets of that size. In an active block $`F\cap S=\varnothing`$, multiplication by $A$ gives $`\alpha\chi_I L_F`$ minus the diagonal term $`\alpha z_{F\cup I}`$ for each row. Each block has at most $`k^2`$ rows. Drop the indicator that the block is active after squaring. Summing over $F$ counts each triple at most six times on the right. Minkowski therefore gives the last bound of (7), since $`\alpha k=O(n^{-3/2})`$. No conditioning on the selected set was used.

## Changing the Gaussian measure

Set $`m=\sum_a u_a`$ and $`M=\sum_a A_a`$, with subscripts $`\lt a`$ for prefixes before $a$. In the rest of the argument $`O_p`$ denotes a bound in every fixed even moment norm as in the parent. We use the parent Hilbert martingale moment bound, summing squared increment norms and taking square roots. Apply it to $u$ and $`A-D`$. The cumulative drift has Frobenius norm at most $`2t\sqrt{\alpha v}=o(1)`$ and operator norm at most $`t\alpha=o(n^{-3/4})`$. Thus for all prefixes

```math
 \|m\|=O_p(n^{3/8}),\qquad \|M\|_F=O_p(n^{1/8}).
```

As in parent (5), [matrix Azuma, Theorem 7.1](https://arxiv.org/pdf/1004.4389v7#page=27) on both signs of the centered increments of norm $`O(n^{-1})`$, and the fixed moment bounds, give $`\|M\|_{\rm op}\le n^{-.3}`$ and $`\|m\|^2+\|M\|_F^2\le n^{.9}`$ off a fair event of probability smaller than every inverse polynomial. Denote the good event by $`\mathcal T`$.

For each $a$ we need the following three bounds,

```math
 u_a^\top m=v+O_p(n^{-5/8}),\quad
 \|A_a m\|=O_p(n^{-7/8}),\quad
 b_a=\tfrac12(m^\top A_a m+\mathrm{tr}(A_a M))=O_p(n^{-7/8}).
 \qquad (8)
```

For the first, (7) bounds the past contribution by $`O_p(\kappa n^{3/8})`$, and each future martingale increment by $`O_p(\kappa\sqrt v)`$. For the second, the past costs $`O_p(n^{-3/2} n^{3/8})`$, the current vector is killed, and each future increment costs $`O_p(\kappa\|A_a\|_F)=O_p(n^{-3/2})`$. In both estimates use the square-root sum bound on future increments.

For the third use (7) on the past, giving $`O_p(n^{-2} n^{3/4}+n^{-1}n^{1/8})`$. The current step adds $w$ because $`A_a u_a=0`$. For a future word $`i\gt a`$, the **combined** change in twice the expression is

```math
 2 u_i^\top A_a m_{\lt i}+\mathrm{tr}(A_a C_i).
```

The diagonal term drops by the zero diagonal of $`A_a`$. Both terms are conditionally centered by (6), with respective norms $`O_p(\kappa n^{-1}n^{3/8})`$ and $`O_p(n^{-1}n^{-1/2})`$ by (7). Multiplying by $`\sqrt t`$ proves (8). Splitting the future increments into the two uncorrected expressions from parent (6) could introduce drift in both.

### The combined budget

Use the comparison Gaussian $`\mathcal N(m,I_d+M)`$ on $`\mathcal T`$. Let $`E_*`$ denote its expectation on a fixed transcript. We detail the transfer from parent (9)–(11) because the separate budget equalities have changed.

* The Gaussian relative entropy against the original prior is $`\|m\|^2/2+\mathrm{tr}(M^2)/4`$ up to error $`O(\|M\|_{\rm op}\|M\|_F^2)`$, of integrated size $o(1)$. The prior exceptional set for (3) retains exponentially small probability by the same Gaussian density second moment as in parent (9).
* Each step has $`E_*h=u^\top m`$, $`\mathrm{Var}_*(h)=v+O(n^{-.8})`$ and $`E_* j=b_a`$. By (8) the centered Gaussian linear part of $j$ is $`O_p(n^{-7/8})`$, and its centered square part is $`O_p(n^{-1/2})`$ by the Frobenius norm. The bound $`\delta=O_p(n^{-5/4})`$ holds since $M$ has zero diagonal, with the same projected square estimate as parent (10). These are integrated moment bounds including the fair transcript on $`\mathcal T`$.
* Thus the Taylor calculation in [parent (11)](j20-value-spin-panel-detection.md) gives $`E_*\log f=u^\top m+b_a-(v+w)/2`$ up to integrated absolute error $`O(n^{-5/4})`$ per step. In detail the centered cubic expectation uses the variance error times $`O_p(n^{-1/2})`$, and the pure fourth-order coefficient cancels at variance $v$. The mixed expectation $`E_*hj`$ equals $`(u^\top m)b_a+u^\top M A m`$, bounded in integrated absolute mean by $`O(n^{-1/2-7/8}+n^{-1/4-.3-7/8})`$. The $`h^2 j`$ expectation additionally uses a quadratic contraction of size $`O(v\|A\|_{\rm op})`$. Finally $`E_*j^2=w+O_{L^1}(n^{-1.3})`$ by (8) and the variance trace perturbation. These estimates require the combined $`b_a`$ only.

After subtracting the Gaussian entropy, the expected log likelihood under the fair experiment is therefore bounded below by

```math
 \mathbb E\left[\frac{\|m\|^2}{2}+\frac{\mathrm{tr}(M^2)}4+
 \frac{m^\top M m}{2}\right]-t(v+w)/2-o(1). \qquad (9)
```

Indeed apply Jensen to the original Gaussian integral of the product of the surrogate densities on the transcript. On bad fair paths use the density floor $`4^{-t}`$. Extending the polynomial expectations to those paths costs a negligible amount.

It remains to evaluate the combination in (9). Write $`m_0,M_0`$ for the prefix before the current word. The norm square has expected increment $v$. In the trace square the conditional expected increment is $`2w+2\mathrm{tr}(M_0 D_a)`$. In the mixed term $`m^\top M m`$ it is

```math
 m_0^\top D_a m_0+\mathrm{tr}(M_0 E_a u_a u_a^\top)
 =m_0^\top D_a m_0-\mathrm{tr}(M_0 D_a)
```

by the zero diagonal of $`M_0`$ and $`A_a u_a=0`$. The trace terms cancel in (9). The residual sum in absolute expectation is at most

```math
 \frac{\alpha}{2}\sum_a\mathbb E\|m_{\lt a}\|^2
 =\frac{\alpha v}{4}t(t-1)=o(1).
```

Thus the reverse divergence is $o(1)$. Pinsker and (5) prove the claimed lower bound uniformly over both forms of adaptation.

[Castro, Lugosi and Savalle, Theorem 1](https://arxiv.org/pdf/1311.5366#page=10) price Gaussian coordinate measurements under a structured covariance alternative. Here the reusable hidden parameter is a dense Gaussian cubic tensor and each paid word provides a bounded-depth tree of sign observations. The change from preselected panels requires (2), (6) and the joint cancellation in (9). No conclusion about revisiting previous words, learning or different caps follows. Literature priority remains open.

## Controls

[Python](j20-value-spin-streaming-panel.py) tests the feedback effect at six sites and depth four as a finite identity check, outside the asymptotic cap. Set the coefficient scale $`\kappa=1`$. The first panel is sites 1,2,5,6. For the next word use the product of the previous first two signs as the target product in the branching example after (6). Across 256 paths the mean deviations of the trace square and the mixed term from the preselected identities are respectively $`-2`$ and $`2`$. The mean of $`m_0^\top D_a m_0`$ is one. Thus the two separate identities fail, while $`-2/4+2/2=1/2`$ exactly matches the drift budget. The script also verifies 6,080 leaf identities and 1,325 even-moment coefficient comparisons.

[Lean](j20-value-spin-streaming-panel.lean) checks the scalar ratio inequality, drift bound, squared block estimate, budget cancellation and summation step, five declarations with standard axioms at trust zero. These checks leave the tree estimate and asymptotic transfer by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-value-spin-streaming-panel.py
file="$PWD/metrics/information-dec20b/j20-value-spin-streaming-panel.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
