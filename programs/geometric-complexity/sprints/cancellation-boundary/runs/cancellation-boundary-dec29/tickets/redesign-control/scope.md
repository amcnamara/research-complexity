# What the shared witness cost measures

RED · [Redesign](../../../../../../OBLIGATIONS.md) · Candidate counterexample · 29 December 2026

**Decision for BRIDGE, CROSS and RED.** Retire the inference from a high witness cost on a specified lift to a high cost for the pair of polytopes. Keep the sufficient implication in [R2](../../../../../../SECOND-LOOK.md). The counterexample already occurs with a simple bipartite perfect matching graph and all signed objectives.

## Main comparison

On the [independent-exit face](result.md#a-face-with-independent-exits) of $m$ triples, use a box $A$ of [paired segments](../../../../../../PROBES.md) and the target $P+A$. Count $`K=\sum_i(f_i+1)`$ for common domains with $`f_i`$ inequalities and free equations. Each vertex of $P$ gets an affine translation witness on each domain. The common domains may themselves be lifts.

* [Two linear observations](result.md#two-observations-of-the-same-lift) of the same graph have the same image, maximizing label sets and tie multiplicities. Let $k$ count consecutive visible third products from the start, including all $m$ when none are hidden. The respective minimum costs are $`\Theta(m)`$ and $`\Theta(m+2^k)`$. Each presentation uses $O(m)$ arcs and $`O(m\log(m+1))`$ sparse bits at unit scale. The same separation holds with $P$ itself in matching incidence coordinates.
* The second observation forces a [matrix of signs](rank.md) on common witnesses. The first forgets the coupling that forces it. A hidden third product permits a uniform state split. Even the second observation allows linear cost per vertex when the domains can vary with that vertex.
* [Adding the same box](result.md#matching-common-addition-and-coordinate-controls) can activate the expensive observation. Appending it as an explicit product stays cheap. Simultaneous invertible changes to XOR coordinates preserve $K$. Both observations already require exponentially many exact optimizing points for the box.
* At unit scale and full visibility, every fixed total absolute projection error below $1/2$ preserves the exponential bound. At $1/2$ one reset suffices for linear cost. [The error calculation](precision.md) keeps feasibility and summand coverage exact.

**First missing implication.** A new lift need not admit any bounded affine observation recovering the old signed state. An intrinsic test would need to force such observations across the allowed replacements, or pay for recovering them. The first adverse check for a proposed transfer is to apply it to the cheaper observation with all third products visible. A second is to permute one hidden layer between the two ends. This argument leaves open the full three-port hull with competing row pairs and the minimum over arbitrary lifts.

## Two separate restrictions on redesign

1. [Fixed binary flags](flags.md). For the table scoring each mixed triple at $-1$ and each constant triple at zero, $r$ triples with up to $k$ bounded affine exceptions to distinct terminal readings need exactly $`2^{r-k}`$ alternatives, even at uniform error below $1/2$. A single interior edge suffices per exception. The range condition on every feasible matching is essential to the lower test. This concerns fixed flags. The optimized-price extension separately assumes the cited price bound.
2. [Prices on a fixed grid](grid.md). In the affine menu model the dimension of edge prices remains nearly full with polynomial resources and arbitrary convex addition at the stated scale. A continuous nonlinear map can recover the price list on the same grid from one scalar. Its precision and max gates are charged. The gate lower bound applies to list recovery. The [chain argument](dimension.md) supplies the local slope estimates. The stronger exact price results, real-box estimates and menu construction are credited with revisions [in the comparison](grid.md#what-is-already-known).

## Proof status and replay

The general results are author proofs. There is no independent review of this ticket. [Shared.lean](Shared.lean) checks the exact inequality factorization and sign-matrix count, including selection of different pieces for different columns. The path forcing, matching equivalence, estimates with error and the two other restrictions are hand arguments. A useful independent check is whether fractional preimages can avoid the forced signs, especially after the final states merge.

From the repository root run the four finite controls below. The [Lean command](rank.md) uses the sibling Mathlib build.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/redesign-control
for file in checks flags minors grid; do python3 -B "$d/$file.py" || exit 1; done
node graph/github_math.cjs "$d"/*.md
```

[Checks](checks.py) cover signed ties, matching enumeration, masks, error and Gram matrices. [Flags](flags.py) checks local signed tables and range violations. [Minors](minors.py) and [grid](grid.py) check scales, rank reconstruction examples, integer probes and price recovery. Finite tests do not establish asymptotic claims.

## Comparison and coverage

The [experiment](../../../../EXPERIMENT.md), R2 and paired probes were read against `f912ae246ad7765b88905ca8f86444903dc6d1a4`. [Affine containment certificates](https://arxiv.org/pdf/1903.05214v1#page=4), [compact evaluation of piecewise affine policies](https://arxiv.org/abs/1801.06751) and [layered automaton flows](https://arxiv.org/pdf/1306.3119v1#page=6) supply nearby models. Here the cost counts shared inequalities and pieces while fixing the receiving map. Neither evaluation time nor ordinary extension size alone is that cost. See the linked proofs for the rank, matching exchange, maximal minor and Gaussian comparisons.

Search covered the internal program records and the [academic index](../../../../../../../../graph/knowledge/README.md#coverage-and-attribution), including affine decision rules, matching signatures and delta-matroids, flow formulations and approximation rank. The Cornell arXiv 316 supplement, filtered S2AG CS v2 of 10 November 2026 and July 2026 Crossref links have different coverage. Local S2AG citations start with 2020 citing papers. Primary preprints and selected citation lists were checked. OpenAlex access and reference coverage were incomplete, and Semantic Scholar throttled two lookups. Later versions, unmatched citations and priority remain open.
