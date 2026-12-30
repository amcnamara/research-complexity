# Active bases on one fixed wall

Fix an edge $e$ of a full-dimensional $D$-polytope $P$ before choosing anything else. Take any family of $F$ different faces containing $e$, possibly including $e$ itself. All logs here are binary. Use nonempty polytopes with $P+Q=R$, real lifts, an affine output and free equations. A positive lift of $R$ costs $b$ inequalities. Use the same lift across the entire wall. Auxiliary fibers need not be bounded.

## Local theorem

For each witnessing edge $f$ of $R$ defined below, let $`\kappa_f`$ be the minimum number of actual active bases covering its pulled-back price cone. Use the [block test](cover.md) on the normals tight on the whole preimage of $f$. The parameters can differ with $f$. Here $`l_f`$ counts exceptional rows, $`q_f`$ is the dimension removed from the span of the normals, $`s_f`$ bounds block sizes in the remaining direct sum, and $`B_f`$ is the resulting $`B_*`$ of (1).

There is a probability law $`\pi`$ on the witnessing edges, depending on the chosen target tests and the negative polytope, **independent of the lift**. For every $f$, simultaneously for every lift and block choice,

```math
 F\pi_f\ \le\ N(K_f)\ \le\space
 \min\{\kappa_f U_D(c_f),\ B_f(s_f+1)^{q_f}\},
 \qquad \kappa_f\le\min\left\{\binom{a_f}{c_f},B_f\right\}.         \qquad (2)
```

Here $`K_f`$ is the closed price cone of $f$, $`a_f`$ counts the active rows and $`c_f`$ is their rank in the dual of the lift's affine hull. In (2) use

```math
 U_D(c)=1+2^D\sum_{j=0}^{\lfloor(D-2)/2\rfloor}\binom cj
 \quad (D\ge2).
```

This gives a separate negative charge in terms of entropy $`H(\pi)=\sum_{\pi_f\gt0}\pi_f\log(1/\pi_f)`$, or more simply the number $J$ of projected negative vertices uniquely winning somewhere in the open wall. In particular

```math
 \begin{aligned}
 \log F &\le H(\pi)+\mathbb E_\pi[\log\kappa_f+\log U_D(c_f)],\\[0pt]
 \log F &\le H(\pi)+\mathbb E_\pi[\log B_f+q_f\log(s_f+1)],\\[0pt]
 H(\pi)&\le\log J\le b_-,
 \end{aligned}                                                    \qquad (3)
```

where the last upper bound is optional if $Q$ has a lift with $`b_-`$ inequalities. Existence of a negative lift of a certain size does not force the entropy to attain that size. The same selected law is used in both inequalities.

## Applying the bound to every correlation edge

Let $`P=C_n`$ be the binary singles and pair products hull, $D=n(n+1)/2$. At **each** edge, for large $n$, the following implications hold.

* If $`b=O(D\log D)`$ and $`\log J=o(D\log D)`$, then with probability tending to one,
  $`\log\kappa_f\ge(1/2-o(1))D\log D`$. The high probability set can be chosen at once for **all** such lifts of the fixed pair with a common budget ceiling. In particular these edges have $`a_f=\Omega(D\log D)`$ active rows with both rank and excess $`a_f-c_f`$ of order $`D\log D`$.
* Suppose for each witnessing edge some presentation as in (1) has $`s_f=O(1)`$ and $`q_f+l_f\le\alpha D`$ for a fixed $`\alpha\ge0`$. If $`\log J=O(D)`$ then

```math
 b=\Omega\left(D^{\,1+1/(2(1+\alpha))}\right).                   \qquad (4)
```

* For $`q_f=0`$, keeping $`l_f\le\alpha D`$ and bounded blocks, the exponent in (4) improves to $`1+1/(1+\alpha)`$. With no exceptional rows this gives $`\Omega(D^2)`$.
* More generally, suppose $`\log J=o(D\log D)`$ and uniformly
  $`(D+l_f+q_f)(1+s_f)=o(D\log D)`$. Then $`b=\omega(D\log D)`$. It suffices for this decomposition to hold on any set of edges of $`\pi`$-mass bounded below by a positive constant. Thus at counting-scale positive cost and few negative winners, even removing a sublinear fraction of the $`D\log D`$ rows and quotienting by a subspace of dimension $`o(D\log D)`$ cannot leave constant-size independent blocks on such a set.
* The restricted conclusions require the conditions on just **one** wall. They are unchanged if the pair and the wall are chosen after a paid redesign.

### Face supply

The family used here has

```math
 \log F\ \ge\ \tfrac12 D\log D-O(D).                              \qquad (5)
```

Use two prior author arguments together. The [exposed join](../merged-fan/edge.md#an-exposed-join-at-any-two-words) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa` shows that every face of $`C_{n-2}`$ yields a distinct face containing this particular edge. In brief, after complements and permutations the two words have form $(1,0,a)$ and $(0,1,c)$. For Hamming distance one first XOR all other bits with the differing bit, keeping it. This is invertible affine on the display since the product of two transformed bits away from that bit $k$ is $`x_i x_j+x_k-x_ix_k-x_jx_k`$. In coordinates $(v,w,x)$ minimize

```math
 vw+v\,d_H(x,a)+w\,d_H(x,c).
```

Zero selects precisely the two endpoints and the arbitrary base with $v=w=0$. The two selector coordinates make this a join. Faces of the base can be selected together with the segment by adjusting the two selector prices. Faces of faces are faces.

On the base use the [overlapping selector count](../scalar-records/blocks.md) at `9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e`. Here are the details needed for (5). Use $`u=\lfloor\sqrt{n-2}\rfloor`$ equal data blocks of length $`h=\lfloor(n-2)/u\rfloor-1-\lceil\log(n+1)\rceil`$. Use a mode bit $`z_r`$ and binary counter $`c_r`$ per block with enough digits for its sum $`s_r`$. Set padding to zero. On words minimize the nonnegative quadratic

```math
 (\sum_r z_r-1)^2+\sum_r\left[(s_r-z_r-c_r)^2+
 z_r(c_r+\sum_{j\lt r}s_j)\right].
```

Its zero words have one active mode $r$, one selector $i$ there, no earlier bits and arbitrary payload on later blocks $`J_r`$, with the counters determined. For each selector order $`J_r`$ independently. Put weight one on within-block pairs. Work backwards in $r$, taking $`B_r`$ one more than the sum of all internal pair weights of $`J_r`$. Put $`w_{ij}=B_r-\sum_{k\prec_i j} w_{kj}`$ for $`j\in J_r`$. These are positive. Price the data pairs by $w$ and subtract $`B_r z_r`$ times the later weight (number of ones), summed over modes. On a zero word the score is

```math
 \sum_{j\in J_r}\sum_{k\prec_i j} w_{kj}(x_k-1)x_j\le0 .
```

Thus the winners are exactly the prefixes, recovering each order. There are $`F=\prod_r(|J_r|!)^h`$ different faces. Since $`\log(m!)\ge m\log n-O(n)`$ uniformly for $`0\le m\le n`$, and $`\sum_r h|J_r|=n^2/2-O(n^{3/2}\log n)`$, this proves (5). The two labels used by the join have no effect on its leading coefficient. The fixed edge and all the other selected words still lie in the original correlation hull.

### Prices, ties and witnesses

Write $W$ for the hyperplane perpendicular to $e$. A price exposing exactly $e$ belongs to the relatively open wall in $W$. In the closed wall $`K_e`$ both endpoints must maximize. Project $Q$ orthogonally to $W$. A unique winning projected vertex on the open wall gives a whole maximizing fiber in $Q$, either a point or a segment parallel to $e$. Its sum with $e$ is an edge $f$ of $R$. Different winning projected vertices give distinct such edges. Conversely an edge having $e$ as its summand has a negative summand parallel to it or a point, so arises this way. Every price in $`K_f`$ belongs to $`K_e`$, since an optimal decomposition maximizes each component. These are the [pinned witnesses](../merged-fan/edge.md#from-a-list-to-adjacencies).

Choose one price $w$ exposing each selected target face exactly. Different choices for different faces lie in distinct relative face interiors of $`K_e`$, by the equalities and strict inequalities on the target vertices. Approach each $w$ by prices in the open wall with a unique projected negative winner. For instance add $`\epsilon v`$ where $v$ exposes exactly $e$, then successively higher powers of $`\epsilon`$ times a fixed ordered basis of $W$. For all sufficiently small positive $`\epsilon`$ target losers stay strict, new target ties outside $e$ are broken by $v$, and every pair of distinct projected vertices is separated by a nonzero polynomial with eventually fixed sign. The price paths can be fixed before $Q$. The eventual winner and the threshold may depend on it. Assign the original test to its eventual edge $f$. Then $`w\in K_f`$ by closedness. Uniform mass on the tests gives $`\pi`$.

For any cone inside $`K_e`$ a single relative face interior cannot meet two different relative face interiors of $`K_e`$. A supporting equality at a relative interior point holds throughout that face. This proves $`F\pi_f\le N(K_f)`$, including at ties. It also proves the analogous counting assertion for a cover by smaller cones. Finally every projected vertex of $Q$ uses a distinct face upstairs determined by its tight rows. This proves $`J\le 2^{b_-}`$, even with unbounded fibers. No perturbation chooses a preferred point in an original tied face.

### Pullback and counting

Use the [local incidence argument](../merged-fan/incidence.md#the-positive-lift) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa`. For clarity let $M$ be the linear part of the positive projection in the affine hull of its lift. Since $R$ is full dimensional its transpose is injective. At a relative interior point of the **entire** inverse image of $f$, a pulled-back price maximizes precisely when it maximizes throughout that preimage. By the polyhedral normal cone formula its maximizers there correspond exactly to nonnegative combinations of the $`a_f`$ tight normals. Their span contains $`L=M^\top W`$ because $`K_f`$ spans $W$. Thus $`K_f`$ is linearly isomorphic to the section in (1) for this $L$, of dimension $D-1$. Minimal supports give the binomial cover by extension to a basis. Also $`b\ge D`$ by the same pullback at a vertex.

Each basis cone restricted to prices is pointed and cut out by $`c_f`$ inequalities. The [section bound](../merged-fan/incidence.md#counting-the-pieces-of-a-cover) gives at most $`U_D(c_f)`$ faces. It takes a bounded slice transverse to the rays in dimension at most $D-2$ and uses the two orientations of a linear functional on a simple perturbation as in [Seidel, pp. 115–116](https://graphics.stanford.edu/courses/cs268-16-fall/Notes/upper_bound_theorem.pdf) ([1995 publication](https://doi.org/10.1016/0925-7721(95)00013-Y)). In particular $`\log U_D(b)\le (D/2)\log(b/D)+O(D)`$ for $`b\ge D`$. The simplification here bounds only a face number. Every basis used in (1) is made of the original active columns. This proves (2). Take logs on the support of $`\pi`$ and average to obtain (3).

### Rates

The total mass of witnessing edges with $`\pi_f\lt 1/(DJ)`$ is at most $1/D$. On all other edges, the log of the first lower bound in (2) is at least $`\log F-\log J-\log D`$. For $`b=O(D\log D)`$ the log of $`U_D(b)`$ is $`O(D\log\log D)`$. This proves the minimum-cover lower bound. In $`\binom{a_f}{c_f}`$, if either $`c_f`$ or $`a_f-c_f`$ were $`o(D\log D)`$, its log would be $`o(D\log D)`$ by the elementary binomial bound. In fact a union of $`o(2^{\log F-\log U_D(b)})`$ bases cannot cover the target tests across the edges. A basis can serve several target walls, so adding these costs across walls would require a new argument.

For (4) use the second bound in (2). For $`d\ge1`$,

```math
 \log A(m,d)\le d\log\max(1,m/d)+O(d).
```

For $`m\ge d`$ multiply the binomial series with argument $2d/m$ by $`(m/d)^d`$. For $`m\lt d`$ use $`3^m`$. Dimension zero costs zero bits. As $`P+T\le b2^s`$ in (1) and $`p\le D-1+l`$, for bounded $s$ and $`l+q\le\alpha D`$ we obtain

```math
 \log B_f+q\log(s+1)\le(1+\alpha)D\log(b/D)+O_\alpha(D).
```

The constant also depends on the block bound. Here $`x\log(D/x)=O(D)`$ as an upper bound uniformly over $`x\gt0`$. Combining with (5) yields (4). For $q=0$ the extra cone in [the refinements](cover.md#refinements-and-limitations) has dimension at most $D-1+l$, at most $O(b)$ inequalities and is pointed. Its projection cannot increase the total face count. Using $`U_{D+l}(O(b))`$ with the argument enlarged to at least $D+l$ gives the claimed half factor in front of the upper log.

For the growing parameters let $X=D+l+q$. Along a subsequence with $`b=O(D\log D)`$ the log cost in the second upper bound of (2) is at most

```math
 O\left(X(1+s)+ X\log(1+b/X)\right)=o(D\log D)
```

under the stated condition, by $`p+q\le X`$ and $`X=o(D\log D)`$. This cannot hold on mass bounded below when $`\log J=o(D\log D)`$ by (5) and the mass estimate. The argument also works with $`H(\pi)=o(D\log D)`$ in place of the log count by Markov's inequality applied to $`\log(1/\pi_f)`$.

## Sharp size of the cover with one common direction

For $`2\le r\le u`$ let $M$ have rows $`(1,i,\ldots,i^{r-1})`$ for $`1\le i\le u`$. In dimension $D=r+2$ take the image

```math
 (p_1,p_2,M^\top x),\qquad p_1,p_2\ge0,\quad
 \pm x_i+p_1+p_2\le1\quad(1\le i\le u).
```

This is a join of a segment and the image of a cube. Initially $`Q=\{0\}`$. Every row of the $2u+2$ inequality description is necessary in the lift, as is seen by setting just that row tight with strict slack elsewhere. At the segment edge the two endpoint nonnegativities are inactive on the relative interior. All other rows are active. There are $`u2^{u-1}`$ bases. Modulo the common vector $(1,1,0)$ there are $u$ independent pairs of opposite units, so any basis must take one row from each pair and both rows from exactly one pair. Conversely this always gives a basis. Thus $q=1$, $s=2$, $l=0$.

Wall prices are $(t,t,z)$ with $`t\ge\sum_i|(Mz)_i|`$. On the boundary with all evaluations nonzero, a nonnegative representation uses the indicated sign at every position. Indeed the difference of the two coefficients there must be $`(Mz)_i`$ and the sum of all coefficients must be $t$. Hence one basis can serve at most **two** strict sign patterns on that boundary. The number of patterns is

```math
 R(u,r)=2\sum_{j=0}^{r-1}\binom{u-1}j .
```

A nonzero polynomial of degree at most $r-1$ can change sign at most $r-1$ times, and one simple root in every requested gap realizes any allowed sequence after a choice of overall sign. Each pattern gives a different uniquely maximizing base vertex. If two cube corners had the same image they could not have distinct scores at a price giving one a strict win. Each such base vertex joins to the segment in its own face. These facts give

```math
 R(u,r)/2\le\kappa\le R(u-1,r)\le R(u,r).                        \qquad (6)
```

For the upper bound double the last position and take the first $u-1$ signs from each realizable pattern. The two final coefficients can absorb any nonnegative surplus above the boundary, split equally on top of the required difference. Strict patterns suffice by continuity and a finite union of closed cones, including on sign ties. The argument also gives a scalar calculation by $u$ absolute values (each one binary maximum) and two further comparisons for the three alternatives. It uses $O(ur)$ linear coefficients with $`O(r\log(2u))`$ bits each. The lift has the same bound on the readout plus $O(u)$ sparse entries in the displayed inequalities.

For $`u=\lceil r\log r\rceil`$ this gives $`\log\kappa=r\log\log r+O(r)`$, while the logarithms of both the binomial estimate and the actual basis count have order $`r\log r`$. Thus even one common dimension prevents a general $`2^{O(D)}`$ cover at this scale. It also prevents extending the sharper $q=0$ **face** estimate to $q=1$, since $`F\ge R(u,r)`$. The rate of the obstruction survives **arbitrary** alternative pairs for this target with $b=O(u)$ and $`\log J=O(r)`$. By (2) some edge then needs at least $`\tfrac12 r\log\log r-O(r)`$ bits of cover size. This example still allows the weaker saving that suffices for (4).

## What is paid

If $`Q=Q_0+S`$ and $`R=R_0+S`$, subtraction of the common support gives $`P+Q_0=R_0`$. Delete the common term at its printed cost and allow a new representation. Independent factor descriptions permit dropping the factor and keeping the other wiring. Otherwise apply these bounds using the actual residual budgets. No bound on the cost of Minkowski subtraction is implicit. The tests on $P$ stay fixed. The witness law, local geometry, coefficient choices and counts may all change. No auxiliary record of a lifted optimizer has to be exposed by a scalar answer. The theorem is existential, with no coefficient or bit guarantee for its generic choices.

## Comparison and finite controls

The [pinned incidence test, (4)](../merged-fan/incidence.md) counts all row subsets of the active rank and uses the older quarter coefficient. Here the two parameters in the block calculation track different choices. The local prices after removing the exceptional contributions determine feasible supports. The shared dual prices determine which local supports are optimal. The [Dantzig–Wolfe decomposition principle, 1960, pp. 101–111](https://doi.org/10.1287/opre.8.1.101) already uses common prices with separate local programs. [Adler and Monteiro, pp. 164–166](https://adler.ieor.berkeley.edu/ilans_pubs/parametric_lp_1992.pdf#page=4) distinguish invariant optimality intervals from changes of optimal basis. Our use of all local supports at once keeps a cover on ties and bounds the number of target faces per record. Neither reference is a source for the wall bound. A transverse slice of a whole cone with extreme generators leads to classical vertex simplicial covers as in [Bliss and Su, §1](https://arxiv.org/pdf/math/0310142v1#page=1). Our basis simplices can extend beyond the subspace where coverage is required. Priority remains open.

Run `python3 -B balance.py` here. The [replay](balance.py) checks 6,436 pairs of primal and dual certificates on a small cone with three opposite pairs, one exceptional column and a one-dimensional common space. It groups them into 64 records, nine with multiple supports, and checks independence of the union of the observed supports each time. It also checks 30,660 representations for (6) across degrees, signs and surpluses. These are finite tests of the formulas. They do not certify minimum covers by enumeration.
