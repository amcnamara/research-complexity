# One pair forces a basis direction at every tied test

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · geometric test.** Use the [direct model](../../../../MODEL.md) and the [shifted coefficients](dilation.md). At large sizes we give a list of simultaneous contacts which forces width at least $`(3/2)^\ell`$ after **every** choice of local bases and shifts, where $`\ell=\lfloor r/100\rfloor`$. This note proves the test and its background estimates. Realizing all the contacts with one inexpensive body is a separate step.

## The two cones

Write $`k=3r`$, $`r=\lfloor n/12\rfloor`$. Work at $`\ell\ge16384`$. The price information in a mixture is its vector $w$ of pair frequencies. Use homogeneous coordinates, with mass and singles
```math
 s(w)=\frac{\sum_{i\lt j} w_{ij}}{\binom r2},\qquad
 p_i(w)=\frac{\sum_{j\ne i} w_{ij}}{r-1}.
```

In particular $`\sum_i p_i=r s`$. Use $P$ for the mass-one polytope of actual mixture vectors, identifying a mask with its pair vector. Each affine function of $w$ on $P$ is a price reading of an ambient point by the constant and pair terms of the direct prices. Write $`G_w(x)`$ for the homogeneous extension of the word losses. The word cone is
```math
                X=\{w:G_w(x)\ge0\text{ for every word }x\}.
```
All entries $`w_{ij}`$ are word losses, using mode $`(0,0)`$ and two labels. Thus $X$ is pointed and $s$ is positive off its origin. For a set $J$ of labels, mode $`(0,1)`$ has loss
```math
       L_J(w)=s(w)-\sum_{i\in J}p_i(w)+\sum_{\{i,j\}\subseteq J} w_{ij}.
```
On a mask $A$ this is $`g(|A\cap J|)`$, with $`g(j)=(j-1)(j-2)/2`$.

The masks span the pair space. Indeed, if an edge weighting sums to zero on each mask, subtract two equations differing in one label. For any two labels $i,j$, every $`(r-1)`$-subset of the remaining labels has zero sum of the differences between their incident weights. Exchanging one member makes those differences equal and hence zero. Thus all edge weights agree and vanish. The proof works on $`k-1`$ labels as well. For distinct markers $a,b$ put $`m(w)=w_{ab}`$. Masks omitting $a$ or omitting $b$ span the hyperplane $`m=0`$, by applying the same argument on each deletion. In particular $`d=\mathrm{rank}(G)=\binom k2`$.

A width-$d$ factorization of all target words on a full cell is equivalent to $d$ independent rays of $X$ whose cone contains the price image of the cell. Indeed the word map is injective, the rows on a full cell span its image, and the $d$ word factors must then be a basis of that image. Their unique preimages are the rays. Conversely use the coordinates in such a basis. This also proves that the linear extensions in [the dilation test](dilation.md) are precisely those coordinates. Full cells can equivalently be tested in $P$ or the weight simplex. The projection is affine onto $P$ and carries relative interiors onto relative interiors. For the reverse direction a full-dimensional cell in $P$ contains an open set of interior points, with an open inverse image in the simplex.

## The marker estimate

Suppose a full cell spans $`m=0`$ on that face, in the sense that its rows there span the homogeneous hyperplane. Then exactly one basis ray has $`m\gt0`$. Indeed $m$ is a nonnegative word, so the zero face uses only the rays where it vanishes. At least $`d-1`$ independent rays are needed there. Normalize the remaining ray $z$ by $`m(z)=1`$. Its coefficient is now exactly $m$. Normalization leaves the product of coefficient and word factor unchanged.

Suppose this cell contains a probe
```math
                 (1-\rho)A+\rho H',\qquad
          0\lt\rho\lt1,\quad a,b\in A,\quad H'\in P,\quad m(H')=0.
```
Removing the marker ray from this row leaves a vector in $X$. For $`i\notin A`$ its nonnegative single frequency gives $`(1-\rho)p_i(z)\le\rho p_i(H')`$. Put $`E=\sum_{i\notin A}p_i(z)\le r\rho/(1-\rho)`$. On $A$ let $`e_i=s(z)-p_i(z)`$ and $`h_{ij}=L_{\{i,j\}}(z)`$. Both are nonnegative by the word tests and
```math
 \sum_{i\in A}e_i=E,\qquad
 z_{ij}=s(z)-e_i-e_j+h_{ij},\qquad
 \sum_{\{i,j\}\subseteq A} h_{ij}\le (r-1)E .
```
For the inequality sum the pair identity and bound the inside pairs by all pairs. At the marker pair $`z_{ab}=1`$, giving $`|s(z)-1|\le(r-1)E`$. For every $`J\subset A`$ of size $`\ell`$,
```math
 \begin{aligned}
 L_J(z)&=g(\ell)s(z)-(\ell-2)\sum_{i\in J} e_i+\sum_{\{i,j\}\subseteq J} h_{ij},\\[0pt]
 |L_J(z)-g(\ell)|&\le (g(\ell)+1)(r-1)\frac{r\rho}{1-\rho}=:D_\rho .
 \end{aligned}                                                            \qquad (1)
```
The bound holds for all bases simultaneously. The ray need not be a mixture vector.

## The masks and a background with one tight word

Allocate $`2\ell`$ head labels in pairs $`i^+,i^-`$, $`2\ell`$ further labels in pairs $`h_i,h_i'`$, two labels $U,V$ and the markers $a,b$. The $`k-4\ell-4`$ other labels are fillers. Identify subsets $`Y\subseteq[\ell]`$ with sign strings $y$, taking the positive sign on $Y$. Let $`J_y`$ take the corresponding head label at every position. Let $`A_y`$ consist of $`J_y`$, both markers and a fixed $`r-\ell-2`$ fillers.

Put $`\beta=2/((2\ell-1)(\ell-1))`$. For $`0\le\eta\le\beta`$ define a background mixture $`\mu_\eta`$ by independent choices followed by uniform padding.

* Take exactly four heads uniformly without replacement.
* Take each pair $`h_i,h_i'`$ and the pair $`U,V`$ together with probability $`1/4`$, otherwise neither. Use independent choices between pairs.
* Each marker has marginal $`1/4`$, with simultaneous probability $`\beta-\eta`$. This specifies their joint law.
* Uniformly choose enough fillers to reach $r$.

These probabilities describe fixed mixtures. Put $`\mu=\mu_0`$ and $`H=\mu_\beta`$. All are actual mixtures, including when the markers cannot occur together. The following two points are in $`X\cap\{s=1,m=0\}`$:
```math
                  R_y=\frac{\mu-\beta A_y}{1-\beta},\qquad H .           \qquad (2)
```
At $H$ every defining constraint except those identically zero on this affine space is strict. At $`R_y`$ the only additional tight word, ignoring unused bits, is $`L_{J_y}`$.

**Proof.** Every pair except the markers has probability strictly greater than $`\beta`$ in $`\mu`$. The two-head probability is $`6/(\ell(2\ell-1))`$. One head has probability $`2/\ell`$ and is independent of the nonhead choices, including padding, since the head count is fixed. Every nonhead marginal is between $`1/4`$ and $`3/8`$. Conditional on the initial choices each filler has inclusion probability between $`3/10`$ and $`3/8`$, by the pool size and $`r\ge100\ell`$. Nonhead pair probabilities except the marker pair are at least $`1/20`$, using sampling without replacement for two fillers. The same strict positivity off the marker holds for $H$. This settles the other three modes, which sum pairs or pairs and singles.

For a head-only set of size $j$ in the remaining mode,
```math
  1-\frac{2j}{\ell}+\binom j2\frac{6}{\ell(2\ell-1)}-\beta g(j)
     =\frac{(j-\ell)((2\ell-3)(j-\ell)+1)}{\ell(2\ell-1)(\ell-1)} .         \qquad (3)
```
The other root is strictly between $`\ell-1`$ and $`\ell`$. For $`j\ge3`$ the maximum of $g$ on integers from zero to $j$ is $`g(j)`$. At $`j=\ell`$ the maximizer is unique. For $`j\le2`$ even subtracting $`\beta`$ leaves a strict gap. This proves the head assertion for $`R_y`$ and strictness for $H$.

For a mixed set take $j$ heads and $`u\ge1`$ nonheads. Write $`x=j/\ell`$, and let $N$ count the nonhead hits, with $`M=\mathbb E N`$, $`P_2=\mathbb E\binom N2`$. Independence of the head draw adds $`(2x-1)M+P_2`$ to the head loss. Expression (3) is at least $`(1-x)^2-\beta`$ since its difference from the square is $`(-(x-1)^2+x-1)/((2\ell-1)(\ell-1))`$. The possible increase in the mask loss over $`g(j)`$ is at most $`1+2\ell u+\binom u2`$. Hence for either background, even after subtracting $`\beta`$ times this mask's full loss, a lower bound is
```math
           (1-x)^2+(2x-1)M+P_2
                    -\beta\left(2+2\ell u+\binom u2\right).              \qquad (4)
```

For $`u\le8`$ the first three terms are at least $`1/256`$. If $`M\le1`$ complete the square to get $`M(1-M)+P_2`$. For one or two nonheads $`1/4\le M\le3/4`$. With at least three, some nonmarker pair contributes $`1/20`$. If $`M\ge1`$ the minimum over $`x\ge0`$ occurs at zero and gives $`\mathbb E g(N)\ge\Pr(N=0)\ge2^{-u}`$. Each independent group avoids its requested labels with probability at least one half. Each of at most eight specified fillers can be avoided conditionally with probability at least one half, including after avoiding the preceding ones. The deduction in (4) is strictly below $`1/256`$ using $`\beta\le2/\ell^2`$.

For $`u\ge9`$ we have $`M\ge u/4`$ and the same minimum is at least $`g(M)\ge g(u/4)\ge 5u^2/2592`$ by nonnegative variance. The deduction divided by $`u^2`$ is below $`1/600`$ already at nine and decreases thereafter. This proves (2).

## A simultaneous test with unrestricted choices of bases

For $`I\subseteq[\ell]`$ take a signal mask $`S_I`$ with exactly the positive heads in $I$, the unprimed labels $`h_i`$ for $`i\in I`$, and $U$. Use fillers for the rest. At a fixed $`0\lt\delta\lt1`$ the common rows are
```math
              W_I=(1-\delta)\mu_\eta+\delta S_I,\qquad
              m(W_I)=b_*=(1-\delta)(\beta-\eta).
```

Suppose for every $y$ a full winning cell contains all $`W_I`$, spans the marker face as above, and contains the probe in (1) with $`A=A_y`$ and some $`H'=H_y`$. Assume the local rank hypothesis. Use $`0\lt\eta\lt\beta`$ and $`0\lt\rho\lt1`$ small enough that
```math
       \frac{\eta g(\ell)+\beta D_\rho}{\delta}
            \lt \varepsilon=\frac{1}{16\cdot4^\ell(\ell+1)^2}.             \qquad (5)
```
These thresholds are independent of the unknown factors.

On the common rows **every** shift at each indicated vertex vanishes. A full cell cannot be contained properly in a different full cell, since the two readings then agree on a full-dimensional set. Take any allowed choices. For each $y$ combine its basis coefficient columns with their nonnegative word entries at $`J_y`$ except for the one marker ray. This operation cannot increase common nonnegative width. After division by $`\delta`$, the entries are
```math
  \frac{L_{J_y}(W_I)-b_* L_{J_y}(z_y)}{\delta}
    =g(|I\cap Y|)+\frac{1-\delta}{\delta}
          \left(\eta g(\ell)+(\beta-\eta)(g(\ell)-L_{J_y}(z_y))\right).
```
By (1) and (5) the error is below $`\varepsilon`$. This uses exact entries and no bound on the shifts.

For clarity, if the resulting matrix had width $`b\lt(3/2)^\ell`$, every disjoint entry would have some product at least $`1/(2b)`$. For one product take the row and column projections of its entries above or equal to this threshold. Their rectangle cannot contain a single hit. Otherwise two large entries have a cross product at most $`\varepsilon(\ell+1)^2`$, contradicting equality of the two products of opposite entries. Each rectangle avoiding single hits contains at most $`2^\ell`$ disjoint pairs, while $`3^\ell`$ are needed.

Indeed split the row and column families into $`A_0,A_1`$ and $`B_0,B_1`$ according to the last bit and delete that bit. Both $`(A_0\cup A_1)\times B_0`$ and $`A_0\times (B_0\cup B_1)`$ avoid single hits. Their disjoint counts together dominate the original count. For a disjoint pair of shortened strings, the possible last-bit extensions are $`00,10,01`$. Both $`10`$ and $`01`$ cannot occur since $`11`$ would then be a single hit. A valid $`00`$ extension contributes in both projected rectangles, and either other extension contributes in at least one. Induct from one empty pair. This is the [Kaibel–Weltge count, Theorem 1](https://arxiv.org/pdf/1307.3543#page=3) with a product threshold.

## Checks

The cone interpretation is the rank-exact case of [Gillis and Glineur, Theorem 1](https://arxiv.org/pdf/1009.0880#page=4). Here the ray to omit is forced separately in each basis on a common set of prices. [Marker.lean](Marker.lean) checks isolation, scalar moment totals, the ray bounds, (3), the two margins in (4), removing the marker and the threshold implication. Eight declarations passed Lean 4.19.0 at trust zero using only `propext`, `Classical.choice` and `Quot.sound`. [marker.py](marker.py) checks all head sizes for $`\ell=16384,20000`$, 968 evaluations of the nonhead quadratic lower envelopes for up to eight nonheads, the large-set bounds and 418,472 probe values on small two-mask examples. The general geometry and counting arguments are by hand. Independent review and priority remain open.
