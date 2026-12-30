# Checking a symmetric lift of the spanning-tree sum

**Confirmed.** This checks only the spanning-tree line of
[the matching argument](../tree-complement-prior/matchings.md) in
`tree-complement-prior`, with the complete local parent pinned at
`adf21efc1a074cdc299b91d3933c1190e49e55ca`.

On the edges $E$ of the complete graph on $`N=n+1`$ vertices, $`n\ge16`$,
let $P$ be the convex hull of spanning-tree incidence vectors. Choose a root.
Take any nonempty real polytope $`H\subset\mathbb R^E`$.
Suppose $`\pi(L)=X=P+H`$ for an affine map from a real polyhedron with $b$
inequalities and free equations. For each root-fixing permutation $`\sigma`$,
assume an affine automorphism $g$ of $L$ induces it, meaning
$`\pi(gx)=\sigma\pi(x)`$ on $L$. Then

```math
 b\ge\lfloor n/8\rfloor\binom n2 .
```

The automorphisms may be chosen independently and the fibers may be unbounded.
The count concerns one exact lift across all objectives. No encoding cost,
error allowance or bound for asymmetric lifts is involved.

## Review design

I had prior exposure to earlier checks, small orbits, slack and support-face
arguments, and recent tree bounds. The frozen record gives the details.
I tried to break the count by rescaling facets and adding lineality, and to
split simultaneous tree optimizers by adding a summand. I developed the
vertex normalization and the idea of transferring matching totals before
reading the proof. My reconstruction shares the small-support, matching
and lexicographic ideas with the parent. Below I allow changes between
different matching partitions and use a separate lift point for each
pair of positions. This tests the simultaneous use of all slack coordinates.

## 1. Obtain a genuine finite action

Put $`r=\lfloor n/8\rfloor`$ and $`k=4r`$. Suppose for a contradiction that

```math
 b\lt r\binom n2\lt\binom n3 .
```

The second step follows from $`3r\lt n-2`$. We have $`k\ge8`$ and $`2k\le n`$.

Work in the affine hull of $L$. Take one defining slack per relative facet,
so there are at most $b$. Their image is the intersection of the image of
the affine hull with the nonnegative orthant, since the facets suffice there.
The common nullspace of their linear parts in the direction space is precisely
the lineality of $L$. Boundedness of $X$ makes $`\pi`$ constant on these lines.
It therefore factors affinely through the slacks.

The slack image is pointed. By the polyhedral decomposition into vertices
and recession directions, its finite vertex set $V$ already projects onto
a generating set of $X$, since every recession direction projects to zero.
In the graph of the factored projection restrict to the affine hull of the
graph points over $V$, retaining nonnegativity. This is exact. It still
contains all convex combinations of these graph points, and every feasible
point still belongs to the original graph.

An automorphism permutes the facets up to positive scaling of their defining
slacks, hence acts invertibly on the slack image and permutes $V$. Delete
slacks zero on $V$, which vanish throughout the restricted affine hull.
Divide each remaining slack by its sum over $V$. The scalings now cancel.
All compatible pairs of output permutation and induced coordinate permutation
form a finite group mapping onto $`S_n`$. Average a witness over the kernel
of this map. It keeps its output and becomes constant on each kernel orbit.
Impose those equalities and use one variable per orbit. Normality of the
kernel gives an action of $`S_n`$ itself on the resulting slots. We have
affine equations in the output $x$ and at most $b$ nonnegative slots with
an invariant feasible set. We never averaged the possibly unbounded
automorphisms on $L$.

**Group dependency.** [Kaibel, Pashkovich and Theis, v3, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15)
([journal](https://doi.org/10.1137/110839813)) gives a support of size at most
three for each slot stabilizer. Indeed its index is at most $b$, and
$`3\lt n/4`$. A support here is a set of labels whose pointwise stabilizer
among even permutations fixes the slot. Two such sets of size at most three
have an intersection with the same property. Their complements have two
common labels, and the three-cycles through both of these and each other
label generate the alternating group on the union. To see this, conjugate
one such cycle by another to obtain cycles through one common label and any
two others. Those generate all three-cycles.

Thus the least such support is unique and is transported by relabeling.
Size three would produce at least $`\binom n3`$ slots. Write $T$ for the
number of slots with support equal to a given unordered pair. This is the
same for every pair and $`b\ge T\binom n2`$. The rest of the argument proves
$`T\ge r`$.

## 2. Transfer a whole witness between matching partitions

Choose two disjoint blocks of $k$ nonroot vertices each. Under independent
even permutations of these blocks the slots supported on cross pairs form
$T$ copies of the natural $`k\times k`$ array. Transport a slot over one
cross pair to any other. Two transports differ by an even permutation fixing
both initial labels, so they agree on the slot. Include the cross edges of
$x$ as one further, signed array. Every remaining slot has support missing
one of the blocks and is fixed by all even permutations of that block.
The same one-block invariance holds for all remaining edge coordinates.

Write $K$ for the linear space of changes of these arrays alone preserving
all the equations. For any feasible witness, denote a typical array by $B$.
Fix a base label $o$ in the common indexing set. Put $`d_i=e_i-e_o`$.
For all $`i,j,u,v`$ the following simultaneous change belongs to $K$, with
the displayed expression evaluated on **each** array.

```math
 B\longmapsto (B_{ij}-B_{io}-B_{oj}+B_{oo})d_u d_v^{\mathsf T}.
```

Indeed, in one block use the transposition $`\alpha=(u\,o)`$ and two dummy
transpositions $`\beta`$ and $`\gamma`$, all three disjoint. On a natural vector,

```math
 I-\alpha=\tfrac12(I-\alpha\beta-\alpha\gamma+\beta\gamma).
```

This follows entry by entry on the three disjoint supports and their
complement. Apply the right hand side to the pullback by an even permutation
fixing $o$ and sending $u$ to $i$. Such a permutation can be the identity or
a three-cycle when $`u,i\ne o`$. The result is $`d_ud_i^{\mathsf T}`$.
Cases with a zero difference need no operation. Apply the corresponding
construction to the other block for $`v,j`$. Every product term is an
allowed relabeling. Each coefficient list has sum zero, so the full signed
combination cancels the right hand sides and every outside coordinate,
including those with complicated one-block actions.

If $W$ and $Z$ have all row and column sums zero, we can consequently change
all arrays in the direction $`\langle W,B\rangle Z`$ simultaneously. Here
the pairing is entrywise. Expand $`Z=\sum_{u,v}Z_{uv}d_ud_v^{\mathsf T}`$
and contract the four-term differences against $`W_{ij}`$. All base terms
cancel. The directions alone need preserve only the equations.

Let $`M_c`$ and $`N_c`$ be two partitions of the cross edges into $k$ perfect
matchings, written as indicator matrices indexed by the same colors. Set
$`a=1/k`$ and let $J$ be the all-ones matrix. First average the witness over
the independent even groups. Each array becomes its constant mean
$`\bar B J`$ by transitivity. Keep all outside coordinates at these averages.
Using the directions from the **original** witness gives the new arrays

```math
 \bar B J+a\sum_c\langle M_c-aJ,B\rangle (N_c-aJ)
 = a\sum_c\langle M_c,B\rangle N_c .
```

Both centered factors have zero row and column sums. The equality uses the
two partitions and $`\bar B=a^2\sum_{i,j}B_{ij}`$. The right side puts
a mean on each class, preserving nonnegativity in every slack array and
recovering each original total by summing on its target matching. This proves
feasibility with a single witness for all equations.

Reverse the transfer to see that the image $Y$ of $X$ under the vector of
matching totals is the same for every such partition. Reordering target
colors gives all permutations of $Y$. These assertions follow under the
small-lift assumption.

## 3. The sum retains a unit gap

Choose the lexicographically greatest point $y$ of the compact image $Y$,
in the order $`1,\ldots,k`$. I claim

```math
 y_i-y_{i+1}\ge1\qquad (i=1,3,\ldots,2r-1).
```

Fix one such $i$. Split each block into halves of size $`h=2r`$. Label
vertices in a block by a bit and a residue modulo $h$. The $k$ matching
classes add a residue shift and either preserve or flip the bit. Order
$`i-1`$ bit-preserving classes first, starting with shifts zero and one
if the prefix is nonempty. This is possible since $`i-1\le h-2`$. Next put
the bit-flipping classes with shifts zero and one at $`i,i+1`$. Complete
the order arbitrarily. Section 2 permits this choice anew at each $i$.

For this projection $`\lambda`$, decompose $`y=p+z`$ with
$`p\in\lambda P`$ and $`z\in\lambda H`$. Holding $z$ fixed shows that $p$
optimizes each successive tree coordinate subject to its earlier values.
For the prefix before $i$, there are two tree vectors $`q,s\in\lambda P`$
agreeing with $p$ on the prefix and satisfying

```math
 q_i+s_{i+1}-(p_i+p_{i+1})\ge1 .
```

* At $`i=1`$, each matching of size $k$ can be extended separately to a
  spanning tree. Their union has cycles, so every tree takes at most
  $`2k-1`$ edges of the union.
* At $`i\ge3`$, the first two shifts form a cycle on each bit class,
  each cycle visiting both blocks. A forest can take the whole first
  matching and omit only one second edge per cycle. It extends to a
  spanning tree of the complete graph. Thus the first two optimum totals
  are $k$ and $`k-2`$. They force two internal spanning trees and exclude
  all other bit-preserving edges. Either tested matching can then supply a
  joining edge. At most one joining edge in total is possible. The two
  continuations therefore achieve one each, while $`p_i+p_{i+1}\le1`$.

Extra vertices, including the root, can always be attached after the forest
is chosen. These bounds apply to fractional $p$ as well. In any convex
decomposition of a prefix winner, every tree used with positive weight
attains each successive optimum, by induction on the prefix.

Compare $`q+z`$ and the swap of positions $`i,i+1`$ in $`s+z`$ with $y$.
Both belong to $Y$ and agree with $y$ before $i$. Consequently

```math
 q_i+z_i\le y_i,\qquad s_{i+1}+z_{i+1}\le y_i,\qquad
 1\le q_i+s_{i+1}-(p_i+p_{i+1})\le y_i-y_{i+1}.
```

The swap is applied **after addition**. There is no separate swap symmetry
or simultaneous prefix optimization requirement on $`\lambda H`$.

## 4. Each disjoint strict pair requires a different slot

Fix one matching partition and one witness over $y$. Use Section 2 with
that partition on both ends. Fix all outside coordinates at the resulting
group averages and restrict each array to be constant within each color.
Use one row per color containing the signed output total and $T$ nonnegative
slack values. Substitution into the equations divides the output total by
$k$ for each entry. The restricted system contains a witness for $y$, and
all its outputs lie in $Y$. It is closed under arbitrary row swaps. Indeed
the outside averages are invariant, and transfer to the reordered partition
just permutes rows of a class-constant witness.

For one of the strict pairs put $`j=i+1`$ and $`\ell=j+1\le k`$. Among feasible tables
with output fixed to $y$ through $j$, take a table $w$ with as many positive
slack coordinates at row $`\ell`$ as possible. This maximum exists by
finiteness of the slots. Every positive slack in **any** row after $j$ of
**any** such table must be positive in row $`\ell`$ of $w$. Otherwise swap
that row into position $`\ell`$ and average the result with $w$ to enlarge
the support while preserving the prefix.

Suppose row $`\ell`$ also covers every positive slack at row $i$ of $w$.
Let $`p'=(i\,j)w`$ and $`\tau=(j\,\ell)`$. For sufficiently small
$`0\lt\epsilon\le1`$ form

```math
 w+\epsilon\big[(p'-w)-(\tau p'-\tau w)\big].
```

All equations remain true. This adds $`\epsilon(w_i-w_j)`$ at row $j$
and subtracts it at row $`\ell`$, leaving all other rows unchanged. At $j$
the slacks are convex combinations. At $`\ell`$ it suffices that
$`\epsilon w_{it}\le w_{\ell t}`$ for every slack coordinate $t$.
The covering assumption permits a common positive step. But the output at
$j$ increases and the earlier outputs are unchanged. This contradicts the
choice of $y$.

Hence some slot positive at $i$ vanishes in every later row after $j$ on
the entire prefix face through $j$. The next pairs use nested faces and
start strictly after $j$. They must use different slots even though each
may use its own table. The $r$ disjoint pairs prove $`T\ge r`$, contradicting
the assumed budget.

## Cross-check of the pinned proof

I found no failed premise in the assigned line.

* The [bounded-slack reduction](../tree-complement-prior/symmetry.md#1-from-a-lift-to-row-coefficients)
  also works. In the Farkas expression for a tight pulled-back row the
  nonnegative constant vanishes. Every positively weighted slack is bounded
  because the entire row slack is bounded. Normalization by the supremum
  commutes with relabeling. Averaging the coefficients over the finite group
  permits summing the slacks on each kernel orbit. Both signs of the affine
  hull equations can be included. All rows use the same preimage.
* In [the cyclic construction](../tree-complement-prior/matchings.md)
  the synchronous shift is even on the union. Conditional averaging in one
  block sends each other label uniformly over the other positions. Subtracting
  the full mean and multiplying by $`(k-1)/k`$ gives the stated centered
  operator. The product cancels every one-block term. The proposed change
  has both margins zero, so centering leaves it unchanged. The final
  permutation preserves every slack sign.
* With the parent's $`k'=2\lfloor n/4\rfloor`$, the strict price can be
  chosen by geometric decay on the finite vertex set. If two adjacent
  values tie, any fixed decomposition is optimal for both orders. For the
  empty prefix the two tested matchings have a cycle in their union.
  Otherwise the earlier even shifts preserve parity, while zero with either
  unit shift connects the two blocks. This gives the strict forest-rank
  comparison. Isolated vertices contribute nothing. In the final move the
  tail average gives each tail row its equal share of available slack. The
  subtraction uses that same divisor, so one small step works in all arrays.
  Finally $`\lfloor k'/4\rfloor=\lfloor n/8\rfloor`$.

This review gives no verdict on the parent's other summands or constructions.

## Prior work and limits

The specialized external dependency is the small-index lemma in Section 1.
The other ingredients are elementary group actions, polyhedral decomposition,
linear algebra and extension of a forest to a spanning tree. Farkas' lemma
is used in the parent comparison.

* [Pokutta, v2, Theorems 1.1 and 2.3](https://arxiv.org/pdf/2606.17017v2#page=2)
  gives the stronger $`\binom N3`$ count for the tree polytope itself with
  full vertex symmetry, and a related [strict-index theorem](https://arxiv.org/pdf/2606.17017v2#page=7).
  The assigned cost concerns a sum and only root-fixing permutations.
* [Pashkovich, v3, Theorem 7](https://arxiv.org/pdf/0912.3446v3#page=9)
  ([journal](https://doi.org/10.1287/moor.2014.0659)) concerns the ordinary
  permutahedron with item symmetry.
  [Braun and Pokutta, Theorem 6.2 and Corollary 6.5](https://arxiv.org/pdf/1206.6318v1#page=13)
  ([conference](https://doi.org/10.1007/978-3-642-32147-4_14)) use invariant
  faces with two transitive blocks and common witnesses. A lexicographic
  prefix here gives symmetry on the remaining positions. The fixed prefix
  itself may have unequal values.
* [Pelleriti and Pokutta, v2](https://arxiv.org/pdf/2612.14834v2#page=1)
  give $`\Omega(N^3/\log^7 N)`$ for general lifts of the original tree
  polytope. A lift of a sum gives no immediate lift recovering the tree
  coordinate of each decomposition at the same cost.

I checked the shared program index, semantic and academic searches on
symmetric extensions, permutahedra, spanning trees and Minkowski summands,
and sampled references and citations under preprint and publication
identifiers, including the [Kaibel et al. conference edition](https://doi.org/10.1007/978-3-642-13036-6_11).
Coverage included the November 10, 2026 S2AG CS snapshot, with both citation
endpoints in CS, citing papers from 2020 and abstracts from 2018, July 2026
Crossref matches and arXiv release 316 with updates through December 29. Some editions are separate, some
citation lists are sparse, and recent preprints lack complete graph coverage.
Several text and citation requests were pending, including conference
lookups and a journal retry. The linked preprints supply the statements
used here. I found no direct implication for arbitrary additions in these
comparisons. **Priority remains open.**

A distinct follow-up would measure how much of the conclusion survives
when only a subgroup lifts. The first test is whether its two-block
actions still supply the signed differences of Section 2 and whether a
pair orbit still costs a quadratic number of slots. Without a suitable
lift action, output symmetry alone gives neither guarantee.

## Verification and replay

A scaled ordinary permutahedron on all edges, one of my initial tests,
cannot flatten the gaps. With consecutive levels starting at one and scale
$`t\ge0`$, successively maximizing disjoint matching sums assigns the
highest remaining $k$ levels to each class. The added gap is $`tk^2`$.

The more serious test is a change of optimizer. Take the sum of segments
$`[0,e_f-2e_g]`$ over ordered distinct edges, as in the
[parent's control](../tree-complement-prior/symmetry.md#boundary-and-checks).
For nonempty strictly nested edge sets $`S\subsetneq U`$, choose $`f\in S`$
and $`g\in U\setminus S`$. On that segment the two sums have slopes
$1$ and $`-1`$, so a common maximizer is impossible even after adding $P$.
The comparison with one fixed summand in Section 3 avoids this failure.

[Exact finite checks](checks.py) passed on 49 one-block operators and 2,401
products at $`k=8`$, 464 matrix units for transfers at $`k=8,12,16`$, 952
strict rank tests for $`16\le n\le127`$, 216 covered binary slack patterns
and 28 incompatible prefix pairs. The cyclic and split partitions in the transfer
tests differ even up to relabeling. Only the cyclic partition has a connected
union of two classes in these tests.
A control with an already connected prefix has zero rank gap. A dummy ray
and line permit a lifted swap to double the ray and translate the line, so
its square can differ from the identity.

The following Lean 4.19.0 files check 18 declarations under the named
premises. Every printed axiom list contains only `propext`,
`Classical.choice` and `Quot.sound`.

| File | Checked implication |
|---|---|
| [Swaps.lean](Swaps.lean) | The disjoint swap formula and the two-block cancellation of separate contributions in linear equations |
| [Transfer.lean](Transfer.lean) | From rectangle directions in a submodule to the mean replacement, positivity and exact totals under the mask identities |
| [Gap.lean](Gap.lean) | From two competing continuations, a fixed summand, swap invariance and prefix optimality to the quantitative gap |
| [Flag.lean](Flag.lean) | From swap closure, nonnegative slack rows, affine equations and a lexicographic optimum with separated gaps to the slot count |

The polyhedral reduction, small-support argument, construction of the
permutations and matching masks, forest certificates and instantiation of
these implications are checked by hand. The finite tests are diagnostics.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-tree-sum
python3 -B "$d/checks.py"
for f in Swaps Transfer Gap Flag; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
```
