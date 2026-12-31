# Exact comparisons after the precision graph

**Decision.** The [prescribed approximation](patches.md) misses open apex patches even with a substantial class of added exact comparisons. A single further layer of comparisons of shared sums needs at least $`\binom{k}{\lceil k/2\rceil}`$ physical maxima for $`k\ge3`$. More generally, in a fixed number of stages, if the possible comparison directions at each added maximum in its stage span $`o(k^2)`$ dimensions after fixing earlier stages, exact coverage requires

```math
                         2^{\Omega(k/\log^2 k)}
```

added physical maxima. Within a stage the graph can be deep. This is a restricted lower bound. A comparison can have high-dimensional suppliers, and the number of stages needed for small spans is unrestricted in $L(k)$.

## What is being counted?

Use the [sprint model](../../../../SPRINT.md). Start with the entire precision graph at any fixed $B$, keeping every physical maximum. Allow any further initial collection of subgraphs each using at most two raw prices and zero. All these gates count, even when discarded. In the lower estimate we can afford to give this collection away for free. Wires from it, the raw prices and zero may be reused without limit in the rest of the graph.

Group the remaining physical maxima in a topological succession of $l$ stages. Additions are unrestricted, with the usual physical cost. At the start of a stage consider an open region where all previous wire faces are fixed points. Freeze those slopes, using the **same** slope at every use. For a maximum in the stage take the differences of its two child slopes as a common price varies through the region where both children have point faces. It suffices to use prices where all earlier wire faces in this stage are also points. Include maxima even when bypassed or unused.

Suppose for stage $j$ all these rows together belong to a union of $`m_j\ge1`$ rational linear spaces, each of dimension at most $`R_j\ge1`$. The spaces may depend on the earlier frozen choices. Require the stated bounds for every such preceding region, with one cover of rows valid simultaneously on that region. One can always cap $`R_j`$ at $`1+k(k+1)/2\le k^2`$. We use the dimension of the linear span through zero.

* A stage of $g$ comparisons of sums of frozen wires has $`m_j=g`$ and $`R_j=1`$ when nonempty.
* One space per physical maximum always suffices if $`R_j`$ bounds the span dimension per maximum. A useful sufficient bound for one maximum is one plus the number of its distinct earlier maximum ancestors **in that stage**. Indeed, choose the first child everywhere as reference. At a maximum the actual slope differs from the first child's actual slope by zero or the second-minus-first child row. By induction the error from the reference belongs to the span of the reference comparison rows at the maximum and its ancestors. Additions preserve the corresponding spans. Applying this to the two children proves the bound, including sharing and repeated uses. Unattainable formal choices are unnecessary.
* Several maxima may use the same space. A space is a mathematical bound on variation, with no separately charged gate. To conclude a physical cost below we use one space per actual maximum.

## One region for the whole middle layer

Take $`k\ge3`$, $`t=\lceil k/2\rceil`$. Put $`S_0=\{x:|x|=t\}`$. On the whole cube prescribe the quadratic gap

```math
 H_x\cdot w=(t-\textstyle\sum_i x_i)(t-\textstyle\sum_i b_i x_i),
 \qquad H_x=e-c_x .
```

For the $`b_i`$ sufficiently close to one the gap is zero precisely on $`S_0`$ and strictly positive elsewhere. The apex price is $`t^2`$, the single prices are $`t+(t-1)b_i`$, and the pair prices are $`-b_i-b_j`$. These affine functions of the parameters are nonzero and pairwise nonproportional because $`t\ge2`$ and their variable sets are distinct. Every distinct vertex difference within one initial wire reads at most two coordinates. Avoid its equality by deleting a proper hyperplane of parameters, for all such differences together. This leaves a common contact with a full open neighborhood of fixed point faces for the entire initial collection.

Every $`x\in S_0`$ now has a simple patch in that neighborhood, obtained by adding a small positive multiple of its Hamming distance to the gap. One further comparison of frozen sums can cut at most one such wall on a relatively open set, since its fixed nonzero row must be proportional to $`H_x`$ and these lines are distinct. A zero row gives identical slopes. A finite union of proper cuts cannot cover an open patch. This proves the single-layer count. It also proves that even an arbitrary final stage needs $`m_l H(R_l)\ge|S|`$ if its input region still meets the walls of a contact set $S$ as above, by the individual-line count in [the level argument](levels.md).

## Keeping a common region through a stage

At the current contact the apex gaps vanish on a set $S$ and are strictly positive outside. All earlier wires have fixed point faces in an ambient neighborhood. For the next stage take the simultaneous spaces above. Use $`H(R)=1+R2^{\sqrt{2R}}`$ and $`G(k,m,R)`$ in [equation (4)](levels.md#simultaneous-choice-and-number-of-levels).

If $`|S|\gt mH(R)`$, apply [the level bound](levels.md) to obtain $`S'`$. Add a sufficiently small positive multiple of the sum of the squares of the defining affine level equations to the current gaps. This is a price change since the square of a linear form with constant term is quadratic and $`x_i^2=x_i`$. The gaps now vanish exactly on $`S'`$. This step keeps the earlier choices and can be arbitrarily small.

In the orthogonal complement of $`\mathop{\rm span}\{H_z:z\in S'\}`$ there is a relative neighborhood of this new contact preserving all strict gaps and earlier faces. Each **nonzero** possible comparison row in the stage cuts a proper hyperplane there by (1) of the level bound. Only finitely many rows arise, even when their covering spaces are large. Move within that neighborhood to avoid all these hyperplanes simultaneously. In physical gate order every addition then has a point face, and at every maximum either the child values are different or the child slopes coincide. Thus all faces are points, and they stay the same on an ambient neighborhood by finiteness. This argument needs no prescribed witness and no independence between suppliers.

The construction can continue with at least

```math
                |S'|\ge (|S|-mH(R))\,2^{-1-4G(k,m,R)}
```

tied words. After the last stage, a surviving label gives a relatively open missed patch by the same Hamming perturbation and deletion of all proper within-wire equality hyperplanes, including those for inactive vertices. Since every movement can be confined to an arbitrarily small neighborhood of the original middle-layer contact, another original label has arbitrarily small positive gap compared with the norm. Both signs of a sufficiently small height change preserve the physical choices.

The same induction can start on the family $`S`$ in [equation (2) of the defect proof](patches.md#a-common-segment-transverse-to-many-walls). The coefficients $`z_i`$ there still vary in an open set, with a different variable set for each price. Thus even additional two-coordinate subgraphs can be made linear around that common contact. At the contact itself the same midpoint estimate holds before the Hamming perturbation. By continuity all the subsequent movements can be taken inside the region where the **original** defect exceeds $`2^{-40}`$ times the prescribed normalized error. This gives the same restriction test starting with $`\binom{k-r}{r}\ge 2^r`$ words for $`r=\lfloor k/3\rfloor\ge1`$, so even this one part of the original error region suffices for the asymptotic bound.

## The price of the repair and its limit

Write $`a_j=m_jH(R_j)`$ and $`b_j=2^{1+4G(k,m_j,R_j)}`$. For exact coverage and $`l\ge1`$,

```math
 \binom{k}{\lceil k/2\rceil}
 \le \sum_{j=1}^{l} a_j\prod_{i\lt j} b_i.                            \qquad (3)
```

Indeed if the current count exceeds $`a_j`$ there is a restriction losing at most the stated subtraction and factor. At or before the last stage the count must be at most the corresponding $`a_j`$, or a patch survives. Substituting backwards proves (3).

For fixed $l$ let $`R=\max_j R_j=o(k^2)`$ and $`m=\max_j m_j`$. The initial count is at least $`2^k/(k+1)`$. The term $`\sqrt R\log(2+k/\sqrt R)`$ is $`o(k)`$. If $`\log m=o(k/\log^2 k)`$ along a subsequence, then $`\sqrt{k\log(16km)}\log(k+1)`$ and $`\log(16m)\log(k+1)`$ are also $`o(k)`$. Thus the right side of (3) would be $`2^{o(k)}`$. This excludes every such subsequence, giving the asserted exponential rate. In particular a polynomial number of comparisons per stage at any fixed maximum depth after the initial collection cannot suffice.

For a growing number of stages the same argument rules out polynomially many spaces if

```math
 \sum_{j=1}^{l}
 \left(\sqrt{R_j}\log(2+k/\sqrt{R_j})+\sqrt{k}\log^{3/2}(k+1)\right)=o(k).
```

**First missing implication for unrestricted cost.** A small physical graph need not come with a decomposition having such a sum. One can always put all remaining comparisons into a single space of full dimension, or use many stages of dimension one. To deduce a general lower bound by this route one would need to bound the cost of the restrictions after possible redesign, or charge graphs for preventing cheap restrictions. None of the estimates here does that.

## Controls

The [last-comparison control](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check-wall/review.md) allows the same terminal maximum to change its row through its two shared suppliers. Equation (3) prices the variation **before** counting a last fixed row. It never infers a bound from the number of possible terminal labels. If there are several witnesses, the argument excludes all actual rows simultaneously up to and including the first possible nonpoint face. A propagated tie cannot create an earlier nonpoint face.

The [folding padding](../../../../TRANSFER.md#failure-test-for-b) can have exponentially many irrelevant breaks. On two raw coordinates all such subgraphs are allowed at the start with arbitrary depth and multiplicity. A fold using additional varying suppliers belongs to the remaining stages and must satisfy the same hypotheses as any other comparison. No enumeration of breaks or pruning premise is used.

Adding maxima to the [precision graph](patches.md) adds a Minkowski summand $T$ to $P$ when all old maxima are retained once. Then $`(P+T)\cap(P+T+C-e)\supseteq Q+T`$, so the old upper error still holds. At a missed simple patch the exact identity still fails by the midpoint inequality on a sufficiently short height segment. Its length can depend on the entire repair. The quantitative lower defect for the original graph need not persist.

## Attribution and replay

The published pair graph and the reviewed qualitative failure are credited in [the patch argument](patches.md). Squared affine exposures occur in [Kaibel and Weltge, Lemma 1](https://arxiv.org/pdf/1307.3543v6#page=2). The [earlier project depth comparison](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md#removing-one-layer) uses a weighted square to remove an affine layer while projecting a summand. Here the claim is a failure of all-wire coverage, including arbitrary-depth stages controlled by spaces of changing rows. [The counting proof](levels.md) records the separate random matrix comparison and Lean scope. Geometric induction, physical accounting and asymptotics are written proofs. Neither priority nor independent confirmation is claimed.

The comparison used the published program index for the assigned controls, semantic searches on correlation faces and sparse matrix rank, and academic reference and citation lookups on 31 December 2026. The local snapshot had arXiv release 316 through December 29, the November 10 CS citation subset with citing year at least 2020, and July Crossref links. Queries covered arXiv 1307.3543, 1602.04485 and 1806.04988 and DOI records 10.1007/s00454-014-9655-9, 10.48550/arXiv.1602.04485, 10.1137/1.9781611975482.58 and 10.37236/8092. Outgoing references were incomplete and the last DOI lacked a local citation identifier. A broad abstract query exhausted temporary database space. Targeted title and identifier checks and primary text reads were used. Editions and citing works were not exhaustively reconciled.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-build
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Restriction.lean")
node graph/github_math.cjs "$D/levels.md" "$D/repairs.md"
```
