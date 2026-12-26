# Counting after a single identification

This is a separate check of the exponential loss in [the pinned cost argument](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/cost.md). I use a cycle and a matching with degree three, keep the identified bit in the replacement circuit and count by overwriting edge bits. The edge-label idea is shared with the [earlier simultaneous-pair review](https://github.com/amcnamara/research-complexity/blob/487f76adf6a6fb9d90fecf3d851e7018315adca3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-pairs/review.md#independent-check-with-edge-labels). The argument below starts **after** the single-miss construction. It places no conditions on the replacement's choice of guard, proof producer, sharing, or rectangle sides.

## A linear number of crossing edges

Let $`m=192k`$ for an integer $`k\ge1`$. Take a fixed cycle on $m$ vertices and a uniformly relabeled perfect matching. Parallel edges have distinct names. Some labeling has more than $`2k`$ crossing edges at every cut with both sides of size at least $`m/3`$.

Indeed, the number of subsets crossing at most $`2k`$ cycle edges is bounded by the choice of an initial bit and at most $`2k`$ changes. For a fixed matching the analogous description takes a bit per pair and the set of differing pairs. For $`s=m`$ or $`s=m/2`$ use

```math
\sum_{i=0}^{2k}\binom{s}{i}
\le 16^{2k}(17/16)^s \lt 2^{8k+s/8}.
```

Thus there are at most $`2^{1+32k}`$ cycle candidates and at most $`2^{116k}`$ matching candidates, counting all weights. At a fixed balanced weight $j$ the number of subsets is at least

```math
\binom{m}{j}\ge\binom{192k}{64k}\ge (27/4)^{64k}/(192k+1)
\gt 2^{160k}/(192k+1).
```

The middle inequality follows by taking the modal term in the binomial distribution of parameter $`1/3`$. Under random relabeling, each fixed cycle candidate has a uniform inverse image of its own weight. The expected number of balanced candidates bad for both tests is at most $`(192k+1)2^{1-12k}\lt1`$. This bound starts below one and decreases. Fix a labeling avoiding all such cases. This is nonuniform.

Each vertex has eight raw ports, one per assignment to its three incident edges. Let $P$ require every vertex to supply some port. Let $Q$ detect an edge reported both ways by the supplied ports, even at one endpoint. Positive cost is $`8m-1`$ for $P$. For $Q$ each of the two reports per edge uses an OR of eight ports. Including their AND and the final aggregation costs at most $`16(3m/2)-1`$. Together these tests cost at most $`32m-2`$ binary gates.

## The redesigned circuit

Let $h$ be an increasing bit on $n$ inputs, $X$ its data and $a$ an independent bank of $n$ markers. For the tied bit $t$ the target is

```math
t\big((P\land\bigwedge_i a_i)\lor Q\big)\,h\big((X_i\lor(Q\land a_i))_i\big).
```

Consider any exact circuit with at most one NOT, $b$ binary gates and at most $w'$ all-one rectangles covering each default matrix. Use guard zero if needed. Both circuits obtained by replacing the NOT output everywhere by a fixed bit are positive and have at most $b$ gates.

* If the guard is low anywhere at $`t=1`$, $`X=0`$, all markers present and $`Q=1`$, keep those ports and vary the bank downwards. The guard stays low. The cofactor with NOT output one computes $`h(a)`$.
* Otherwise conflicts with all markers and $`t=1`$ force high guard even with arbitrary data. For each edge word supply exactly its indicated port at every vertex, all markers and $`t=1`$. The target is $`h(X)`$. If the cofactor with NOT output zero agrees on any such whole slice, again $`S_0(h)\le b`$.
* If neither case applies, this latter cofactor, always below the answer, misses a true point on every edge word. Pick one such point separately for each word. The guard is low there. Choose an enabled proof in the other cofactor. Its support has low guard by monotonicity, so the target is true on the support. There is no conflict on this subset. Consequently it contains $t$, the full bank and every indicated vertex port.

## Splices and the count

Count distinct supplied vertices inside an occurrence of the proof. The root has weight $m$, an OR follows its chosen child and an AND has weight at most the sum of its child weights. Descend through a heavier child at each AND until first reaching weight at most $`2m/3`$. This weight exceeds $`m/3`$, so the cut is at a binary gate. Group by physical gate, **one** rectangle covering this incidence and the exact subset of markers inside. If the matrices were deduplicated, pull both rectangle sides back to actual occurrences using the equivalence classes. Each such pullback is still all ones.

Use a fixed reference inside in each nonempty group. Splice it into each member's exterior. This is legal at the same physical gate despite any number of other occurrences. Every marker missing inside occurs in the exterior, which can also repeat markers already supplied. The rectangle makes the splice accepted. The new target therefore holds on its support. In particular $t$ is present, so there was no need to group by its position or to transform the cover by restricting $t$. The full bank now excludes conflicts by the guard test. Truth forces occupancy. On any edge leaving the reference inside, the far vertex must be supplied by the member's exterior. Its report must equal the near vertex's reference report. This fixes at least $`2k`$ edge bits **of the member's original word**.

Select $`2k`$ such edges per group, in a fixed order. Map each word and $`2k`$ extra bits to its group and that word with the selected positions overwritten by the extra bits. This is injective. Read the extra bits off the new word and restore the overwritten positions from the group reference. Cancelling the number of edge words gives

```math
2^{2k}\le\#\{\text{nonempty groups}\}\le b w' 2^n.
```

For $`b\ge2^{n+1}`$, Shannon expansion $`h=h_0\lor(X_i\land h_1)`$ for increasing bits gives $`S_0(h)\le2^{n+1}-2\le b`$. Otherwise the count forces $`w'\gt2^k`$ whenever $`k\ge2n+1`$.

In the one-pair reduction $`N=B+w+1`$, $`n=O(N^2)`$ and the preparation costs $`O(N^4)`$. Set $`k=\lceil N^4\rceil+2n+1`$. The enlarged source parameter $`N_*=B_*+2w+1`$ is between $m$ and a constant times $m$ by the explicit graph syntax and remaining construction costs. Hence $`g(N_*)=o(k)`$. For large $N$ the cover alternative contradicts the common sublinear exponent. A small replacement must yield a positive circuit for $h$ at its binary price. This argument needs no algorithm for finding the successful restriction.

## Scope of the formal check

[Count.lean](Count.lean) verifies the injection for group-dependent chosen edges and the consequence of occupancy and agreement on the reference splices. It verifies the numerical alternative and the integer inequalities behind both graph estimates. The graph existence proof, the proof-cut and raw-support interpretation and the asymptotic comparison are hand arguments. Replay with the sibling math checkout and the pinned Mathlib version from the repository root.

```sh
set -eo pipefail
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-one-pair
base=$PWD
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean -t0 -DwarningAsError=true -j 2 --root="$base/$d" "$base/$d/Count.lean"
```
