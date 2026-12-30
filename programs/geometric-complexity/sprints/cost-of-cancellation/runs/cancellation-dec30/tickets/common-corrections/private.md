# A full ambient control with cubic rank in separate selector blocks

**Author control.** Choose any one primary partial permutation and weight matrix of [the original test](../permutation-masks/local.md#1-a-tractable-binary-reference) at `afd67fedbbd6468ca39437bf49dc89e11bb2c117`. The following tractable support retains all true winners, gives the correct primary value and individual slacks, and enforces selector overlap and all within-side McCormick implications on its **whole primary face**. For any implementation with separate selector blocks as specified below, any one linear section and any compatible choices on a constant fraction of the secondary arrays, the joint correction rank on the primary ties is at least $`(1-o(1))b^3`$. A particular such implementation attains this order with leading constant one. This is a comparison for a class of graphs.

## The face in all coordinates

There are $b$ selectors, $b$ left and $b$ right labels. Write $`S_i`$ for the matched left singleton or the empty set at selector $i$. In a word with that selector, the left and right sets are denoted by $L,R$. Use the standard unit singles and the four pair bounds of the [McCormick body](../incident-pairs/cuts.md#costs) at `f31a422817bb69cd07500c71efc079ea02c1b908`. Define a polytope $K$ by taking the convex hull over all selectors of the following three branches.

* Take $`L=R=\varnothing`$.
* Fix $`L=S_i`$ and let the entire right group be a complete McCormick body.
* Fix $`R=[b]`$ and let the left group be a complete McCormick body with all singles of $`S_i`$ equal to one.

All other entries are the products with fixed bits, hence affine. This includes every selector pair, every selector-payload pair and every cross-side entry. Fixing a left single to one identifies its incident pairs with the other singles, leaving the smaller complete body. Write $w_0$ for the fixed primary price and $`P=4b^2`$ for its value.

Indeed the winning binary words at one selector have either empty right set with left contained in $`S_i`$, full right set with left containing $`S_i`$, or proper nonempty right set with left exactly $`S_i`$. All are present. Every point of $K$ scores $P$ because the primary price ignores both same-side pair lists and the free singles cancel in the other entries. All required binary words remain extreme by the unit box. On each branch every within-side pair is bounded by both corresponding entries at the one selected selector. All other selectors give zero readings. All linear selector-subset inequalities in [the overlap test](../incident-pairs/nested.md#a-linear-strengthening-and-a-counterexample) follow. They and the individual inequalities survive convex combinations. The fractional triangle with half singles and zero pairs is possible in the right branch. We have not required the exact binary face.

To realize $K$ as the full primary face of one global support, use selector-pair price $`w_{12}`$ and $`\tau=w_{12}/(w_0)_{12}`$ for $`b\ge2`$. Here $1,2$ are selectors, $`(w_0)_{12}=-2P`$. Put $`y=w-\tau w_0`$. Use

```math
\max\left(P\tau+h_K(y),\ (P-1/2)\tau+C[-\tau]_++\sum_l |y_l|\right),\qquad C=2P+2\sum_l|(w_0)_l|.
```

The second branch is a support and loses strictly at $w_0$. Every losing original word has primary value at most $`P-1/2`$. With one selector any positive loss includes an entire weight at least one. With another selector count the selector penalty alone loses at least $P$, all selector-payload prices are nonpositive and the positive payload sum is below $`2b^2`$. For a losing word $v$, $`P-1/2-C\le w_0\cdot v\le P-1/2`$. The second branch therefore dominates $`w\cdot v`$ for either sign of the scale. It follows that every original word belongs to the global polytope, and all their primary slacks are unchanged. No other primary price must be served by this control. The guard costs $`O(D)`$ and contributes no backward coefficients through the strict first choice.

## Physical scope

Use a maximum tree over the scores $`y_i+H_i(y)`$ with $`y_i`$ the selector single price. Each $`H_i`$ is a separate homogeneous graph for the corresponding three branches, excluding the selector price. It sees no selector singles. Arbitrary redesign, biases removed by recession, affine wiring and sharing **within** a block are allowed. Every price enters through the common linear centering. There is no sharing of nonlinear operations between these blocks in this comparison. In particular, if $`g(B_b)`$ is least signed support cost on one complete block, this architecture is available for $`O(D+b\,g(B_b))`$ physical maxima, by restricting to smaller bodies when needed. A smaller block is the projection to those labels, with its support given by padding zero prices.

At the primary price all these homogeneous blocks and the maximum tree tie. At any open execution for a requested word, the selector chosen by the tree must be the specified one. This follows from the partial derivatives in the selector singles, unaffected by centering. On a through-minus-before comparison, both endpoints have that selector. The tree coefficients are identical and the other selector blocks receive zero. Thus each column has support entirely in the designated block of primary ties. This holds for arbitrary compatible resolutions of persistent ties, including fractional choices, because selector derivatives are unit vectors and the tree weights are nonnegative and sum to one. This conclusion also holds for the dummy four-word combinations.

## What the unpriced target pairs require

Use [the secondary cells](../incident-pairs/nested.md#second-prices-on-both-sides) as in [the signed split](split.md). Here $`p=\lfloor b/\log b\rfloor`$, $q=b-p$. Fix any subfamily of density at least $`\eta\gt0`$ among all length arrays. For a nondummy selector on either side there are $`n=q`$ or $`n=q-1`$ variable targets. The latter excludes a fixed matched target. Choose one variable target $j$. Project its actual through-minus-before differences onto the $n-1$ pairs with the other variable targets of that side. The projection is the vector of bits indicating the targets earlier than $j$. At a length tie allow **either** orientation, even chosen using all the other data.

Let $a$ be the affine dimension of this projected family and write $`c=n-1-a`$. We claim $`c=O_\eta(\log b)`$, uniformly in the target, group, family and tie orders. Put $`\alpha=\eta/8`$. For some length $l$ with $`\min(l-1,p-l)\ge\alpha p`$ the conditional density given $`\lambda_j=l`$ is at least $`\eta/2`$ for large $b$. Otherwise the discarded end intervals and the retained interior could not account for density $\eta$.

Choose $a$ coordinates distinguishing the affine span by row reduction. On each of these pivot coordinates the level and earlier-bit data have at most $p+1$ possibilities, since only equality admits two choices. Once the pivot bits are known, the other bits are determined. Each of the $c$ remaining levels then has at most $`M=\max(l,p-l+1)\le(1-\alpha)p`$ choices. Ignoring unrestricted cells elsewhere gives

```math
\eta/2\ \le\ (1+1/p)^a(1-\alpha)^c .
```

Taking logs and using $`a/p=O(\log b)`$ proves the claim. This is the pivot argument of the subspace bound attributed to Odlyzko, compare [Eberhard, Lemma 4.3, p. 13](https://arxiv.org/pdf/2008.01223v2#page=13), [journal](https://doi.org/10.1007/s00493-020-4657-0). That version uses independent balanced variables over finite fields. Here the affine span is real and tied bits may depend on other levels. The factor $`(1+1/p)^a`$ accounts for this ambiguity without assuming their independence.

List the $n$ targets in any fixed order, unrelated to the price-dependent earlier bits. The columns for the first $j-1$ listed targets vanish when projected to the pairs from target $j$ to later listed targets. The current columns project with rank at least $`n-j-O_\eta(\log b)`$, since dropping coordinates cannot increase codimension. Thus the target-pair rank on this side is at least

```math
\binom n2-O_\eta(n\log b).
```

Both sides contribute in disjoint coordinates, with no change on the opposite side. These gradient columns are linear images of the actual backward differences. Different selectors are supported on disjoint physical blocks in this architecture, so the rank of the **one concatenated matrix** is at least the sum over the $b-1$ nondummy selectors. Subtracting a fixed section on the gradient columns, even mixed across blocks, costs at most the ambient dimension $D$. This gives

```math
r\ \ge\ 2(b-1)\left(\binom{q-1}2-O_\eta(b\log b)\right)-D=(1-o(1))b^3.                \qquad (1)
```

In particular cheap extra tags or hidden sign changes confined to the separate blocks cannot lower (1). Dropping the unpriced target pairs would lose this proof.

## Attaining the leading order

One may choose the [all-execution graphs](../all-continuations/prices.md) at `74b00d2e09151ff17d210fca5b82b5fa0239bcb2` for the two free sides per selector. Their separate backward vectors span affine dimension at most $`b+\binom b2+b`$ each. At any chosen open execution using one of these branches, its free-side price lies on a full-dimensional open set under projection. Indeed the free-side singles and same-side pairs span all its independent prices, also after centering. A forced single can be eliminated before projection. Thus the bound for all open executions applies even for coincident winners of two branches. Allowing a zero coefficient on an unused branch adds at most one linear dimension per block. Fractional resolutions are convex combinations of binary resolutions. The additional maximum trees have only $`O(b)`$ labels, and the guard remains unselected. This gives $`r\le(1+o(1))b^3`$ by adding at most $D$ for a section. One explicit cost is $`O(b^7)`$ with the cited flow bounds. This is an example of the rank scaling at a stated budget, with no minimum-size inference for the whole support.

## Verification

[private.py](private.py) checks all 34 three-label partial permutations with nonconstant weights, all 512 original words per primary price, 1,341 retained binary incidences and 1,944 tests on conditional branches. It checks 3,570 ambiguous projection counts over all nonempty subsets of three bits. [Private.lean](Private.lean) verifies encodings of pivot and prescribed bits, the product cardinality upper bound, the elementary matched cancellations and the two-sign guard. Its axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The support construction, generic executions, dimension bounds and asymptotics are hand proofs.
