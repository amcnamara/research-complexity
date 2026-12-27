# A gap obstruction for exact balance through rank three

COUNT · [Counting proof](supports.md) · Hand proof using established power-series closure

**Claim.** For a fixed sentence as in the [counting theorem](supports.md) of quantifier rank at most three, let $`a_m`$ count labelled simple subcubic graphs of size $`2m`$ with exactly $m$ successful singleton marks. Set $`a_0=0`$. Then $`(a_m)`$ is P-recursive, meaning that it satisfies a nontrivial homogeneous linear recurrence with polynomial coefficients for all sufficiently large indices. In particular, if there are infinitely many balanced sizes then the gaps between consecutive such sizes are bounded. **No infinite subset of the shifted squares** $`2c(t+1)^2`$ for fixed positive integer $c$ can be the entire spectrum in this fragment. This conclusion needs no complexity-class assumption and covers fixed ordinary counting quantifiers as well.

The proof concerns the count over **all** models, without a bound on their treewidth. The polynomial algorithm in [supports.md](supports.md) is separate. Polynomial time alone would not give the gap assertion.

## 1. Rooting before taking an exponential

Work with formal power series over the rationals in finitely many variables. Use the signed decoration of a support $A$ from the counting proof, before pairing its remaining objects. Keep the chosen subset $L$, all local consistency checks, the optional matching of forbidden repeats, any loops and bundles marked at vertices, and the factors $`6/d_v!`$. A vertex descriptor $r$ records its walk record and the list of objects it emits. Use variables $`X_r`$ for the vertex descriptors and $`Y_j`$ for the object types. A vertex contributes one $X$ and from zero to three $Y$ factors. Keep all edge and vertex signs. The remaining weight matrix $W$ for pairing objects has not yet been applied.

Let $C(X,Y)$ be the exponential generating series for connected decorated supports. At size $h$ sum their signed monomials on $[h]$ and divide by $`h!`$. Include singleton components. The series for arbitrary decorated supports is

```math
S(X,Y)=\exp C(X,Y).
```

Indeed every local test at this stage is componentwise, and the unordered partition of labels gives exactly the exponential formula. A future completion can join different components. Neither the global histogram test nor a condition on the output bit has been imposed yet.

**All first derivatives of** $C$ **are rational functions.** For $`X_r\partial_{X_r} C`$, distinguish a vertex of descriptor $r$. Use the finite-state breadth-first scan of [Section 5](supports.md#5-why-length-four-is-affordable) from that root. With numbered incidences a rooted connected object has no nontrivial port-preserving automorphism fixing its root. Following port words reaches every vertex. Its discovery code therefore has exactly $`h!`$ labellings with freely distinguished root. Conversely each labelled rooted object supplies exactly one code and label order. The factorial cancels, so the ordinary series of accepting scans equals this Euler derivative. The bounded queue works **from every root**, which is important for this conclusion.

Each vertex step can emit the whole vertex monomial and the weights for exactly the edge flags it creates. Taking the initial-to-final weighted path sum in a finite state graph is rational by the geometric series for its transition matrix. Every processing step has positive $X$ degree, with the final finite checks incorporated into acceptance. For $`Y_j\partial_{Y_j} C`$ instead weight the distinguished vertex by its multiplicity of objects of type $j$. The same scan works. Divide by the corresponding variable to obtain each first derivative as a rational function.

A series is D-finite when its mixed derivatives span a finite-dimensional space over the rational function field. Every derivative of $S$ is a rational multiple of $S$, by induction using the preceding first derivatives of $C$. This proves D-finiteness. Merely knowing D-finiteness of $C$ would not justify exponentiation.

## 2. Pairings and exact populations

For $u$ a vector of object multiplicities, write $`u!=\prod_j u_j!`$. The weighted perfect matching sum $J(u)$ on distinguishable objects satisfies

```math
\sum_u J(u)\frac{Y^u}{u!}
=\exp\left(\frac{1}{2}\sum_{i,j}W_{ij}Y_iY_j\right).
```

Expanding the exponential partitions the distinct objects into unordered pairs. The factor of two per pair removes orientation, also for equal types. This uses the signs and multiplicities in $W$, including the number of bijections between two bundles. The right side is D-finite by logarithmic differentiation. The factorial series $`\sum_{d\ge0}d!\,y^d`$ is D-finite by the first-order coefficient recurrence. A coefficientwise product with the product of these series over $j$ gives the ordinary series $`\sum_u J(u)Y^u`$.

Take its Hadamard product in the $Y$ coordinates with $S(X,Y)$, retaining all $X$ coordinates. Equivalently multiply the ordinary matching series by $`\prod_r(1-X_r)^{-1}`$ before a full Hadamard product. The result is D-finite and its coefficients now include all pairing weights. At a fixed descriptor population the associated object population is determined. The factorials removed in this step concern **objects**. The original $`1/n!`$ for vertex labels and the total normalization $`6^n`$ remain.

## 3. A diagonal for exact half

Partition the descriptor counts by capping each at the constant $B$ in the counting proof. For each capped vector the allowed powers per coordinate form a singleton or a tail. Apply a Hadamard product in $X$ with the product of these monomials or geometric tails. This is a finite number of rational filters, including all outcomes for absent types. Adding the descriptor totals that forget to a given unmarked type, then capping at $B$, recovers its capped global count even from individually capped entries. Thus on this part every descriptor $r$ has a fixed bit $`g_r`$ from the record computation. Set the bit arbitrarily for unused descriptors. The same fixed table is used for incomplete flags, so the support cancellation is unchanged.

Let $`l_r`$ count the objects of a descriptor. Use two new variables $p,v$ and substitute

```math
Y_j\mapsto v,\qquad
X_r\mapsto
\begin{cases}
p^7 v^{3-l_r} & g_r=1,\\[0pt]
v^{4-l_r} & g_r=0.
\end{cases}
```

All exponents are nonnegative since $`l_r\le3`$, and every substituted monomial has zero constant term. An assignment with $b$ successful bits among $n$ records now contributes $`p^{7b}v^{4n-b}`$ times its scalar weight. This cancels the extra object exponents without evaluating a formal variable at one. Sum the finitely many parts. The diagonal condition is precisely $`2b=n`$, already before the cancellations. Drop the empty term. The ordinary diagonal is therefore

```math
T(z)=\sum_{m\ge1}\frac{6^{2m}a_m}{(2m)!} z^{7m}.
```

The series is D-finite by closure under polynomial substitutions with zero constant terms, finite sums, products, Hadamard products and diagonals. The dependence on absent descriptors and all maximal counts has been filtered before identification of variables.

## 4. Recurrence and its consequence

A nontrivial univariate differential equation with polynomial coefficients gives a homogeneous polynomial recurrence by comparing coefficients. Group terms with the same shift. For a fixed shift the different derivative orders contribute falling factorials of different degrees, so some shift coefficient is nonzero. Beyond finitely many indices solve for the last term.

For clarity the subsequence indexed by multiples of seven is P-recursive too. If the recurrence has positive width $w$, advance a window of $w$ consecutive values by rational transition matrices, ignoring the finite initial exceptions. At a start index $`7m`$, the next $`w+1`$ observations at offsets $`0,7,\ldots,7w`$ are rational row vectors on that window, with entries in $`\mathbb Q(m)`$. They are linearly dependent. Clear denominators. Width zero gives an eventually zero sequence directly. In this subsequence recurrence, the ratio of consecutive factors $`6^{2m}/(2m)!`$ is rational in $m$. Divide out the first factor and clear the remaining denominators to get the claimed recurrence for $`a_m`$.

In particular a run of $w$ consecutive zeros past the exceptions propagates forever. Consecutive possible half-sizes $`c(t+1)^2`$ differ by $`c(2t+3)`$. An infinite set supported on them contradicts the propagation property. In [Gaps.lean](Gaps.lean), `RootGaps.propagate` and `RootGaps.square_tail` verify that implication from the eventual zero-window rule for an integer sequence, including width zero. Lean 4.19.0 with `Std` reports `propext` and `Quot.sound` for both. Run from the repository root.

```sh
p=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$p/Gaps.lean")
```

The differential equation and its graph interpretation are hand arguments. No recurrence coefficients have been computed. The separate [profile transfer](profiles.md) derives periodicity by construction. This recurrence gives a necessary condition even for **other** counting methods that produce a D-finite diagonal with this support. An infinite square-only spectrum precludes any such series. The argument leaves unrestricted unary decision open. Recognition of the full scaled-square set itself uses only arithmetic.

## Sources and verification boundary

* **Established closure.** [Lipshitz, 1988](https://doi.org/10.1016/0021-8693(88)90166-4) proves D-finiteness of diagonals. [Gessel, Lemmas 5 and 6, author copy p. 15](https://people.brandeis.edu/~gessel/homepage/papers/dfin.pdf#page=15) ([JCTA 1990](https://doi.org/10.1016/0097-3165(90)90060-a)) gives the polynomial substitution and partial Hadamard forms. See also [Chen, Chyzak, Ma and Zhu, v2, Theorems 3.1 and 3.2](https://arxiv.org/pdf/2506.22011v2) for complete and pairwise diagonals. We use the established qualitative theorems, with no dependence on newer quantitative estimates.
* **Enumeration precedents.** Gessel's Corollary 11 already gives P-recursiveness for finite degree sets including subcubic graphs. [Palmer, Read and Robinson, SIAM J. Discrete Math. 2002, Sections 3–4](https://doi.org/10.1137/S0895480194274777) derive a recurrence for labelled claw-free cubic graphs, a case in which every vertex is on a triangle. These are important controls. The step here is to handle the distribution of the moving mark, including global tests, by signed short-cycle supports, rerooting, distinguished residual objects and an equality diagonal. Priority is open. Periodicity in this ticket uses the separate switching argument.
