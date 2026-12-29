# How far one extra positive observation can go

Fix the actual [routing and matchings](residual.md) of the total-read test. Here are two challenges to the interpretation of the bound.

## Concentrating reads and permitting all overlaps

The [splice](splice.md#two-donors-and-one-common-equation) uses just one selected endpoint per changed edge. On an edge selected only by the first donor, put all the second donor's pieces at **both** endpoints, repeating them as often as desired. The first donor still has one endpoint used only by its blue pieces. That endpoint can be pinned to the second value. The other can be doubled. The same argument with the roles switched works on the other changed edges. The problem of a heavy opposing donor in the earlier two-position argument is real. Here the sum with the common bit still gives odd total when $`l=|F\setminus D|`$ is odd.

Even differences give an actual limitation on this particular inference. Let both donors use all information leaves on both sides, and use the just-described concentration at every changed edge. Then both tuples at each changed information row and both at its unpinned ordinary endpoint are present. With center $z$ the assignment

```math
 x'=z\oplus{\bf 1}_{F\cap D}
```

is coherent with all these menus when $l$ is even. At changed edges the pinned endpoints use the center, at all other positions the two donors already agree, and $h(x')=h(x)$ since $x'$ differs from $x$ on $l$ bits. Padding and private pins allow the assignment. If a selected endpoint would be omitted entirely, filling it with the prescribed value has the same effect. This is a test of the hybrid itself, without claiming arbitrary occurrence patterns can be produced by a correct circuit.

For a matching with $M$ edges, reserve one edge if $k$ is odd and arrange the others into disjoint pairs, discarding a leftover. Use every union of $`\lfloor k/2\rfloor`$ pairs plus the reserved edge if present. For fixed $k$ this family has order $`M^{\lfloor k/2\rfloor}`$ and satisfies the even-difference condition. Thus that condition alone cannot improve the exponent in the record bound.

## A paid filter specialized to the placement

There is an $O(TP)$ binary AND/OR filter with no NOTs passing **all** positives and rejecting the individual flips and all odd splices of this placement. The displayed implementation uses $Tn$ ordinary parity occurrences in a proof of a coherent test, with no charge per occurrence to gate size. The read budget in the lower bound is $Rn$, where $`T=64(256R^2+1)`$. The filter makes this distinction concrete even with $R$ growing.

Construct one tree test per matching, rooted at the common parity leaf. Each copy of a visited host row must choose an enabled tuple, with agreement along each tree edge. Ignore coordinates on edges not used in the tree. Each occurrence of a row in this tree can choose separately. The following description includes the subdividing paths of the logical wires.

1. Include the common XOR tree down through each incoming copy wire, along its information splitter back to its information leaf. This is the initial tree, with the unused branches of splitters omitted.
2. For each information edge of this matching include the **whole** splitter. Follow both branches to its two ordinary XOR trees and include those trees up to their output leaves. They are distinct across this stage since the edges form a matching.
3. For every remaining input to an included ordinary XOR tree, follow its own copy wire and the necessary splitter path back to the corresponding information leaf. Use a fresh copy of that path, ignoring its other branches. Even when a physical row occurs elsewhere the new branch ends in its own copy of the leaf.

This is a tree by construction. Private paths can be ignored. Every original coherent assignment gives valid choices on the tree, so the AND across all matchings is positive-sound. For a visited row and a bit toward its parent, OR the terms for the at most sixteen suitable tuples, each term requiring its port and the child messages for that tuple. At the root omit the bit condition. With degree at most four this costs a constant number of binary gates per visited occurrence. In one matching each information splitter and its connecting paths are traversed at most three times, once for each destination. The remaining trees occur just once. The stated size includes combining the answers. A proof in this recurrence visits each ordinary output leaf once per matching.

On the placed masks, each ordinary output XOR tree enforces its parity, and the common tree reads exactly the bits supplied through the primary splitter copies. With information pinned, a single wrong ordinary parity gives rejection. For an odd splice use the matching in the record. Its changed information bits reach **both** of their ordinary equations and the common equation through one and the same splitter apiece. The fresh copies for other incident information bits give their unique unchanged values. Thus even allowing all the copies, the common bit and the selected ordinary parities have the same odd contradiction. In particular any positive resynthesis retaining these tested answers must obey the splice bound on qualifying proofs. A short description of this filter does not imply a proof with the required small total.

### First failed premise for a conversion

The filter only protects its own placement. For a concrete failure in the residual, reserve one extra long path with private pins at its two end leaves when routing. This disjoint constant-size addition to the logical graph obeys the same routing and padding estimates. Keep the two endpoint values zero, allow both equal pairs at each internal relay, and keep the private edges one. All original tests and their proofs go through with these extra rows fixed. The tree tests ignore them. Now flip just one of these two endpoint values on an otherwise coherent test. Unit slope on the extra path gives a negative by the same offset construction. Every free region can be repaired and every unit status is unchanged. The filter still accepts. A required answer is therefore missing **inside** the reviewed residual, even at the lower weight.

The construction uses long, placement-dependent observations. Each one is legitimate at its stated gate cost. It would be incorrect to delete all positive-sound observations on the ground that the short regional or local checks can be fixed.
