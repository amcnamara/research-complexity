# Overlapping affine acceptance forces a fixed error through quadratic size

**SOURCE · [source obligation](../../../../../../OBLIGATIONS.md).** At $`B=n^3`$ the general question remains open. The conclusion holds for **arbitrary overlap** through $`B\le n^2/256`$ for dyadic $`n\ge256`$, and through $`B\le n^2/1024`$ from $`n=64`$. A single word outside the entire catalogue has acceptance **above** $`1/3`$. For $`B=o(n^2)`$ the lower bound tends to $`1/2`$. There are also two sufficient conditions at cubic size.

Keep $`N=2^n`$, $`S=2^{21}n^3`$ and the [December order, gates and transformed donors](union.md#setting). One schedule law fixed before the input gives probability at least $`1/2`$ of acceptance by the deadline to every transformed donor. Each schedule's entire event on the full word cube must be a union of at most $B$ binary affine sets. Arbitrary codimensions and post-input choice of a successful branch are allowed. No independence or disjointness is imposed on the branches in the quadratic conclusion. The word can depend on the law, and the same distribution on outside words works for all laws covered by the proof.

## Results and limits

| Evidence | Consequence |
|---|---|
| [Quadratic guarantee](union.md#overlap-estimate) | A shifted Chebyshev polynomial of the hit fraction transfers the existential branch event at loss at most $`(2+9^k\delta)/(1+k^2/B)+\eta`$. Here $`\delta`$ is the earlier flat discrepancy and $`\eta`$ bounds the density of the full catalogue. |
| [Conditional ranks](ranks.md#how-ranks-enter) | At cubic size it suffices that each short consistent prefix leaves a suitably bounded expected number of hits. The proof also permits a corrected count expressed as a signed sum of affine indicators. A pairwise independent family with mean $`1/8`$ defeats the raw moment estimate. Its overcount has an exact correction. |
| [Common measurements](coordinates.md) | At cubic size, branches determined by a few forms each from a common family with limited independence also transfer. A construction with private bits satisfies the rank condition but rules out that common description of the given branches. |
| [Intersection obstruction](moments.md) | Two auxiliary laws agree closely on every labeled intersection and even on every parity, while the union probability differs by at least $`15/19`$. A rank inconsistency at order four prevents either law serving as the required uniform reference. |
| [Count obstruction](counts.md) | With the actual uniform reference and distinct affine branches, all normalized moments can match to better than $`2^{-n}`$ under an alternate law that changes union probability by $`1/2`$. One labeled branch changes by more than $`1/4`$, excluding the donor law. |
| [Verification](verification.md) and [attribution](comparison.md) | Lean checks the quadratic transfer on field rows and two lemmas in the cubic rank argument. The finite substitutions, structural reductions and examples are hand arguments with exact rational checks for the two moment constructions. Independent review and priority remain open. |

The two obstructions cannot be combined by identifying their laws. One loses the uniform affine reference. The other loses control of labeled intersections. Neither gives a distribution with the requisite small bias relative to uniform that separates this class, let alone a schedule law covering every donor and avoiding every outside word.

## What remains at cubic size

Here is a quantitative test for a proposed negative answer. Call a schedule good if the [score and partition sufficient condition](ranks.md#a-moment-under-just-the-uniform-law) holds, allowing the [low rank reduction](ranks.md#removing-branches-of-small-rank), or if the [common measurement condition](coordinates.md#condition-and-transfer) holds. Each good schedule has excess $`D(E)-Q(E)`$ at most $`a+o(1)`$ uniformly, where $`a=4/65+e^{-16}`$. If a fraction $b$ of schedule mass is outside both conditions then mean excess is at most $`a+(1-a)b+o(1)`$. A law giving every outside word less than $`1/3`$ has mean excess at least $`1/6-\eta`$ by completeness and catalogue size. It would need

```math
b\ge\frac{1/6-a}{1-a}-o(1) \gt 1/10
```

for all sufficiently large lengths. Thus up to a tenth of schedule mass can even be unrestricted. The proof has no way to force enough good mass for arbitrary unions.

The next structural question is whether a family with a large conditional rank spike must admit a low-cost correction of its count as in [the slope example](ranks.md#pairwise-independence-does-not-suffice-for-the-moment-estimate). A useful positive result would bound the corrected uniform moment in (2) with the coefficient cost in (3). A negative test should preserve actual joint binary ranks and measure error on labeled intersections. Changing only the polynomial of normalized hit count runs into the selector example.

## Tape interpretation

All randomness, including future draws, is fixed by the schedule. The deadline includes input pauses, work-head motion, all local computation and the final decision. Only the preimage of acceptance by that deadline matters here. The proof gives no lower bound on the cost of updating compressed information and no method to find the outside word efficiently. A nonlinear final decision or time condition may give many more branches. The nondeterministic guess of a small circuit and verification can use a union of point events indexed by the full catalogue. No bound on such a representation by the allowed number of branches follows from guessing one circuit per path. The result therefore restricts a proposed global certificate description, without assuming it for actual tape machines.
