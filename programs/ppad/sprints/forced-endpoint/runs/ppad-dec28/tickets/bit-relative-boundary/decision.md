# Can one full triangle report a relative degree?

**Only with additional structure for the local rule tested here.** The signed number of full triangles to the right of a cut is a boundary invariant. Its positivity is the majority vote of all answers under a fixed rule. That vote is unanimous exactly when neither side contains opposite signs. Under this restriction both signs and both locations can still occur. If the promise only constrains boundary data, an adversarially supplied triangle can instead be eliminated altogether, at zero extra label queries or polynomial cost on printed descriptions.

This addresses the [alternative obligation](../../../../../../OBLIGATIONS.md) in the [forced endpoint sprint](../../../../SPRINT.md). The opening prediction was that gluing cancels interior incidences while a neutral pair can break agreement. The [two triangulations](flip.md) test that prediction. The counting criterion and extraction bounds below refine it. The [diagonal comparison and grid audit](https://github.com/amcnamara/research-complexity/tree/86498e705e10be147ea6a77a77cca3b9d5db63a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary) were published first.

## Model and decision

Use the [oriented grid conventions](flip.md), allowing any integer half-width $W\ge4$ and height $H\ge6$. The cut is $x=W$, with the only external $01$ edge from $`(W-1,0)`$ to $`(W,0)`$. All other exterior vertices have label $2$. Use diagonal $AC$ everywhere except that one bit selects $BD$ or $AC$ at $`(W+2,2)`$. The controls use $W=4$. A valid answer is any full triangle, identified by its cell and the triangle index within that cell. No path or certificate of connectivity is supplied.

The printed input includes the dimensions in binary, the diagonal bit and a finite Boolean circuit of $g$ bounded fan-in gates for interior labels, including its wiring. Two output bits encode $0,1,2$, with the fourth code also mapped to $2$. Override the exterior labels as above. Let $N$ be the total bit length, and let $q$ be the sum of the bit lengths of $W,H$ plus a constant for addressing. Take deterministic uniform computation with exact answers. Every input bit is accessible. On malformed or off-promise inputs a separator may return either bit within its time bound. A separate oracle model gives public dimensions and triangulation, and charges one query per vertex label, including preprocessing. There is no circuit in that model.

Let $`L_+,L_-,R_+,R_-`$ count answers by side and sign. A counterclockwise $01$ edge contributes $+1$ and a $10$ edge contributes $-1$. Their sum around a triangle is its sign if full and zero otherwise. Each shared traversal cancels with its reverse. Put $s$ equal to this edge sum up the seam. The left outer arc has sum one, the right outer arc zero, and the right half traverses the seam downwards. Thus

```math
L_+-L_-=1+s,\qquad d=R_+-R_-=-s,\qquad L_+-L_-+R_+-R_-=1.
```

The decision is $`b=[d\gt0]`$. In particular it can vary with the seam even though the exterior is fixed. The equations hold for any consistent retriangulation preserving the two oriented boundaries. They also hold on any oriented disk split into two such regions with those boundary sums. Circuit costs below use the specified grid.

## When every answer works

On a full triangle, set $`v=r\mathbin{\oplus}[\text{negative}]`$, with $r=1$ on the right. Vote one comes from a right sink or a left source. Vote zero comes from a left sink or a right source. For $T$ answers, let $`V_i`$ count votes for $i$ and $E$ count answers with $v\ne b$. Then

```math
V_1-V_0=(R_++L_-)-(L_++R_-)=2d-1,\qquad
2E=T-\lvert 2d-1\rvert.
```

Indeed the margin is odd and positive precisely when $d\gt0$. The minority count is the number of errors. Subtracting the absolute margin removes the surplus of the larger class.

The formula has a sharper interpretation. For integral $d$ one has $`\lvert2d-1\rvert=\lvert d\rvert+\lvert1-d\rvert`$. Subtract the two absolute signed counts from the two unsigned counts separately to get

```math
E=\min(L_+,L_-)+\min(R_+,R_-).
```

Thus **every answer works exactly when each half lacks at least one sign**. Take this as the promise for the positive result. It is an interior restriction. Requiring $`d\in\{0,1\}`$ as well would force $T=1$, so the threshold formulation matters when many answers are allowed. For example, two left sinks and one right source give $d=-1$. Two right sinks and one left source give $d=2$. The two examples with one active pair in [the construction](flip.md) realize all four side and sign combinations. They also force the displayed vote rule uniquely among Boolean rules that see just those two features and work on this entire promise.

The number $E$ counts possible incorrect outputs, with no distribution on witnesses. A single such output invalidates the all-answer guarantee. The diagonal flip keeps $d$ fixed and increments $E$ by one. The same mechanism is absent from modifications that only insert directed cycles, since those contribute no full triangles.

## Implication to ordinary directed search

Assign code zero to the exterior source. For cell $`(x,y)`$ and triangle index $`t\in\{0,1\}`$ use

```math
1+2(2Wy+x)+t.
```

Pad unused codes by loops. Use the incoming and outgoing proposals of [the construction](flip.md). At the source set the predecessor to itself and the successor to the first face of cell $`(W-1,0)`$. That face receives the exterior arc even if it passes the path onward. All real edges are mutual. A missing incoming proposal at a genuine source fails the incoming composition, and a missing outgoing proposal at a sink fails the outgoing composition. No other vertex fails either composition. Thus even the disjunctive endpoint test away from zero gives exactly the full triangles. No selected path, consistency between calls or preference for sinks is needed.

Here are explicit cost bounds.

* There are $4WH$ faces and $O(q)$ bits per code. Decode with division by the public row length and re-encode with multiplication and addition. Schoolbook bit circuits need $`O(q^2)`$ gates. A constant number of tests on the cell, its edge and neighbor identifies the adjacent face, including the exceptional diagonal. Three label evaluations suffice for a face, since the two incident orientations agree on the arc. For each of the two maps this uses $`O(g+q^2)`$ bounded fan-in gates and $`O((g+q^2)\log(g+q+2))`$ printed bits with indexed wires. Uniform construction, including reading the entire input, takes polynomial time in $N$. If circuit size must also be polynomial in code length, append $g$ padding bits, require them all to be zero on active vertices, and loop every other code. This adds $O(g+q)$ gates and preserves every answer.
* From **any** returned endpoint, decode one face and evaluate its three labels to verify and read $v$. This costs $`O(g+q^2)`$ gates with the circuit fixed and polynomial time on the printed instance. With vertex queries, at most three suffice, or two when validity is given since the third label is determined. For the finite examples the cell and triangle index already name the witness. Both flipped answers have this same cost.
* Consequently a polynomial-time procedure for ordinary directed endpoint search would decide this fixed promise problem with one call. Equivalently, a lower bound excluding every polynomial-time separator here would exclude polynomial-time search for ordinary End of Line. The language admitting at least one full triangle with vote one has polynomial-length, polynomially checked certificates and agrees on the promise. There is no requirement to recognize the promise.

The observable differs from raw side on mixed locations. In ordinary circuits it can also be made a first bit. Extend each code by its computed vote, using zero at the source and at nonanswers. Keep the graph on correct extensions, translate each proposed neighbor to its correct extension and loop the incorrect copies. A constant number of evaluations suffices, so the asymptotic gate bound above survives. The extended source is still zero. This explains the remaining loss of information when answers are merged by their vote. Neither construction preserves a fixed bound on the number of input coordinates read per output. There is no conclusion about the [constant-locality decision](../../../../../../CONTROL.md) or a reverse reduction from general search.

## Two label queries are sharp on the positive promise

Suppose the extractor gets the **address only** of a valid answer, alongside public geometry and the vertex oracle. Two queries suffice since the two labels determine the third. One query fails even when it can inspect any grid vertex. This concerns worst-case exact extraction with a supplied answer, with no uncharged label-dependent preprocessing.

Use $W=4,H=9$ with $AC$ everywhere. In all cases supply the first face of cell $`(3,6)`$. For each desired bit $b$, start with the exterior, set the two labels at $`(4,6),(4,7)`$ to $b,1-b$ and default other interior vertices to $2$. There are two independent choices.

1. Use the bottom construction of [the flip test](flip.md) with $a=b$, or put $1$ at $`(4,1)`$ for both bits and, only for $b=1$, put $0$ at $`(3,1),(4,2)`$. In this second version the first face at $`(3,0)`$ passes to the second there. For $b=0$ that second face is a left sink. For $b=1$ it passes to the first face at $`(3,1)`$ and then to a right sink in the second face at $`(4,1)`$. All remaining bottom triangles lack one of the three labels.
2. Rotate every label on $`[3,5]\times[5,8]`$ by a common addition modulo three. The two special seam vertices are strictly inside the block. Every face crossing its perimeter sees at most the constant perimeter label and the outside default. Inside the block a cyclic permutation preserves fullness and sign. Thus the supplied face and the second face at $`(4,6)`$ remain a left sink and a right source for $b=0$, with the signs reversed for $b=1$.

This gives three answers in each instance, all with vote $b$, and $d=3b-1$. The first query must be fixed since all public data and the supplied address agree. With the initial bottom construction and no rotation, only $`(4,1),(4,6),(4,7)`$ differ between the bits. At the first site use the second bottom construction to equalize the replies. At either other site choose a rotation separately on each input to equalize that label. Thus for **each** possible probe, some pair with opposite decisions returns the same reply. These pairs need not be the same across probes.

[The probe replay](probes.py) checks all 36 answers on the 12 grids and overlap at all 90 possible sites. With the supplied face's first two labels, the possible ordered replies are $01,12,20$ for zero and $02,10,21$ for one. Supplying the oriented labels instead of the address would remove the query cost.

## What an unrestricted interior permits

Suppose instead that promise membership and the target bit depend only on the labelled exterior, labelled seam and public geometry. All assignments away from them are allowed. Let an extractor receive the input and a free arbitrary full triangle and be required to return the target for **every** such triangle.

**Witness elimination.** An extractor with $Q$ vertex queries implies a decision tree with at most $Q$ queries without a supplied answer. The converse holds by ignoring the answer.

To see this, overwrite only the four labels of the cell at $`(W+2,1)`$ by $0,2,1,2$ in corner order. It always has diagonal $AC$, lies strictly inside the right half and misses the seam. Its two full faces form a self-contained component. The modified instance is promised whenever the original one is and has the same target. Run the extractor on the modified instance with the known face $ABC$. Answer overwritten queries by constants and forward all other queries. This even supplies the entire component for free. There is no assumption about the extractor's behavior on wrong witnesses. For the previous promise the simulation loses its premise. The patch inserts opposite signs on the right and hence leaves the promised domain.

For printed instances, append four address comparisons and output selection to the original label circuit. The cost is $O(q)$ new gates. Reprinting all indices uses $`O((g+q)\log(g+q+2))`$ bits in the usual indexed format, plus the header. Feed this new description and the known answer to the extractor. This gives polynomial-time equivalence of decision and extraction for such promises, including $`d\in\{0,1\}`$. It leaves open the cost of the decision with unrestricted inspection. It also leaves open a change of search relation that prevents insertion of the known answer.

**Sharp control with a binary relative degree.** In [the grid family](flip.md), take $a=0$, use the flipped diagonal and allow at most one $10$ pair, with all other slots $20$. Then $d$ is zero or one. Fix the supplied answer to the test cell's $ABC$ in every case. On the all-inactive grid, changing slot $j$ changes only the label at $`(4,3j)`$, from $2$ to $1$, and reverses $b$. If a deterministic extractor skips that site, its adaptive transcript on the modified grid is identical. All $M$ such sites must therefore occur on the same inactive transcript. Reading them all suffices on the family. This proves exact worst-case cost $M$, even with a valid answer. For arbitrary labels the $H-1$ interior seam labels suffice by the boundary formula. Conversely take $`M=\lfloor(H-3)/3\rfloor`$, pad any extra rows with label $2$ and translate the construction so its seam is at $x=W$, filling extra columns with $2$. This gives worst-case query order linear in $H$ even for binary relative degree.

This last bound concerns a weak promise. On the one-active input the left bottom sink already votes incorrectly. A printed circuit for the control could contain a literal switch indicating whether the exceptional slot exists. No bound on inspection of a printed circuit follows from counting vertex queries.

## Comparison and verification

* **Established counting identity.** Friedl, Ivanyos, Santha and Verhoeven, [v1, 24 May 2005, section 4, Definition 8, Theorems 1–2 and Fact 3](https://arxiv.org/pdf/quant-ph/0505185v1#page=5), give the signed boundary formula and local flow. The [journal article](https://doi.org/10.1007/s00224-008-9121-2) appeared online in 2008 and in volume 45 in 2009. The locators refer to v1. Its query problem asks for a witness. The present question starts with an arbitrary witness already supplied.
* **Directed construction.** Goldberg, [v1, 16 June 2015, Definitions 1.2 and 1.7](https://arxiv.org/pdf/1506.04882v1#page=4), gives an oriented crossing graph and specifies the answer obtained by following a chosen path. Our single exterior edge replaces the added boundary fan. No path-following hardness result is used. A positive-only output would also change the relation. Compare Kontogiannis, Panageas, Pollatos and Yan, [v3, 26 October 2026, Table 1 and related work](https://arxiv.org/pdf/2609.23879v3#page=6), an external preprint. The new negative triangle in the flip is a legal answer here.
* **Coverage.** The program search for Sperner, trichromatic and fully labelled cases gave no matching all-answer theorem. The semantic search for signed oriented triangles found an archived [cubical parity statement](https://github.com/amcnamara/research-complexity/blob/c8bb872663e232296f56d3602f0ffbeaa3d00392/PhysicalPnp/KuhnCubeParity.lean#L663) giving odd cardinality, with existence at line 817. It does not state unanimity. The historical local index and DOI vectors reported staleness. The [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) included arXiv updates through 25 December 2026, CS-only S2AG from 10 November 2026 and Crossref links from July 2026. Both citation directions gave no local edges for the three preprint records and their indexed DOIs. The FCT [proceedings identifier](https://doi.org/10.1007/11537311_22) did not resolve locally. External searches and primary texts supplement that incomplete coverage. Journal numbering, other versions and priority for the combination of the vote criterion and the patch argument remain unchecked. The derivation is self-contained.
* **Proof status.** These are candidate deductions and a counterexample to automatic local extraction. There is no independent review here. The relevant new test for a stronger alternative is to exhibit a family that excludes the fixed patch while still allowing some opposite signs in a half, and supply a different polynomial-cost observable correct on every component. Boundary invariance alone cannot certify that step.

Run the following from the repository root using the pinned Lean 4.19.0 toolchain.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary
python3 -B "$ticket/flip.py"
python3 -B "$ticket/probes.py"
(cd lean && "$HOME/.elan/bin/lean" "../$ticket/Boundary.lean" && "$HOME/.elan/bin/lean" "../$ticket/Queries.lean")
node graph/github_math.cjs "$ticket/flip.md" "$ticket/decision.md"
```

[Boundary.lean](Boundary.lean) checks the face identity, region cancellation assuming paired edge lists and the two-region formula assuming outer flux one. It proves the vote margin, exact error formula, unanimity equivalence and effect of adding a right pair on lists with multiplicity. [Queries.lean](Queries.lean) checks the decision-tree simulation under a target-preserving patch with a common valid witness, the two-query necessity given pointwise overlap, and the sensitive-site bound for separate single-site alternatives. The geometric incidences, circuit compilation, application of the patch and realization of the sensitive sites are hand arguments, with the [finite grid replay](flip.py) for the controls.

The `#print axioms` output uses no axioms for `face`, only `propext` for `two_probes`, `simulate` and `eliminate`, and `propext` and `Quot.sound` for `add_pair`. For `region`, `two_regions`, `margin`, `exact_error`, `unanimous_iff` and `sensitive` it lists `propext`, `Classical.choice` and `Quot.sound`.
