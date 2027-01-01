# A quadratic contact bound on entire cyclic pairings and its failure after one change

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author control. Use the [actual direct triple problem](contacts.md) only. The fixed core, every tested triple law and the known zero winner of the original direct family are unchanged. This is a test of the implication involving **one common negative point**. No small joint factorization is asserted.

## Result

Take $`N=2m`$ test labels with $`m=2^k\ge4`$. In two banks $`L_i,R_i`$ indexed modulo $m$, let pairing $c$ match $`L_i`$ to $`R_{i+c}`$. Give the two endpoints of each pair opposite signs of its own variable. Write $`H_c`$ for the contact count with just this fixed labeling, maximized over **all points and all laws** in the question. Bit renaming and reversing the conventions within any pairs do not change the count.

There is a single negative edge body $C$ of lift cost $`O(N^2\log N)`$ such that for every shift $c$,

```math
              m(m-2)\ \le\ H_c(C)\ \le\ 6m(2m-2)+22 .                \qquad (1)
```

At a law positive throughout the permanently tight triples of this pairing and supported there, the whole winning face has dimension $`\binom m2`$. Every point of that face admits at most **one** pattern of this pairing, even by laws far from the face's defining law. Yet for **every other bipartite perfect matching** of these banks the fixed-label count is the maximum $`4\binom m3`$.

A second version $`C+A`$ at the same cost order retains the upper bound in (1) and has at most one contact per winning point at the uniform tight law of **every** perfect matching, including nonbipartite ones, and in a relative neighborhood of that law. A single further signed identification at a cyclic pairing already permits all $`4\binom{m-1}3`$ patterns on the remaining variables. Thus both versions have **cubic** unrestricted $H$. The first bound in (1) concerns $C$ alone.

The two sources are [SWITCH's band transport](../om-switch/control.md#4-the-bounded-linear-system) and [DENSE's matching projection](../om-dense-triples/projection.md#1-one-lift-transports-the-same-matrix-in-both-coordinates), at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. The extra constraint here is a common absolute-value budget on the deviations. The point of the calculation is the upper bound off the designated faces, the test on all representatives and the failure under a change in labeling.

## The cyclic body

Write $`M_c`$ for the edge indicator of pairing $c$. On physical edges the output is

```math
                  \sum_c\alpha_c M_c+\eta B,
         \qquad \alpha_c\ge0,\qquad \sum_c\alpha_c=1 .               \qquad (2)
```

The bounded linear lift specified below has these properties.

* At $`\alpha_c=1`$, for any symmetric zero-diagonal table $U$ on the $m$ pairs with
  $`|U_{ij}|\le1`$ and $`\sum_{i\lt j}|U_{ij}|\le3`$, output $B$ has entries zero on matched edges, $`U_{ij}`$ at $`L_i L_j`$ and $`R_{i+c}R_{j+c}`$, and $`-U_{ij}`$ at $`L_i R_{j+c}`$. These are exactly the possible deviations there.
* Throughout the lift $`|B_{ij}|\le1`$ and $`\sum_{i\lt j}|B_{ij}|\le12`$. Whenever a triple contains an edge of **each** pairing with $`\alpha_c\gt0`$, the sum of its three $B$ entries is zero.

Here $`\eta`$ is fixed once for the whole body. Every triple contains at most one edge of any particular matching. A triple meeting both banks contains edges of exactly two different cyclic matchings, and a one-bank triple meets none. At every lift vertex and triple the leading score in (2) is at most one. At equality the deviation sum is zero by the second property. There are finitely many strict gaps, so choose $`\eta\gt0`$ small enough to preserve them all. Also require $`63\eta\lt\delta`$, with $`\delta`$ the smallest strictly positive shift weight among **all** lift vertices. This choice follows construction of the lift, which is independent of $`\eta`$. Thus on every point every triple scores at most one, with equality exactly when every supported shift meets the triple. For a nonvertex this follows by interpolation, including the converse since positive weights cannot cancel.

For any positive tight law of pairing $c$, score one is achieved at the entire $`\alpha_c=1`$ piece. No other shift meets every tight triple. In fact fixing just one edge of $`M_c`$ and allowing every third label already excludes every other shift, by choosing a third avoiding the two possible mates in that other shift. Thus the whole winning face is exactly the indicated piece. The stated dimension follows as all entries of $U$ may vary independently near zero.

## Linear bounds and the ambiguous triples

Here are details of the lift to account for fractional points. Partition the ordered off-diagonal slots $`(i,j)`$ by $`v\in\{0,\ldots,k-1\}`$ with $`j-i\equiv2^v\bmod 2^{v+1}`$. Write $`h=2^{v+1}`$. This band has $`m^2/h`$ slots. Make two groups for the two possible bits $v$ of the shift. For each group take a symmetric input on the band, bounded in absolute value entrywise by its total shift weight. Sum the inputs for the left-left block. The other two outputs from this input are the negative of a shift on columns alone for the left-right block and a simultaneous shift on both indices for the right-right block.

Implement those two transports separately, as follows. For each higher bit $`j\gt v`$, take the current array $F$, write $`F=F_0+F_1`$, and pass on $`F_0+P F_1`$, with $P$ the corresponding shift by $`2^j`$ on the indicated indices. Bound each part entrywise by the total weight in this group with that bit value. All these shifts preserve the band. Finally split into $h$ parts by the **whole** residue modulo $h$, with the analogous absolute bounds, and apply exactly that residue shift to each part. Sum the results in physical slots by equations. Require symmetry on the right-right output and impose the two global bounds on $B$ above with absolute-value auxiliaries bounded between zero and one. These steps use only bounded variables. Zero deviations are possible for every simplex weight.

At a pure shift all transports are forced and the desired deviations are realized by the input $U$ in the nonempty group of each band. Every absolute pair value then occurs four times, giving exactly the budget of three on unordered entries of $U$. The inequalities for a band cost $`O((m^2/h)(1+k+h))`$, including both groups and both transports. Summing and adding the final global bounds costs $`O(m^2\log m)`$. Requiring the full residue at the last split is important at fractional weights.

For a common tight triple with a single supported shift the deviation sum is zero directly. For two supported shifts $s,t$ meeting that triple, the same-bank edge has difference $`\pm(s-t)`$. Let $w$ be the exponent of two dividing that nonzero difference modulo $m$. Only band $w$ can supply the same-bank slot, including after a simultaneous rotation. Any left-right contribution from band $v$ has displacement congruent to $`2^v+a`$ modulo $`2^{v+1}`$, with $a$ a residue of $s$ or $t$ by the final split. To reach either required displacement $s,t$ this forces $`v=w`$. In that band the two groups separate the two shifts. Each nonempty group has a forced exact transport and gives zero sum on the triple. There is no triple common to three shifts. This proves the second property, including all possible intermediate mixtures of transported entries.

## Counting every legal witness at a common point

Fix pairing $c$. Its permanently tight triples are exactly the ones containing an edge of $`M_c`$. There are two physical moving representatives per pattern, obtained from one another by exchanging every chosen endpoint with its mate. At the $c$ face their common score is
$`\eta(\sigma_i\sigma_j U_{ij}+\sigma_i\sigma_l U_{il}+\sigma_j\sigma_l U_{jl})`$, where the physical left sign is positive. Its maximum is $`3\eta`$. It requires three signed entries equal to one, leaving zero budget on every other entry. These signs and positions determine the pattern completely. Every tight term is constant there, so this upper test at a point of the face applies to **any** witnessing law, with either or both representatives and any positive total moving mass. Conversely a small step from a positive tight law suffices.

Now take an arbitrary common point and witnessing laws for any list of distinct patterns. Choose one preimage and one vertex with positive weight in a fixed convex decomposition of it. This vertex wins every one of the laws. Denote its shift support by $S$.

For a witness with no moving mass on triples meeting a shift of $S$, each moving triple used has leading score zero. Compare against the point on the $c$ face attaining $`3\eta`$ on both representatives and one on all tight terms. The first point cannot exceed any of these bounds, so it must attain the moving bound on at least one representative. Three entries of $B$ must all equal one. There are at most twelve such edges, giving at most $`\binom{12}2/3=22`$ triangles, since two distinct edges determine at most one triangle. Each accounts for at most one pattern.

If any other witness occurs, there is one with a moving triple meeting a shift of $S$. Both its representatives then meet both banks. Let $`w_j`$ be the average leading score at pure shift $j$ on this witness. Their sum is two since tight triples also meet both banks. Their maximum $M$ is at least one third. Indeed the total tight mass and the two individual representative masses sum to one, and each of the three is bounded by some $`w_j`$. A pure shift with zero deviation supplies score $M$. If $`|S|\ge7`$, some supported $`w_j\le2/7`$, whence the lifted vertex scores at most
$`M-\delta/21+3\eta\lt M`$. This contradicts its optimality. Thus $`|S|\le6`$. Every pattern in this second class has a representative containing one of the $`m|S|`$ supported matching edges, with $`2m-2`$ possible third labels. This proves the upper bound (1) for the entire list. The argument never requires the same tight part, scale or representative across patterns.

For the lower bound use any one other shift $d$ and its entire face. All triples $`L_i,R_{i+d},L_l`$ score one there. Require $`l\notin\{i,i+d-c\}`$. In the labeling $c$, the negative bit $`i+d-c`$ of the pattern is distinguished by its sign relative to the two others. It specifies $i$ since $d$ is fixed and then the remaining bit specifies $l$. The $`m(m-2)`$ patterns are distinct, and the pure laws already suffice.

## A change in the labeling

Take any bipartite perfect matching different from every shift. Select one of its edges, belonging to shift $c$. The uniform law on triples containing that edge exposes exactly the $c$ face as proved above. A second edge of the new matching fails to belong to $`M_c`$. Add a third label from a third $c$ pair to that edge. A small step toward this triple exposes a **unique** point by the three-entry budget. Both laws are entirely tight in the new labeling. Moving a sufficiently small positive amount toward any of its patterns now leaves this same point winning. This gives all $`4\binom m3`$ contacts.

A related failure uses just one identification and applies to the next version too. Start with a uniform tight law for shift $c$ and move slightly toward a triple on three different pairs. Identify two of those bits with signs making the corresponding endpoints opposite. The entire resulting law is now tight. Its unique winner admits every pattern on the remaining $`m-1`$ bits by a further small step. All strict gaps persist at these steps by finiteness.

## Every matching near its own uniform tight law

In the [DENSE lift](../om-dense-triples/projection.md#2-which-face-wins) set its scalar to one, call its transported matrix $Z$ here, and add

```math
                       \sum_{i\lt j}|Z_{ij}|\le m/2+12 .
```

Here $Z$ is the **output** matrix denoted by $B$ in that source. The input bounds there imply absolute output bounds of one, so the new linear constraints cost $`O(N^2)`$. Write $A$ for the resulting body with its own sufficiently small positive scale $`\gamma`$ in the source's output formula. To check the restriction directly, at the uniform tight law for any perfect matching the leading term is maximized uniquely in the doubly stochastic matrix at the permutation interchanging mates, by strict rowwise maxima. At this permutation the two transports are forced. Within-pair entries of $Z$ equal $`1/2`$ by the fixed diagonal and opposite rows. The cross entries are precisely the signed copies of $U$ above. The new bound leaves exactly three units in the unordered $U$ table. Every allowed table is still realizable using input $`Z/4`$ in the original constraints. In particular the matching permutations remain feasible. The bounded system has finitely many vertices away from each such permutation. Choose $`\gamma`$ retaining their strict gaps simultaneously at all these laws. All tight triples score one on the whole indicated face, which persists on a relative neighborhood.

On this face any moving pattern scores $`\gamma`$ times the same signed sum minus $`\gamma/2`$. Its maximum again specifies the unique table and the pattern. Hence the one-pattern conclusion holds for that labeling at every point winning anywhere in the indicated neighborhood, even if the laws for contacts are outside the neighborhood. This includes the fixed-single four-atom changes from a generic positive anchor there.

Finally use $`C+A`$ with the product lift. Any fixed decomposition of a winning point wins separately in both summands, by equality of support values. Thus the cyclic bounds from above are retained everywhere, and the one-pattern test applies for every matching at its own neighborhood. At a cyclic uniform law both faces have the three-unit budget. A small move to any one moving triple selects a unique point in each, hence also in their sum. This proves the asserted failure after one identification.

## Checks and limit

[Cyclic.lean](Cyclic.lean) checks the small supported shift, the one-third bound, the weighted strict gap, saturation with two possibly unequal representative masses and the exhausted budget. The five axiom checks at trust zero, warnings as errors and Lean 4.19 report only `propext`, `Classical.choice` and `Quot.sound`. See also [the source residue check](../om-switch/Residues.lean) for the band and finite-scale identities. [cyclic.py](cyclic.py) checks all ambiguous triples through $`m=32`$ at the four indicated powers of two, both representatives and the lower-bound counts. It checks the two-step change on all 20 and 40,312 noncyclic bipartite matchings for $`m=4,8`$ respectively. These are finite checks of incidences and scores. The fractional system, cost accounting, interpolation and conclusions about the continuum are hand proofs. Reproduce with [the previous commands](contacts.md#evidence-and-scope) and these filenames. The comparator bound for $A$ is the same [external input](incidence.md#evidence-and-gap) as in the matching example. The controls are adaptations of the cited local sources. Priority is open.

This excludes proving the global statement just by finding many patterns at a point for one of these designated cyclic labelings, even testing every legal law there and the uniform neighborhoods of every other pairing. It does not exclude a test varying the labeling or going beyond those neighborhoods. No lower bound for arbitrary redesign is inferred from this particular example.
