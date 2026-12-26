# A sharp cost for leaving the map domain

[Model and corrected upper bound](price.md) · [Permanent estimates](boxes.md) · [Surplus register](../../../../../../OBLIGATIONS.md)

**Claim for review.** For every fixed $`A_0`$, uniformly in $`|m-2n|\le A_0\sqrt n`$ as $n$ tends to infinity, the minimum total absolute real coefficient mass satisfies

```math
T_{\rm map}\sim C,\qquad T_F\sim\tfrac32 C,\qquad
C=n\binom m2 I(d,n-1),\qquad d=m-n. \qquad (8)
```

In particular the ratio tends to $`3/2`$ at $`m=2n`$, where the two leading constants at scale $`n^{5/2}`$ are $`\sqrt\pi`$ and $`3\sqrt\pi/2`$. The $`5/4`$ estimate in [parent (12)](../ge-surplus-transition/maps.md) was an arithmetic error, corrected in [equation (2)](price.md). Every alternative extension to the functional cube pays the same lower bound even with new terms and all refinements. In fact restricting equality to maps and boards with exactly one two-mark row, all other rows single and avoiding both its holes, already gives the functional leading constant.

The lower witness adds to a signed measure on maps a sum of zero-mass perturbations. Each uses a two-mark row with negative sign and pays it back on its two singleton choices. Excluding both holes from the remaining rows keeps the perturbation away from the pinned rows of a collision. On the outside rows the perturbation cancels a change of density in the measure on maps. That change increases total mass by a factor approaching $`3/2`$.

## Map ingredients

Use $`a,r_0,r,r_*,u,W,\rho`$ and the two board sizes $`(p,l,R)`$ from [the estimates](boxes.md). Here $`a=(2n-m)/\sqrt{2n}`$, $`\rho`$ is the centered normal density of variance three, $`h=l-p`$, and the smaller board has $`p=n-2`$, $`l=m-1`$, $`R=r_*`$. Put

```math
\beta_{p,l}=\frac{\binom{l-2}{h-1}}{p^2 2^{l-2}},\qquad
\beta=\beta_{n,m},\qquad \beta_*=\beta_{n-2,m-1}.
```

Use the [moving endpoint measure (2)–(4)](../ge-surplus-transition/boundary.md) on maps to the $p$ holes. For a row function $f$ with mean $v$, polarize the homogeneous polynomial

```math
P_{p,l}(u;f)=h\binom lp\int_0^{Rv}
 s^{h-1}\prod_{c=1}^p(f(c)-s)\,ds.
```

Polarization averages products of linear factors over row permutations. Testing on singleton indicators gives the signed weights of words. Below $P$ denotes the large measure and $`P_*`$ the small one with the indicated labels removed. We use three facts.

* The total mass is $`\Pr[\mathrm{Bin}(l,1-R)\le p]`$, by the beta integral.
* The mass of any collision fixing two rows to $j$ with arbitrary allowed sets on the outside rows is $`\beta_{p,l} Z_j`$, using (3). Indeed take the second derivative in $`f(j)`$ and divide by $`l(l-1)`$ to pin those rows. Only boundary terms survive since the integrand at fixed $s$ is linear in $`f(j)`$. With $`V=Rv`$ and $`G=\prod_c(f(c)-V)`$ the two cross terms give $`2(R/p)V^{h-1}G_j`$. The other term is $`(R/p)^2((h-1)V^{h-2}G-V^{h-1}\sum_c G_c)`$, both expressions before multiplying by $`h\binom lp`$. Doubling the outside indicators as in (3) divides the prefactor by $`2^{l-2}`$, giving exactly $`\beta_{p,l}Z_j`$.
* For any product $E$ of allowed sets on **all** $l$ rows,

```math
-\frac{d}{du}P_{p,l}(u)(E)
=\frac{p\,l(l-1)\beta_{p,l}}4\frac{-R'}R U(u).
\qquad (9)
```

Indeed differentiating the limit adds $`R'v`$ and replaces $s$ by $Rv$. Use $`h\binom lp 2^{-l}=p\,l(l-1)\beta_{p,l}/4`$ and polarize on doubled indicators. Here $U$ uses these $l$ sets, so (4) controls even a box with no collision pins.

## One measure on the cube

Use a fixed twice continuously differentiable cutoff $`\chi`$ equal to one on $`[-1,1]`$, between zero and one and supported on $`[-2,2]`$. For instance at $`1\le |x|\le 2`$ put $`\chi(x)=1-10t^3+15t^4-6t^5`$ with $`t=|x|-1`$. Write

```math
g(u)=\chi(u/W)\rho(u),\qquad
w_a=g+a g'+\tfrac12(g''-u g'),\qquad
\gamma=\frac{\sqrt2}{n^{5/2}} .
```

All integrals below are over the real line with compactly supported weights. The functions $`g,g',g'',u g'`$ have bounded absolute integrals uniformly in $n$. For each row $i$ and unordered pair $`s,t`$ of holes, define a signed row measure

```math
L_{i,st}=\tfrac12\delta_{\{s\}}+\tfrac12\delta_{\{t\}}-\delta_{\{s,t\}}.
```

Use the smaller board on the other rows with **both** $`s,t`$ excluded. Define

```math
Q_{i,st}=\frac{\gamma}{\beta_*}\int g'(u)P_*(u)\,du,\qquad
\mu=\int w_a(u)P(u)\,du+
\beta\sum_{i=1}^m\sum_{s\lt t} L_{i,st}\otimes Q_{i,st}. \qquad (10)
```

This is one signed measure fixed before seeing a column. All boards in its support have at least one mark in each row. An empty row column costs zero even after refinement.

### Objective

Only the first term contributes to total mass. Work on a subsequence where $a$ tends to a finite $`\alpha`$. At fixed $u$ the binomial in the mass of $P$ has mean $`d+\sqrt{nr_0}\,u`$ and variance asymptotic to $`n/2`$. Its tail below or at $n$ tends to $`F(u)=\Phi(2\alpha-u)`$, using the standard normal distribution function $`\Phi`$. Also $`F_1`$ of (2) tends to $`\Phi(\alpha)`$. Dominated convergence uses a fixed polynomial times $`\rho`$. Integration by parts gives

```math
\lim\mu(\mathbf1)
=\int\rho\left(F-\alpha F'+\tfrac12(F''+F+uF')\right)
=\tfrac32\Phi(\alpha).
```

Indeed $`F''=(2\alpha-u)F'`$ and $`\int\rho F=\Phi(\alpha)`$ by adding independent normals of variances three and one. Thus the mass is $`3F_1/2+o(1)`$ uniformly for bounded $a$ by subsequences.

### Two marks in one row

If a column requires $`s,t`$ in row $i$, only the negative atom of $`L_{i,st}`$ can survive. Extra literals on that row either kill it or leave it untouched. On the rest we need $`Q_{i,st}`$ on any ordinary box of allowed sets. By integration by parts and (9), its mass is

```math
\int g(u)
 \frac{\gamma (n-2)(m-1)(m-2)}4
 \frac{r_0^{3/2}}{\sqrt n\,r} U_*(u)\,du .
```

Here $`-r_*'/r_*=-r'/r`$. The scalar multiplying $`U_*`$ after $g$ is $`1+O(\Lambda/\sqrt n)`$ uniformly on the support. By $`0\le g\le \rho`$ and (4) the absolute column mass in $`\mu`$ is at most $`(1/2+o(1))\beta`$.

## Collisions with arbitrary additional literals

Pin two rows at a hole $j$. A perturbation with one of those rows special is zero here. If $j$ belongs to its pair the other pinned row cannot use $j$, and otherwise the special row cannot. Likewise no pair containing $j$ contributes elsewhere. Thus on the support meeting these pins the two rows are singletons. Additional literals there either kill everything or impose nothing.

On each of the $`N=m-2`$ remaining rows let $`f_i(S)`$ be the indicator that the mark set $S$ satisfies all additional literals on that row. The singleton restrictions $`f_i(\{c\})`$ define the large allowed sets. Put

```math
L_i(s,t)=\tfrac12(f_i(\{s\})+f_i(\{t\}))-f_i(\{s,t\}).
```

A smaller board uses those same singleton restrictions after deleting $`i,s,t`$. Hence the collision mass divided by $`\beta`$ is exactly

```math
\int w_a Z_j\,du+
\gamma\int g'(u)\sum_{i=1}^N\sum_{\substack{s\lt t\\[0pt]j\notin\{s,t\}}}
 L_i(s,t) Z_j^*(i,s,t)\,du . \qquad (11)
```

The factors $`\beta_*`$ cancel. If no large bracket exists as specified before (5), every $Z$ here is $`O(n^{-4})`$ on the interval. The sum has $`O(n^3)`$ terms and $`|L_i|\le1`$, so (11) is $`o(1)`$. Otherwise fix the common majority signs from (5).

### Counting contributing pairs

Call a pair opposite when its two majority signs differ. Uniformly,

```math
\sum_{i,s\lt t}
\left|L_i(s,t)-\tfrac12\mathbf1_{\sigma_s\ne\sigma_t}\right|
=O(n^2\log n). \qquad (12)
```

To prove this, first take a row with only negative literals. The two-mark test is the product of its two singleton tests. Hence $`L_i`$ is exactly one half for opposite row signs and zero otherwise. Each disagreement with the majority can affect at most $n$ pairs. Their total number of affected pairs with multiplicity is at most $`nN\sum_c e_c=O(n^2\log n)`$. A row with any positive literal allows at most one singleton, so it disagrees on at least $`n-k-1`$ holes. There are only $`O(\log n)`$ such rows by (5). Charging all their pairs proves (12), including tests that are identically zero on singletons yet admit a double.

Multiplying (12) by $`\gamma`$ and the uniform bound $`\Lambda`$ makes the error $`O(\Lambda/\sqrt n)`$. On the remaining opposite pairs use (5)–(6), summing over $i$ before taking absolute values. The errors from $`e_s+e_t`$ sum over pairs to at most $`n\sum_c e_c=O(n\log n)`$, and there are at most $kn$ opposite pairs. With the prefactor $`\gamma N`$, the full error is $`O(\Lambda/\sqrt n)`$. The number of opposite pairs avoiding $j$ is $`k(n-k)+O(n)`$. Consequently

```math
\begin{aligned}
\gamma\sum_{i,s\lt t:\ j\notin\{s,t\}} L_i(s,t) Z_j^*(i,s,t)
&=-\frac{\gamma N}2 k(n-k) B_j+O(\Lambda/\sqrt n)\\[0pt]
&=-(a-y)B_j+O(\Lambda/\sqrt n).
\end{aligned}\qquad (13)
```

Indeed $`a-y=\sqrt{2/n}\,k`$ and $`k=O(\sqrt{n\log n})`$. This sign accounts for deleting one predominantly denied hole and one predominantly allowed hole.

### Cancellation

Insert (13) and (5) into (11). The leading expression is

```math
\begin{aligned}
\int\left(g+y g'+\tfrac12(g''-u g')\right)B_j\,du
&=\int g B_j\,du+
\tfrac12\int g'\left((2y-u)B_j-B_j'\right)\,du\\[0pt]
&=\int g B_j\,du+O(\Lambda/\sqrt n).
\end{aligned}\qquad (14)
```

The boundary term vanishes because $`g'`$ is compactly supported. By (4) every collision therefore has mass at most $`(1/2+o(1))\beta`$ in modulus. This completes the peak estimate for **all** columns. The objective of (10) is at least $`(3/2-o(1))C`$, since $`\beta C=F_1/r_0`$, $`r_0\to1/2`$ and $`F_1`$ stays bounded below in the window.

For comparison $`\int gP`$ alone has mass $`F_1+o(1)`$ and collision peak at most $`(1/2+o(1))\beta`$ directly by (3)–(5) and the same negligible case. This reproves the map side in this window independently of the faulty upper comparison. The two upper bounds in (1)–(2) now give (8).

All weights here are exact reals. The asymptotic errors bound the common peak and mass of an exact measure, with no relaxation of pointwise equality. The lower argument requires no efficient oracle for the weights. One finite description expands the integrals in (10) using moments of $g$ up to degree $m$, integrating its derivatives by parts. Each atom of the map part is polynomial of degree at most $m$ in $u$ before averaging by [parent (6)](../ge-surplus-transition/boundary.md). The smaller map part has degree at most $`m-1`$. There are at most $`n^m+m\binom n2 (n-2)^{m-1}`$ distinct supported boards. The signed witness pays no additional coefficient cost in the identity. The rational upper bound and its term count are in [the price calculation](price.md).
