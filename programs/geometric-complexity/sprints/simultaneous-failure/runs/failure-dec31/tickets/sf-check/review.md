# Independent review of the two slack blocks and the shared shift

**All four starting claims are confirmed in scope. The unrestricted cubic lower bound remains open.** This review concerns `sf-matrix` under `slack` at [the supplied revision](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md) `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a`. The default pin covered exactly `proof.md`. I verified the file list and the SHA-256 of its `git show` bytes against the pin. There was no parent result record at that revision. The verdict covers the assigned statements only.

I knew the general slack factorization, LP duality and disjointness methods. I had no previous exposure to this assignment or its evidence. Before reading the brief, program records or proofs, I froze tests for concentration within and across row sizes, the two empty indices, kernel freedom, the full product of column lists and degenerate lifts.

## 1. Fixed-body comparison confirmed

Let $C$ be the hull of the binary singles and distinct unordered pair products $`p(x)`$ in dimension $`D=n(n+1)/2`$. Fix a nonempty finite list $`q_j`$ with hull $Q$. Use real lifts with free equations, affine outputs and possibly unbounded fibers, counting inequalities in each whole lift. Set $`R=C+Q`$ and take a finite price set $W$ including outward normals for all relative facets of $Q$, $R$ and $C$. With $`h_X`$ denoting support and the dot products evaluated rowwise, the blocks are

```math
S_j(w)=h_Q(w)-w\cdot q_j,\qquad
H(y)(w)=h_C(w)-w\cdot y,\qquad
T_{xj}=S_j+H(p(x)).
```

Write $`a=\mathrm{xc}(Q)`$, $`b=\mathrm{xc}(R)`$ and $`r_*=\mathrm{rank}_+([S\mid T])`$. I checked [the comparison](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md#1-fixed-bodies-and-arbitrary-extra-prices) by comparing each block to the facet-by-vertex matrix in the body's own affine span.

Every vertex occurs on its generating list. For $R$, this uses **all** sums $`p(x)+q_j`$ and the support identity $`h_R=h_C+h_Q`$. Selecting relative facets and vertices gives the ordinary slack matrix up to positive row scales. In the other direction, each additional column is a convex combination of the vertex columns. For each extra price choose a maximizer. Restricted to the direction space of the affine hull, that price belongs to the cone of active facet normals. Pairing with the maximizer minus each list point expresses the whole new row as one nonnegative combination of the facet rows. This includes ties and zero rows.

Thus the block ranks equal the individual costs by the factorization theorem for positive dimension. The count also agrees directly with the pinned LP calculation. Each feasible column has one preimage across all prices. A maximizing output has a preimage, so strong duality leaves no constant slack. Every recession ray maps to zero since the output is bounded, and its inequality changes pair to zero with the optimal multipliers. The free equations contribute no slack. Conversely the affine hull is essential to the facet test, and the parent imposes it. The nonnegative rank of a concatenation is bounded below by both block ranks and above by their sum, by restriction and subadditivity on the two zero-extended blocks. Hence

```math
\max(a,b)\le r_*\le a+b\le 2r_* .
```

**Degeneracies.** For a point, the first block has rank and cost zero, and $`r_*=b`$. For a segment in a proper affine subspace, the endpoint columns and two opposite facet rows have positive off-diagonal entries and zero diagonal after ordering. Prices constant on the line contribute zero. Repeated endpoints and interior points preserve this rank of two. These checks allow independent factor lists for the two blocks.

For the parent's additional price test, $R$ has full dimension. Fix a maximizing decomposition $`c+q`$ at the extra price. Every facet of $R$ tight there has a normal separately maximized by $c$ and $q$ on their respective bodies. Thus one active-normal expansion works simultaneously for both blocks, even at ties. This fact concerns the rows of the matrix. It imposes no uniqueness on their factor vectors.

## 2. Sufficient extraction confirmed

In [the panel implication](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md#2-a-sufficient-panel-for-the-lower-bound), $r$ is now the width of **any** specified factorization with left factor $U$. Use the nonempty data subsets $A$ with price $`w_A`$ scoring $`-(z-\sum_{i\in A}x_i)^2`$ for a separate selector $z$. These prices differ on their data singleton coefficients. The law $`\pi`$ gives them uniform mass and vanishes elsewhere. The columns $`c_B`$ use selector one and data support $B$ of size at most $k$, with other bits zero. Include the separate origin $`c_\star`$ in every constraint and sum over column labels.

Write $`H_B=H(c_B)`$. The common signed $d$ and nonnegative $`z_B`$ obey $`U(z_B-d)=H_B`$ on all rows, minimizing $`\pi^\top Ud`$ with value $E$. Write $`Us_j=S_j`$ and $`Ut_{xj}=T_{xj}`$ for the given nonnegative factors. For one fixed $j$, the differences $`t_{xj}-s_j`$ represent every $`H_B`$, so the common shift constraints are feasible. The zero word attains support zero for each negative square. The origin column therefore forces $`e_A=(Ud)(w_A)=(Uz_\star)(w_A)\ge0`$. The selector-one empty column instead has slack one at every panel row. Only the panel needs the sign bound. The objective is bounded below, and the finite LP attains its minimum. If $Q$ is a point the feasible shift from $`s_j`$ has cost zero.

The auxiliary projection in the parent contains each designated point. Its recession directions satisfy all the homogeneous facet inequalities of $C$, which has full dimension by the zero, singleton and two-element words. Boundedness of $C$ forces those directions to vanish. The following rank check uses the entries of $`Uz_B`$ directly.

### Testing concentrated shifts

Fix $`m=4k`$, $`k=\lceil24\log_2 D\rceil`$ and $`N=2^m-1`$. The labels fit with the separate selector for all sufficiently large $n$. At row size $s$ and column size $`1\le t\le k`$, the disjoint and single-hit degrees of every row are respectively $`\binom{m-s}{t}`$ and $`s\binom{m-s}{t-1}`$. Whenever both are positive, uniform pairs of each kind have the same row marginal, even after restricting the rows within that layer. Across sizes the degrees change. A global average over pairs could give the wrong weights.

Instead take one minimizing shift and count rows. The family $`G=\{A\ne\varnothing:e_A\le1\}`$ satisfies

```math
|G|\ \ge\ \sum_{A\ne\varnothing}(1-e_A)
= N(1-E)\ \ge\ N/D .
```

One size layer has at least $`N/(mD)`$ of these rows. A family $F$ on the data labels missing a full trace on every $k$-set satisfies

```math
2^{3k+1}|F|
\le \sum_{L\ \text{shattered by }F}2^{m-|L|}
\le 3^m .
```

Indeed the number of shattered sets is at least $`|F|`$ by the shattering lemma, and each has size at most $`k-1`$ by downward closure. The last sum over all sets counts three choices per label. Even the single layer is too large for this estimate, since $`D^{24}\le 2^k`$ gives

```math
\frac{mD\,3^{4k}}{N\,2^{3k+1}}
\le 4k\left(\frac{81\cdot 2^{1/24}}{128}\right)^k
\longrightarrow 0 .
```

This addresses concentration without assuming any particular layer has small mean. For the requested conclusion only the full family is needed. [Trace.lean](Trace.lean) checks that case with the exact integer comparison, including the subtraction of the empty input row.

### Checking the one extra term

Let $K$ be the shattered $k$-set. For each $`L\subseteq K`$, including the empty trace, use one **nonempty** good row $`A_L`$ with $`A_L\cap K=L`$. Use every selector-one column $`B\subseteq K`$. The same $`z_B`$ works across all of these rows. The table

```math
(Uz_B)(w_{A_L})+1-e_{A_L}
=(1-|L\cap B|)^2+1
```

has nonnegative rank at most $`r+1`$ because the adjustment is one nonnegative row function times the constant column function. Its levels are two and one at zero and one hit, with all other entries nonnegative. The parent instead uses the extra term alone on the empty trace, which gives the same required levels. Both sides have the full set of subset indices.

[Braun and Pokutta, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) at $`\rho=2`$ gives $`r+1\ge 2^{k/16}\ge D^{3/2}`$. The last exponent is $`24/16`$ with base-two logarithms. This proves the stated implication from $`E\le1-1/D`$.

## 3. Exact signed dual confirmed

I checked [the dual](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md#3-exact-dual) by eliminating $d$ before taking multipliers. Regard $e$ as a free vector on **all** of $W$ and write $`Uz_B-e=H_B`$. These equations already imply $`e\in\mathrm{im}\,U`$, since any one $`H_B`$ lies there. A single preimage of $e$ works in every equation. The cost is $`\pi^\top e`$.

Pairing the equations in the order $`Uz_B-e-H_B`$ with signed $`f_B`$ gives the free coefficient $`\pi-\sum_B f_B`$ and the nonnegative-variable coefficients $`U^\top f_B`$. Consequently ordinary finite LP duality gives the attained maximum

```math
E=\max\left\{-\sum_B f_B^\top H_B:
\sum_B f_B=\pi,\quad U^\top f_B\ge0\ \text{for each }B\right\}.
```

**Kernel test.** If $`U^\top g=0`$, then $g$ annihilates every $`S_j`$ and $`T_{xj}`$, and hence every $`H(p(x))`$. Taking the zero word gives $`g^\top h_C=0`$ even though $`h_C`$ may be nonzero off the panel. Subtracting the other words shows that $`\sum_w g(w)w`$ annihilates the spanning word images, so it vanishes. Pairing with any $`S_j`$ then gives $`g^\top h_Q=0`$. The parent's correction by $`g=\pi-\sum_B f_B`$ preserves the objective, the multiplier inequalities and the individual induced prices. This check allows dependent and duplicate generators.

## 4. Both support inequalities confirmed

For any exact-sum feasible tuple put $`p_B=\sum_w f_B(w)w`$, and denote its objective by $`v(f)`$. Choose $`x_B`$ and $`j_B`$ maximizing the two lists at $`p_B`$ independently, with any ties. The first equality in [the comparison](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md#4-both-support-inequalities) follows from $`\min_j f_B^\top S_j=f_B^\top h_Q-h_Q(p_B)`$. To check the two inequalities separately, expand their gaps using $`\sum_B f_B^\top h_C=\pi^\top h_C=0`$.

```math
\begin{aligned}
\pi^\top h_Q-\sum_B h_Q(p_B)-\sum_B h_C(p_B)
 &= \sum_B (U^\top f_B)^\top t_{x_B j_B}\ \ge 0,\\[0pt]
\sum_B h_C(p_B)-v(f)
 &= \sum_B \left(h_C(p_B)-p_B\cdot c_B\right)\ \ge 0 .
\end{aligned}
```

The first gap uses the presence of every translated column, including the particular pair of maximizers. The second uses membership of each designated point in $C$, including the origin. At **every** maximizing tuple $`v(f)=E`$. Neither sign argument requires coordinatewise positivity of $`f_B`$. [Support.lean](Support.lean) checks both comparisons for the finite tables.

## Boundary and verification

By (1), along a hypothetical sequence of cost $`a+b=o(D^{3/2})`$, the minimum joint width eventually satisfies $`r_*+1\lt D^{3/2}`$. For any factorization with $`r+1\lt D^{3/2}`$, every panel included in the same row set must have $`E\gt 1-1/D`$. This is a necessary condition. Different panels can use different signed tuples and reuse the same factors. The missing implication is a lower bound on the **distinct** factors required by simultaneous failure, valid across arbitrary choices of both lifts. The review supplies no unrestricted verdict.

**Formal coverage.** Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked the following theorems. Each `#print axioms` returned only `propext`, `Classical.choice` and `Quot.sound`.

* `PanelCheck.trace` starts from $`m=4k`$, $`k\gt0`$, $`D^{24}\le2^k`$, nonnegative shifts and the mean bound multiplied by $`DN`$. It proves that all traces occur on one $k$-set among nonempty good rows. The separate fixed-size stress test is by hand.
* `PanelCheck.support` takes the price evaluations on both lists, the translated block factorization, nonnegative right factors, signed dual constraints, zero weighted support for $C$, the objective identity and maximizing words. Its first comparison permits any list index $`j_B`$, so it applies at a maximizing one. The identification of the finite sums with support evaluations at $`p_B`$ is by linearity.

The lift argument, LP equivalence and attainment, kernel test, rank reduction and final application of the external bound are hand checks. Replay from the repository root with the adjacent mathlib build.

```sh
set -eu
p="$PWD/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-check"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in Trace Support
do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$p/$file.lean"
done
```

### External premises and attribution

* **Established.** I used the relative facet description, finite-dimensional LP duality with attainment, polyhedral projection and the shattering lemma. [Yannakakis, 1991, Theorem 3 and proof, p. 457](https://www.tcs.tifr.res.in/~prahladh/teaching/2011-12/comm/papers/Yannakakis1991.pdf#page=17) counts variables and constraints together in the stated asymptotic comparison. [Fiorini et al., v5, 13 March 2015, Theorem 3](https://arxiv.org/pdf/1111.0837v5#page=8) gives the exact inequality count in positive dimension. [Braun et al., v3, 16 May 2014, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) treats nested polyhedra. Here each block is a body's own support slack table, and every price is tight somewhere.
* **External-published.** The numerical input is [Braun and Pokutta, ECCC TR13-056, revision 5, 23 June 2016, Theorem 4.4, p. 14](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14), [journal record](https://doi.org/10.1007/s00453-016-0132-0). I checked the first bound in that revision, $`2^{k/(8\rho)}`$ for the full subset table with levels $`\rho,\rho-1`$ and arbitrary nonnegative remaining entries. The [previous grouped review](https://github.com/amcnamara/research-complexity/blob/b68593cc3391d01059190648b0045c729fdae37e/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md#1-the-common-points-suffice) checks the related one-group step. The current test must first obtain the common rows and columns from a single shift.
* **Priority open.** I compared program and cumulative records, semantic results and academic references and citations under slack factorization and shifted unique disjointness. The local samples include arXiv 316 with changes through 29 December 2026, S2AG CS of 10 November 2026 and July 2026 Crossref links. I checked arXiv `1111.0837` and `1204.0957` and the corresponding journal identifiers. The cumulative local shard reported stale data. The academic index did not resolve the 1991 DOI or the FOCS DOI `10.1109/FOCS.2013.79`, and older reference lists were incomplete. I used the primary texts linked above. I did not reconcile every edition or audit the external proofs.
