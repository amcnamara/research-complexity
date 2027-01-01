# Disjoint winning faces from the contact count alone

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Use [the direct triple price with all ties](contacts.md). No size or width bound is needed for this result. The proof prices repeated failures of a common contact by an actual family of disjoint faces. There is also a ceiling on how far one can take the recursive probability estimate, even with arbitrary branching laws.

## Statement

For an arbitrary negative polytope $R$ on $N$ labels take $`H=H(R)\le c N^3`$ for a sufficiently small absolute $`c\gt0`$. For $`N\ge3`$ we have $`H\ge1`$ using a pure triple. Put

```math
 l=2\lceil(2H)^{1/3}\rceil,\quad q=\lfloor N/(6l)\rfloor,\qquad
 D=\frac l2\left\lceil\frac{3q^2}4\right\rceil .
```

Reserve any $`\lfloor N/2\rfloor`$ labels. Actual laws on the others expose at least

```math
                       2^D=2^{\Omega(N^2/H^{1/3})}                   \qquad (1)
```

pairwise disjoint whole winning faces of $R$. Each still realizes the complete test on the reserve by arbitrarily small further moves. Its projection onto edges there has contact count at most $H$. The count is $`2^{\Omega_C(N^{4/3}/(\log N)^{1/3})}`$ when $`H\le C N^2\log N`$. At that scale each of these faces also has dimension $`\Omega(N^2)`$ and satisfies the earlier necessary lift conditions on its own residual test. No sum of those lift costs is justified.

One can first fix a pure anchor on three further labels by applying this result on the remaining labels inside its entire winning face. More generally (1) holds with the corresponding number of available bits in **every** [residual copy](link.md#the-residual-copy) after a generic positive tight law on two-sided labels. When this number is a linear fraction of $N$ and $`H=O(N^2\log N)`$, the same exponent in order of growth is forced with every singleton frequency and **one strict physical edge order fixed**. It counts whole winning faces, distinct from the [counts of new price vertices](colors.md).

## Successive choices in the blocks

Use the [equal-sum blocks](local.md#many-choices-with-all-earlier-targets-zero) on the unreserved labels. There are three banks of $q$ blocks of $l$ labels. Use every triple of block indices from zero with sum $`\lfloor3(q-1)/2\rfloor`$ in any fixed order. There are $`\lceil3q^2/4\rceil`$ such slots. For one slot do the following $`l/2`$ times.

* Choose one physical label in each of its three blocks uniformly among those unused **at this slot**. Maximize the resulting pure triple on the preceding face, keeping all its winners.
* Retire the three chosen labels until the end of the slot.

All choices of maximizer are retained in the tree. Only the pure triples are sampled. Successive maximization is achieved by one actual law supported on the history, by successive small positive steps. Indeed every excluded vertex has a strict gap, and all comparisons within the current face are exactly the next comparisons after positive scaling.

At a current node give every unused label of these three blocks its own positive free bit. Give the retired labels in the first and second blocks constants zero and one respectively, and any constant to the retired labels of the third. In each bank give lower blocks zero and higher blocks one. Every triple from an earlier slot is permanently nonmonochromatic since the earlier index triple has an entry lower and an entry higher than the present one. Every earlier triple in this slot is tight by retirement. Other labels may be constants.

A fixed point of the parent face can therefore win at most $H$ of the candidate next steps. Each such win gives a distinct usable pattern with this one labeling, with all earlier mass tight, and positive moving mass no matter how small. There are at least $`(l/2)^3\ge2H`$ options. A point outside the parent cannot win on any child. Thus the probability that any fixed point survives to the end of the $D$ steps is at most $`2^{-D}`$, by conditioning on the full history. Every set meeting all leaf faces already has size at least $`2^D`$, even if its points are not vertices.

## Resolving all ties without touching the reserve

Take **one** law $`\nu`$ positive on all triples at all the slots, chosen to separate every two vertices of $R$ with distinct lists of those readings. Only finitely many proper hyperplanes have to be avoided. On each leaf maximize this same law, again taking the whole winning face. All the slot readings are individually constant on that face. Two such resulting faces that intersect must coincide. Indeed every reading used by either exposing law agrees throughout their union, by agreement at the common point, so every point of either wins for both laws. The probability of any one resulting face is at most $`2^{-D}`$ by taking a fixed point on it. This proves the disjoint count.

Every law used before the reserve is tight when all first-bank labels are zero and all second-bank labels one. The reserve is untouched. Small moves from any of these terminal laws toward arbitrary laws on the reserve realize its full projected test. The contact transfer uses one fixed preimage of a common point and all these tight earlier labels. In particular the [signed identification estimate](incidence.md#why-the-dimension-bound-survives-on-every-branch) gives the stated dimension at counting scale, by first using opposite pairs on the reserve. The same argument with the initial three labels colored nonmonochromatically establishes the pure-anchor variant.

In the residual copy project the whole winning face to the chosen representatives. Its contact count is at most the original one. Apply the proof just given to that polytope. The fixed-single correction of [LINK](link.md#the-residual-copy) carries its terminal and later laws into the original price domain at one common sufficiently small scale. Scores within the original face change by the projected scores up to a common positive factor and constants, and external vertices remain excluded. The correcting mass stays on permanently tight physical triples. Thus the full winning faces in the original body are the preimages in that original face. Disjointness survives, as do the reserved tests. Choosing the original law away from edge equalities keeps its strict order everywhere in the copy.

## Ceiling for the recursive use of the pattern cap

Consider **any** finite tree of successive face restrictions by actual laws, with probabilities on children summing to one at each nonterminal node. Assume each child is assigned a pattern in one current labeling and that a point can win on children of at most $H$ distinct patterns at that node. For instance use earlier laws tight on the current labeling and any number of variants per new pattern, with arbitrary positive masses on representatives. Labels and laws can depend on the full past. Empty children are excluded. There are at most $`A=4\binom N3`$ patterns per node.

The following is the upper bound for survival probability obtained by recursively using only that cap. Set $`u(v)=1`$ at a leaf. Otherwise sum $`p_w u(w)`$ over children $w$ separately per pattern, with $`p_w`$ the conditional probability. Take the sum of the largest $H$ pattern totals, or all if fewer, for $`u(v)`$. This is valid at every fixed point by induction and uses the full weights of variants within each pattern.

For $`B=A-H+1`$ and a node with current face dimension $d$ we have

```math
                              u(v)\ge B^{-d}.                         \qquad (2)
```

The consequence is that the reciprocal of this bound at the root is always at most $`B^{\binom N2}=\exp(O(N^2\log N))`$. The bound applies to **this inference** even when there are arbitrarily many optimizer walls. It is no upper bound on actual face counts or on what can be proved by using stronger geometry of the child faces.

To prove (2), induct on tree height. Call a pattern neutral if **any** child bearing it keeps the entire current face. Every point wins on every such unchanged child. If there are $t$ neutral patterns, then $`t\le H`$. At equality there can be no other patterns, as each additional child contains at least one winner. In that case take every child and use induction. The same proof works whenever all patterns are neutral.

Otherwise $`t\lt H`$ and every child of a nonneutral pattern is a proper subface of dimension at most $`d-1`$. In particular $`d\ge1`$. Put the at most $`A-t`$ nonneutral patterns in $B$ lists of size at most $`H-t`$, allowing empty lists. This is possible since $`(A-H+1)(H-t)\ge A-t`$. Use all neutral patterns and the best of these lists. If the total probability of children bearing neutral patterns is $x$, induction gives

```math
                u(v)\ge x B^{-d}+\frac{1-x}{B}B^{-(d-1)}=B^{-d}.
```

Even a child of a neutral pattern that drops dimension contributes the required first-term bound. The estimate permits changing optimizers within any pattern and at ties.

### A direct check on the histories

For a control on the local count take independent permutations of ranks $`1,\ldots,l`$ in the three blocks of each slot and take the convex hull of the resulting arrays. Put the rank of the chosen first label on the first-to-second edge, that of the second on the second-to-third edge and that of the third on the third-to-first edge. The rule defines one physical entry per edge, since any two block indices determine the third by their sum. Put zero elsewhere. A current triple scores the sum of its three ranks. Thus at a fixed rank vertex belonging to the current face there is exactly one winning next choice on unused labels. The successive winners put the next largest rank on each chosen label. Every ordered history gives a distinct face and they are disjoint. This uses only the stated triple laws and illustrates exact point counts on a local history. It does not assert a small global $H$. Even the [edge permutahedron alone](order.md#how-many-subdivisions-the-same-order-pays-for) realizes factorially many different orderings on a simplex of quadratic size. Counting regions cannot convert (1) into the requested super-counting cost.

## Evidence and comparison

[Packing.lean](Packing.lean) checks the list capacity, the averaging bound, the one-step sum over winners, accumulation of the half probability and the compensation for a dimension drop. Five printed theorems at trust zero and warnings as errors in Lean 4.19 use only `propext`, `Classical.choice` and `Quot.sound`. [packing.py](packing.py) tests 33,768 ordered slot pairs, 15,870 histories with a next choice for two through four labels per bank in the rank control, and 20,118 weighted steps for (2) with up to five patterns. Use [the commands in contacts](contacts.md#evidence-and-scope). The block identification, generic perturbation, conditional survival argument and transfer to physical prices are hand proofs.

At `3f3376a4f86bde944fa91a25a657cf7ba607685d` the [OVERLAP grid](../om-overlap/grid.md) and the [OUTER grid](../om-outer/grid.md) give stronger exponents using larger masks and hypotheses on the joint table. Here only contact count on *triples* is used, with no hypothesis on either paid resource and a complete test retained on the reserve. The fixed-single transfer is the same one already checked in [the residual copy](link.md#the-residual-copy). The block choice comes from [the local count](local.md#many-choices-with-all-earlier-targets-zero). These are internal comparisons. No external packing or concentration theorem is used. Priority and the unrestricted implication remain open.
