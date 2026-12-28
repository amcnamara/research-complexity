# Three disjoint paths and chains of matched stars

LOCAL · [first reduction](shorten.md) · candidate hand proof

**Lemma.** In a simple subcubic graph let a link be three internally disjoint paths of length three between two distinct vertices. There is a common projection to a simple subcubic graph plus a set of extra edges such that the following holds. If a subsequent map cancels every closed walk of length at most five of the simple part, it cancels all original closed walks through length five and makes the three paths of **every** original link equal after reduction. The extra edges can be mapped arbitrarily respecting endpoints and reversals. The projection has bounded fibres, bounded edge lengths and bounded degree, with effective constants.

We use the convention of [the first reduction](shorten.md) for mapping edges to walks. There are no prescribed colours. Requirements here are imposed even on links that are irrelevant to a particular sentence.

## A disjoint first family

Each end of a link is the centre of a star with its three neighbours as tips. These two stars are disjoint. The middle edges form a perfect matching between their tips. Extra edges are allowed. Take a maximal collection of links with pairwise disjoint **vertex sets**. In each selected link identify the two centres and identify each matched pair of tips. Simplify loops and parallel edges throughout. This fold, unlike the earlier contractions, may identify nonadjacent vertices. Each resulting star is subcubic. A joined tip has its centre and at most one further incidence from each old tip. The original link now has three equal paths after reduction.

Consider any other link. As soon as it uses a selected middle edge, one path shortens and all three paths become equal modulo closed walks through length five. So assume it avoids all such edges. We may also discard links with endpoint images at distance at most two by the same argument.

**Intersection rule.** If the link meets a selected star, it uses that star in full at one of its ends. A selected tip cannot be an endpoint, for that would use all three of its incident edges including the forbidden middle edge. A selected centre cannot be internal, since an internal vertex on a length-three path is adjacent on the path to an endpoint, which here would be a selected tip. A selected tip used internally must use its spoke, since it has only one available edge besides the spoke and the forbidden edge. This forces the centre, hence the whole star. By maximality, at least one endpoint star of every remaining link is selected.

The other end is either another selected star or a star entirely outside the collection, called external below. Two ends on opposite sides of the same selected link have already been identified, so those links were discarded. Others still have disjoint endpoint stars and their matching survives. In the following argument count incidences before simplification when referring to the original side of a selected star.

## External stars

Every external centre has only external neighbours. Each of its tips has a neighbour that is a selected tip, by the matching to a selected star. Hence no external centre is a tip of another external star. Suppose two distinct external centres share a tip $u$. Its three neighbours must be these two centres and a single selected tip. In particular both external stars are matched to the **same original selected side**, since that selected tip belongs to just one selected star before folding. Each tip of that side has only one incidence left after its spoke and selected matching edge. These three remaining incidences force the same three external tips and the same matching in both cases.

Merge external centres with identical tip sets and simplify. Such a common tip already has both centres and its selected neighbour, so the identification cannot raise a degree. Distinct resulting stars, including the folded selected stars, are now vertex-disjoint. A link retained above still runs between two such stars by a perfect matching. Links using identical matchings on the same two stars need only be handled once.

Each star can have at most two distinct partner stars, since each tip has at most two incidences available for matchings. If two different matchings occur to the **same** partner, they differ at some tip on each side, precluding another partner at either star. Their union contains at least five different matching edges. With six spokes these eight vertices therefore have at most $`3\cdot8-2\cdot11=2`$ edges leaving. Contract this whole pair. All its links collapse. The remaining matching pattern on stars is a simple graph of maximum degree two, consisting of paths and circuits, as well as possible unused stars.

## Where to cut a long chain

An internal path star or any circuit star uses every incidence. Each tip meets its own centre and one tip at each adjacent star, with no other exits. Each internal transition along the chain uses the indicated matching.

* On a path cut every link with at least six other links before it **and** at least six after it. A path without such a cut has at most twelve links.
* On a circuit of at least seven stars cut every link. Contract a shorter circuit entirely, since it has no exits.

A cut removes its three matching edges for now. **No simple cycle through length five uses a removed edge.** In a path a cycle that short cannot reach an end from the cut. In a circuit it cannot wind around, since this requires at least seven transitions. Number the consecutive stars by integers, lifting indices in the circuit case. The putative cycle has a maximum and a different minimum index. At either extreme the trip in and out uses different matching edges, since the cycle is simple. It needs two different tips at that star and at least two spoke steps between them, as each tip has only one edge towards the next inner index. Thus at least four spoke steps and two transitions are necessary. This argument uses no agreement between matchings beyond the fact that each is a bijection.

Every remaining path segment has at most thirteen stars. Fold each segment by identifying all its centres, and identifying the three tip positions along the successive matchings. On a path the positions are unambiguous. Each tip position has at most two unused incidences in all, one from either end for a nontrivial segment. The simple quotient is again subcubic. This covers the single-star case as well. Call the resulting simple graph $Y$.

## Restoring the cut links formally

For each cut add **one** extra edge between the images of its two centres. Map each removed matching edge to the walk from its tip to the first centre, along that same extra edge and from the second centre to its matched tip, using the appropriate orientation. Map the inverse by reversal. The spokes exist in $Y$ at the ends of a cut. The three paths of that link all reduce to precisely the extra edge. A link folded within a segment has all three paths reducing to empty. This also covers coincident copies of the matching. No condition on the extra edges is needed beyond coherent substitution.

For the short walks, before the cuts all maps send steps to steps or points. A closed walk of length at most five at the cut stage splits into simple cycles of that bound and retracings, by splitting at repeated vertices. The simple cycles avoid removed edges and each maps to a closed walk of length at most five in $Y$. The retracings cancel even across a cut by the inverse convention. Thus the short walks used to discard earlier links are still valid. This proves the lemma.

For explicit loose bounds the first fold has fibres at most two and the external twin merge at most two. The isolated pair contraction costs at most eight. Short circuits use at most 24 vertices and each segment at most 52. One can multiply these five bounds. The edge walks have length at most three and at most two extra edge ends occur at any vertex of $Y$. Unbounded chains therefore do not require unbounded fibres. These bounds refer to the projection before the final replacement.
