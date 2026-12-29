# Tests of the cover comparison and limits of the evidence

The [application](application.md) uses the [general comparison](comparison.md). These tests use only given permutation actions. They do not enumerate the actions on the printed diagrams.

## Nonregular boundary covers and the planted example

[cycles.py](cycles.py) takes both five-sheet tuples on the [two-copy control](../planted-orbit/source.md) and the three-active-summand tuple of [the marked family](../planted-orbit/transport.py). For each take also the action on ordered pairs of distinct sheets. Projection to the first coordinate is a connected degree-four covering of the original five-sheet cover. Indeed the action has image $`A_5`$, transitive on such pairs, and every orbit used here is also checked by the rank of the incidence matrix. The five-sheet action is nonregular, with a nontrivial point stabilizer in the monodromy group.

A circle disk encloses two downward geometric meridians. Its parallel on the circle boundary reads their ordered product up to conjugation and inversion, by cutting the twice-punctured disk along paths to its punctures. Either starting order gives the same cycle lengths. The knot torus uses the based preferred longitude. For each actual cycle the test divides the signed determinant by the cycle length and checks primitivity and the required residue. It computes $`w_i^2`$ from the two directions, using the sign convention $`d_i=-(a_i-e_i)/2`$ in the [slope calculation](application.md). A global sign reversal reverses $B$ and leaves the divisibility tests unchanged.

On the two-copy control the literal $P=1800$ output has **9,702,023 crossings**. The test prints them once and checks every row. The two actions use the same rows with $B/P=-976$. Among the 1,399 circles the counts for each partition on five sheets are as follows.

| Class | $`1+1+1+1+1`$ | $`1+1+3`$ | $`1+2+2`$ | $5$ |
|---|---:|---:|---:|---:|
| Supplied | 997 | 40 | 8 | 354 |
| Alternative | 1006 | 40 | 4 | 349 |

The knot cycle lengths are $`1,2,2`$ on five sheets and ten cycles of length two on twenty sheets. Thus for example the five-sheet preferred surgery lifts once with determinant $-225B$ and twice with determinant $-225B/2$. The full comparison at cutoff twenty uses $`A=E=232792560`$ and $`P=2AE`$. On this control the numerical crossing count is $`584193813186791808023`$. The twenty-sheet replay walks the slots with repeated local states skipped. It **does not** produce a literal diagram of that size.

## A nonzero transfer and a nonlifting class

For each action, use the plat presentation with one oriented generator per upper pair. The two upper labels are inverse. Propagate by the signed Hurwitz rules, impose each lower pair product and add the preferred slope relator. The lifted presentation complex suffices for first homology since it gives the cover subgroup as its fundamental group.

In a word, record at each sheet the endpoint and edge chain of the lift modulo four. Products act rightmost first, so the chain for $ab$ starting at $s$ is the chain for $b$ at $s$ plus that for $a$ at $b(s)$. Equivalently take edges for inverse generators with the usual right action and lift inverse relators. This is just a choice of edge orientations and attaching directions. Two binary masks store low and high bits of all edge coefficients. The test walks a slot until its actual signed state returns, checking the permutation of strands, both lifted labels and both raw path products before skipping whole repetitions. At the advertised parameters these data agree with the old slot on entry and exit. The test accounts separately for writhe, upward traversal and the based slope. It checks that every lifted relator closes and has zero chain boundary modulo four.

Write $F$ for the matrix with those relator chains as rows and $s$ for the number of sheets. The binary first Betti number is $`bs-s+1-\mathrm{rank}_2 F`$ with $b$ upper pairs. The defect $e$ below is the codimension of the image of reduction from $`H^1(-;\mathbb Z/4)`$ to $`H^1(-;\mathbb F_2)`$. Coboundaries lift. After unit elimination modulo four, every remaining independent relation with diagonal factor two gives one obstruction. A second calculation lifts each binary cocycle $z$ as a vector of zeros and ones and measures the span of $`Fz/2\bmod 2`$ modulo the column space of $F$ over the binary field. Indeed adding $2v$ to a lift changes the obstruction by $Fv$.

For the degree-four map sum the four lifts of each oriented edge over the five-sheet cover. For every lifted relator the test compares this sum with the four corresponding relators upstairs. It measures the rank of transferred binary cycles modulo the upstairs relators. This is also the rank of degree-two pullback by the cap-product identity.

| Given action | $`(b_1,e)`$ on five sheets | $`(b_1,e)`$ on twenty sheets | Transfer rank modulo two |
|---|---:|---:|---:|
| Supplied | $`(2,0)`$ | $`(9,0)`$ | 2 |
| Alternative | $`(2,0)`$ | $`(9,0)`$ | 2 |
| Three active summands | $`(4,0)`$ | $`(21,1)`$ | 4 |

Two adverse cases occur in the last row.

* The degree vanishes in the field, yet degree-two pullback has rank four.
* On the twenty-sheet cover there is a degree-one class $x$ that does not lift. The test prints a cocycle mask and a relation mask annihilating $F$ modulo two but pairing to one with the obstruction. For the full period these are `0xf3f50f0f3f93005f270d8fa00f3f51d2b` and `0x50f0f00000000cca09f300065606c50041ad781a`. Bits run first by sheet within each generator or relator, starting at bit zero. Thus $`x^2\ne 0`$. Indeed the connecting map of the modulo-four extension is the square in degree one. On a triangle lift the edge values to zero or one. The integer coboundary divided by two is the product of the two consecutive edge values. By duality some oriented triple with two entries $x$ is nonzero. This explains concretely why a proof lifting **all** classes on the whole cover would fail.

For an adverse comparison the script also propagates the changed labels and chains without assuming any slot agreement at printer parameters $30$ and $60$ on these same actions through $`A_5`$. The lifted relation matrices modulo four change, but the two numerical columns of Betti numbers and defects stay unchanged. Those tests decide neither full triple equality at the smaller parameters nor an optimal period.

## Replay and coverage

From the repository root, with Python 3.12 or newer and pinned Lean 4.19.0, use the following commands. The Git check pins the three external Python inputs.

```sh
t=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets
d="$t/cover-products"
rev=b3ebd63eb4f4bdbb8b5e5e14cad952e7435298b1
git diff --exit-code "$rev" -- "$t/one-filling/filling.py" "$t/planted-orbit/transport.py" "$t/planted-orbit/trace_check.py"
PYTHONPATH="$t/planted-orbit:$t/one-filling" python3 -B "$d/cycles.py"
(cd lean && ~/.elan/bin/lean "../$d/Lift.lean")
node graph/github_math.cjs "$d/comparison.md" "$d/application.md" "$d/checks.md"
```

[window.py](window.py) computes a sufficient cutoff and the two period factors. To print, put the directory of `filling.py` and this directory on `PYTHONPATH`, and call `print_at_cutoff(source, k, stream)` with the [literal input format](../one-filling/filling.py). The optional `primes_only=True` uses the smaller parameter for the prime-field statement. The checks include cutoffs five through 128. The general size estimate is proved in the application. The code does not compute full cup product tables. The [Lean scope](comparison.md#comparison-with-prior-results-and-formal-scope) is arithmetic and the abstract naturality deduction. The topological proofs and their composition are author arguments awaiting review.

## Prior work and residual scope

* [HD-TOWER](../../../../../../../../branches/high-distance-cover-transfer.md#hd-tower-logarithmically-many-sheets-and-all-maps-between-covers) at `b3ebd63eb4f4bdbb8b5e5e14cad952e7435298b1` already gives one polynomial period $`4E^2`$ for the bounded category with sheet maps and first homology **dimensions** over the stated prime fields, by wreath products. Its base is a double branched cover. Here the preferred filling on the knot itself requires a second slope calculation. The extra data are the products, orientations and natural comparison of the cohomology maps.
* [Gilmer, Theorem 2.7](https://msp.org/agt/2007/7-4/agt-v7-n4-p04-p.pdf#page=4) and [Remarks, Theorem 2](https://arxiv.org/pdf/0711.2673v1#page=2) already contain the single-manifold odd comparison. The [local proof](comparison.md) explains the even qualification. The incoming lead [Gilmer, 0810.4320v4, §1](https://arxiv.org/pdf/0810.4320v4#page=2) concerns an invariant of weak prime congruence. The [oriented class argument](../../reports/2026-12-29-160405-alignment.md) concerns the base action. The comparison here works on the full first cohomology of each matched component.
* [Kawauchi, 1992, Main Theorem, pp. 300–301](https://ir.library.osaka-u.ac.jp/repo/ouka/all/4930/ojm29_02_07.pdf#page=3) studies lifts of specified regular covers under imitation. [Auckly, Kim, Melvin and Ruberman, v2, Theorem A](https://arxiv.org/pdf/1804.03777v2#page=2) gives an invertible homology cobordism with group ring coefficients. For covers carried from the source, such homology comparisons can give ring comparisons by restriction along the covered cobordism. A pullback construction alone leaves open whether every small action of the new base factors through the prescribed map. Our reverse direction uses the two explicit slope systems.
* I compared historical and program records, semantic search, full text, the offline academic graph and public primary statements. The graph used arXiv 316 with changes through December 29, 2026, S2AG CS dated November 10, 2026 with both endpoints retained and citing year at least 2020, and July 2026 Crossref-to-arXiv links. I checked incoming and outgoing records for both Gilmer papers on congruence under their arXiv and publication identifiers. The indexed passages were math/0612282v6, pp. 4–6 and 0711.2673v1, p. 2. The latter was checked in the requested preprint edition. The December 29 OpenAlex updates found nine and one incoming records respectively under the publication identifiers. They lack outgoing refreshes. Semantic Scholar throttled attempts on the latter paper including retries. I also followed the weak prime congruence, Rolfsen twist and equivariant hyperbolization leads. Older and non-CS citations, all journal revisions and other imitation variants remain incompletely covered. Priority is open.

The first issue for independent review is the passage from the simultaneous surgery picture to the **same** dictionary on nonregular covers, including the local even correction and the degree-two transfer square. No step of the stated comparison is left conditional on global lifting. A separate stronger question is whether the same printer at the earlier smaller period preserves all triples. The finite checks above do not answer it.
