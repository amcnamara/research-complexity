# How much space do independent copies of this matching seed need?

**No universal constant density.** For example, take $`t=\lfloor h/\log_2 h\rfloor`$. The largest common side $b$ achievable by pinning slots of this one $`F_h`$ to make an AND of $t$ whole $`F_b`$ seeds is

```math
b=\Theta\!\left(\frac{\log h}{\log\log h}\right).
```

The requested side of order $`\log h`$ is impossible even if the pinned edges and the matching witnesses of different copies can interact. This is a candidate for [copies](../../../../../../OBLIGATIONS.md), pending independent review. The graph argument is independent of any circuit lower bound.

## Precise bounds

Use the [designated three-slot graph](test.md) with $h$ vertices per shore, retaining its edges, numbering, padding and unused positions. Each physical slot carries a constant or one free bit. Every position in the $t$ smaller words occupies a distinct free slot, including irrelevant positions. Each word ranges independently over its whole cube. All flags in a row may be high at once. Write $`T(h,b)`$ for the maximum number of such copies obtainable **by one restriction**. Use binary logarithms.

* [Necessary, (7)](lower.md) for every sufficiently large $`b\le h`$ and $`t\le T(h,b)`$,

```math
t b\min\!\left\{\log b,\frac{\log h}{\log b}\right\}=O(h).
```

* [Sufficient, (14)](upper.md) for sufficiently large $b$ and an absolute $`c\gt0`$,

```math
t b\log b\le c h\quad\Longrightarrow\quad t\le T(h,b).
```

Thus $`tb/h\to0`$ whenever $`b\to\infty`$ and $`\log b=o(\log h)`$. When $`(\log b)^2=O(\log h)`$ the bounds give $`T(h,b)=\Theta(h/(b\log b))`$ as $b$ grows. The example at the start follows by first using $`b\le h/t`$ and then solving $`b\log b=O(\log h)`$, with a sufficiently small constant in the reverse direction. For $`b=h^{\Theta(1)}`$ the necessary estimate may only give the original slot count up to constants. Whether a loss is forced there for growing $t$ remains open.

## Why the bounds meet for small sides

1. [Test a subfunction](test.md) inside each smaller copy that is perfect matching on a 3-connected bounded-degree expander with every edge in a matching. [Minimize the free edge count](pins.md) over physical matchings. The optimum face sees precisely the logical matchings, despite any extra physical witnesses. Contracting its pinned components recovers the logical cycle spaces. Recovering stars and removing at most one shared vertex per copy gives disjoint minor models. This step makes the lower bound apply to arbitrary pins, beyond placements built from paths.
2. [Lift small regions](local.md) from all but $`O(h^{5/8})`$ vertices to integer affine moves. Cut the tree of projective linear parts by depth, then cut translated coordinate squares at the resulting scale. A small physical region cannot support a large expanding minor at constant cost. [Pruning the large branch sets](lower.md) ensures that a surviving core either lifts or already costs enough in diameter.
3. [Construct the copies](towers.md) by reserving disjoint images of squares under powers of a hyperbolic matrix. Rotating the smaller grids to its eigenvectors makes each move depend on one transverse row and a wrap choice. This bounds congestion even with logarithmically many levels. A [constant change of scale](transfer.md) realizes the traffic on exactly the available slots. [General minor universality](upper.md#larger-grids-and-the-precise-use-of-minor-universality) suffices in the remaining large-grid regime.

## Separate reader consequence

[CHECK at d01d2589](https://github.com/amcnamara/research-complexity/blob/d01d25898d7fe809037b934fecd1343c11f7f01c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-signed/review.md) confirms the **earlier** packing (8) and signed (9) on ordinary repeated lists, conditional on [exact positive (18)](https://github.com/amcnamara/research-complexity/blob/eee7aa28dc27d37e6f90f2fbe83a5ec84920aa05/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-arity/result.md#the-quantifiers) on sufficiently large smaller sides of this same sequence. With reader NOT cap $q$ and $`x=h/2^q`$, the reviewed scale is $`H_{\rm old}=x/(q+1)^{17/16}`$. That verdict remains separate from every new step here.

Under the same premise, [the new deduction (16)](readers.md) uses the better of the two available sides,

```math
H=\max\{H_{\rm old},x/\log(2+x)\},\qquad
d\le\epsilon H\ \Longrightarrow\ \log(s+2)=\Omega(H)
```

for sufficiently large $H$, span $d$ and total gate count $s$. The new packing precedes all coins and allows arbitrary circuit redesign. It rules out guaranteed polynomial recovery from order and range alone at logarithmic span when $`x/(\log N\log\log N)\to\infty`$. For $`h=N^{\Theta(1)}`$ within the selector range and $`x=O(\log N\log\log N)`$, extracting one of $`\Omega(2^q)`$ independent whole copies by pins leaves at most logarithmic common side. Such a block admits a polynomial positive circuit. This limits the extraction argument. It leaves the general recovery question open there and gives no new ordinary NOT budget for HALF-CLIQUE or K3.

## Decision and checks

The first independent tests should challenge [the minimum face and shared vertices](pins.md) and [the simultaneous traffic count](towers.md#counting-every-visit). A distinct next question is whether projections that reuse each input a bounded number of times still obey (7). [A two-use example](pins.md#shared-contracted-vertices) already defeats the minimum-cost step. A positive preprocessing circuit likewise need not provide one physical edge per logical bit.

The [verification record](verification.md) gives finite controls, partial Lean coverage and replay commands. The [source comparison](comparison.md) distinguishes the alternate family at `9534a85d2` and the public minor and wiring guarantees. Priority is unresolved.
