# Two physical comparisons and a mixed line in each input per triangle

**Necessary condition.** In the [sprint model](../../../../SPRINT.md), suppose a supplied graph has the terminal property of the [reviewed wall result](../po-check-wall/review.md) at `56ca805054e5d2316c346e0f40436257aa7b86bd`. At generic true walls every earlier gate has even lattice length and the final maximum switches strictly. Write $U,V$ for its two fixed input wires. Count all physical gates once including additions, with arbitrary depth, fan-out and repeated inputs. Take $`n\ge2`$, $`N=2^n`$, $`D=n(n+1)/2`$ and $`a_x=p(x)`$ for the vector of singles and products of distinct bits.

Refine by the fans of all wires including inactive ones, and by the target. In a full cell write $u,v$ for the two input slopes reduced modulo two, and $`r=u+v`$. In the strict winning cone $`W_x`$ at least one of $u,v$ is $`a_x`$ by the [parity characterization](../../../../TRANSFER.md#2-what-equality-modulo-two-means-geometrically). On both sides of a generic true wall $xy$ the ordered pair is locally fixed at some ordering of $`a_x,a_y`$. Indeed an even length leaves each residue unchanged, and opposite slots must supply the winners. This applies to actual optimizing slopes for every allowed lattice summand.

Call a generic interior facet a **test** if either input has odd length. A simultaneous odd change counts even if $r$ stays fixed. Record the union $J$ of earlier physical maxima with odd length at any test, whether or not reached. At a generic facet the slope change of each wire is a multiple of the common primitive normal. Thus odd length is exactly a nonzero change of its residue. Use maximal relative patches or any further finite polyhedral subdivision.

* On a small generic loop at **each** exposed triangle, some one sector has tests witnessing at least two distinct members of $J$. Even restricting to the first maxima encountered backwards from the two slots through additions gives this bound.
* **Each** fixed slot has odd jumps along at least $`\binom N3`$ different lines interior to winning cones. One line per triple uses all three words in its affine difference. The two slots may use the same line.

This strengthens a direction count for the terminal case of the [local rank control](../../reports/local-rank.md) at `f20e268ed2e98ddc95ea437661feca568985152f`. The union of physical labels can repeat across triples. No addition of the per-triangle gate charges is justified.

## Why a reversal costs two columns

Expose any triple $x,y,z$. Two bits distinguish its three words, by separating a pair left together by a first split. Penalize the fourth pattern, and penalize squared errors in fitting every other bit by its affine interpolant on the three patterns. These costs are quadratic on the cube and a constant can be dropped. At a generic exposing price avoid all slope equalities except those forced by the span of the price cone. A small transverse disk then sees only the three sectors of the target. All exposed differences at every wire lie in the real difference plane of the three words, including those used on rays inside a sector. This is the [integral loop and support argument](../po-glue/loops.md) applied simultaneously to both slots.

Around this disk there are three true switches. Hence at least one sector has different winning slots in its two incident collars. Otherwise three flips return to the opposite starting bit. This compares just the collars and allows any number of internal switches, including intervals of equality. Use $x$ for a reversing sector and name slots and neighbors so the ordered pair changes as follows.

```math
       (a_x,a_y)\longrightarrow(a_z,a_x),\qquad
       (\Delta u,\Delta v)=(a_x+a_z,a_y+a_x).
```

The two net changes are nonzero and different. In every sector, reversing or otherwise, the net change of $r$ is $`c=a_y+a_z`$ for the two neighbors $y,z$.

For each slot expand just the addition gates backwards until a leaf or maximum. The coefficient of each physical maximum is the parity of the number of those paths, with both arcs counted for a repeated input. The coefficients are independent of prices, since there is no intervening choice. Leaves never jump. If only one maximum appeared oddly at the tests of this sector, the two changes at each crossing would be $`(b_1 d,b_2 d)`$ with one fixed binary column $`(b_1,b_2)`$ and an arbitrary vector $d$ depending on the crossing. At nontests take $`d=0`$. Summing leaves a zero component or two equal components, a contradiction. This prices two distinct columns even when the direction, the exposed faces and the downstream choice vary.

For either slot the sum of its changes is outside $`\{0,c\}`$. At least one individual jump must be outside this set. Its line has a representative

```math
       \alpha a_x+\beta a_y+\gamma a_z,\qquad
       \alpha+\beta+\gamma=0,\qquad \beta\gamma\lt 0.
```

The last condition follows by pairing with the crossing price, since both losses to $x$ are strictly positive. If $`\alpha=0`$ the primitive direction reduces to $c$, since a changing single bit has difference one up to sign. Thus all three coefficients occur. The support is intrinsic to the line. A nonzero weighting of the cube annihilating all monomials through degree $d$ has at least $`2^{d+1}`$ support points. For degree zero use the constant. Otherwise split at a varying bit and multiply test monomials by the two literals to apply induction on each nonempty half. At degree two this gives affine independence on any union of two triples of distinct points, after removing duplicates. Hence a mixed line identifies its triple.

If $r$ passes through zero on an open arc in **any** sector, each part from a collar to that arc has total change outside $`\{0,c\}`$. This forces two distinct mixed rays where $r$ changes, since a line meets the open sector in at most one ray of the local fan. Without that hypothesis the slot argument allows simultaneous odd changes.

## Matching test, swaps and invisible terms

Take the [published triangle with the diagonal segment](../po-glue/loops.md#the-integral-loop). In its two score differences $a,b$ inspect the grouping

```math
 \begin{aligned}
 U&=\max(0,3a+2b), & T&=\max(2a+3b,a), & V&=\max(T,b),\\[0pt]
 \max(U,V)&=\max(0,a,b)+2\max(0,a+b).
 \end{aligned}
```

The omitted form $`2a+2b`$ is dominated, using $0$ for $`a+b\le0`$ and the larger of the two shifted scores otherwise. For a literal positive-graph check use scores $`s_0,s_1,s_2`$ of the three perfect matchings of the complete graph on four vertices. These have disjoint edge sets. Put $`a=s_1-s_0`$, $`b=s_2-s_0`$ and lift each form $`ia+jb`$ by $`5s_0`$, using coefficients $`(5-i-j,i,j)`$ on the three scores. All are nonnegative. Three additions for the scores, at most twenty for the five forms and four maxima suffice for the fixture. The lifted value is exactly $`\max_i s_i+2\max(2s_0,s_1+s_2)`$, including ties. The difference coordinates remain injective on slope differences modulo two by disjointness.

Write $O,A,B$ for the residues in this chart of the three labels $0,a,b$. Traverse counterclockwise. The three true rays $`(0,-1),(1,1),(-1,0)`$ have strict earlier comparisons and strict terminal switches. The complete changes inside the sectors, suppressing repetitions of the ordered residues, are

| Strict winner | Ordered residues | Additional information |
| --- | --- | --- |
| $O$ | $`(O,B)\to(O,A)`$ | Direct change at $`(-1,-1)`$ |
| $A$ | $`(O,A)\to(A,A)\to(A,B)`$ | The root switches at $`(1,-1)`$ inside the agreement interval |
| $B$ | $`(A,B)\to(O,B)`$ | The root also bends evenly at $`(-1,1)`$ and the inactive $T$ changes oddly at $`(-3,1)`$ |

In the reversing sector the tests at $`(2,-3),(3,-1)`$ have earlier rows $`(1,0,0),(0,1,1)`$ in order $U,T,V$. The same $V$ also serves the direct change in the first sector. Agreement of residues permits distinct actual slopes.

Adding the common shift $`\max(\max(2s_0,2s_1),s_0+s_1)`$ to both slots preserves this record and terminality. The middle form never wins strictly and the two pad comparisons have only even jumps. This costs three additions, two maxima and two final additions. Computing the equal value by doubling a prior $`\max(s_0,s_1)`$ would introduce an earlier odd wall. An audit must inspect the particular physical gates.

[triangle.py](triangle.py) sweeps the exact arrangement of all form differences and checks the lift. [Sector.lean](Sector.lean) checks the reversal, the binary path obstruction and the exclusion of jumps confined to $`\{0,c\}`$ given the telescoped totals. Exposure, path expansion, geometry and counting above are hand proofs. This is an author test on a fixed matching triangle. Neither the fixture nor the comparison of published results establishes priority or an unrestricted size bound.
