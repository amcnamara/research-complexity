# A second calculation of the plane bound

I checked [the pinned proof, (1)–(8)](https://github.com/amcnamara/research-complexity/blob/69d6ff86861e7dc4fbad791de5c1abbd5d51bf4a/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-affine-converse/planes.md) for the assigned $`m\ge4`$. The argument below uses the same multiplier. It accounts exactly for the losses, reuses one coefficient bound after trimming, and handles unequal labels by fixing a changed block. Taking a supremum over **all smaller block lengths at once** handles empty sides without solving a separate endpoint recurrence.

## One weighted component

Put $`G=\mathbb F_2^m`$ and $`g=2^m`$. Use arbitrary block lengths $`\mathbf r`$ including zeros, with sum $N$. As in [the cutoff calculation](cutoffs.md), put

```math
 B_a=\binom a{\lfloor a/2\rfloor},\qquad
 B=\prod_k B_{r_k},\qquad M=B\sqrt{\max(1,N-1)}.
```

A word $x$ has cell $`\pi(x)`$ given by the parities of the negative counts. For $`f=\exp(q)`$ with a real quadratic $q$ including its constant, let $`F_i`$ be the full mass in cell $i$, $F$ the total and $`A_i`$ the mass there after replacing each $`f(x)`$ by $`\min(f(x),t)`$, $`t\gt0`$. For any $`w\ge0`$ summing to at most four on every affine plane, the claim needed per component is

```math
 r=J_w(f,t)=\sum_i w_i A_i-F\le gMt. \qquad (A)
```

Three distinct points complete to a plane by adding their sum. Hence any three scores sum to at most four. A singleton score $`4e_i`$ costs at most $`3Mt`$ since $`A_i\le F_i`$ and the quarter cutoff gives $`3A_i\le F-F_i+3Mt`$. If $`2\lt w_i\lt4`$, write $`w=(1-s)4e_i+s v`$ with $`s=(4-w_i)/2`$. Then $`v_i=2`$. Each pair outside $i$ sums to at most two in $v$ by the triple bound. This controls planes avoiding $i$, and planes containing it pass because $`4e_i`$ saturates them. At $`w_i=4`$ the score is a singleton. By affinity it suffices to check $`0\le w\le2`$. These restrictions survive every translation.

## One local inequality for both losses

Take $`u=u_4(f)`$ from [the cutoff calculation](cutoffs.md). For fixed $i$ put $`c_j=1-w_j/2`$ on $`j\ne i`$. These numbers lie in $`[0,1]`$ and any three sum to at least one. I get

```math
 \sum_{j\ne i} c_j F_j\ge u.
```

Indeed integrate the mass with $`j\ne i`$ and $`c_j\ge z`$ over $`0\le z\le1`$. If $k$ indices other than $i$ have $`c_j\lt z`$, deleting them and $i$ gives the lower bound $`(3-k)_+u`$ on that mass, with zero sufficient when $`k\ge3`$. The integral of the lower bound is $u$ times the sum of the three smallest coefficients, since $`(3-k)_+`$ counts how many of those three reach $z$. Ties cause no ambiguity.

Write $`\ell_{ij}=(w_i+w_j-2)_+`$ for $`i\ne j`$. Since $`w_i-\ell_{ij}=\min(w_i,2-w_j)\ge w_i c_j`$ and $`A_i\le u+Mt`$, we have

```math
 C_i=w_i A_i-\sum_{j\ne i}(w_i-\ell_{ij})F_j\le w_i Mt. \qquad (B)
```

This recovers (4) of the pinned proof. It will also control the score of a trimmed factor.

## A product with a trimmed factor

Fix upper lengths $`(n,\ldots,n)`$. Let $`\lambda`$ be the larger of $g$ and the supremum of $`r/(Mt)`$ over the restricted scores, every positive cap, all eligible quadratics and **all** $`0\le r_i\le n`$. This is finite since there are at most $`2^{mn}`$ words. The same supremum bounds both factors obtained by any cut.

For a product $`fk`$ of two such exponential quadratics on disjoint words with labels added, write $`M_1,M_2`$ for the values of $M$ on the two sides, each within the length bounds. I get

```math
 J_w(fk,t)\le 3\lambda M_1 M_2 t. \qquad (C)
```

First suppose the right factor is half balanced. Trim the left to quarter balance with retained profile $U$. For distinct right labels $`j,k'`$ set

```math
 z_i=w_{i+j}+w_{i+k'}-2.
```

The indices $i$ and $`i+j+k'`$ have the same value. For indices in different such pairs the two values sum to at most zero by the plane constraint. Quarter balance puts at most half the left mass on a positive pair, and every other index scores at most the negative of its value. Thus $`\sum_i U_i z_i\le0`$. It follows that the individual scores $`\sum_i U_i(w_{i+j}-1)`$ for distinct $j$ have nonpositive pair sums. Against the half-balanced right profile their weighted sum is nonpositive by comparing any positive score to the other scores. This includes zero mass on either side. [Plane.lean](Plane.lean) proves these two steps directly.

Split each original signed row linearly by its retained and removed fractions. On the retained fraction bound the clipped positive terms by their full values. This gives precisely the nonpositive contribution just checked. An original row of left weight $`a\gt0`$ at label $i$ contributes $`aJ_{w_{i+\cdot}}(k,t/a)`$. A zero row contributes zero. If the right test has cost $R$ at every translation and cap, the removed fractions therefore cost at most $`3M_1Rt`$, by the quarter trim. Here $`R=\lambda M_2`$ works.

If instead cell $j$ on the right is dominant, trim it to the mass of all other cells. Denote the central binomial product on that side by $`B^{(2)}`$. The removed part touches at most $`B^{(2)}\le M_2`$ words by the half cutoff, integrality of $`B^{(2)}`$ and at most one partial removal. Each such column costs at most $`\lambda M_1t`$. Use subadditivity of clipping to separate the parts. The retained factor $`k_0`$ is half balanced, but its score needs a fresh check. In the following display $`F_i,A_i`$ concern the original right factor. Only cell $j$ changes. For any translated score,

```math
 J_w(k_0,t)
 \le w_j A_j-\sum_{i\ne j}(2-w_i)F_i
 \le C_j\le2M_2t.
```

The first inequality uses retained total $`2\sum_{i\ne j}F_i`$. The second uses $`w_j-\ell_{ji}\le2-w_i`$. This is also checked in `afterTrim` in [Plane.lean](Plane.lean). Thus $`R=2M_2`$ suffices on the retained factor even when it is no longer a quadratic exponential. The two costs add to at most $`(\lambda+6)M_1M_2t`$, proving (C).

The parent uses $`16/3`$ in place of two for the retained factor. Its proof also works. At retained total $V$, each clipped mass is at most $`v=V/6+M_2t`$ by ignoring $j$ in the original cutoff. Their sum is at most $`V/2+v\le4v`$. Filling four slots of size $v$ at the highest scores bounds the weighted sum by $`16v/3`$ using the four triple inequalities. Subtracting $V$ leaves at most $`(16/3)M_2t`$.

## An exact identity for the clipping loss

For each nonzero $d$ the unordered pairs $`\{i,j\}`$ with $`i+j=d`$ partition $G$. Put $`s_{ij}=w_i+w_j-2`$. Any two of these pairs make a plane. Hence at most one pair $`P_d`$ has $`s_{ij}\gt0`$. Let $`a_d`$ be its coefficient or zero if absent. All other pairs have $`s_{ij}\le-a_d`$. Put $`E_i=F_i-A_i`$ and use

```math
 \begin{aligned}
 Y_0&=\sum_i(w_i A_i^2-F_i^2),\\[0pt]
 Y_d&=A_i A_j-\sum_{\substack{k+l=d\\[0pt]\{k,l\}\ne P_d}}F_kF_l
           \qquad(P_d=\{i,j\}\text{ present}),\\[0pt]
 Y&=Y_0+\sum_{d:\,a_d\gt0}a_dY_d .
 \end{aligned}
```

All sums over distinct-cell pairs here and below count unordered pairs once. Define $`b_{ij}=0`$ on the positive pair, $`b_{ij}=-a_{i+j}-s_{ij}`$ otherwise, including directions with no positive pair. Thus $`b_{ij}\ge0`$. Expanding gives

```math
 rF-Y=\sum_i E_i C_i
    -\sum_{\{i,j\}}\left(\ell_{ij} E_iE_j+b_{ij}F_iF_j\right). \qquad (D)
```

Indeed start from the full product $`\big(\sum_i w_i F_i-F\big)F`$, subtract $`F\sum_i w_i E_i`$, and compare diagonals using $`F_i^2-A_i^2=E_i(F_i+A_i)`$. On a positive pair $`F_iF_j-A_i A_j=E_i F_j+E_j F_i-E_i E_j`$. On each remaining pair the coefficient difference is $`-b_{ij}`$. This yields (D) with exactly the $`C_i`$ of (B).

In particular

```math
 rF-Y\le Mt\sum_i w_i E_i\le Mt(F-r).
```

The last step uses $`\sum_i w_i F_i\le2F`$. This implies the parent's (5) since $`r\ge-F`$. More usefully here, $`r\le F`$ gives

```math
 Y-r^2\ge(r-Mt)(F-r)\ge0\qquad\text{if }r\ge Mt. \qquad (E)
```

For an adverse example use two words with masses three and two in distinct cells and score two on just those cells. With cap two, $`r=3`$, $`Y=11`$ and $`rF=15`$. Dropping the loss fails even when $`Y\ge r^2`$. A single mass three with the same cap and score two has $`r=1`$ and $`Y=-1`$, so the size condition matters.

## Both orientations of the unequal cells

For any mask $S$ use $`W_S(x)=f(x)f(x^S)`$ as [above](cutoffs.md#return-to-the-quadratic-family). Every ordered word pair has a unique first word and mask. The product of clipped entries is at most the product clipped at $`t^2`$.

For the diagonal, (C) and the even mask count give

```math
 Y_0\le\sum_{\partial S=0}J_w(W_S,t^2)\le 3\lambda M^2t^2.
```

Here each factor's square root is at most $`\sqrt{\max(1,N-1)}`$. This coarse bound is enough even at the empty mask.

For $`a_d\gt0`$ I extended the [three-block restriction](https://github.com/amcnamara/research-complexity/blob/0ea78cdb02a20a02bbc4c3ae407501bbc00c3753/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-profile-review/reverse.md#unequal-labels-by-fixing-one-block). Choose a changed block $k$ with $`d_k=1`$. If its length $`a=r_k`$ vanishes then $`Y_d=0`$. Otherwise keep **both** orientations in $`2Y_d`$. For every mask with $`\partial S=d`$, fix the entire word of $x$ on block $k$. Exactly one label of each pair agrees with that block parity. Thus the chosen pair is one prescribed cell on the remaining blocks and all other pairs form its full complement. The cut still leaves two quadratic factors with labels added, since fixing signs only changes their coefficients.

Write $`s_l`$ for the number of flipped sites in block $l$. The half product bound from [the cutoff check](cutoffs.md#three-matches-suffice) gives, at this fixing, clipped mass in the prescribed cell minus the full mass outside at most

```math
 t^2\prod_{l\ne k}B_{s_l}B_{r_l-s_l}.
```

Indeed use that prescribed cell as the one deletion in the half cutoff. There are $`2^a`$ fixings and $`2^{a-1}`$ odd masks on block $k$. The count for either parity on every remaining block now gives

```math
 2Y_d\le 2^{2a-1}t^2(B/B_a)^2,\qquad
 Y_d\le \frac{B^2t^2}{4b_a^2}\le 2M^2t^2,\qquad b_a=2^{-a}B_a.
```

For the final inequality $`b_a\ge1/\sqrt{2(a+1)}`$. Indeed $`b_2=1/2`$, $`b_{2h+2}/b_{2h}=(2h+1)/(2h+2)\ge\sqrt{h/(h+1)}`$ for $`h\ge1`$, and $`b_{2h+1}=b_{2h+2}`$ for $`h\ge0`$. Use $`(a+1)/2\le2\max(1,N-1)`$.

I also checked the parent's single orientation in (7). For each mask, flipping it exchanges the two ends of every pair without changing the product. The quarter product test can delete the chosen two cells, leaving half the outside mass and cost twice the product of the quarter costs. That half counts exactly one orientation per other pair. At $`N\ge5`$ the two square roots supply the factor $`1/2`$ recorded in [the cutoff check](cutoffs.md#return-to-the-quadratic-family).

## Closing the comparison

If $`\lambda\gt g`$, approach the supremum with $`r\gt Mt`$. By (E) and the mask bounds, using $`a_d\le2`$,

```math
 \lambda^2\le3\lambda+4(g-1)\lt7\lambda .
```

This contradicts $`g\ge16`$. It proves (A), including the full and empty cuts. In the parent's induction its bound (8) implies $`\lambda^2\le(11/2)\lambda+6`$ for $`\lambda\gt g`$, also impossible. Through total size four the cell size bound in [the cutoff check](cutoffs.md) gives $`r\le\sum_i A_i\le gMt`$ directly.

## One whole-word tolerance

For the plane hull $`\mathcal A`$ the finite minimax identity gives

```math
 D=\max_{0\le v\le1}\left(v\cdot p-c(v)\right),\qquad
 c(v)=\max_{\text{planes }H}\frac14\sum_{i\in H}v_i .
```

Indeed TV of two probabilities is the maximum difference of their expectations over unit-interval tests. The test cube and the hull are compact convex polytopes, and the difference is affine in each argument separately, so the minimum and maximum interchange.

Now use equal block lengths $`n\ge1`$. The largest atom of $P$ is $`t=g\rho\,2^{-mn}`$ because each cell has $`2^{mn-m}`$ words. Write $`Q=\sum_{j=1}^K f_j`$ including label probabilities and normalizers in each term. They enter as constants in the exponent for positive finite components. All bounds pass to zero weights and limits by finite-dimensional continuity.

Fix $`v\ne0`$ in the test cube. Every cell belongs to a plane, so $`0\lt c(v)\le1`$. Use (A) with $`w=v/c(v)`$. At each word, $`\min(P,Q)\le\sum_j\min(f_j,t)`$. The remaining target mass is at most $`\epsilon`$ in total. Hence

```math
 v\cdot p\le\epsilon+c(v)(1+KgMt),\qquad
 D\le\epsilon+KgMt
   =\epsilon+4^m\rho K b_n^m\sqrt{mn-1}.
```

The zero test adds nothing. This dual calculation also checks the separation step in (1). The parent's downward hull is closed as a compact set plus a closed cone. A strictly separating upper score must be nonnegative along all coordinates and hence normalizable as above. A dominating plane mixture scaled by $`1+KgMt`$ gives overlap at least $`(1-\epsilon)/(1+KgMt)`$.

Finally $`b_n\le1/\sqrt n`$ for $`n\ge1`$. For even sizes use $`b_{2h}=\prod_{k=1}^h(2k-1)/(2k)`$, square each factor and bound it by $`(2k-1)/(2k+1)`$ to telescope. For odd sizes use the next even one. Thus $`D\ge\epsilon+\gamma`$ gives

```math
 K\ge\frac{\gamma}{4^m\sqrt m}\,n^{(m-1)/2}
```

using only $`\rho\le1`$. Every step permits the profile to depend on $n$. The restrictions and masks belong to the proof, with no extra visible words, seeds, auxiliary sites or new label choices given to the mixture.
