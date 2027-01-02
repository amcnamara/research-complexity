# How much the same required corner can share

PARABOLA · [slack](../../../../../../OBLIGATIONS.md) · author candidate. **The number of intersecting proper embeddings cannot serve as a multiplier on their individual prices.** One preimage per required word suffices in the constructions below. The superpolynomial lower bound for the full [partial coloring](../../../../MODEL.md#the-registered-test) remains open.

## The test that decides the overlap argument

Use $`m=3r+2`$, $`R=2m`$, $`r=2s`$ and $N$ bits at size $R$. Write $`p_s`$ for the smaller grid price. In the [four-cycle construction](crossings.md) at `a7ba3a4553fee305b3237cf906459a92a0477cf7`, every smaller signed word has a physical image with **$`2^{3s-1}`$ distinct unordered pairs of matching descriptions**. The component cuts lie in the intersection of the two different tight families in every description. All the images of smaller required words remain genuine with **each** description. The same average array gives the same physical word once its encoding is fixed.

Even allowing any of the three cycles on each four-block, arbitrary orientations and controls, and arbitrary perturbations invisible on the common cuts within the stated radius and mass, the joint cube price differs from $`p_s`$ by at most $`O(N)`$. The reflected polytope prices are likewise within an additive $`O(N)`$ of one another. Each joint price is within constant factors of its corresponding smaller price. The optimized shifted tables have the additive comparison. A branch using one smaller witness can absorb the whole family and zero all previous slacks there. The amount paid for that witness is unknown.

The [earlier rank control](../cc-parabola/decision.md) at `c0d2bc594e696dccf9a84a81fc04ce897cfdddf9` allowed a high rank in one physical slack. Here the repeated resource can be the **entire** smaller separator. Counting different explanations of its input does not require different physical inequalities. A charge of one genuinely expensive residual problem could still succeed.

## Scope beyond the example

Starting with a full witness at size $R$, one can keep one copy and add the following costs. In each case the inherited slacks on the routed required words depend only on one selected quadratic, with a possible safe bypass. The added inequalities can have other dependencies.

| Inputs covered | Additional cost | Argument |
|---|---|---|
| Any paid choice of a cut family given by constants, bits and complements that contains all violations, with the section's coefficient bound | $`O(C+N\log^2(2R))`$ for a choice costing $C$ gates | [Bounded moment trades](section.md) · `72dd088bc2b1925942626cdeb4bd0d6a0f18fd4c` |
| Small perturbations of mixtures over all pairings within fixed pools, including relabeling the pools between words | $`O(N\log^2(2R))`$ | [Forced opposite pairs](pairings.md) · `88eafd27d8251cad4c9647625f55fa732e057f18` |
| Small perturbations of the convex hull of **all permutations** of the proper center, even changing pools within one mixture | $`O(m^7 W_R^2)`$ for unsigned width $`W_R`$ | [Quadratic tests on each cardinality](pools.md) · `cbc6f8608ecaf3a3d8e2aca185452776aa586649` |

In the last two rows small means within $`2^{-w}`$ in normalized maximum pair distance for unsigned width $w$ at $r$. On those regions alone at mass at most $`D_0 2^{3w}`$, the proper construction's scale, one size $`m+2`$ separator plus the indicated overhead suffices. The required inputs include arbitrary real genuine mixtures whose observations lie on the grid. All words outside the regions, including negative encodings and zero, retain the full test in the full redesign. The embedded grid preserves both promises and the free gap exactly. On extra free words in the neighborhoods the branches may accept. In products a single shift is chosen after redesign. The [direct restriction](crossings.md#the-whole-smaller-promise-at-the-same-corners) preserves the common winner, ties and strict losses. There is no new bound on the unrestricted direct price.

## What would change the decision

Test the one remaining section itself. Fix the coordinate order and consider the signed coefficients of a single quadratic, with the cone of [literal readings](section.md#the-cone-of-readings) required and negative evaluations forbidden. The first adverse case is the [exposed face](crossings.md#what-a-genuine-reading-forces), where two saturated coordinates permit the single smaller reading. A new lower argument would need to charge distinct inequalities **inside** one such representation or establish a cost that remains after arbitrary simultaneous recoding. The multiplicity calculation on the tested overlaps is settled without either result.

All four notes specify their checks and scope. Eight Lean declarations verify local algebra and positivity implications. The incidence, asymptotic, linear-lift and recovery arguments are hand proofs, with finite Python controls. See the [source comparison](section.md#checks-and-provenance) and [further coverage and limitations](pools.md#checks-and-comparison). No independent verdict or priority claim.
