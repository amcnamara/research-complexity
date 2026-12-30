# Verification record for the image check

[Scope and derivation](review.md) · [Pinned claim and proof](https://github.com/amcnamara/research-complexity/blob/3f4cf0acfbd04c10782285618089db6f81e4c054/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/windows.md)

## Independent tests

[images.py](images.py) evaluates the full pyramid with exact rational arithmetic. In each case the first map outputs the final readout together with the requested exposing coordinates and a redundant zero. Take faces in order, including a nonzero score on that zero coordinate, then drop the extra coordinates. The test checks the entire final correlation vertex set. It computes lexicographic optima separately on every factor, retaining all ties, and compares the base to the apex before evaluating the residual support.

The 23 cases passed with both a zero summand and $`S=-T'`$. The latter reflects the restricted addition. Both signs of the probe line are evaluated on the same maximizing faces. Every tested interior second difference is at least six. All eight endpoint patterns of three independent unit errors leave at least two.

| Cases | Geometry tested | Installed polygons per case |
| --- | --- | --- |
| 18 | All six linear automorphisms of the two-bit simplex at $`p=1,2,4`$ | 24 |
| 1 | Delete one of three bits with two representatives per vertex | 1,680 |
| 2 | Keep two of three or four bits after a flip and a rational shear invisible on the selected face | 1,680 or 43,680 |
| 1 | Five-bit change of the cut reference, with all pulled face scores zero | 7,203 |
| 1 | Eight bits with an exposed equality, one deletion and a shear | 1,058,841 |

The shear coefficient is $`(10^{12}+1)/997`$. In the four-bit test reversing the two effective face scores changes which words survive. The eight-bit test uses exactly $`n=3k+5`$. Columns invisible to every pulled face and probe coordinate have seven choices each, all counted by multiplicity. Identical score lists can also be grouped because support values add. The tests use the normalized fold endpoints at every step. They exercise selected chains and parameters only.

### Formal scope

* [Parity.lean](Parity.lean) proves `recover` and `minor` for the six target words, using diagonal entries as singles. The determinant excludes any two copies of the same symmetric coordinate. The proof needs only six distinct words and the specified alternating differences.
* [Witness.lean](Witness.lean) proves `probe` with fixed orientation for the entire line, `shortProbe`, both integer radius bounds, the real box comparison `boxBeats` and the unit-error margin `gap`.
* [Faces.lean](Faces.lean) proves `pullList` for linear maps with arbitrary kernels. The theorem `survival` starts with a sum base and apex, zero evaluations on the designated factor and strict base advantage at every nonzero pulled face score. It proves the full-factor conclusion or the all-zero case.

The assembly of the geometric witnesses with these lemmas, the polygon lift, indecomposability, circuit partition and bit counts are mathematical proofs in the review. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed with trust zero and warnings fatal. Every printed axiom list is `propext`, `Classical.choice` and `Quot.sound`, except `altRange` with `propext` alone and `altMod` with no axioms.

From the checkout root, with the sibling math workspace available, run

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-images
python3 -B "$d/images.py"
sh "$d/verify.sh"
```

### Pinned replay

I also ran the original [windows.py](https://github.com/amcnamara/research-complexity/blob/3f4cf0acfbd04c10782285618089db6f81e4c054/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/windows.py) from the pin. It passed 128 register and selector tests, 48 arbitrary lists and 45,384 ordered quadruples. [Rectangles.lean](https://github.com/amcnamara/research-complexity/blob/3f4cf0acfbd04c10782285618089db6f81e4c054/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/Rectangles.lean) proves the incidence implication and [Moments.lean](https://github.com/amcnamara/research-complexity/blob/3f4cf0acfbd04c10782285618089db6f81e4c054/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/Moments.lean) proves the eight-point minimum for a balanced nonzero real support under the stated vanishing literal sums. The literal hypotheses follow by expanding complements, with repeated indices reducing to singles or zero. The two printed axiom lists use `propext`, `Classical.choice` and `Quot.sound`.

```sh
pin=3f4cf0acfbd04c10782285618089db6f81e4c054
parent=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector
git show "$pin:$parent/windows.py" | python3 -B -
for name in Moments Rectangles
do
  git show "$pin:$parent/$name.lean" | (
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  )
done
```

## Comparisons and limits

The [earlier polygon test](https://github.com/amcnamara/research-complexity/blob/bb5e533ce46c6439ec5c783fd82d2e5d04d83891/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md#L5-L31) already accounts for the dyadic lift, convex additions and unit error. The [earlier fixed selector](https://github.com/amcnamara/research-complexity/blob/175b98aac0e0136faccf006a10fb3f48b27d72e6/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/survival.md) already handles changing the faces with a prescribed output selector. The additional issue here is choosing a single list **before** the output map is known, with integral terminal tests after every such real map. The earlier proofs do not give that quantifier by enumerating the completions for one map.

* The pair count is an instance of the [Kővári–Sós–Turán method](https://www.impan.pl/en/publishing-house/journals-and-series/colloquium-mathematicum/all/3/1/94006/on-a-problem-of-k-zarankiewicz). [Fenner et al., Theorem 2.7](https://arxiv.org/pdf/1005.3750v2#page=5) count for forbidden two-by-two rectangles. Here a pair can repeat twice before the needed third incidence.
* [Ghorbani et al., Lemma 4](https://arxiv.org/pdf/1810.02296#page=6) treats integer trade volume. For the separate parity argument the standard Reed–Muller evaluation matrix with a constant row and all monomials through degree two has no dependence on six columns modulo two. Indeed for $`m\ge3`$ its dual has distance eight by [Abbe, Shpilka and Ye, Section II, Table I](https://arxiv.org/pdf/2002.03317#page=6). Each alternating combination uses four words and its coefficients sum to zero. The constant row therefore adds no constraint on these combinations. The direct recovery proof avoids a coding premise.
* [Montúfar, Ren and Zhang, preprint Theorem 3.12](https://arxiv.org/pdf/2104.08135#page=11) give the layerwise maxout region bound, numbered [3.13 in the journal](https://epubs.siam.org/doi/pdf/10.1137/21M1413699#page=15). Compare [Telgarsky, Lemma 3.6](https://arxiv.org/pdf/1602.04485#page=8) for univariate piece counting. The direct line argument permits signed affine skip connections, charges physical maxima and separates the final envelope.

I searched the program and archive semantic indexes for selector changes, correlation faces, cyclic polygons and shared signed networks. The offline title and two-way citation checks included the papers above and the lift and pyramid sources in the review, using preprint and publication identifiers where available. The CS graph of November 10, 2026 has abstracts from 2018 and citing works from 2020. The search also used arXiv release 316 with supplements through December 29, 2026 and July 2026 Crossref-to-arXiv links. The journal identifiers for the pyramid, extremal grid and maxout results lacked local citation matches. I checked primary texts separately. Older references, corrections and later editions have incomplete coverage. Priority is open.

The `signed` decision is that choosing the map after seeing the addition cannot guarantee shallow support for the specified terms. A separate test would need to control what remains after removing common summands or replacing the pair. This review covers only the pinned statement.
