# Geometry · A cubic bound for positive correlation lifts with label symmetry

**Supervisor candidate for [faces and slack](../../../../../OBLIGATIONS.md), 30 December 2026 at 07:38 UTC.** Entry at `5a9397c850beedb1ce70774fb37217ec09b6ccf2`. The new step is an exposed correlation face where two adjacent cyclic offsets compete for one remaining label. This transfers [CROSS's argument for spanning trees](../tickets/tree-complement-prior/matchings.md) at `69e3e4755566f687a0ae33787ba15346a7a86cd0` to the correlation target, even after arbitrary addition. The cost restriction is symmetry of the **positive lift**.

## Statement

Let $`C_n`$ be the hull of the singles and unordered pair products of binary words of length $`n`$. Write $`D=n(n+1)/2`$. Let $`Q`$ be any nonempty polytope in the same coordinates. Choose $`16\le s\le n`$ labels. Suppose $`X=C_n+Q`$ is the affine projection of a real polyhedron with $`b`$ inequalities and free equations, possibly with unbounded fibers. Require that for each permutation of the chosen labels, fixing the rest, some affine automorphism of the extension induces that permutation on projected coordinates. No compatible choices of these automorphisms are required. Then

```math
 b\ \ge\ \lfloor s/16\rfloor \binom{s}{2}.
```

In particular the bound is $`\Omega(D^{3/2})`$ for $`s=\Omega(n)`$. Even $`s=\omega((D\log D)^{1/3})`$ gives a diverging gain over counting. One common addition, any redesign of the negative side and a different affine projection are allowed so long as the remaining positive lift satisfies the hypothesis. There is no negative budget. The argument also works if the positive lift is for a **different polytope** admitting the same symmetry and a Minkowski summand whose exposed image in the construction below is the required cyclic image.

## What the symmetry buys

Here are the inputs from [CROSS's bounded slacks and small supports](../tickets/tree-complement-prior/symmetry.md) and [cyclic matching argument, steps 1, 2 and 4](../tickets/tree-complement-prior/matchings.md). We give the details relevant to extra fixed labels and to restricting the face. Suppose the claimed bound fails, so $`b\lt\binom{s}{3}`$.

Use all supporting rows in a finite defining system of $`X`$, with both signs for equations, closed under the relabelings. In the affine hull of the extension express their slacks by nonnegative combinations of facet slacks by linear duality. Tightness removes the constant. Only bounded slacks can occur since the projection is bounded. Normalize bounded facet slacks to supremum one. Automorphisms permute these exactly. The group of compatible permutation pairs on labels and slacks is finite and projects onto the full label group. Average the row decompositions over it. Coefficients then agree within each orbit of the kernel of that projection. Sum the variables in each such orbit. Thus $`X`$ is exactly the projection of an invariant affine system with output coordinates and at most $`b`$ nonnegative variables called slots, with a genuine action of the label group. Original preimages witness one inclusion and the defining rows give the other.

By [Kaibel, Pashkovich and Theis, arXiv v3, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15) ([journal](https://doi.org/10.1137/110839813)), applied with parameter three, every slot is fixed by all even permutations fixing some set of at most **three** labels pointwise. The index bound is strict here. Two such sets have the same property on intersection, since the alternating groups on their complements generate that on the union. Two common labels suffice, using the three-cycles through both. Hence there is a unique smallest set, preserved setwise by the stabilizer. A set of size three would require at least $`\binom{s}{3}`$ slots. Thus each support has size at most two. If there are $`T`$ slots supported on any specified pair, the count is the same on every pair and $`b\ge T\binom{s}{2}`$.

Set $`h=\lfloor s/8\rfloor`$, $`k=4h`$, $`m=2h`$. Choose disjoint blocks of $`k`$ labels each and index each by $`\mathbb Z/k\mathbb Z`$. Write $`x_a,y_b`$ for their bits. Project a point of the correlation space to the $`k`$ entries

```math
 z_d=\sum_a (xy)_{a,a+d}\qquad (d\in\mathbb Z/k\mathbb Z),
```

where $`(xy)_{ab}`$ denotes the corresponding input **coordinate** even on the added polytope. For witnesses invariant under simultaneous cyclic shift of both blocks, one can arbitrarily permute the offset entries in every cross array, keeping all noncross entries fixed. This includes the $`T`$ arrays of slots and the one array of projected pair coordinates. Under separate even permutations of the two blocks, the slots of each cross array are naturally indexed by pairs. Transport from one pair is well defined by its pointwise stabilizer. The simultaneous shift, even on the union, also acts this way. Every other slot and output coordinate is fixed under all even permutations of at least one block.

For clarity, on one block subtract the average action of all its even permutations from the average conditioned on sending $`v`$ to $`u`$, giving an operator $`D_{uv}`$. On vectors this gives $`(p_v-\bar p)(e_u-\mathbf1/k)`$ by double transitivity. Use primes for the other block. To act by a permutation $`\sigma`$ of offsets, apply

```math
 I+\sum_{a,b}D_{a0}(D'_{b,\sigma(b-a)}-D'_{b,b-a}).
```

It is an affine combination of group actions, preserving the equations. Every noncross coordinate stays fixed. On a shift-invariant array $`p_{ab}=v_{b-a}`$ the added change is the double centering of the matrix $`v_{\sigma(b-a)}-v_{b-a}`$. Its row and column sums vanish, so the change gives exactly the desired permutation. All constrained coordinates remain nonnegative. This reasoning only permutes whole arrays on shift-invariant witnesses. It does not assume that the underlying label permutations themselves realize all permutations of offsets.

## The correlation face and one vacant label

Take the price $`w`$ on the original coordinates given, up to a constant and binary reduction, by

```math
 -\Big(\sum_a x_a-2\Big)^2-\Big(\sum_b y_b-m\Big)^2
   -\sum_{\{a,a'\}\ {\rm nonadjacent}} x_ax_{a'} .
```

Nonadjacency refers to distinct vertices in the cyclic order of the first block. This is shift invariant and uses no cross entries. Let $`\pi`$ be the offset projection above and $`F_P(w)`$ the full exposed face of $`P`$. Then

```math
 Y=\pi F_X(w)=\pi F_{C_n}(w)+\pi F_Q(w).
```

Every point of $`Y`$ has a shift-invariant witness by averaging its lift over the simultaneous shift. The offset permutations keep the price value fixed, so they act on these witnesses and $`Y`$ is invariant under **all** permutations of its coordinates.

On the correlation face the two selected first labels must be neighbors and the second set has size $`m`$. Translate both sets to make the first pair $`\{0,1\}`$. Hence the first summand of $`Y`$ is precisely the convex hull of the vectors

```math
 z_d=\mathbf1_{d\in B}+\mathbf1_{d+1\in B},\qquad |B|=m .
```

Other bits do not enter. For every $`\ell`$ from $`h`$ through $`2h-2`$ one may place $`\ell`$ offsets first and then two more, so that either one of the next two positions can be filled to value two along with all the first $`\ell`$, but both cannot. Indeed set $`r=m-1-\ell`$, so $`1\le r\le\ell`$. Form the initial offsets $`J`$ from a run of length $`\ell-r+1`$ beginning at zero followed by $`r-1`$ runs of length one, leaving a gap of one between consecutive runs. Then

```math
 J\cup(J+1)=\{0,\ldots,m-2\}.
```

All $`\ell`$ values equal two exactly when $`B`$ contains this set. The next two offsets $`k-1`$ and $`m-2`$ require the extra labels $`k-1`$ and $`m-1`$, respectively. There is just one vacant label. This proves the assertion also for convex combinations, since an average reaching two requires every term to reach two.

## Charging the same positive lift

Take a lexicographically maximal point $`z`$ of $`Y`$ in the fixed order of positions $`1,\ldots,k`$. Permutation invariance makes it weakly decreasing. For each $`i=\ell+1`$ in the preceding range it satisfies $`z_i\gt z_{i+1}`$. Otherwise this point would be lexicographically maximal also in the order with the two adjacent positions swapped. For the tested $`i`$ permute the **whole** displayed decomposition of $`Y`$ to put the constructed offsets in the chosen positions. Its sum is still $`Y`$. In any decomposition of $`z`$ into the two permuted summands, the first component must be lexicographically maximal in both orders, since an improvement would improve the sum with its second component unchanged. This contradicts the vacant-label test. Each adjacent test may use a different decomposition of $`Y`$. No assumption about how $`Q`$ chooses optimizers is needed.

Fix **one** shift-invariant witness at this $`z`$. At each position $`i`$ write $`s_i\in\mathbb R_+^T`$ for the vector of cross-slot values. For each strict pair above some coordinate of $`s_i`$ must be positive and vanish at all positions beyond $`i+1`$. Otherwise choose $`0\lt\epsilon\le1`$ so $`\epsilon s_i\le\sum_{j\gt i+1}s_j`$ componentwise. Average the witness over permutations of the tail beyond $`i+1`$. To this average add a signed change, on every offset vector $`v`$ of the original witness, of

```math
 \epsilon(v_i-v_{i+1})\Big(e_{i+1}-\frac{1}{k-i-1}\sum_{j\gt i+1}e_j\Big).
```

This is $`\epsilon`$ times the difference between the change under the original adjacent swap and its average after permuting position $`i+1`$ to a tail position. It preserves the equations, leaves noncross entries fixed and preserves the face price. All slacks are nonnegative by the choice of $`\epsilon`$ and convex combination at $`i+1`$. On the projected vector the same formula holds by summing each cross array along offsets. It increases position $`i+1`$ without changing any earlier position. This contradicts maximality. Taking every other pair among $`h-1`$ consecutive strict pairs gives $`\lfloor h/2\rfloor`$ distinct coordinates, since each earlier witness vanishes on later pairs. Thus $`T\ge\lfloor s/16\rfloor`$, as claimed.

## Limits and checks

The argument takes the cyclic transport and the final nonnegative-slot charge from CROSS. The exposed two-neighbor face and the forced strict range above replace the tree rank test. [CROSS's comparison](../tickets/tree-complement-prior/prior.md) distinguishes symmetric lifts from ordinary lifts. A symmetric output alone permits asymmetric extensions, as in the edge permutahedron control. Both the orbit step and the ability to move slack entries together would require new arguments there. No unrestricted scalar bound, arbitrary-lift improvement or priority verdict follows.

[Exact tests](cyclic_correlation.py) check 3,240 run layouts through $`k=324`$ and exhaust the face images at $`k=8,12,16`$ for all six required adjacent tests. The second offset would be harmless if there were **two** vacant labels. [Lean](CyclicCorrelation.lean) checks the finite-set contradiction, the elementary two-price swap and summand implications and the range arithmetic. The action, face construction and lexicographic argument remain hand proofs. Independent review is open. Run from the repository root with

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30
python3 -B "$d/reports/cyclic_correlation.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/reports/CyclicCorrelation.lean")
```
