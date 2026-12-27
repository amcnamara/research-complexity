# Permuting the directed lanes still costs exponential width

**Candidate for the positive product.** The [ordered obstruction](ordered.md) used a branch order. Here the copies of the two directions may occur in **any order**, interleaved with copies from other sites. Even the order of the two outgoing branches of the same logical parent can change at each occurrence.

Consider the bare XOR pyramid with $h$ downward steps. At each site the private bits differ exactly when the logical false bit is one. Use separate maps to a bare triangle of positive products. Select physical rows $`T_0\lt\cdots\lt T_h`$ for successive logical rows. Require the following three conditions.

1. At each selected row, every physical site is blank or represents one directed disagreement of **one** site in that logical row. At least one lane of $`T_0`$ is nonblank. There is no lower bound on copies in advance.
2. On every diagonal input $`(z,z)`$ all physical sites between these rows are zero. It suffices that a diagonal cannot report a failure in the intervening rows since the selected rows are already zero.
3. Let the two words differ exactly on a logical path from the apex to **either** child of a site in logical row $t$. Every one on $`T_t`$ must propagate to some one on $`T_{t+1}`$ by a physical downward path of ones. In particular this follows when any physical failure between the cuts, including on $`T_t`$ and excluding $`T_{t+1}`$, must certify a logical label at or above row $t$. The sole possible logical answer on these inputs is at row $`t+1`$.

The physical sites inside a band may be arbitrary products of Boolean functions of the two entire private words. The width of $`T_h`$ must be at least

```math
2(3/2)^{\lfloor h/4\rfloor}-1. \qquad (1)
```

This rules out polynomial side length for the two-lane implementation under these conditions, whatever its extra depth. It applies to word comparisons too when each selected site reads only one logical pair of private words and is zero on equal words. Restrict each alphabet to two common symbols. A nonempty product on these symbols avoiding the diagonal is exactly one directed disagreement. Choose the two apex symbols to retain a nonempty first lane. This last extension requires such an apex pair among the common symbols.

## An alternating subsequence

Fix an arbitrary reference word $z$. Color each nonblank lane by which party, Alice or Bob, has to change the logical bit from its reference value while the other keeps the reference value to make the lane one. Flipping that reference bit switches both possible colors at the site.

Suppose a subsequence in physical order has $k$ lanes of alternating colors. At each of its lanes choose either logical child. To test this choice, change only the indicated party's word from $z$, flipping precisely a path through the parent to the chosen child. The selected lane is one, even if other physical copies elsewhere are also one. By condition 3 it reaches an output lane at the next cut. That lane represents the chosen child, and its color relative to $z$ is the same as at entry.

**All the exits chosen for one occurrence precede all exits chosen for the next occurrence.** Indeed for any two such choices at consecutive occurrences, the two moving parties are opposite. A common physical site with value one on both inputs would be one on $`(z,z)`$ by taking its Alice factor from one input and its Bob factor from the other. This contradicts condition 2. Since horizontal positions change by zero or one at each step, reversing order would require a meeting. The same proof works with either party moving first. This is the [mixed-input implication](Ordered.lean) using a single reference for the whole row.

Hence we can advance each occurrence to either child independently while keeping the same length and alternating colors. We can also retain **both** exits of each occurrence, grouped in the order of the occurrences, though within each pair the physical order is unknown. The two exits are distinct since they represent different logical sites. A chain here is a sequence of physical positions justified by several test inputs. It does not need to be active on any one input.

## Growth in four steps

Number occurrences from zero. In the next three logical steps send the even occurrences to parents at positions congruent to zero modulo four, and the odd occurrences to positions congruent to two modulo four. This is possible from every position $i$ since all of $`i,i+1,i+2,i+3`$ are reachable. Use the preceding one-exit argument three times. The reference stays fixed.

In the fourth step use both exits. Each even group now has child residues zero and one in some order, and each odd group has two and three in some order. Consider two changes of the reference on this new row alone.

* Flip the bits at positions of residues one and three.
* Flip the bits at positions of residues one and two.

In either case the two colors within every group become opposite. Passing from one change to the other reverses both colors in every odd group and neither color in any even group. Thus at each of the $`k-1`$ boundaries **exactly one** of the changes yields a color switch. This remains true if many groups use the very same logical child.

In a nonempty binary sequence the number of runs is one plus the number of switches, and one entry per run gives an alternating subsequence. Summing the two run counts gives $`2+2k+(k-1)=3k+1`$. Choose the better new reference. We have obtained

```math
2k_{\rm new}\ge3k+1.
```

We may change the reference because each cut reads fresh local comparisons and the propagation guarantee holds for **all** path pairs. No history needs to be preserved after changing the reference. Starting with one lane and iterating $`k_{\rm new}+1\ge(3/2)(k+1)`$, using single exits on the remaining rows, proves (1).

## Scope and checks

The first missing implication for an unrestricted reduction is the existence of such cuts. A position might read several sites at once, retain a private prefix, or report a later label before that logical row. No claim about these possibilities or about unrestricted exact identities follows. The result rules out a wider class than a fixed lane order, with a weaker base in the exponential.

[Lean](Alternation.lean) checks the three-step residue shift, opposite colors in a pair, the boundary identity and the run-count bound. The [earlier Lean argument](Ordered.lean) proves nonintersection for the two orientations after ordering the inputs appropriately. The reduction from private words, extraction of subsequences, choice of reference and iteration are hand arguments. [The replay](alternation.py) verifies all 65,534 possible within-group order patterns for lengths one through fifteen and runs twenty successive growth steps with permuted exits. It tests the combinatorial implication without assuming that a physical embedding exists. Independent verification and priority remain open.
