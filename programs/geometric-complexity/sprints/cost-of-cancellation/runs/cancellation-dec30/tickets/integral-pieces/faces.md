# How many faces can force one lift inequality tight?

**DUAL · candidate.** Work with an exact identity $`C_n+Q=R`$ of nonempty real polytopes, where $`C_n`$ records singles and pair products of binary vectors. Fix one polyhedron $Y$ mapping affinely onto $R$. Count its $b$ scalar inequalities, allow free equations, arbitrary auxiliaries and unbounded fibers. No size bound on $Q$ is needed. The lift is fixed before any prices. The argument permits an entirely new pair and any common addition.

For an inequality $i$ of $Y$, call a nonempty face $G$ of $R$ **forced** for $i$ if every lift of every point of $G$ makes $i$ tight. Let $`k_i`$ count inclusion-maximal such faces. This counts faces downstairs, even if the upstairs tight set is a single facet. Write $`L(d,k)=\sum_{j=0}^{\min(d,k)}\binom dj`$.

**Necessary condition.** For $`n\ge 2`$,

```math
 \sum_{i=1}^b L(b-1,k_i)\ \ge\ (3/2)^{n-1}. \qquad (1)
```

In particular if $`k_i\le k`$ then $`b(b+1)^k\ge(3/2)^{n-1}`$. A polynomial positive lift therefore requires $`\Omega(n/\log n)`$ maximal forced faces for one physical inequality. With bounded $k$ the inequality cost is exponential. The same test applies on a specified exposed face followed by affine projection, with forced faces measured on that resulting image. One cannot silently substitute face counts measured before projection.

## A local version that retains ties

Let $`m=n-1`$. Use the anchor $`o=p(0)`$ and columns $`p_X`$ with last bit one and remaining support $`X\subseteq[m]`$. Use **all** sets $`A\subseteq[m]`$, including the empty set. Give the following linear functional by its evaluation on generators, with $`t=\sum_{j\in A}x_j`$.

```math
 w_A(p(x))=-x_n+\sum_{j\in A}x_jx_n-2\sum_{j\lt\ell,\ j,\ell\in A}x_jx_\ell\space
 =\begin{cases} -(1-t)^2 & x_n=1,\\[0pt]
 -t(t-1) & x_n=0. \end{cases} \qquad (2)
```

Every row is maximized at $o$ with value zero. At $`p_X`$ it ties exactly for a singleton intersection and loses by one for disjointness. Independently choose any $`q_A\in F_Q(w_A)`$ and any optimal dual certificate for the same $Y$ at each row. Here $F$ denotes the full maximizing face. Put $`r_A=o+q_A`$. With $`\pi`$ the output map and $`s_i`$ the inequality slacks, LP duality gives on $Y$

```math
 h_R(w_A)-w_A(\pi y)=\sum_i\lambda_{Ai}s_i(y),\qquad \lambda_{Ai}\ge0.
```

Equality multipliers disappear on the equation space. Put $`I_A=\{i:\lambda_{Ai}>0\}`$. Each such $i$ is forced over the entire maximizing face. Conversely a lift is optimal exactly when all these slacks vanish. This is one dual constraint matrix across all rows, with the objective entering the stationarity equations. Nothing selects a unique primal or dual optimum. The calculation works also if integral dual optima are required and available at these integer prices.

At a disjoint pair $`(A,X)`$ say $i$ is available if $`i\in I_A`$ and **some** lift of $`p_X+q_A`$ has $`s_i>0`$. At least one is available, since the total slack is one. For an available $i$ set

```math
 \mathcal B(i,X)=\{B:i\in I_B,\ |B\cap X|=1\}.
```

The following two counts can each replace $`k_i`$ in (1), taking the maximum over cells using $i$ and zero for unused indices. One may first select just one available index per disjoint cell.

* The fewest faces of $R$ missing $`r_A`$ whose union contains the points $`r_B`$ for $`B\in\mathcal B(i,X)`$.
* The fewest faces of $Q$ missing $`q_A`$ whose union contains the $`q_B`$ for these same rows. In this version replace $`b-1`$ in $L$ by the inequality count of any fixed lift of $Q$.

In the first version one can even charge only the different **other inequalities of $Y$** needed to separate these points, as below. A small uniform bound would have to hold across a common system. Allowing independent auxiliary descriptions at every price would lose (1).

### Why the first count is at most the number of maximal forced faces

For each such $B$, both $`r_B`$ and $`p_X+q_B`$ maximize $`w_B`$ on $R$. Their segment lies in a single maximal forced face for $i$, by extension of $`F_R(w_B)`$ in the finite face lattice. Every such face misses $`p_X+q_A`$ by availability. It must miss $`r_A`$ too, since

```math
 r_A+(p_X+q_B)=r_B+(p_X+q_A).
```

If the two left points belonged to that face, their midpoint would force both right points into it. Thus at most $`k_i`$ faces suffice even if we require them to contain the translated segments. Pulling those faces back by $`q\mapsto o+q`$ gives the same upper bound for the second count.

### Counting actual inequalities

Fix one lift $`z_B`$ of each $`r_B`$, once for every test. A face $G$ of $R$ missing $`r_A`$ and containing some of the required $`r_B`$ pulls back to an exposed face in $Y$. An exposing objective has strictly positive slack at $`z_A`$ and zero at every preimage of $G$. Its dual certificate supplies one inequality $j$ slack at $`z_A`$ and tight over $G$. Necessarily $`j\ne i`$ as $`i\in I_A`$. The same argument in a lift of $Q$ works with chosen lifts of $`q_B`$ and no excluded index.

Thus in the first version a disjoint cell can be labeled $`(i,J)`$ with $`J\subseteq[b]\setminus\{i\}`$, $`|J|\le k_i`$, all of $J$ slack at $`z_A`$, and at least one member tight at $`z_B`$ for each $`B\in\mathcal B(i,X)`$. Only these properties of $J$ are needed. In particular one may minimize over such sets directly. For the empty competitor set take $`J=\varnothing`$.

Two cells $`(A,X)`$ and $`(B,W)`$ with that label cannot have $`|B\cap X|=1`$. Otherwise $`i\in I_B`$ and a member of $J$ is tight at $`z_B`$, where the second label requires them all slack. The reverse cross is excluded by symmetry. These are valid sets in [Kaibel and Weltge, v6, proof of Theorem 1, pp. 2–3](https://arxiv.org/pdf/1307.3543v6#page=3). Each contains at most $`2^m`$ disjoint cells out of $`3^m`$. Counting possible labels gives (1). In fact at most $`2^m\sum_i L(b-1,k_i)`$ cells can admit labels with any prescribed budgets $`k_i`$, even if other cells have no short label. Hence with a smaller budget than (1) allows there is a disjoint cell where **every** available inequality fails that budget.

When $Q$ is a point there are no competitors for an available index. All labels use only constraints tight at **any one** chosen lift of $`o+Q`$. Already this active set has size at least $`(3/2)^m`$. This ordinary radial lower bound is baseline. The [radial cone paper, Proposition 2 and discussion on p. 3](https://arxiv.org/pdf/1805.10325v1#page=3) explicitly covers projected cut faces and cites the earlier cut-cone bound. A single translation common to all maximizing faces gives the same proof. Partitioning by maximizing translation would instead multiply the budget by a cover number. The argument above allows separate translations even for rows sharing a label.

## Pulling the scores back before counting

There is a stronger transfer to the **original** positive lift. Let a polytope $P$ have a face exposed by $u$ mapping affinely onto $`C_n`$ by a map with linear part $T$. Choose one point there above the anchor and each column, fixed across rows. For all rows take the prices

```math
 v_A=M u+T^{\mathsf T}w_A.
```

Choose $M$ large enough to exclude all off-face vertices of $P$ for this finite list, dividing the largest secondary oscillation by the least positive primary gap and taking a strictly larger positive number. For the whole face no penalty is needed. This choice uses only $P$. In $`P+Q=R`$, use any negative optimizers for these prices. The anchored ties and unit losses hold in the original coordinates, since the translation part of the affine map cancels in differences. The entire label proof applies verbatim to the original $R$ and $Y$. Thus (1) also holds there, without any inference from the number of faces after projection. One can further enlarge $M$ after seeing $Q$ so that every negative optimizer lies in its single primary face. This last refinement has no uniform bound on price precision.

The test differs from counting optimizing points. For example in (2) add the sum of segments from zero to $`2e_{jn}+e_n`$ over $`j\in[m]`$, with $`e_{jn}`$ the pair coordinate unit and $`e_n`$ the last single. Their payoffs are $`2\mathbf1_{j\in A}-1`$. There are $`2^m`$ distinct required optimizers. Use the product of a vertex simplex for the target and the segment cube for the lift. At a disjoint cell the simplex constraint on the column weight has positive multiplier equal to the column loss, and never has positive multiplier at a singleton cross, with the usual simplex certificates. Thus the local labels need no other indices despite all the different optimizers. The positive simplex is expensive.

## A cheap control where the local count is large

For $`s\ge2`$ take a unit segment on coordinate zero and a unit cube on coordinates $`1,\ldots,s`$ as the summand. Their sum is the full unit cube. Each bit can equally be the choice of one edge of its own bipartite four-cycle perfect matching. In the positive lift write $`r=(r_0,\ldots,r_s)`$ and use

```math
 0\le u,\qquad u\le r_j\le1\quad(0\le j\le s),\qquad
 u\ge\sum_{j=0}^s r_j-s .
```

These $`2s+4`$ inequalities project onto the cube because the last lower bound never exceeds the minimum coordinate there. The negative cube costs $`2s`$ inequalities. For $i$ the inequality $`u\ge0`$, the maximal forced faces are precisely the $`s+1`$ zero-coordinate facets. The lift itself is integral. Indeed it is the convex hull of the apex $`(\mathbf1,1)`$ and the base with $`u=0`$, $`0\le r\le1`$, $`\sum r_j\le s`$. For $`u<1`$ use $`(r-u\mathbf1)/(1-u)`$ in the base. Its vertices are binary by moving two fractional coordinates in opposite directions, or moving the sole fractional one when the sum is slack.

Use the zero anchor and the other endpoint of the segment as column. The first price has coefficient $`-1`$ on coordinate zero and $`+1`$ elsewhere. Its unique negative optimizer has every cube bit one. At the translated column all coordinates are one and $`u=1`$. The support slack is one. A certificate uses $`u\ge0`$, $`u\le r_0`$ and the upper bounds on the remaining coordinates. In fact **any** certificate uses $i$ with weight one. At the translated anchor the only tight constraints involving $`u,r_0`$ are $`u\ge0`$, $`u\le r_0`$ and the sum lower bound. Moving $u$ and $`r_0`$ together leaves both latter slacks fixed, so comparison on this feasible segment forces weight one. Every other active constraint stays tight at its end.

For competitor $`j\ge1`$ take coefficient zero on coordinate zero, $`-1`$ on $j$ and $`+1`$ elsewhere. Both segment endpoints tie. Its unique negative optimizer changes just coordinate $j$. A certificate uses $i$, $`u\le r_j`$ and the rewarded upper bounds. Any two competitor anchors lie in no face missing the first anchor, since every coordinate they fix in common is fixed there too. Exactly $s$ separating faces are needed, also on the negative cube. Deleting the auxiliary variable and taking the usual cube bounds costs $`2s+2`$ positive inequalities and removes this behavior. This control tests the local inference, without claiming to realize the whole matrix (2).

**Boundary.** Large numbers of faces forced by one physical inequality can coexist with cheap descriptions. To improve a general bound one must control the simultaneous incidence tests in (2) for every redesign, or charge the cost of a redesign that reduces these numbers. A count on an individual supplied lift cannot do this. No scalar circuit, bit-time, class separation or priority claim follows.

## Verification boundary

[Incidence.lean](Incidence.lean) checks the pin polynomial, exclusion of cross pairs, the sum over per-index menus given the valid-set bound and label properties, and the binomial menu estimate. It uses Lean 4.19.0 with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The declarations use `propext` and `Quot.sound`, plus `Classical.choice` for the two counting lemmas. The polyhedral steps, valid-set input and asymptotics are outside these declarations. [incidence.py](incidence.py) checks 43,688 pin evaluations, 3,279 disjoint and 7,108 singleton cells, the segment payoffs, and 40,952 cube certificates. These finite tests are author checks.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/integral-pieces
python3 -B "$d/incidence.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/Incidence.lean")
```
