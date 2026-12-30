# Finite lower bound for complete mixed faces

**Confirmed.** For all integers $`p\ge1`$ and $`m\ge128`$ define

```math
 N=m^2+2pm+2m+p(p+1)/2,\qquad a=N-p(m+1)+1,\qquad
 T=\frac{(\ln 2)(m/2-1)}{2\sqrt{2^{1/(2m)}-1}} .
```

Every real lift of one admissible outer polytope satisfies

```math
 b\ge\max\{a+pT,\mathrm e pT\},\qquad T\gt m^{3/2}/5 .
```

In particular, at $`p=m`$ this forces $`\Omega(D^{5/4})`$. The check below also gives a stronger finite estimate. Define

```math
 \rho=\frac{\ln 2}{m},\qquad H=2\exp((\rho-1)/2),\qquad
 U=\frac{(m-1)\ln 2}{H\sqrt{\rho}} .
```

Then $`U\gt\sqrt2\,T`$, and for every $`0\le w\le1`$,

```math
 b\left(\frac{p+w}{p+1}\right)^{p+1}\ge wa+pU . \qquad (1)
```

I pinned the complete `mf-intersect` publication at `4e552f9a5d5b21cef1b8d9a4a370cd471b6cae7a` under `faces`. This verdict covers the finite inequality and balanced consequence in [sampling.md, (1)](https://github.com/amcnamara/research-complexity/blob/4e552f9a5d5b21cef1b8d9a4a370cd471b6cae7a/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-intersect/sampling.md). It excludes the separate rank saturation and common recovery questions.

**Exposure and test.** I had reviewed the earlier two-bank bound, stability, available slots and retained inequalities in this session. I knew the earlier geometry, support and survival arguments and had seen the brief and related search, assignment and commit excerpts. I froze that exposure and my tests before reading this proof. I tried to lose dimension through unbounded fibers, charge the same row twice and concentrate all the support on one label. The independent derivation uses cyclic shifts to count products, adds rows to a required set, and combines the two charges in one average.

## What remains available

Let $P$ be the convex hull of the binary displays with selector and bank lengths $`p,m,m`$. Keep only singles, distinct selector products, both sets of selector-bank products and the mixed products $`X_cY_d`$. One polytope $`K\supseteq P`$ must have exactly the same entire minimizing face for every test. Tests choose at each label a side $`B_j`$ and a binary word $`q_j`$ and minimize the affine reading

```math
 L=1-\sum_j s_j+2\sum_{j\lt l}s_js_l+
 \sum_{j,c}\left(q_{jc}s_j+(1-2q_{jc})s_j(B_j)_c\right).
```

On atoms the first three terms equal $`(\sum_j s_j-1)^2`$. The remaining terms count mismatches at selected labels. The binary winners thus have exactly one selector and match the chosen word on its side. Their convex hull is the minimizing face. Count $b$ inequalities of an arbitrary lift with affine output and free equations.

Choose one preimage for each one-selector atom before testing. Denote its nonnegative slacks by $`z_i(j,x,y)`$. Fix a test and let $I$ be the rows vanishing at every chosen winning preimage. Use the [previous two-sided direction argument](https://github.com/amcnamara/research-complexity/blob/e88d46b42c17f94dfaf95b866ca3c144477e4e36/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-banks/review.md#one-simultaneous-reading-for-all-pairs) at their average. The tight rows there are exactly $I$. Within the solution space of the equations, any direction annihilating their linear parts permits sufficiently small moves of both signs, since every other inequality has strict slack. Both moves remain optimal by linearity and minimality. Every affine output reading vanishing on the face therefore pulls back to a linear combination of these slacks. Indeed its linear part annihilates the common kernel, and the constants agree at the average. This covers recession directions and uses only one choice of preimages.

The constant and all displayed monomials are independent by evaluations at zero, unit words and pairs, giving output dimension $N$. At each label its winners form an affine image of the opposite cube. In homogeneous coordinates the span of the union has dimension exactly $`p(m+1)`$. The selector coordinates separate the $p$ origins and the selector times free-bit coordinates distinguish all $`pm`$ differences. Thus the space of vanishing affine readings has dimension $a$, including $`a=m^2+3m+1`$ when $`p=1`$. Pullback is injective because the image contains $P$. Hence $`|I|\ge a`$.

For each mixed coordinate take the vanishing reading

```math
 X_cY_d-\sum_{j:B_j=X}q_{jc}s_jY_d-\sum_{j:B_j=Y}q_{jd}s_jX_c .
```

Collecting the coefficients gives matrices $`v_i`$ fixed for this test. At every atom of label $j$ the sum $`\sum_{i\in I}z_i(j,x,y)v_i`$ equals $`(x-q_j)y^\top`$ or $`x(y-q_j)^\top`$. Flipping the signs of the appropriate rows or columns and complementing the corresponding input bits reduces the uniform output law to $`xy^\top`$ for two independent uniform binary words. Membership in any fixed subspace is transported by the same invertible sign changes.

## Counting products in a subspace

For a real matrix subspace $V$ of dimension $r$, the following bound is exact when $V$ consists of all matrices supported on a prescribed set of whole rows.

```math
 \#\{(x,y):xy^\top\in V\}\le 2^m+(2^m-1)2^{r/m}. \qquad (2)
```

For each left word $x$, the right vectors allowed by $V$ form a subspace. A subspace of dimension $d$ contains at most $`2^d`$ binary words by projection onto pivot coordinates. Greedily choose a basis of left words maximizing the right slice dimension at each step among binary words outside the preceding span. Number it from zero. The resulting dimensions $`d_i`$ are nonincreasing and sum to at most $r$. Indeed the product spaces with these basis words as left factors add directly, as seen by applying the dual basis.

Count the zero left word separately. Group the others by the first basis prefix containing them in its span. The group at step $i$ has slice dimensions at most $`d_i`$, and the cumulative number through that step is at most $`2^{i+1}-1`$. Summation by parts against the decreasing weights $`2^{d_i}`$ bounds the nonzero contribution by $`\sum_{i=0}^{m-1}2^{i+d_i}`$. Only the cumulative bounds are needed.

For levels $`0\le t\lt m`$, set $`k_t=\#\{i:d_i\gt t\}`$. The map $`i\mapsto i-k_t+m[i\lt k_t]`$ is a cyclic permutation. Its average over levels at fixed $i$ is $`i+d_i-\bar d`$, where $`\bar d=\sum_i d_i/m`$. By convexity of the exponential,

```math
 \sum_i 2^{i+d_i-\bar d}
 \le \frac1m \sum_t \sum_i 2^{i-k_t+m[i\lt k_t]}
 = 2^m-1 .
```

This proves (2). For the equality example with $k$ allowed rows, any nonzero right word requires all left bits outside those rows to vanish. The zero right word allows every left word, giving equality with $`r=km`$.

## Force the required rows into a random set

Fix the test and one label. Let $W$ be a uniform word pair, $`S(W)\subseteq I`$ the rows positive at that atom among the available rows and $`c_i=\Pr(i\in S(W))`$. If $`S(W)\subseteq R`$, the reading lies in the span of the matrices indexed by $R$. Thus (2), divided by $`2^{2m}`$, gives for every fixed $`R\subseteq I`$

```math
 \Pr(S(W)\subseteq R)\le e^{-G+\rho|R|},\qquad G=(m-1)\ln 2 .
```

For this label drop the indices of zero use probability, which occur on no word pair. Draw a reference subset with product law $Q$ and membership probabilities $`\pi_i`$, positive whenever $`c_i\gt0`$. Given $W$, enlarge the draw by adjoining all of $`S(W)`$. Write $`P_W`$ for the enlarged law and $`C(W)=\sum_{i\in S(W)}\ln(1/\pi_i)`$. Independence in the reference draw gives a pointwise identity

```math
 P_W(R)e^{-C(W)}=Q(R)[S(W)\subseteq R] .
```

Under uniform $W$ and conditional $`R\sim P_W`$, the expectation of $`\exp(G-\rho|R|-C(W))`$ is at most one. This follows by summing the identity against $`e^{G-\rho|R|}`$ and using the fixed-subset bound. Since $`1+z\le e^z`$,

```math
 G\le\mathbb E[C(W)+\rho |R|]
 =\sum_i\left(c_i\ln(1/\pi_i)+\rho(c_i+(1-c_i)\pi_i)\right).
```

Take $`\pi_i=\min(1,c_i/\rho)`$. For $`c_i\ge\rho`$ the summand is $`\rho\le H\sqrt{\rho c_i}`$ since $`H\gt1`$. Otherwise put $`t=\sqrt{c_i/\rho}`$. Dividing by $`\sqrt{\rho c_i}`$, the summand is at most

```math
 t(1+\rho-2\ln t)\le 2\exp((\rho-1)/2)=H ,
```

by the same exponential inequality at $`(\rho-1)/2-\ln t`$. Thus $`\sum_{i\in I}\sqrt{c_i}\ge U`$. Moreover

```math
 \frac{U}{T}
 =\frac{m-1}{m/2-1}\exp((1-\rho)/2)
   \sqrt{\frac{e^{\rho/2}-1}{\rho}}
 \gt\sqrt2 .
```

This calculation charges actual uses. It permits arbitrary dependence among the required rows.

## One average for both bounds

For **all** lift rows let $`h_{ij}`$ be the probability that row $i$ is positive somewhere among the winning preimages for a fresh uniform side and word at label $j$. If the two projections of its positive support at that label have measures $`\alpha,\beta`$, then $`h_{ij}=(\alpha+\beta)/2`$. On the label just analyzed, $`c_i\le\alpha\beta\le h_{ij}^2`$. Rows dropped locally contribute zero at that label. The fixed section makes the hit probabilities independent of the test used to obtain the matrices.

Set $`s_i=\sum_j h_{ij}`$. For every test, simultaneously $`\sum_{i\in I}s_i\ge pU`$ and $`|I|\ge a`$. Now choose the test uniformly. A row survives precisely when it is missed at every label. Therefore

```math
 wa+pU\le\mathbb E\sum_{i\in I}(w+s_i)
 =\sum_i(w+s_i)\prod_j(1-h_{ij}).
```

For each row take the arithmetic-geometric mean inequality on its $`p+1`$ nonnegative factors, whose sum is $`p+w`$. This proves (1) without independence between rows. A single sure hit wipes out the contribution. Equal probabilities $`h_{ij}=(1-w)/(p+1)`$ attain the per-row maximum. This equality statement concerns one row only.

Take $`w=1`$ to get $`b\ge a+pU`$ and $`w=0`$ to get $`b\ge (1+1/p)^{p+1}pU\gt \mathrm e pU`$. In particular the latter factor is four for one label. The argument accounts for both uses of the same surviving rows through the product in the expectation.

Convexity on the unit interval gives $`2^{1/(2m)}-1\le1/(2m)`$. Cauchy–Schwarz on $`[1,2]`$ gives $`\ln 2\ge2/3`$. Hence

```math
 \frac{T}{m^{3/2}}\ge\frac{\sqrt2}{3}\left(\frac12-\frac1m\right)
 \ge\frac{63\sqrt2}{384}\gt\frac15 .
```

For $`p=m`$, $`D=(p+2m)(p+2m+1)/2\le6m^2`$, giving $`b\gt \mathrm e D^{5/4}/(5\cdot6^{5/4})`$.

## Audit of the pinned route

I also checked the original proof directly. Perturbing the loss in both directions works by the finite vertex set of $K$. The pullbacks of those losses attain zero because the map is onto. Affine Farkas gives a slack combination with zero constant remainder by evaluation at a minimizer. The coefficients used can only come from rows in $I$. In the source's slice bound the zero word is allowed among the exceptional left words. The other exceptional words have independent slices of dimension exceeding $`\sqrt r`$ whenever their left factors are independent. This justifies the dimension bound and the tangent in its (3).

For a single label in the source's (4), set $`\lambda=2^{1/(2m)}-1`$ and use its empty common pool. The required sets are fixed before the independent sampling. With $`u_i=\sqrt{\lambda/c_i}`$ for positive frequencies, the probability of covering the required set is bounded below by $`\exp(-\sum_i c_i u_i)`$ by Jensen. Conditioning in the opposite order gives the upper bound

```math
 2^{1-m/2}\prod_i(1+\lambda e^{-u_i})
 \le 2^{1-m/2}\exp\left(\sum_i\sqrt{\lambda c_i}\right),
```

since $`e^{-u_i}\le1/u_i`$. Comparison gives precisely $T$. At any prefix, a completion's available set is a subset of the remaining rows. Changing the next label therefore deletes at least $T$ rows in expectation, with a choice achieving at least the mean. Deleted rows never return to a longer prefix, and the final available set is disjoint from all deletions. For the other bound $`s_i e^{-s_i}\le 1/\mathrm e`$ suffices. These steps validate the stated claim without using any claim about sampling across multiple labels or about saturation.

**Boundary.** If only minimum values were prescribed, directions preserving optimality could move the mixed readings. If one adds a polytope with a test-dependent optimizing translate, the slack functions of the translated atoms could change with the test. The fixed probabilities in the averaging argument would then need a new justification. The result supplies neither that justification nor an unrestricted circuit lower bound.

## Reproducibility

[Arithmetic of the slices](Slices.lean) proves `Sharp.slices` from a bounded diagram and its transpose. [Enlargement](Expand.lean) proves `Sharp.enlarge` from the capacity and change-of-measure identities, and `Sharp.rare` for the small frequencies. [Joint bound](Joint.lean) proves `Sharp.one_row` and `Sharp.joint` for independent uniform label draws from their miss counts, with the same surviving set in both pointwise bounds. All five print only `propext`, `Classical.choice` and `Quot.sound`. Geometry, the greedy basis and its diagram, probability model identifications, substitution of constants and asymptotics are hand proofs.

[Exact replay](stress.py) checks all 17,576 bounded decreasing integer profiles through size eight. It also uses integer elimination on 126 subspaces in sizes two through four, with 26 equalities in (2). The 4,096 families of three supports on a two-by-two space with unequal product masses exercise the measure identity and the enlargement marginals. The 465 finite averages include duplicate rows and complementary events ensuring both charges are positive. Fifteen further parameter choices check the per-row equality case. These are finite tests. I separately replayed the pinned [author checks](https://github.com/amcnamara/research-complexity/blob/4e552f9a5d5b21cef1b8d9a4a370cd471b6cae7a/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-intersect/verification.md). `Sample.lean` passed with the same three axioms and `replay.py` reproduced the counts there.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-sharp
python3 -B "$d/stress.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Slices Expand Joint
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```

## Prior work and limits of the search

The [original two-bank estimate](https://github.com/amcnamara/research-complexity/blob/8e7b3be30e7f21f022d82383f89a891b633d44c5/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) includes a square root of a logarithm of the width in its denominator. The pinned proof removes this loss. [Braun, Fiorini, Pokutta and Steurer, Theorem 1, v3](https://arxiv.org/pdf/1204.0957v3#page=7) concern nonnegative rank for nested polyhedra. Here matching an entire face supplies vanishing signed readings. [Natarajan Ramamoorthy and Rashtchian, Lemma 14, ITCS 2020](https://drops.dagstuhl.de/storage/00lipics/lipics-vol151-itcs2020/LIPIcs.ITCS.2020.35/LIPIcs.ITCS.2020.35.pdf#page=16) ([preprint](https://arxiv.org/pdf/1910.11921v1#page=18)) sample cells for binary vector-matrix-vector queries. [Query-with-Sketch, Theorem 1.1, v1](https://arxiv.org/pdf/2609.18024v1#page=2) assumes high answer min-entropy after small partial input assignments to bound probes in a systematic data structure. Our real row count uses neither systematic storage nor a probe budget.

**Related count from product codes.** After deriving (2) I found an alternative source of the decreasing diagram. [Schaathun, The Weight Hierarchy of Product Codes, Theorem 1 and Definition 2, November 2000](https://doi.org/10.1109/18.887876) ([article text](https://www.researchgate.net/publication/220638923_On_the_Weight_Hierarchy_of_Product_Codes)) bounds the support of a subcode of a product code. Here is my deduction. For nonzero binary word pairs whose products belong to $V$, the rank of those integer columns over the binary field is at most $r$, by vanishing minors. Consequently at least $`m^2-r`$ independent binary bilinear forms vanish on them. Evaluating these forms on nonzero pairs gives a subcode of the tensor square of the binary simplex code. Its single-factor generalized weights are $`2^m-2^{m-i}`$ by counting common zeros of $i$ independent forms.

For a subcode of dimension $`m^2-r`$, the theorem gives support at least the minimum of

```math
 \sum_{i=1}^m 2^{m-i}(2^m-2^{m-t_i})
 \quad\text{over}\quad
 m\ge t_1\ge\cdots\ge t_m\ge0,\qquad \sum_i t_i=m^2-r ,
```

with integer indices padded by zeros. Subtract this from $`2^{2m}`$ to bound all qualifying pairs including the zero factors. Setting $`d_j=m-t_{m-j}`$ recovers the expression $`2^m+\sum_{j=0}^{m-1}2^{j+d_j}`$ for a decreasing diagram of area $r$. Thus the diagram bound has an existing coding-theoretic route. The direct real proof above is independent of that theorem.

**Priority open.** I searched program and local history for weighted sampling and binary rank-one queries, semantic paper metadata for tensor rigidity and product codes, and external sources for the primary statements. I checked references and citing records for the sampling and query-with-sketch papers under preprint and publication identifiers, the pair theorem under both identifiers earlier this session, and product-code records including the IEEE DOI. Local coverage included arXiv metadata through 29 December 2026, S2AG CS of 10 November 2026 with citing years from 2020, July 2026 Crossref-to-arXiv links and selected updates. The local ITCS DOI search missed the proceedings paper. Some reference lists were empty. The separate product-code generalizations and all version changes were not reconciled. No priority claim follows for the constants or the complete result.
