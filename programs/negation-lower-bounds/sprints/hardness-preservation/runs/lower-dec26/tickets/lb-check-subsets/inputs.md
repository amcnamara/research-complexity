# Inputs to the subset-threshold comparison

These checks concern only the hypotheses used by [the review](review.md). In particular the number $L$ of independently sampled polynomial images is fixed before the length grows. Write $`s=\lceil k/2\rceil`$. We have $`c\ln m=O(k)`$ and $`\log n=o(c)`$. For the second estimate, $`\sqrt m/\log m`$ is eventually increasing and already exceeds $`\log n`$ by a factor tending to infinity at the lower bound on $m$. Choose fixed $`0\lt u\lt1/2`$ so small that both $`m^c2^ku^{k/12}`$ and $`m^c(2u)^s`$ tend to zero. This choice is independent of $L$.

## A common set and private points

I checked [overlap (1)](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/overlap.md), [the row argument](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/rows.md) and [the background variant](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background). Here is my reconstruction.

For independent uniform polynomials of degree below $c$, at least $`\delta k`$ common values for fixed $`\delta\gt0`$ supply a matching of that many evaluation arguments. On a submatching of size above $`4c`$, the equations equating the paired values either have rank at least $`6c/5`$ or force a fixed fractional linear substitution. To verify the second alternative, the evaluation spaces on first and second arguments have dimension $c$ each and their sum has the equation rank. Each dimension follows by the root bound on distinct arguments. Their intersection has dimension above $`4c/5`$. For every $`1\le j\le J=\lceil c/2\rceil`$, multiplication by the second argument to power $j$ is injective since all arguments are nonzero. That intersection and its multiple both lie in dimension at most $`c+j`$ and therefore overlap nontrivially. In first-argument coordinates this gives nonzero polynomials $`A_j,B_j`$ of degree below $c$ with $`A_j(x)=y^j B_j(x)`$ on the pairs.

Cross multiplying successive identities gives $`A_{j+1}B_j B_1=A_j A_1 B_{j+1}`$ identically by the degree bound $`3(c-1)`$. Thus the ratios are powers of $`A_1/B_1`$. The reduced numerator and denominator of this ratio have degree at most one since their $J$-th powers divide $`A_J,B_J`$. The ratio equals $y$ except at at most $`c-1`$ first arguments, so it is nonconstant. Clearing denominators in the original value equations leaves degree at most $`2(c-1)`$ with more roots, giving an identity. A substitution and the second polynomial determine the first, so this alternative has probability at most $`m^{4-c}`$ over all substitutions.

Otherwise while extracting $`r=\lceil6c/5\rceil`$ independent equations, the span at each earlier step contains fewer than $`\delta k/2`$ matching edges, since that many would exceed $`4c`$ eventually. Each of at least $`(\delta k/2)^r`$ ordered independent sequences is satisfied. The expected total of satisfied independent sequences among all argument pairs is at most $`k^{2r}m^{-r}`$ by rank. The overlap probability is thus at most

```math
m^{4-c}+(2k/(\delta m))^r\le m^{-3c/5+o(c)}.
```

Write $`Y_i`$ for each sampled image, $U$ for their union and $R$ for an independent product background of density $u$. With probability tending to one all rows qualify and different rows meet in fewer than $c$ values. Indeed the expected internal collision count and pairwise intersection bound are both $`O(k^2/m)=O(1)`$ by interpolation. No qualifying support meets $R$ in $`k/12`$ or more points except with probability at most $`m^c2^ku^{k/12}`$.

Every qualifying support in $`R\cup U`$ therefore overlaps some row in at least $`k/(3L)`$ points. If there are $c$ values outside that row and $R$, choose $c$ of them deterministically given the support, row and background. Their coverage by other rows costs probability at most $`((L-1)k/m)^c`$, by assigning distinct evaluation sites within each row and using interpolation. Sum over all $`m^c`$ possible polynomials. **On average** over that polynomial and the sampled row the large-overlap probability is bounded above as just proved. The combined failure bound is $`L m^c m^{-3c/5+o(c)}((L-1)k/m)^c=o(1)`$. Thus every support has fewer than $c$ points outside its row and $R$. Two such rows would imply size below $`k/12+3c`$, impossible.

Choose one inclusion-minimal $`X\in[R,R\cup U]`$ retaining a qualifying witness of each type. Fix one such $`W_i`$ per row. Then

```math
K_i=(W_i\cap Y_i)\setminus\left(R\cup\bigcup_{j\ne i}W_j\right),
\qquad |K_i|\ge s-k/12-c-2(L-1)c\ge k/3.
```

Indeed any other witness of a different type uses fewer than $`2c`$ points of this row outside $R$. Each point in $`K_i`$ is necessary to every witness of type $i$ in $X$, since deleting it would otherwise preserve all types. This proves the required simultaneous deletion property. Resolve all choices before relabelling or using any observer lists.

## One affine map for all the selected rows

I checked the [incidence estimate](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/incidence.md) and the [embedding through (7)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/embedding.md). The following second-moment calculation also suffices in place of simultaneous off-diagonal tail estimates.

Fix the disjoint lists in the review, of length $`h_0=\Theta(k)`$. Each test $`J_x`$ reads at most $`B=O(\ln^2 m)`$ positions excluding $x$. For one list $H$, a uniform invertible affine map $`\phi`$ and background $R$, set

```math
p=h_0/m,\qquad I_y=[\phi(y)\in H]J_{\phi(y)}(\phi R),\qquad
P=m^{-1}\sum_y I_y,\qquad C_{yz}=\mathbb E_\phi I_y I_z .
```

The product defining $`I_y`$ is zero outside the list. For $`y\ne z`$ the mean of $`C_{yz}`$ over $R$ is a common $`\gamma=O(p^2)`$, since distinct targets specify one affine map and $`\phi R`$ has the product law. In the sum for $`m(m-1)C_{yz}`$ discard at most $`2Bh_0`$ target pairs testing one another. Each remaining product avoids $`R(y),R(z)`$. Each other background bit enters at most $`2Bh_0`$ products. Indeed its image is a linear combination of the two targets with both coefficients nonzero. Fix one target and one of its tested positions and the other target is determined. Each product therefore shares inputs with at most $`4B^2 h_0`$ others. Disjoint inputs give zero covariance. Bounding each remaining covariance by one and including the discarded terms yields

```math
\mathbb E_R (C_{yz}-\gamma)^2=O(B^2 h_0^3/m^4).
```

By summing squares and Markov, the off-diagonal error matrix has Frobenius norm at most $`k^{-1/4}mp^2`$ except with probability $`O(B^2 k^{1/2}/h_0)=o(1)`$. The diagonal error is $`O(p)`$. For any real weight $Z$ on maps let $`a_y=\mathbb E_\phi Z(I_y-P)`$. The vector sums to zero. In the quadratic form on this vector the constant matrix disappears, leaving the bound $`O(k^{-1/4}mp^2)\sum_y a_y^2`$. Apply Cauchy–Schwarz to $`\sum_y a_y^2=\mathbb E_\phi Z\sum_y a_y I_y`$ to obtain

```math
m^{-1}\sum_y a_y^2\le O(k^{-1/4})p^2\mathbb E_\phi Z^2 .
```

This holds for all weights and, by a finite union, for all lists. Centering uses the actual passing fraction for each map.

Let $`\mathcal A`$ mean $`P_j\ge bp`$ on all lists, with probability at least $`\delta`$ over $`R,\phi`$ from the review. A set of backgrounds of probability at least $`\delta/2-o(1)`$ has both the matrix bounds and $`\Pr_\phi(\mathcal A)\ge\delta/2`$. Fix one.

For a fresh row use $`q=\lfloor k/r\rfloor`$ full blocks of $`r=\lfloor c/t\rfloor`$ evaluation indices. Any $t$ distinct blocks together have independent uniform evaluations. With probability tending to one no map sends more than $`M=\lceil\ln m\rceil`$ of the $k$ evaluations to any list. The failure bound $`tm^2\binom{k}{M}p^M`$ tends to zero by interpolation. Impose this event **after** the next estimate.

Take arbitrary ordered distinct blocks and subsets of at least $`r/8`$ indices in them. Multiply $`[\mathcal A]`$ successively by each subset's count of successful evaluations for the corresponding list. At step $j$ suppose the preceding product $Z$ is bounded by $`M^{j-1}`$ and has mean $`\mu\ge(\delta/2)(b r p/32)^{j-1}`$. Since $`\mathbb E_\phi ZP_j\ge bp\mu`$, the fraction of field values with $`\mathbb E_\phi Z I_{jy}\lt bp\mu/2`$ is bounded by

```math
e_k=O\left(k^{-1/4} M^{2(j-1)}/(b^2\mu^2)\right)=o(1)
```

uniformly, using $`rp=\Theta(1/\ln m)`$. Given the preceding blocks, the chance at least $`r/16`$ evaluations in the next block are bad is at most $`2^r e_k^{\lceil r/16\rceil}`$. This remains negligible after multiplying by $`tq^t 2^{(t-1)r}`$ for all orders and preceding subsets. Hence every allowed next subset multiplies the mean by at least $`b r p/32`$.

For **any** subset of at least $`k/3`$ distinct values of the row, take one index per value. At least $`q/8`$ blocks contain at least $`r/8`$ chosen indices, since otherwise the total is at most $`qr/4+r\lt k/3`$. Summing over at least $`(q/16)^t`$ ordered distinct dense blocks counts disjoint tuples. The expected product of successful counts on the chosen indices, restricted to $`\mathcal A`$, is bounded below by a positive constant since $`qrp=\Theta(1)`$.

The full counts have bounded moments of order $`2t`$ over row and map by grouping repeated indices, using $`2t\le c`$ and $`kp=O(1)`$. Hölder bounds the product's second moment. Markov gives a fixed bound on that moment over maps alone for a random row with probability at least seven eighths. Cauchy–Schwarz now gives a constant $`\beta\gt0`$ chance over maps of hitting all lists, uniformly for every such subset, on a row event of probability at least $`3/4`$.

Choose fixed $L$ with $`\beta L/4\ge a`$. Conditional on a good background the expected number of rows failing the guarantee is at most $`L/4`$. With probability at least half, at least half the rows therefore enjoy the guarantee. Intersect with the private-set event by subtracting its **unconditional** failure probability. For these rows use their actual private sets, which may depend on all the rows and the background. The expected number successful under one map is at least $`\beta L/2`$, hence at least $a$ succeed with probability at least $`\beta/4`$. This gives the constant success probability needed in (8) of the pinned argument. No independence of row successes under the common map is required.

## The one-sided positive comparison

I checked [the transfer at (11)–(12)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md) and [its product argument](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate). Only fixed density $u$ is needed, so one width suffices. Put

```math
w=\lceil\log_2(n^A+2)\rceil+4\lceil\log_2 m\rceil,\quad
T=16w\lceil\log_2 m\rceil,\quad B=64T/u,\quad \rho=BLk/m .
```

Then $`2w\le c`$ eventually and $`\rho=O_{u,L}(w/c)=o(1)`$. For $`d\le c`$ a specified set of size $d$ lies in $U$ with probability at most $`(Lk/m)^d`$ by assigning evaluation sites.

**Product estimate.** Suppose a probability law on sets of size at most $`2w`$ gives containment of any specified nonempty set of size $d$ probability at most $`B^{-d}`$. Draw $T$ independent masks of density $`u/T`$. Their union is dominated by a product mask of density $u$. Keep each original label with its mass and a carried subset, initially the label itself. Together with past masks the carried set must cover some original label.

At current size bound $j$ and fresh mask $Z$, replace each carried $S$ by $`S\cap S'`$ if some carried $`S'\subseteq S\cup Z`$ gives size below $j$. This preserves the invariant. Failure requires $`|S|=j`$ and $S$ the unique distinct carried set in $`S\cup Z`$. At each possible image the total mass of labels that could fail is therefore at most $`B^{-j}`$ since its original labels contain $S$. The image law at fixed $S$ is the mask law conditioned to contain $S$, with density ratio at most $`(T/u)^j`$. Hence expected failing mass is at most $`64^{-j}`$. With probability at least $`3/4`$ the lost mass is at most $`2^{-j-1}`$. On such a step discard failures and lower the bound by one. Otherwise retain all sets unchanged. Total discarded mass is at most half. Reaching zero certifies a hit. With $l$ masks left, failure is at most $`4^j 2^{-l}`$ by induction, charging a factor $`1/4`$ for no decrease and at most one for a decrease. In particular failure is at most $`4^{2w}2^{-T}\le m^{-8w}`$.

**Circuit argument.** For each gate combine its two approximate positive labels, then close by adding a term on a rejected set $S$ of size at most $`2w`$ whenever the current label rejects $`S\cup R_u`$ with probability at most $`m^{-8w}`$. Here $`R_u`$ is a fresh product mask. Each addition introduces at most that much false acceptance on the mask. There are at most $`(m+1)^{2w}`$ additions.

A closed label has at most $`B^d`$ minterms at each size $`d\le 2w`$. If there were more, draw a uniform such minterm $M$ and maximize $`B^{|C|}\Pr(C\subseteq M)`$ among sets of size up to $d$. Comparison with the empty set forces a proper subset of a minterm. Given containment of this $C$, the law of $`M\setminus C`$ satisfies the product estimate by maximality. Then closure would force acceptance of $C$, contradicting minimality of $M$.

Combining two labels of width $w$ gives minterms of size at most $`2w`$, and closure preserves that bound. Trim to width $w$. The cost in lost acceptance on $U$ at each gate is at most $`\sum_{d=w+1}^{2w}\rho^d`$. Both error directions propagate by monotonicity, so sum over at most $`n^A`$ gates once each, even with sharing. The two totals are $`O(m^{-2})`$ since eventually $`\rho\le1/4`$. Inputs and constants need no modification. For a nonconstant final label with shortest minterm length $d$, acceptance on $U$ is at most $`\rho^d/(1-\rho)\le u^d`$ eventually, using $`\rho\le u/2`$. The product mask accepts with probability at least $`u^d`$. Constant labels give equality. This proves the directed comparison uniformly for every circuit of the assigned size.

Condition on the transformed background and apply the comparison to $`z\mapsto g(R'\cup z)`$. Pinning inputs to one is free. The transformed row union is independent of $`R'`$ with the original law, by invariance under each fixed affine map. Averaging and using the full-cube condition $`g\le h`$, the fresh mask and background together have product density at most $`2u`$, so

```math
\Pr[g(R'\cup U')=1]\le m^c(2u)^s+O(m^{-2})=o(1).
```

This is an unconditional error bound before the successful rows or observers are selected.
