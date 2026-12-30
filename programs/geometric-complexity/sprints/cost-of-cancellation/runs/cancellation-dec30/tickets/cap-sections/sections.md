# What a unit change of the final coordinate transports

**Candidate for faces and signed circuits.** The projected sections have linearly moving vertices. On a positive tie they add the entire winning face per unit. At zero a convex hull can be necessary. The [independent triangular review](../check-triangular/review.md) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a` covers the two capped lifts. The fixed sections, the distinction at zero and the restrictions on walks below are separate deductions.

## Fixed sections and signs

Use the reviewed real model with a polytope $`0\in P\subseteq\mathbb R^D`$. At a price $u$ let $`h_P(u)`$ denote its support and $`F_P(u)`$ the whole exposed face. A common map has columns $`v_i`$. Write $`S_s`$ for the image under this map of

```math
 t_k=s,\qquad
 0\le t_i\le b_i+\sum_{j\gt i}a_{ij}t_j\quad (i\lt k),\qquad 0\le s\le 2.
```

The interval for $s$ indexes **separate** systems. Every earlier width is at least one throughout its feasible suffix by the cap-two hypothesis. Each system has $`2(k-1)`$ inequalities and one free equation. The capped lifts allow $`0\le t_k\le c`$ instead, with $`c=1,2`$ and $2k$ inequalities. Assume their projected supports differ by $`h_P`$, larger cap minus smaller. Set

```math
 z_j(u)=u\cdot v_j+\sum_{i\lt j} a_{ij}r_i(u),\qquad
 r_i(u)=\max(0,z_i(u)),\qquad z=z_k.
```

Eliminate in increasing order as in the review. For a fixed suffix the contribution of the current variable to the maximum is its width times $`r_i`$. Thus

```math
 h_s:=h_{S_s}=A+s z,\qquad
 A=\sum_{i\lt k}b_i r_i,\qquad h_P=\max(0,z).                 \qquad (1)
```

Only the capped optimization takes the last positive part. A representation obtained from a signed scalar graph by the review's extra output row has $`z=h_P`$ everywhere. A general admissible pair need not have this property.

**Exactly which cones are shared?** In a fixed section every maximizing lift chooses fraction zero or one of its width at a strict negative or positive comparison respectively, and any fraction at a tie, for each $`i\lt k`$. These choices exhaust the maximizers by elimination. They are simultaneously realizable by back substitution. Two prices expose the same projected face if and only if the first $`k-1`$ signs, including zeros, agree. Indeed equality of image faces gives equality of the full maximizing preimages. The admissible fractions in each coordinate then agree, because widths are strictly positive. Conversely the same signs give exactly the same choices. Inclusion corresponds to freeing some strict choices. This describes one fan independent of $s$, with each relatively open cone specified by the sign record. It also permits linear combinations of columns to vanish and individual comparisons to tie throughout an open set.

On each full-dimensional closed cone $C$ the section exposes a single vertex in its interior, written $`x_s(C)`$. There $z$ is linear with gradient $`d_C`$. Comparing linear forms gives

```math
 x_s(C)=x_0(C)+s d_C,\qquad
 d_C=x_2(C)-x_1(C)=x_1(C)-x_0(C).                            \qquad (2)
```

For $`u\in C`$ this vertex still wins. All vertices of $`F_s(u)=F_{S_s}(u)`$ occur this way, by perturbing $u$ toward a price exposing the desired vertex. For fixed $u$ and any second price $w$, the support of that face at $w$ is the right derivative of $`h_s`$ at $u$ in direction $w$ by finiteness of the vertex set. Hence the two successive signed differences of these **face supports** agree, including when $w$ leaves a tie. In particular $`F_0(u)+F_2(u)=2F_1(u)`$. These conclusions specify affine dependence even without reference to $P$. Equal fans alone allow three homothetic segments of lengths $`1,2,4`$.

## When the target determines the difference

For $`s\gt0`$ equation (1) gives $`S_0+sP=\mathrm{conv}(S_0\cup S_s)`$ by taking supports. Exposing this identity yields the complete rule

```math
 F_0(u)+s F_P(u)=
 \begin{cases}
 F_s(u) & z(u)\gt0,\\[0pt]
 \mathrm{conv}(F_0(u)\cup F_s(u)) & z(u)=0,\\[0pt]
 F_0(u) & z(u)\lt0 .
 \end{cases}                                                  \qquad (3)
```

An exposed sum uses every pair of maximizers, while an exposed convex hull uses only the sets attaining the larger support, or both on equality. In the last case $`F_P(u)=\{0\}`$. In the middle case the difference per unit of face supports in direction $w$ is the signed derivative of $z$ and only its positive part equals $`h_{F_P(u)}(w)`$. In particular unmodified transport for the whole face holds there exactly when $`F_0(u)\subseteq F_1(u)`$, equivalently the derivative is nonnegative in every direction. This is automatic if $`z=h_P`$ globally.

If the interior of $C$ meets $`h_P\gt0`$, then $`d_C`$ is an actual vertex of $P$, since $`h_P`$ agrees with that linear form on an open set. It wins wherever $`u\in C`$ and $`z(u)\ge0`$. At a positive price $u$ the distinct $`d_C`$ for $`C\ni u`$ are precisely the vertices of $`F_P(u)`$. Indeed they all win there, and one can approach $u$ inside the open region of any such vertex avoiding all section walls. If $`z(u)=0`$, take zero together with the velocities from incident chambers having positive points arbitrarily close to $u$, and then take their convex hull. This gives $`F_P(u)`$ by the same perturbation for each nonzero winning vertex, which strictly beats zero after perturbation. A chamber wholly in $`h_P=0`$ gives only $`u\cdot d_C\le0`$ on that chamber from the output equation.

## First test at an edge

Let $u$ be in the relative interior of a common wall. The two neighboring cones $`C^-,C^+`$ give both endpoints of the exposed section edge. Orient it from minus to plus and call its vector $`e_s`$. All three vectors are positive multiples of one another because the wall and its sides are fixed. Thus

```math
 e_s=(1+s\lambda)e_0,\qquad
 e_2-e_1=e_1-e_0=d_{C^+}-d_{C^-}=\lambda e_0,\qquad
 \lambda\gt-1/2.                                             \qquad (4)
```

At $`h_P(u)\gt0`$ the increment is the oriented target edge, or zero if the winner stays put. In fact (3) makes the target face a segment parallel to $`e_0`$ or a point, with $`\lambda\ge0`$. In the segment case the **same** two target endpoints work throughout the positive part of that relatively open wall. The closed wall retains each endpoint as a winner at its positive boundary, even where more vertices tie. A single target edge may be witnessed on many walls, with different initial lengths.

Three tests isolate the limits.

* **Independent optimizers.** In dimension two set $`t_2=s`$, $`0\le t_1\le 1+2s`$ and $`\pi(t)=(t_1-s,s)`$. At $`u=(0,1)`$ the exposed faces are the intervals $`[-s,1+s]\times\{s\}`$. Here $`z(x,y)=y+|x|`$ and $`P=\mathrm{conv}\{0,(-1,1),(1,1)\}`$. The two endpoint increments give exactly the winning edge endpoints. Subtracting the old left endpoint from the new right endpoint gives $`(2,1)\notin P`$.
* **Even one fixed tied word.** In the [reviewed example](../check-triangular/review.md#a-projection-that-changes-coincident-points) take $`u=(-1,0)`$ and fix the last variable. The first three choices `000` and `011` give $`(-s,-s)`$ and $`(-s,s-2)`$. Both maximize for every $s$, coincide only at one, and have velocities $`(-1,-1)`$ and $`(-1,1)`$. Neither is the unique target winner $`(-1,0)`$. The exposed section edge runs from $`(-s,-3)`$ to $`(-s,1)`$, both endpoints moving by the correct winner.
* **A wall at zero.** For $`\alpha\ge0`$ take $`0\le t_1\le b+(1-\alpha)s`$, $`b\ge1+2\max(0,\alpha-1)`$ and image $`t_1+\alpha s`$. Then $`z(x)=\alpha x+(1-\alpha)\max(0,x)`$. Every choice gives $`P=[0,1]`$ but the section $`[\alpha s,b+s]`$ has signed length increment $`1-\alpha`$ at the tie $`x=0`$. This can vanish or be arbitrarily negative. The lower bound in (4) is approached with minimal $b$ and growing $`\alpha`$.

## What has to be priced

For a finite acyclic signed affine and binary maximum circuit on all real prices, the [review](../check-triangular/review.md#dimension--confirmed) gives the model above with $`k=G+1`$ from $G$ physical maxima, including arbitrary fan-out. A fixed finite absolute error on all real prices permits passage to the homogeneous limit by dividing along rays. Every conclusion for an approximate graph concerns that limit. Conversely a pair gives an exact graph with at most $k$ maxima. The first $`k-1`$ rows evaluate the section difference without the final clamp. The equalities throughout this note use one graph for every price and section and incur no separate gate per cap, tied vertex, incidence or edge. No encoding or uniformity guarantee for arbitrary real data is used.

The support calculus and signed edge weights are baseline facts. See [Brandenburg, Grillo and Hertrich, Theorem 3.9 and Lemma 3.10](https://arxiv.org/pdf/2410.04907v2#page=11) and [their journal version](https://doi.org/10.1007/s00454-026-00875-1). The key input here is the one moving coordinate and the survival of the same comparisons in every section. [Black et al., Proposition 10.2 and (35)](https://hexagonmath.org/pdf/2612.00451v1#page=23) already use a common map and two right sides for a rational bias-free network. The strict widths and the cost comparison used here come from the pinned local review. A gate lower bound would need a restriction on how often a single comparison can implement (4) on different walls.
