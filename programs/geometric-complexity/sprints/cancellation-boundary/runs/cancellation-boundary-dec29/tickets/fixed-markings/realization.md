# One filled triangular host

**Geometric premises.** Take the [triangular dictionary](../../../../EXPERIMENT.md) at `d3e8bf007d295f201c6dd7126941b1b8586c5724` and the [local realization, pairing calculation and pins](../lift-invariance/geometry.md) at `e1b104c1b15018cc140d137882fe678b277cfa63`. The [box splitting](../../../../../marked-covers/runs/marked-covers-dec29/tickets/separate-lifts/surgery.md) and [insertion proof](../../../../../marked-covers/runs/marked-covers-dec29/tickets/separate-lifts/transfer.md) are at `dca2972a89645dfc14b18f533c58d8437367e1e0`. These are prior author arguments. The algebra in [circuit.md](circuit.md) is independent of those premises. I give the changes needed for one common installation.

For each size, construct the **entire** inventory before selecting any designation. All slopes, base paths, oriented curves, the triangulated manifold and hence all its actual covers are then fixed. Each displayed variation selects one of the preinstalled curves at each named test position before receiving any objective. At every setting keep all original probes and separate meridian controls. This gives literal equality of the old observations and of the underlying dictionary. Several experiments below can use disjoint extra boxes in the same manifold. Compare settings **within** an experiment, keeping all others fixed.

## Letters for the marks

In the source disk frames each connected five-sheet action gives a common double transposition $`\tau`$ on the anchors and $`\tau^{b_a(x)}`$ on a probe $`P_a`$. Here $x$ is the full assignment of directed and prefix singles. The reading $`b_a(x)`$ is the bit itself at a singleton or the XOR at a pair. All assignments occur. No uniqueness is assumed. A parallel control box on each probe, filled with $q=30$, gives the literal order list $`1,D_a,D_a,D_a,D_a`$ where $`D_a=1+120 b_a(x)`$. We may include these controls even for labels whose tests are omitted.

Additional boxes, each on a constant anchor, give independent coordinates. In a transposition their lifted meridian classes are opposite generators of order $`1+4q`$, and zero on a fixed sheet. The two transpositions are independent. The local linking value on a generator is

```math
-q\frac{1+2q}{1+4q}\equiv-\frac{q/2}{1+4q}\pmod1
```

for even $q$, up to one common orientation. This is the diagonal of the negative slope times the inverse of the two-sheet presentation. All boxes, controls and the old part are orthogonal summands. We use $q=30$ except in one explicitly priced variant.

In traversal order, for a trivial-permutation word $U$ of lifted class $`g_i`$ on sheet $i$ with $`121g_i=0`$ and $`g_{\tau(i)}=-g_i`$, put

```math
V(a,U)=(U P_a U^{-1} P_a^{-1})^{61}.
```

Lifted probe paths cancel and the result is $`61(g_i-g_{\tau^{b_a(x)}(i)})=b_a(x)g_i`$. This again satisfies the input hypotheses. Thus two applications multiply by two bits. Using $`U V(a,U)^{-1}`$ multiplies by the complementary bit. For each column use powers and concatenations on the chosen meridians, transporting within a bounded distance in the common frames. In particular each $`e_i`$ in the [long circuit](circuit.md) takes one box and each $`t_j`$ takes three. Use the same signed coordinates in both transpositions. An ordinary test with column $`C_i`$ at label $i$ gives $`b_i(x)C_i`$ on the first sheet of each transposition and its negative on the other. It has the literal control order list and reduction rank $`2b_i(x)`$ modulo $11$ across the five sheets, by the unit norm. All proper sublist isometries and subgroup comparisons act in both copies, fixing all other summands.

A position in the comparison includes **all five** lifts of a designated mark. It may also include all the alternatives within its slot, up to the single permutation used in the circuit proof. Orders and Gram entries of even the unchosen alternatives agree. Physical pointers into a numbered inventory are a separate observation.

## Literal orders and the zero test

For any designated list of these literal orders, a known zero bit forces all five classes at that label to vanish. Deleting that position and putting the zero tuple back determines the full marked isometry type. This argument applies to any competing construction with those same order lists. The complete triangular list and either retained mixed list always contain such a position. If every singleton is one, an internal XOR is zero. Otherwise a zero singleton suffices. Hence **all proper position sublists of the literal dictionary on a class determine its full type there**. Counting individual lifts as positions would make even deletion of a fixed sheet sufficient. This is a per-class rigidity statement. It does not construct a common coordinate change between different covers.

For a fixed smaller list $S$ of length $N$ that can be simultaneously active, use the ordinary tests above on $S$ with one circuit. Put separated tests on the other labels. On every class and every sublist missing some member $p$ of $S$, the same formula $`F_p`$ works, independently of the assignment. It also works for the full list if $p$ is inactive. Whenever $S$ is fully active its whole relation is visible. The matching and port lists in this ticket give two examples with many simultaneous ties.

## Every proper active sublist, across all assignments

Here we keep **literal** orders everywhere. Let $J$ be all the triangle labels or the list retaining the three designated ports, in both cases including every singleton. Fix a target assignment $`x^*`$ with an active singleton in every occupied triangular cell. Let $`S=\{i\in J:b_i(x^*)=1\}`$, $`N=|S|`$. We will hide the relation on the entire active list at this target, while allowing all tests jointly on every other assignment.

Traverse cells $`(i,j)`$ with $`i\lt j`$ in increasing $i$, alternating traversal of $j$ in successive rows. Consecutive cells have grid distance at most two. Use the directed bit and following prefix sites of the opening experiment, placing each initial prefix at the first cell of its row and each pair at its first endpoint. A cell holds at most six singles. Each single has at most five neighbors, so there are at most $36$ labels there. Group cells consecutively in twos, using a last triple if necessary. Each group contains between $2$ and $108$ active labels. Apply the circuit with one ordinary coordinate per group and all other slots in group order. For unequal groups use the sign rule separately with the actual group size. Its proof uses only nonvanishing of each signed group sum modulo $11$. With $`g=\lfloor\binom n2/2\rfloor`$ groups there are $`k=N-g`$ non-anchor slots. Choose a singleton as anchor and another singleton as the last fixed slot in the last group. This allows every active third port to vary.

For every singleton $z$ that is zero at the target, install a fresh isotropic vector $`u_z=(2,6,9)`$ on three private constant boxes. Assign it to an active singleton $`o(z)`$ in its cell. All these directions are orthogonal to the circuit and one another. In place of the ordinary selected column install the alternatives giving

```math
b_i(x)\left(C_i+\sum_{o(z)=i}x_z u_z\right),\qquad i\in S .
```

Use $`V(i,V(z,U))`$ for the additional terms. Other labels have independent ordinary readings. The additional terms change no order or Gram entry. They vanish at the target, and a setting change still preserves all reductions. On any assignment the common unpaired map of the circuit extends by multiplying each extra triple by the owner's scale $`s_{o(z)}`$.

Compare settings with core columns $`X_i,Y_i`$. At the target the circuit comparison applies to every proper active sublist. Elsewhere there are two cases.

1. If a label $p$ of $S$ becomes inactive, apply the deletion isometry $`F_p`$ to the core and fix the extra boxes. The **entire** list is matched.
2. If all of $S$ stays active and the assignment differs, some previously zero singleton $z$ is now one, because $S$ includes every previously positive singleton. Write $`p=o(z)`$. Use $`L_p`$ from the circuit proof on its span. On the extra summand set

```math
L u_z=Y_p-X_p-L_pX_p,\qquad L u_{z'}=0\quad(z'\ne z).
```

Extend by zero on the chosen complements. This still has image in $`11T`$, so $`L^*`$ kills the core span and all additional directions. The isometry $`I+L-L^*`$ corrects exactly the discrepancy at the owner, matching the entire list, including the other extra terms. Alternative differences lie in $`11T`$ as before.

This gives one identification on all proper named spans and inclusions per class. The second case may depend on the assignment. Without these terms, take the adjacent matching on $`n\ge4`$ and change only $`s_{3,0}`$ from zero to one off the matching face. Its two neighbors $`a_{31},s_{3,1}`$ are zero. All previously positive labels stay positive and new ones appear. The old full circuit would now be revealed on a proper active sublist. The proof covers these off-face assignments too.

## All proper positions of the entire dictionary under affine recoding

Two variants separate the zero obstruction from the cost of changing the readings. Keep the same literal controls in both. These are two **different** score encodings. In each, every alternative in a slot has exactly the same five orders, on every class. Take $J$ as above with $`N=|J|`$ even. Pair consecutive positions on the cell traversal, using the width-two circuit with $`g=k=N/2`$. Thus a single relation has $`k-1`$ independent parameters. In the mixed instance with $`m\in16\mathbb Z_{\gt0}`$ and $`n=11m/2`$ both list lengths are even. Indeed $`|H_{\rm labels}|=13n(n-1)/2`$ and the three-port list has $`2n^2-n+n(n-2)+3n(n-1)+\binom{n-m}2+3m`$ positions. Every cell has at least four singles and at most one third port. Put any such third position second or third in its cell so its global index is even. Thus each is a variable $b$ slot, and the last fixed slot is a different label.

**Complement selected readings.** Fix a target assignment before installing the collection. At every position zero at that target, complement its selector. Read the maximum order literally at unflipped sites and subtract it from $122$ at flipped ones. This gives $`D_i`$ at every label and every assignment. The flip vector takes $N$ bits or is generated from the target. All tests are active at the target. Any other assignment changes a singleton, hence misses some position of this circuit. One fixed deletion isometry for each missing position works in the anchor frames across all classes. The full marked circuit is visible just on classes over the target. This uses only $q=30$.

**Scale all maximum orders by the same positive constant.** To keep the original $11$-primary data and make the *whole* relation visible everywhere, use additional constant anchors with $q=240$. This multiple of $30$ has the identical exterior action argument. The [surgery splitting](../../../../../marked-covers/runs/marked-covers-dec29/tickets/separate-lifts/surgery.md) works box by box. The meridian order on a transposition is $`1+4q=961=31^2`$, with linking numerator $-120$ up to sign, a unit. The cap matrix can use columns $`(481,240),(2,1)`$ in the same coordinates as the first insertion. Make the circuit on these boxes with $31$ replacing $11$, $`\mathbb Z/961`$ replacing $R$, and $`(30,6,5)`$ in each triple since $`900+36+25=961`$. The proof uses the square-zero ideal generated by the prime, a unit coordinate in each isotropic vector and, at width two, one positive sign per group. All its conclusions hold with this substitution.

Concatenate each **constant** column word with the corresponding old control meridian, using aligned local frames and disjoint parallel copies. This produces one designated curve per label. In homology its lifted class is the sum of the constant circuit column and the control lift on orthogonal summands of coprime orders. The fixed sheet is zero. Each moved sheet has order

```math
\mathop{\mathrm{lcm}}\nolimits(961,D_i)=961D_i.
```

Thus divide the maximum by $961$, or read the original order list on the $961$st powers. The original $11$-primary class is recovered by projection, and the span dimension modulo $11$ stays $`2b_i(x)`$. Multiplication by $121$ instead kills the control and acts by a unit on the new columns. Consequently the joint test on this multiple works at **every** class, even on a score tie with different zero patterns. This variant pays for score-independent redundancy at every position.

All deletion isometries in this case are constant on the new boxes across every assignment and fix every control. For the common unpaired subgroup map, use the circuit scaling in the new summands and identity elsewhere. On each concatenated cyclic subgroup the scale can be taken congruent to the prescribed one modulo $961$ and to one modulo $121$, by coprimality. Thus even the full unpaired subgroup diagram of the combined marks and controls agrees. Pairwise linking entries agree by orthogonality. The designated columns are unchanged modulo both primes.

## Placement and price

Choose the site order inside a cell by a fixed local enumeration with the indicated reservations. Place the ordinary box in its group and a triple for consecutive non-anchor slots at the earlier slot. Consecutive non-anchor slots in these constructions are within a bounded number of cells, including across groups. A given triple is used in just two slots of the circuit. One ordinary box has at most $108$ slots. Each slot uses at most two neighboring triples and at most six additional ones in the zero-singleton construction. Coefficients can be reduced to absolute value $60$ or $480$ respectively. At most two nested selectors, each with the constant power $61$, and at most $31$ alternatives per position suffice. Thus even after laying down all alternatives, walks have bounded length and each bounded local block receives a bounded number of passages.

For $g$ groups, $k$ other positions and $z$ extra zero singletons the number of constant boxes is $`g+3(k-1)+3z`$, plus one per independent ordinary label outside the circuit if used. There is one separate probe control box per original label. With $d$ variable positions and $p$ options each, install $`N+(p-1)d`$ curves on the circuit slots. In particular $p=11$ or $31$. A constant box contributes two cyclic factors of order $`p^2`$ upstairs in every class. A probe box contributes two of order $121$ just when active. These factors, hence every ambient torsion order, are literally unchanged by designation. At full activity the pure circuit spans a subgroup of order $`p^{4(N-1)}`$ across both copies. For the combined curves the control part multiplies this by $`121^{2r}`$ for $r$ active controls in the list, since the two primary parts separate by integer multiples.

Use the common exterior and PL placement argument of [the pinned construction](../lift-invariance/geometry.md). Lay down all based words as disjoint polygonal curves by general position relative to the preserved graph and seams, before filling. Each word can be perturbed within its homotopy class and its access adjusted along that perturbation. Triangulate by finite bounded local models, preserving the curves as edge loops. Do all fillings **once**. For the hyperbolic version apply the prior candidate [zero-linking replacement](../../../../../marked-covers/runs/marked-covers-dec29/tickets/lifted-linking/transfer.md) at `21c26e61f65d1b2c364d557607267a3864726192` once to the whole filled mesh, with zero choices and slope parameter $30$. Its degree-one comparison fixing this graph and inducing integral homology isomorphisms on the pullbacks would preserve the marked pairing by naturality. The earlier downstairs review alone does not imply this. Optional uniqueness of the class over an assignment has the separate contour premise from the first ticket.

This costs $`\Theta(n^2)`$ tetrahedra, bounded stars and bounded combinatorial length per curve, with $`O(n^2\log n)`$ output bits and polynomial printing time under those templates. Keeping a fixed finite number of these experiments in one inventory only changes constants. The grid and singles already cost quadratic size. The argument provides no metric length bound, executable triangulation generator or independent geometric verification. A supplied cover needs only its action labels for the probe readings or integral homology presentations of linear mesh size to evaluate orders, as in the pinned construction. No enumeration of all covers is part of this price.
