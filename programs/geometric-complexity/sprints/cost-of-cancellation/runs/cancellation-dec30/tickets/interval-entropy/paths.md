# A dense binary control with exact interleaved readings

Take $`q\ge3`$ and $`t=p`$ any positive multiple of $`q`$. Set $`a=tp`$, $`n=t+p+q`$, $`D=n(n+1)/2`$. We construct a binary stable-set hull of dimension

```math
 d=2tq(12p-1)=\Theta(aq) .                                                \qquad (8)
```

Its support costs exactly $`d`$ physical binary maxima, on all real prices with the signed conventions of [the interval bound](boundary.md). **A fixed linear map** of the original order prices gives the whole position grid. The crossed endpoint scores agree exactly, including constants. The target and computation are common to all the tests.

This control costs cubic work for balanced parameters. It tests whether consecutiveness and boundary rank supply a low-entropy basis by themselves. The redesign argument separates arbitrary groups of eight from consecutive groups even after optimizing the minimum graph.

## Graph

Use a clique of options $`(\sigma,i,j)`$ where $`\sigma\in\{-1,1\}`$, $`1\le i\le t`$, $`1\le j\le q`$. Write $`s=(i,j)`$ and $`\Delta_s=j-i\bmod q`$. With $`J`$ the all-ones matrix of the indicated size, set

```math
 (\Pi_h)_{i'j'}=\mathbf1\{j'-i'\equiv h\bmod q\},\qquad
 P_s=J-\Pi_{\Delta_s},\qquad W_{sb}=P_s+bE_{ij}\quad (b=0,1).
```

Here $`E_{ij}`$ is the coordinate matrix. Attach the following vertices to each $`(\sigma,s)`$.

* For each $`c=0,1`$ take one path with $`4p-1`$ vertices. The odd positions, called data vertices, list $`(b,l)`$ for $`b=0`$ then $`b=1`$, each time with $`l=1,\ldots,p`$ in **increasing** order. Put one spacer between every two consecutive data vertices. A data vertex has as option neighbors the support of $`W_{sb}`$ in bank $`\sigma`$. Give each spacer the footprint of the data vertex immediately preceding it.
* For each data vertex add a separate vertex with just the complementary option neighbors $`J-W_{sb}`$ in bank $`\sigma`$. Call these vertices complements. They have no incident path edges.

There are no other edges. In particular each path has nondecreasing option neighborhoods from left to right. Remove each path in that order, then the complements and then the clique. At each removal the later neighbors are a clique, so this is a perfect elimination order.

The support rule at a vertex $`v`$ with remaining neighbors a clique is to add $`[w_v]_+`$ and subtract it from the remaining neighbors' prices, deleting $`v`$. For a fixed remaining stable set one can use $`v`$ exactly when none of the neighbors is present, equivalent to subtracting once for each present neighbor from the unconditional gain. This proves the update at all prices. At equality keep both available choices. The hull of all maximizing stable indicators gives the full face. This is the usual chordal elimination rule on this explicit family. It uses one maximum per vertex, at most $`O(d\,tq)`$ affine incidences with unit signed coefficients and depth at most $`d`$. The empty set and singleton vertices give dimension $`d`$. Fewer maxima leave a nonzero price direction annihilated by all raw rows, on which the output is linear in the homogeneous limit. This contradicts positive width.

## A common price map

Use [the scores of the interval test](boundary.md#the-orders-and-the-observations), with $`P=3pq`$ and $`1\lt X_{lj}\lt2`$. The nonnegative quantities

```math
 B_{il}=\sum_{h\le u_{il}} X_{lh},\qquad
 C_{ij}=\sum_l A^j_{il}(u)X_{lj}
```

are read by negating the corresponding selector-payload prices. They may be zero at the ends. The penalty $`P`$ is a selector single price. For a triple $`r=(i,l,j)`$ put

```math
 m_r=\sum_{h\lt j}X_{lh}+\tfrac12 X_{lj}-B_{il},\qquad
 \eta_r(u)=\mathbf1\{u_{il}\lt j\}.
```

Thus $`|m_r|\gt 1/2`$ and the positive bit of $`m_r`$ is $`\eta_r(u)`$. Put $`\rho=16a`$, $`H=256a^3`$ and $`\beta_+=1/4,\ \beta_-=3/4`$. Write $`R`$ for the $`p`$ by $`q`$ stack of copies of $`J+I_q`$ of size $`q`$ by $`q`$. Set the prices

```math
 \begin{aligned}
 x^\sigma_{rbc}
  &=\rho m_r-\sigma\beta_\sigma(-1)^{b+c}
                       \langle R+cE_{lj},X\rangle
     &&\text{on data vertices},\\[0pt]
 \bar x^\sigma_{rbc}&=\rho m_r &&\text{on complements},\\[0pt]
 w_{\rm spacer}&=-P,\qquad
 Z^\sigma_{ij}=H-\sigma\beta_\sigma C_{ij} &&\text{on spacers and options}.
 \end{aligned}                                                          \qquad (9)
```

In the last line $`H`$ denotes $`256a^3/(3pq)`$ times the selector price, so (9) is linear in the original prices. The coefficients have logarithmic bit length in $`n`$. In particular no threshold bit is given as an extra input. The perturbation has magnitude at most $`2(pq+p+1)\lt8a`$. Data and complements have the same strict signs. No two positive path vertices are adjacent.

For each option in bank $`\sigma`$ the loss of positive nonoption prices from its neighbors is the corresponding entry of

```math
 4\rho\sum_r \eta_r(u)m_r\, J-\sigma\beta_\sigma C .                     \qquad (10)
```

Indeed data and complement give the common part. For each triple the alternating sum is

```math
 \sum_{b,c=0}^1(-1)^{b+c} (P_s+bE_{ij})
           \langle R+cE_{lj},X\rangle=E_{ij}X_{lj}.
```

There are $`aq`$ triples, $`|m_r|\lt2q`$, and $`q^2\le a`$. Hence the common loss is below $`128a^3`$. Every option ties and beats the case with no option by the same positive amount. For each option take precisely the available positive data and complements. These are the only winning indicators. They form a simplex by projection to the option coordinates. Small perturbations of an option price and then generic perturbations give genuine unique winners on incident open regions. The signs of any other gaps can be fixed on an open subbox as in the interval test.

At the prices of $`u`$, evaluate the winning indicators of order $`v`$ for the two options at $`(i,j)`$. Their available sets are computed with $`\eta_r(v)`$. Formula (10) for the losses now uses that bit and the same $`m_r`$ at $`u`$, giving $`C(v,X)`$ in place of $`C(u,X)`$ there. Subtract the through score (positive bank) from the before score (negative bank). The common terms cancel and $`\beta_++\beta_-=1`$. The result is

```math
 C_{ij}(u,X)-C_{ij}(v,X)
       =\sum_l(A^j_{il}(u)-A^j_{il}(v))X_{lj}.                           \qquad (11)
```

This is the true grid identity on **all** columns and weights at once. One can prescribe any fixed right permutation per selector by changing the sum defining $`m_r`$ once. With freely supplied prices the same graph also accommodates different right permutations between orders by choosing margins of the designated signs and magnitudes one. Only the fixed-order grid is asserted to use the one linear map (9).

## Density

Each data vertex has at least $`t(q-1)`$ option neighbors. Even after reshaping, both its option column and its price derivative on the box have full column rank. The square parts of $`W_{sb}`$ reduce by permutation to $`J-I_q`$ or $`J-I_q+E_{hh}`$. Both are invertible, since the former has inverse $`-I_q+J/(q-1)`$ and a diagonal increment by one leaves determinant ratio $`1/(q-1)`$. When $`p\ge2q`$ there is also an untouched square part.

For the data price derivative, divide by the nonzero factor of $`R+cE_{lj}`$. What remains is $`R+cE_{lj}+\gamma e_l v^\top`$ where $`v`$ is the derivative row of $`m_r`$ in the $`l`$th row of $`X`$, with half-integer entries, and $`|\gamma|\ge16a`$. For $`p\ge2q`$ take an untouched square part. Otherwise the inverse of $`R`$ is $`I_q-J/(q+1)`$. The determinant ratio is $`1+c(R^{-1})_{jl}+\gamma v^\top R^{-1}e_l`$. Its first two terms sum to a number in $`(0,2]`$. The last term is zero or has magnitude at least $`16a/(2(q+1))\gt2`$. Thus every nonzero right direction is detected on both sides by suitable left probes.

[values.py](values.py) scales the actual prices by 64 and checks the winning simplex and (11) at nine centers for $`(p,q)=(3,3),(4,4),(6,3)`$. For each center it varies one left position over all possibilities and compares every destination, for $`12{,}588`$ exact tests. The formula for arbitrary changes follows by summing the triple contributions. No assertion about the optimizing circuit layout uses these samples.
