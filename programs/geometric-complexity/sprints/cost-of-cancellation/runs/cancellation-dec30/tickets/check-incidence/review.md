# Incidence at a prescribed correlation edge

**All three statements are confirmed.** The second holds with $A=4$. For the third, the proof uses both uniform bounds in the hypothesis. The central estimate below counts faces of one fixed dimension through the prescribed edge.

I reviewed the [witness bijection](../merged-fan/edge.md#from-a-list-to-adjacencies) and [inequality (4) and its implication](../merged-fan/incidence.md) of `merged-fan` at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa`. The default pin covers the complete local parent and its result. The verdict is confined to the three questions about the exact polytope sum and one lift. It excludes the graph, list and conflict-row claims.

Before reading the parent, I froze tests of parallel fibers, transverse ties, coinciding projections, boundary prices, extreme endpoint distances, and the rank count with dependent rows and lineality. I had already seen the program and sprint, reviewed the [ordered-prefix calculation](../check-four/review.md) and worked on ties under projection in `check-triangular`. The test here uses smaller faces of the prefix simplex and compares ranks directly on the price hyperplane.

## 1. Count the entire projected fiber once

For $`n\ge4`$ set $`D=n(n+1)/2`$ and let $C$ be the convex hull of binary words displayed by their singles and unordered pair products. Denote the displayed generators by $z$. Take any nonempty polytope $`Q\subset\mathbb R^D`$ and put $R=C+Q$. Write $`F_P(w)`$ for the full maximizing face of $P$. Fix any edge $`e=[u,v]`$ of $C$. Use $`H=(u-v)^\perp`$, orthogonal projection $T$ onto $H$ and the price sets

```math
 U=\{w:F_C(w)=e\},\qquad
 K=\{w\in H:g_z(w)=w\cdot(u-z)\ge0\ \text{for all }z\}.
```

Every binary word is exposed by a signed sum of its singles. Hence $U$ is the nonempty relatively open part of $K$ with strict gaps off the endpoints. Mixing any price in $K$ with one in $U$ shows $`K=\overline U`$.

For $`w\in U`$, maximization separates across summands and factors through $T$ on $Q$. Thus

```math
 F_R(w)=e+F_Q(w),\qquad
 F_Q(w)=Q\cap T^{-1}\big(F_{TQ}(w)\big).
```

If the projected face is a singleton $`\{q\}`$, the second summand is the whole fixed fiber, a point or a parallel segment. The sum is an edge $f$. Otherwise the sum has a direction independent of the edge direction and has dimension at least two. The fiber determines $f$ even when many prices give $q$, and $`Tf=\{Tu+q\}`$ recovers $q$. This proves the bijection between the distinct edges $`\mathcal E`$ exposed in $U$ and the vertices of $`TQ`$ winning uniquely somewhere in $U$. It includes the case of a one-point projection.

The closed cones $`N_R(f)=\{w:f\subseteq F_R(w)\}`$ for $`f\in\mathcal E`$ cover $K$ exactly. Indeed, choose $`q'\in Q`$ with $`e+q'\subseteq f`$. Optimality at both translated endpoints forces both endpoints to be optimal on $C$ since each summand deficit is nonnegative. This proves containment in $K$. In $U$, avoiding the finitely many proper equality hyperplanes for distinct vertices of $`TQ`$ gives a dense set of unique projected winners. The finite union of closed cones therefore covers $`\overline U`$.

For a test, take $`w_0\in U`$, $`0\ne h\in H\cap w_0^\perp`$ and $`Q=[0,v-u]+[-h,h]`$. The prices $`w_0\pm\epsilon h`$ for small positive $`\epsilon`$ expose different edges while $`w_0`$ exposes a parallelogram. There is no unique winner on $Q$ at any of these prices. This checks both the projection and the closure step.

## 2. The incidence inequality

Let $Z$ be any real polyhedron mapping affinely onto $R$ by $`\pi`$. Count its $b$ defining inequalities with repetitions. Equations and auxiliary variables are free, fibers may be unbounded, and the same lift is used at every price. There is no approximation or randomness. For $`X_f=Z\cap\pi^{-1}(f)`$, let $`a_f`$ count the rows tight throughout $`X_f`$ and $`c_f`$ their rank on $`L=\mathrm{dir}(\mathrm{aff}\,Z)`$. Put

```math
 S=\sum_{f\in\mathcal E}\binom{a_f}{c_f},\quad
 t=\lfloor n/2\rfloor,\quad m=n-t,\quad r=(t-1)(m-1).
```

I will prove the finite bound

```math
 (m!)^{t-1}\ \le\ S\binom{b}{r}. \qquad (1)
```

### Pull the lift back to the price hyperplane

The zero, singleton and doubleton words span the full affine dimension $D$ of $C$, hence of $R$. The linear part $`p:L\to\mathbb R^D`$ of $`\pi`$ is surjective. A direction in the common kernel of the $b$ rows on $L$ gives a whole feasible line through any point of $Z$. Boundedness of $R$ forces that direction into $`\ker p`$. Thus $`b\ge D`$.

At a relative-interior point of $`X_f`$ exactly the $`a_f`$ rows are tight. A valid inequality tight there is tight throughout, by extending the segment from any other point a little past the relative-interior point. The same argument for any maximizing objective shows that $`w\in N_R(f)`$ exactly when $`p^*w`$ maximizes there on $Z$.

These maximizing objectives on $L$ form the nonnegative span of the active outward normals. Indeed, any nonnegative combination works. The span with nonnegative coefficients is closed, as it is a finite union of cones on independent rows by the reduction below. An objective outside it can be strictly separated by a direction in $L$ weakly satisfying every active row and strictly improving the objective. A small step preserves all slack rows, a contradiction to maximality.

In a representation with fewest positive coefficients the used rows are independent. Orient any dependence to have a positive entry and subtract a multiple until the first coefficient reaches zero. Extend the independent set to a basis of the active span with zero weights on added rows. There are at most $`\binom{a_f}{c_f}`$ possible index bases.

Each $`N_R(f)`$ spans $H$ because $f$ is parallel to $e$ and its exposing price remains strict off $f$ in a relative neighborhood in $H$. Thus the span of every such basis contains $`p^*H`$. On $H$, membership of $`p^*w`$ in a basis cone requires just the $`c_f`$ nonnegative coordinate inequalities. There are no further span equations. Padding with zero rows gives a cover of $K$ by at most $S$ cones each given by $b$ linear inequalities on $H$. Each cone lies in $K$.

### Count distinct spans of the same rank

For $`w\in K`$ let $`A(w)\subset H^*`$ be the linear span of the gaps $`g_z`$ vanishing at $w$. Given a finite cover as above, I claim that there are at most $`S\binom{b}{r}`$ different $`A(w)`$ of dimension $r$.

Work in the common kernel $M$ of $`A(w)`$. Near $w$ in $M$ all strictly positive gaps stay positive. Choose $y$ there avoiding the zero hyperplanes of **all** cover rows whose restrictions to $M$ are nonzero. This is possible since finitely many proper hyperplanes cannot contain a relatively open set in $M$. If $`M=\{0\}`$, there are no hyperplanes to avoid. Then $`A(y)=A(w)`$.

Take any covering cone containing $y$. Each of its tight rows vanishes on $M$ and hence belongs to $`A(w)`$. Conversely, in every direction annihilating those tight rows, small steps of both signs from $y$ stay in the covering cone and therefore in $K$. Every original gap zero at $y$ must vanish in that direction. By linear duality, the tight rows of this cone span $`A(w)`$ exactly. The cone index and a choice of $r$ independent row indices recover this span. This proves the count even for overlapping cones of different dimensions.

### Force the endpoints into a family of small faces

A face $F$ of $C$ containing $e$ and of dimension $`r+1`$ gives one such span at any price exposing $F$ exactly. The vectors $`u-z`$ for $`z\in F`$ span the direction space of $F$. Restriction of the corresponding forms to $H$ kills precisely the line through $`u-v`$, giving rank $r$. The span determines the face. A generator belongs to $F$ exactly when its gap lies in that span, since all forms in the span vanish at the exposing price.

First arrange the two endpoint words. Complement bits to make the first zero, so the second has weight $`d\ge1`$. If $`d\gt m`$, keep a pivot bit $p$ set in the second word and XOR every other bit with it. The new distance is $`n+1-d\le m`$. This involution is affine on the display. In the original bits $x$ the new single, pair away from the pivot and pair with the pivot are respectively

```math
 x_i+x_p-2x_ix_p,\qquad x_ix_j+x_p-x_ix_p-x_jx_p,\qquad x_p-x_ix_p .
```

Permutations and bit complements are also affine automorphisms. There are now at least $t$ common zero positions. Choose $t$ of these as the selector positions, complement the first selector, and arrange the other $m$ positions so the differing ones come first. Both endpoints have just selector one active and their payloads are the empty prefix and the prefix of length $`1\le\delta\le m`$ in the natural order. These coordinate changes are used only to construct faces of $C$. No change of metric on $Q$ is needed.

Write $`y_i`$ for selector bits, $`x_j`$ for payload bits, $`h=\sum_i y_i`$ and $`\ell=\sum_j x_j`$. Fix the identity order $`\sigma_1`$ and choose independent permutations $`\sigma_i`$ of the $m$ payload indices for each other selector. Use the [ordered-prefix score](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) from `fe9030ddeae05df18f959085b8d8bd16d0da82c2`, written up to an additive constant as a linear objective on the display,

```math
 \ell^2-\sum_{i=1}^t y_i\sum_{j=1}^m(2j-1)x_{\sigma_i(j)}
 -(m^2+1)(h-1)^2.
```

When $`h\ne1`$ the score is strictly negative. With exactly one selector $i$ it is at most zero because the cheapest $`\ell`$ positions cost $`\ell^2`$, with equality precisely for a prefix of $`\sigma_i`$. Thus the maximizing face consists of the convex hull of all these prefix words.

This face is a simplex. In the coordinates $`y_i,y_ix_1,\ldots,y_ix_m`$ only words with selector $i$ contribute. The initial word and the successive differences within that chain give a basis of this coordinate block. The disjoint blocks therefore certify linear independence of all displayed winners.

Keep just the two endpoint words in the first chain. In each other chain keep the prefixes of lengths $`1,\ldots,m-1`$. This subset spans a face of the simplex, hence a face of $C$ by taking a small secondary objective on the finite vertex set. It has $`2+(t-1)(m-1)=r+2`$ vertices and dimension $`r+1`$. From its vertices in each varying chain one reads the first label, then each new label by set difference, and finally the missing label. Thus the $`(m!)^{t-1}`$ choices give different faces through the same edge, even for $m=2$. Returning to the original coordinates preserves incidences and dimensions. Combining the resulting distinct spans with the cover count proves (1).

### An absolute constant

All logarithms in the bounds are binary. Put $`s=m(t-1)`$. Since $`tm=\lfloor n^2/4\rfloor`$ and $`m=\lceil n/2\rceil`$, we have $`D/2-n\le s\le D/2`$ and $`m\ge\sqrt D/2`$. Integrating the logarithm from $1$ to $m$ gives

```math
 \begin{aligned}
 (t-1)\log_2(m!)
 &\ge s(\log_2 m-\log_2\mathrm e)\\[0pt]
 &\ge \frac D4\log_2 D-\frac n2\log_2 D
       -\frac D2(1+\log_2\mathrm e).
 \end{aligned}
```

Here $`\mathrm e`$ is Euler's number. For $`n\ge4`$ the loss $`(n/2)\log_2 D\le n\log_2 n\le n^2/2\le D`$. For $`x=D/(2b)\le1`$ and $`r\le D/2`$, the binomial expansion gives $`\binom{b}{r} x^{D/2}\le(1+x)^b\le\exp(D/2)`$. Hence

```math
 \log_2\binom{b}{r} \le \frac D2\log_2(b/D)+\frac D2(1+\log_2\mathrm e).
```

Substitute in (1) to obtain

```math
 \log_2 S+\frac D2\log_2(b/D)
 \ \ge\ \frac D4\log_2 D-(2+\log_2\mathrm e)D.
```

Since $`2+\log_2\mathrm e\lt4`$, the claimed absolute constant works at every allowed size.

## 3. Uniform consequence

Suppose the count in part 1 and every $`\binom{a_f}{c_f}`$ for those same edges are at most $`2^{BD}`$ with one fixed $B$ along the sequence. Part 1 gives $`S\le2^{2BD}`$. Part 2 with $A=4$ yields

```math
 b\ge 2^{-8-4B}D^{3/2}.
```

The edge, summand and lift can all vary with $n$. The two controls must hold together for the chosen edge. To obtain the same conclusion for unrestricted lifts by this argument one would need a bound on the total multiplicity $S$ or an equally effective cover for some edge. Counting projected vertices alone leaves the active bases uncontrolled.

## Comparison with the pinned proof and earlier work

The parent's [join construction](../merged-fan/edge.md#an-exposed-join-at-any-two-words) also localizes to any edge. XOR at a differing bit handles distance one. In the recoded words $`(1,0,a)`$ and $`(0,1,c)`$, the penalty $`st+s\,d_H(z,a)+t\,d_H(z,c)`$ on $`(s,t,z)`$ vanishes exactly at the endpoints and the entire base $`(0,0,z)`$. A secondary objective can tie both endpoints to any exposed base face via the two selector coefficients. This supports the parent's use of the historical prefix count on $`n-2`$ bits.

The parent counts all faces of a section using [Seidel, pp. 115–116](https://graphics.stanford.edu/courses/cs268-16-fall/Notes/upper_bound_theorem.pdf#page=1). The perturbation there is in the affine hull of the bounded section. A sequence of unbounded norms under vanishing right-side changes would give a unit recession direction by normalization. Thus each tight set recurring arbitrarily near the original system is feasible there by taking limits. Generic perturbations avoid dependent tight sets, and the resulting cones refine the old ones. This step does not assert that a given lift becomes simple for free. The proof of (1) controls the rank by choosing subfaces, avoiding a general upper bound on the total number of faces.

[Deza and Pournin, v1, Lemmas 3.7–3.8](https://arxiv.org/pdf/1806.07643v1#page=9) give connectivity within each vertex class and an adjacency criterion across classes. Part 1 counts the distinct edges across a fixed pair using the entire fiber over a projected vertex. [Castillo and Ferroni, v1, Theorem 3.1](https://arxiv.org/pdf/2608.27247v1#page=6) use permutation chains and triangular heights for facets of a specially constructed binary polytope. Here independent chains in the correlation display survive deletion of selected prefix lengths and still contain prescribed endpoints.

I searched the program and public indexes for edge normal cones, active bases, Minkowski sums, permutation faces and the upper bound theorem. The local snapshots included arXiv through 2026-12-29, the 2026-11-10 S2AG computer science selection and the July 2026 Crossref selection with partial updates. Citation and reference coverage was incomplete for arXiv `1806.07643` and [its journal identifier](https://doi.org/10.4153/S0008439518000668), arXiv `2608.27247` and [Seidel's journal identifier](https://doi.org/10.1016/0925-7721(95)00013-Y). The comparisons use the linked texts. Priority remains open.

## Reproduction and limits of verification

[WallCount.lean](WallCount.lean) proves the finite cone counting step. Given a finite real system, an exact finite cover by systems of $b$ rows and witnesses with pairwise distinct active spans of rank $r$, `Incidence.coverCount` bounds the witness count by the cover size times $`\binom{b}{r}`$. It proves the perturbation and span equality using `avoid` and `contained`, then selects the indices by `selectRows`. All four `#print axioms` checks return only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0. The fiber bijection, construction of the cover, correlation witnesses, estimates and asymptotic consequence are hand proofs.

[checks.py](checks.py) uses integer arithmetic. For $`n=4,5,6`$ it takes zero and one word of each nonzero weight as the endpoints. It evaluates every order choice on every word, recovers the exact selected sets, checks distinctness within each distance and computes affine ranks. It finds respectively $`2,6,36`$ faces per distance, or $254$ cases in all. To expose the subface explicitly, assign value zero to retained lengths and minus one to discarded lengths in each chain. A selector coefficient gives the initial value, and selector-payload products implement successive differences. Multiplying the main integer score by $`t(m+1)+1`$ dominates this secondary score off the simplex. A separate test realizes the two projected winners and the intervening tie in part 1.

For the rank test use $`n=4`$, $`Q=\{0\}`$, and the simplex of 16 word weights $`\lambda`$ summing to one, projected by their barycenter. Over the chosen edge only endpoint weights may be positive. For one other word $j$ replace nonnegativity by four rows $`\pm s\le\lambda_j`$ and $`\pm t\le\lambda_j`$ in two new coordinates. Duplicate another nonendpoint row, allow a free line, and force a further coordinate to zero with two opposite inequalities. The image is unchanged. In the affine hull those last two rows restrict to zero. Over the entire edge the 13 ordinary nonendpoint rows, four square constraints, duplicate and two zero restrictions give 20 tight rows of rank 16. Enumeration finds eight independent index bases among $`\binom{20}{16}=4845`$ subsets. This tests the cost of using all subsets even when most are dependent.

Run from the checkout root with the pinned toolchain and built sibling Mathlib packages.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-incidence
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d/review.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/WallCount.lean"
)
```
