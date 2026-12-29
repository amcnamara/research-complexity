# Two sparse cuts of a minimal support

Use $`H',V,\beta,\delta,\epsilon`$ from [the projection lemma (1)–(4)](projection.md). A minimal support $T$ is a nonzero word of $V$ containing no strictly smaller nonzero word. The following bound is for every such support, regardless of the size of the original space or of an ordinary refinement.

**Lemma.** There are symmetric weights $`w_{ij}\in[0,1]`$ on $H'$ satisfying

```math
w_{ii}=1,\qquad
\sum_{i\ne j}w_{ij}\le r/16,\qquad
w_{ij}\ge \exp(-\epsilon |T|)\quad(i,j\in T).
\qquad (7)
```

The sum is over ordered pairs. We use the distance and telescoping argument of [the earlier lemma (4)–(8)](../bit-joint-helpers/diameter.md#choose-one-field-and-a-distance) at `8add699f30d268900e5fb960ce4c8911220ca79c`. Its one-cut estimate required a field of order at most $`1/(K^2\log^2(K+1))`$. Here a field of order $`1/(K\log(K+1))`$ works when $t$ has order $`K\log(K+1)`$.

## Distance and cut loss

Let $`C_{ij}`$ denote covariance at field $`k=\beta\mathbf1`$. Take $`w_{ij}=\beta^2 C_{ij}/128`$ for distinct positions. The sum bound follows from (3). As in [the quadratic tilt proof (5)](../bit-joint-helpers/diameter.md#choose-one-field-and-a-distance), $`w_{ip}w_{pj}\le w_{ij}`$. Here is the calculation. For distinct indices use the signs $`X,Y,P`$ at $`i,j,p`$ and the mean $m$ of $P$. Under the law at $k$, form

```math
Q(z)=\mathbb E[XY(1+zP)](1+zm)
-\mathbb E[X(1+zP)]\mathbb E[Y(1+zP)]
=a+b_1z+c z^2 .
```

We have $`a=C_{ij}`$ and $`mb_1-m^2 a-c=C_{ip}C_{pj}`$. For $`z=\tanh v`$ and $`-\beta\le v\le0`$, changing field $p$ by $v$ in (4) gives $`(\cosh v)^2|Q(z)|\le a`$. At $`s=\beta/4`$ use $`0,-s,-2s`$, which lie in range since $`\tanh\beta\ge\beta/2`$. Second and first differences give $`|c|s^2\le2a`$ and $`|b_1|s\le4a`$. Thus $`C_{ip}C_{pj}\le 7a/s^2\le128a/\beta^2`$. Repeated indices are immediate. Hence $`d(i,j)=-\log w_{ij}`$ is a distance with infinity allowed at zero weight.

For a split $`T=A\sqcup B`$ into nonempty parts, (2) and translation by $T$ give $`F(A)=F(B)\ge\delta/8`$. Order the two parts separately. Write $`A_i,B_j`$ for their prefixes before $`i\in A,j\in B`$. Telescope $`F(T)-F(A)-F(B)+F(\varnothing)=-2F(A)`$ in both indices. The mixed difference for adding $i,j$ at $`A_i\cup B_j`$ has absolute value at most

```math
\min\{4\beta^2,\ 512w_{ij}\exp(4\beta m_{ij})\},
\qquad m_{ij}=|A_i|+|B_j|+2 .
\qquad (8)
```

Indeed integrate the mixed derivative of $`-\log Z_V`$ over the two field intervals of length $`2\beta`$. Its absolute value is at most one by Cauchy. The partition function throughout is at least $`e^{-2\beta m_{ij}} Z_V(k)`$, so (4) gives the other bound. In particular $T$ lies in one finite-distance component, since otherwise a split across components has zero loss.

Put $`b=|T|`$ and let $L$ be its diameter. Fix an endpoint of a diametral pair and let $`x_i`$ be distances from that endpoint. We have points at zero and $L$, and $`|x_i-x_j|\le d(i,j)`$. By (2), $`\beta b\gt1/16`$. Call a centre $`z\in[0,L]`$ sparse if for all $`u\gt0`$,

```math
\#\{i\in T:|x_i-z|\le u\}\le12u/\epsilon .
\qquad (9)
```

A sparse centre carries no point and cuts $T$ into two nonempty parts. Take the left part $`A_z`$ and order both sides by increasing distance to $z$. For an opposite pair put $`u=|x_i-z|+|x_j-z|`$. Then $`m_{ij}\le12u/\epsilon`$ including ties. Since $`48\beta/\epsilon\le1/2`$, (8) is bounded by $`\min\{4\beta^2,512e^{-u/2}\}`$.

## Keep the two side counts separate

Take $`R_*=32\log(1/\delta)`$. Write $`l_z,r_z`$ for the numbers of points within $`R_*`$ on the left and right respectively. The bounds we need are

```math
\beta(l_z+r_z)\le12\beta R_*/\epsilon\le1/128,\qquad
2F(A_z)\le4\beta^2 l_z r_z+\delta/128 .
\qquad (10)
```

To see the first, write $`\ell=\lceil\log_2(K+1)\rceil`$. Since $`t\ge K\ell`$ and $`x\log(1/x)`$ is increasing for $`0\lt x\lt1/e`$, we have $`\delta\log(1/\delta)\le 2^{-80}(82\ell)/(K\ell)`$. For the second, sum the bound for $`u\le R_*`$ using the product of the two counts. Integration of (9) against $`e^{-u/4}/4`$ yields $`\sum_i e^{-|x_i-z|/4}\le48/\epsilon`$. The entire tail costs at most

```math
512 e^{-R_*/4}(48/\epsilon)^2
=512\delta^8(48/\epsilon)^2\le\delta/128
```

by $`K\delta\le2^{-80}`$.

**Two sparse centres at distance at least $`R_*`$ must have more than $`1/(16\beta)`$ points strictly between them.** Let them be $`z\lt z'`$. Write $`S=A_{z'}\setminus A_z`$ and $`s=|S|`$. Each of $`r_z,l_{z'}`$ is at most $s$, even at equality in the distance condition. If $`s=0`$, (10) contradicts $`F(A_z)\ge\delta/8`$. If $`1\le s\le1/(16\beta)`$, apply (2) to the symmetric difference and use $`1-e^{-x}\le x`$ for $`x\ge0`$. This gives

```math
\begin{aligned}
\beta s/2
&\le 1-e^{-\beta s}\le 1-R(S)\\[0pt]
&\le F(A_z)+F(A_{z'})\\[0pt]
&\le 2\beta^2(l_z r_z+l_{z'} r_{z'})+\delta/128\\[0pt]
&\le \beta s/32+\delta/128\lt\beta s/2 .
\end{aligned}
\qquad (11)
```

This contradiction uses one **inner** side of each cut. Bounding both sides by (9) alone would lose the factor $s$ in the price when the middle is small.

## Cover the interval

Group sparse centres by the integer $`\lfloor16\beta |A_z|\rfloor`$. In one group the number of points between any two centres is less than $`1/(16\beta)`$. By (11) each group lies in an open interval of radius $`R_*`$ about any member. There are at most $`16\beta b+1\le32\beta b`$ groups. These intervals have total length at most $`64\beta bR_*\le\epsilon b/2`$ by (10).

For each remaining centre choose an open interval about it of radius $u$ with more than $`12u/\epsilon`$ points, counting multiplicities. A strict failure of (9) persists on a sufficiently small increase in radius. Together with the first intervals these cover $`[0,L]`$. Pass to a finite subcover. Among **only** the intervals obtained from failures of (9), repeatedly select a longest and remove all intervals meeting it. The selected intervals are disjoint, so the sum of their radii is at most $`\epsilon b/12`$. Their concentric triples cover all the discarded intervals as well. This part costs length at most $`\epsilon b/2`$. Hence $`L\le\epsilon b`$, proving (7).
