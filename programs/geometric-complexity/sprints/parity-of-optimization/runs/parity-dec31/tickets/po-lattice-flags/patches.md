# Absolute-cost tests on triangle patches and fixed flags

**One patch of every triangle.** In $`\mathrm{poly}(n)`$ physical gates, independently of the size of any supplied graph, a parity-invisible prefix can meet all of the following requirements simultaneously.

* At every generic true edge center the entire prefix is monochromatic, wire by wire.
* At some relatively open patch of **every** true triangle there is one and the same first-changing maximum. On these patches all other comparisons before it are monochromatic. Its internal lines include a distinct one for each triple.
* For $`n\ge11`$, on a different relatively open patch of one of those same triangles, the **entire** prefix is monochromatic.

The prefix by itself contributes zero modulo two everywhere. It can precede the [reviewed terminal form](../po-check-wall/review.md) by the [common even translation](reuse.md#stacking-the-blocks-in-an-order-forced-by-ancestry). That extra attachment is charged separately and depends on the size of the supplied graph. In contrast to [the full-cone result](reuse.md), the records witnessing the open patches below have no dependence on such a graph.

## What rank two needs

Use the [dimension-two block](reuse.md#a-block-for-one-intermediate-dimension) on a fixed list of wires, counting their whole diagram for the [guard](guards.md). We only inspect its gap rows. Take twice the resulting last maximum for the prefix. No output from the list itself is included ahead of that block. Only the doubled and shifted readings from the proof are present as physical predecessors.

Here are the exact hypotheses from that argument. At a generic target center for a face $A$ the list's rank $r$ is at most $`\dim A`$ since its variations are parallel to $A$. If $`r\lt2`$ at a nonzero center then $`R_2,R_1`$ are both positive. The lower-rank strictness proof applies without any validity assumption. In particular a forced equality on a target cone would still have to hold on its whole **span**. This works even when $r$ is strictly smaller than the target dimension. If $`r=2`$ at a triangle and the list includes an odd change, the shifted readings force the first change at the last maximum. Its local gap has a dominant row outside all side spans. Thus an odd internal line occurs, since both signs occur and there is no generic true-side change. As in [the support proof](reuse.md#the-triangle-gate-really-uses-different-lines), this line belongs to no other triangle plane. All these statements hold on generic relative patches, by common refinement. A list can equivalently be joined by sums for the rank test.

## Published selector factors in two-bit coordinates

This tests the [selector example](../po-lattice/selectors.md) at `70b9362cc6b03793df1bca4908053e0dfcc3fa8d`. The earlier assertion concerned designated selectors and reached subgates. Here the same elementary factors supply **all** three-word planes on actual prices, with every earlier wire included.

Fix two bit positions. Call their binary patterns corners, keep any three distinct corners $S$, and call the other $`m=n-2`$ positions tags. Write $`q_s`$ for the correlation label of pattern $s$ with all tags zero. Write $`c_{sa}`$ for the change on turning on tag $a$ alone. It is the unit vector on single $a$ plus pair coordinates joining it to the set bits of $s$. Thus

```math
 p(s,z)=q_s+\sum_a z_a c_{sa}+\sum_{a\lt b}z_a z_b e_{ab}.
```

In the old selector factors replace the selector origin of arm $s$ by $`q_s`$, put the tag single into its effective coordinate $`c_{sa}`$, and keep the tag-pair axes. More explicitly the list for this chart contains the factors and three pairwise comparisons between the arms

```math
 \begin{aligned}
 A_s={}&\{q_s\}+\sum_a[0,c_{sa}]
      +\sum_{a\lt b}\mathrm{conv}\{i c_{sa}+j c_{sb}+ij e_{ab}:i,j\in\{0,1\}\},\\[0pt]
 B_s={}&(m-1)\sum_a[0,c_{sa}],\qquad
 T_s=A_s+\sum_{t\in S,\ t\ne s} B_t .
 \end{aligned}
```

For $`m\le1`$ take $`B_s=\{0\}`$. The comparison of two arms is binary hull. Each tetrahedron compares first within each fixed second bit, then across those two results. Each atom costs boundedly many additions. Allow $`O(1+m^2)`$ gates per chart even counting sums and repetitions. Include all $`4\binom n2`$ charts, a list of $`O(n^4)`$ gates. This is a family of inconsistent local copies of bits as in the published failure test. It is only used for the incidence of tied directions.

Every triple of distinct words has three distinct patterns on some two positions. Choose a position separating two words, then another separating the pair still together. For their chart denote the prescribed tag words by $`b_s`$. At the three corners prescribe the tag-single prices $`w\cdot c_{sa}=2b_{sa}-1`$. Each is an affine function of the two corner bits, with freely chosen coefficients on the tag single and its two mixed terms. The three-by-three interpolation matrix on any three corners is unimodular. At the missing corner its value is a signed sum of the other three and has magnitude at most three.

Set all tag-pair prices to zero. Prescribe corner constants $`-|b_s|`$ on the three corners and $`-(3m+1)`$ on the fourth. Four arbitrary integral corner values are possible up to a common offset using the two singles and their product. True scores on the specified corners are now minus Hamming distance from the prescribed tag word, up to that offset. Every score at the missing corner is at most minus one after removing the offset. The triangle is exact.

Every factor comparison is strict, including the losing first comparison in a tetrahedron, since both effective prices are signed units. Each $`T_s`$ exposes the desired label plus the common translation

```math
 (m-1)\sum_{t\in S,\ a} b_{ta}c_{ta}.
```

Indeed each effective coordinate occurs once in the segment and $`m-1`$ times in tetrahedra. Each tag pair occurs once. The translation need not be even, since we use only differences. Thus the three arm comparisons expose all three primitive sides. Strict exclusions persist locally. On a generic relative patch the list therefore has rank exactly two and odd changes, even after all other charts are included. Earlier gates in the physical prefix are controlled by the rank-two block, irrespective of incidental ties in the other charts.

## A missing patch on the same triangle

Distinguish bits one and two and take $`m=n-2\ge9`$ common bits. Give the common singles price $-7$, their mutual pairs price $2$, the distinguished pair price $-1$ and every other field price zero. With $t$ common ones, the common contribution is $`t(t-8)`$, strictly highest at $`t=m`$. Thus the three winners have all common bits present and distinguished patterns $`00,10,01`$. They are among the triples just tested. Their difference plane is spanned by

```math
 d_i=e_i+\sum_{a\text{ common}}e_{ia},\qquad i=1,2 .
```

Work near this price inside the same triangle cone. In **any** chart a common bit outside the two chart positions is excluded as a tag by each of its elementary factors. Even given both chart bits and one other tag it gains at most $`-7+3\cdot2\lt0`$. These strict exclusions persist. Consequently complete exposed arms have support only on the two chart bits and the two distinguished bits, including products among these at most four positions. Intermediate comparisons within an elementary factor, even on a bypassed branch, involve at most four positions too, possibly a different set.

No nonzero vector in the plane of $`d_1,d_2`$ has this limited support. Each nonzero coefficient forces incident pairs with **every** common bit. Thus at a generic point of this patch every factor wire exposes a point, all the intermediate sums expose points, and no arm comparison can have a nonpoint face. The combined diagram has rank zero. The whole prefix is therefore monochromatic on a relatively open patch, as claimed. This separates the quantifiers even for one fixed triangle.

## A flag chosen in advance

There is a simpler order-of-quantifiers test. For any **one** prescribed full flag a single first maximum can persist from zero through the edge. Compare the two linear prices of that edge, paid twice by sharing at the output. Every containing face ties them. The comparison is the first maximum in this prefix and has an odd segment throughout.

More generally, partition the descending positive dimensions of a prescribed flag into any consecutive intervals. For each interval take two vertices in its last, smallest face. For each nonfinal interval choose one vertex in the next face and one outside that next face. To enforce strict exclusion throughout subsequent levels, use a common vertex of the final edge as the retained vertex at every interval. At the final interval take the edge endpoints. Order these comparisons by interval, with linear inputs, and add twice their sum. Earlier comparisons are strict after leaving their interval. Later ties do not affect the first index. This realizes every equality pattern permitted by monotonicity on that flag in a fixed order using $`O(D^2)`$ extra gates. There is no conflict with the [necessary full flag](flags.md), which may depend on the graph and the order. This separate padding test does not impose the sole terminal on edges.

## Verification

[Exact replay](patches.py) checks two-coordinate separation on all $4960$ triples of five-bit words, the $2048$ prescribed corner and tag tuples with three tags, and the two price interpolations. At eleven bits a fixed integral tangent perturbation of the missing patch gives strict comparisons throughout $220$ charts, with $83820$ comparison occurrences checked. Occurrences in this last check are a test count, never a charge for shared work. [Lean](Patches.lean) verifies the two-position lemma for any three binary words, the fourth-corner bounds and the common-tag inequalities. Its axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The rank-block hypotheses, chart embedding and generic geometry are verified on paper. No independent review or novelty claim.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-lattice-flags
python3 -B "$d/patches.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Patches.lean")
node graph/github_math.cjs "$d/patches.md"
```
