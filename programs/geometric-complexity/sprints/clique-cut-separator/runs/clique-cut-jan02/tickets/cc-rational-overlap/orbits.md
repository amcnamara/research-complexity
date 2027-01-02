# Symmetric tests of the decoded pairs need a full mask of named labels

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. This is a consequence of [the proper presence and absence construction](cylinders.md) at `cc2ac3166171049854f4068daedb1d9ad564d356`. It applies even when a proposed test may use different positive decompositions, both literal signs, free auxiliary labels, unbounded real coefficients and one shared affine witness. It concerns **decoded pairs**. The [registered price](../../../../MODEL.md) permits every raw bit as a separate input.

## Model and conclusion

Take $`n=3R`$ and let $G$ be the alternating group on the data labels. Allow a system of affine equations on the decoded input $Y$, unrestricted real variables and variables taking values in real cones. Include any number of coupled equations. Each cone is a nonnegative hull of generators, allowing arbitrary families and finite sums. There is a linear action of $G$ preserving it. Multiple cones may be treated as one product. A generator names a set $T$ when it is fixed by **all even permutations fixing $T$ pointwise**. It may still depend symmetrically on everything outside $T$.

Assume a choice of feasible lifts on **pure** inputs $`Wv_A`$ for all $R$-masks $A$ at the common mass $W$ of the construction, with cone components equivariant under $G$. This holds for an invariant system with affine equivariant action on tuples and linear action on the cone components. Average one lift over the subgroup fixing a reference mask, then transport to the others. An equivariant pure choice by itself suffices even if the free parts are chosen separately. No assignment to hidden laws on mixed inputs is assumed.

**Claim.** If the cone components are generated using fewer than $R$ named labels per generator, the system accepts **every image of the whole smaller grid**, including every strictly negative image. There is no bound on the number of generators or their dimension. It suffices that the reference pure choice has such a decomposition and that the transported generators lie in the cone.

For example consider any affine equivariant transformation from the decoded input into one or more quadratic coefficient tables. Test membership in nonnegative combinations of signed literal terms, using fewer than $R$ distinct data axes per term. Allow any fixed auxiliary axes, terms outside the original active mask, both orientations, and all lengths on the auxiliary axes. Use any invariant family of generators, including tuples with shared weights, provided a generator as a whole uses fewer than $R$ named labels. Equations may combine the tables. The claim applies. It also covers an invariant cone of continuous components generated on such named sets. An arbitrary nonsymmetric support restriction or nonlinear bit generator lies outside the conclusion.

## Proof

Write $`q(A)=Q(A)/W`$ for the signed law of the construction. The sum of these coefficients is one, and the combination of the pure inputs with these coefficients is the target image. Use that same signed combination of the chosen lifts. Every affine equation is automatic. It remains to prove that the resulting cone components belong to their cones.

Choose a reference mask $`A_0`$. Decompose a reference cone vector into generators with nonnegative weights. Average this sum over the stabilizer of $`A_0`$ inside $G$. The vector is unchanged. Work with one generator $v$ at a time. Choose an ordering on its named set $T$, with $a$ positions inside $`A_0`$ and $b$ outside, so $`a+b\lt R`$. An injection of these positions into the $n$ labels specifies a unique transported vector. An even extension exists since two unused labels allow parity adjustment. Two such extensions differ at the source by an even permutation fixing $T$ pointwise.

At any pure mask $A$ the transported average is uniform over placements with the first type inside $A$ and the second outside $A$. Indeed any such placement can be attained by a relabeling sending $`A_0`$ to $A$, with parity fixed using two unused outside labels, and all multiplicities are equal. There are $`(R)_a(2R)_b`$ such placements using falling factorials. Fix one placement with image sets $`I,J`$ of the two types. Its coefficient in the signed combination, before multiplying by the generator weight, is
```math
                    \frac{q(C(I,J))}{(R)_a(2R)_b}\ \ge\ 0 .
```
This is exactly [the proper-pattern assertion (1)](cylinders.md#claim). The coefficients are simultaneous across every coordinate of the vector. Thus the combined witness is in the cone. This step explains why ordered prefixes alone, which control inclusions, were insufficient for generators that also use outside labels.

For a nonempty negative example take a single negative data entry on the smaller grid and use its one-control cut. All larger pairs are strictly positive. More generally the conclusion holds for all names in the injection because the system in this claim sees their decoded values.

## Exact inequality count under symmetry

For all sufficiently large $R$ the minimum number of inequalities in an affine lift of the **decoded** promise with a coordinate-symmetric pure slack choice is
```math
                             \binom{3R}R .                              \qquad (1)
```
Here equations and free variables are unrestricted. There is one nonnegative slack per inequality. It suffices that on the pure inputs at mass $W$ the chosen slack functions on masks, as a set, are closed under the action of $G$ by relabeling their arguments. A common representation of $G$ on auxiliary coordinates is unnecessary. Upper bound by one nonnegative mass per mask and equations matching the pairs. This accepts every genuine instance including zero and excludes every forbidden instance by nonnegativity of pure losses. It may exclude free instances.

Suppose there are fewer inequalities. The stabilizer in $G$ of each individual slack function has index at most the number of distinct functions. By [Dixon and Mortimer, *Permutation Groups*, Theorem 5.2A, p. 147](https://doi.org/10.1007/978-1-4612-0731-3), an index strictly below (1) forces containment of the alternating group fixing some set of fewer than $R$ labels, apart from the theorem's exceptions. The small-degree exceptions end at nine. The two-block exception would have index $`\binom n{n/2}/2`$ for even $n$. This exceeds (1) for large $n$ since
```math
    \frac12\binom n{n/2}\ge\frac{2^n}{2(n+1)},\qquad
    \binom{3R}R\le 2^R(1+1/2)^{3R}=(27/4)^R .
```
The second inequality uses the term of degree $R$ in the binomial expansion. We use the strict-index theorem at $`R=n/3`$, beyond the $`k\lt n/4`$ range of [Kaibel, Pashkovich and Theis, Lemma 20](https://arxiv.org/pdf/0911.3712#page=15).

Each slack is constant on each pattern on its own named set. Indeed masks with the same pattern are equivalent by an even permutation fixing that set, since there are at least two unnamed outside elements to adjust parity. Its signed sum is a nonnegative combination of pattern totals. So all slacks in the signed combination are nonnegative and all equations hold. This contradicts exclusion of a negative image and proves (1).

The count is for inequalities in that affine system on physical coordinates. It ignores any input cube. Pulling an upper bound back to paired bits by subtraction would add the cube and use rows of $`O(w_R)`$ bits, generated in polynomial work in the displayed count and width. The reverse implication fails here. A signed affine combination of decoded pure inputs can equal the desired decoded integers without matching even one specified encoding as a vector of bits. Even a symmetric binary lift can inspect individual digits. This is why (1) does not price that lift.

## Boundary test on the four-bit defect

On [the original fixed-mass construction (2)](../cc-marginal-coupling/coupling.md#one-deficit-for-all-blocks) at `40d790857fd93590e367000b2fee15cab73212bc` let $S$ be its designated cut, $D$ the disjoint negative mask and $R$ its mask size. The sole negative mass is $`-1`$ on $D$. By [the pinned reserve formula](../cc-marginal-coupling/faces.md#integer-pairs-with-reserves-on-every-tight-mask) at `dcfbbe83a916dd0e71924ed84f5ec98a252b0b6c` the tie law has large weight on every mask meeting $S$ once or twice. The defect changes each by at most one.

If $`|S|\ge R`$, any pattern on fewer than $R$ labels agreeing with $D$ leaves an unnamed element in $D$ and another in $S$. Swapping them pays the negative atom. All proper pattern totals are therefore nonnegative, enough for both symmetry arguments. If $`|S|\lt R`$, the pattern requiring absence of all $S$ already sees mass $`-1`$ in that signed law. In fact **no** law with nonnegative proper patterns can have those pair totals. Otherwise computing the loss by summing $g$ of the number of hits against the nonnegative pattern totals on $S$ gives a nonnegative result. Computation by pair totals gives $`-1`$.

This pinpoints a boundary on the shared controls. The genuine tie itself always admits the original nonnegative law. Directly reading the four changed bits and generating the whole-mask list of [the earlier result](../cc-rational-ordered/boxes.md#price-and-scope) at `802ba9eeb8677bb4ef37a0ca9f6816acdd7336cf` is still permitted.

## Attribution and verification

The signed combination of slacks is classical. Compare [Kaibel, Pashkovich and Theis, Proposition 6 and Lemmas 12–13](https://arxiv.org/pdf/0911.3712#page=6) and [Braun and Pokutta, Theorem 5.1](https://arxiv.org/pdf/1206.6318#page=9) for the orbit-partition argument on polytopes. Their [Lemma 2.8](https://arxiv.org/pdf/1206.6318#page=5) cites the alternating-group theorem. We check the two-block index separately using the book statement. The application here uses the explicit full-grid signed measure and works directly on common affine equations, without requiring bounded fibers. The generator argument allows cones with arbitrary real generating families under the stated equivariance. No priority claim is made.

Run `python3 -B orbits.py`. The [replay](orbits.py) checks all four prescribed words under each of two layouts of the original four-bit construction at mask size five. The seven words with cuts of size five or six each passed all 25,931 proper patterns and the ordered-placement mass totals. One size-four cut exposed the negative pattern. All eight negative neighbors had the required bit distances and fixed masses. It checks the two-block comparison for even sizes six through 300. [Orbits.lean](Orbits.lean) verifies the placement coefficient, reassembly in common coordinates and preservation of affine rows. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The underlying group statements are external and the applications and claim on decoded pairs await independent review.
