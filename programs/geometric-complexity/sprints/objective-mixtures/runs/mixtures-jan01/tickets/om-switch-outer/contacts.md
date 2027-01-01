# Keeping whole neighborhoods at tight rows

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · Author extension of [the class test](prefixes.md) on the same fixed outer body $H$. Same direct model, bit and comparison premises. Here we keep all members of $Z$ winning at particular boundary prices and therefore keep the support on a relative neighborhood in the actual simplex, with no claimed uniform radius.

Take all the rows covered by [class budget (1)](prefixes.md#what-the-lift-retains). For the neighborhood guarantee assume additionally that **every mode $01$ word with zero loss is invariant under every label transposition preserving the pair array**. There is no hypothesis about the number of vanishing pair words. One lift of cost $`\mathrm{poly}(n,K)`$ suffices for this entire union, with all points and words translated inside a common dilation of $H$. This lift may be combined by a convex hull with [the rare-label construction](cone.md) at the sum of the two costs plus two inequalities. Each piece avoids every marked facet.

## A change to the final condition

Use the same systems for copies and declared lengths, with the same weak integer conditions for every prefix. At the final prefix do the following.

* Keep the strict condition in mode $01$ only for count tuples **splitting** some nonempty class, meaning a count strictly between zero and that class size.
* For every pair and for every mode $01$ representative at the final prefix, require the projected point $q$ to satisfy $`q-\delta a_x\in H`$. Use the same positive $`\delta`$ throughout. Include the direct pair words even if they vanish.

The split test uses the finite count tables of [section 2](prefixes.md#2-the-bounded-polyhedral-test-on-the-actual-bits). The representative profiles are quadratic in the membership bits, using the bit products already charged there. This adds at most $`2g(d+K)`$ inequalities for translated preimages, together with polynomially many bit links. At positions past the product use the zero word. At a fractional suffix some proposed shifts may interpolate or impose further restrictions. Soundness only uses these shifts when the relevant bits have been forced.

If a touching normal terminates before the declared length, the weak prefix condition suffices. Otherwise all declared digits and representative profiles are exact at contact. The pair tests imply nonnegative pairing against every word in modes $00,10,11$. The splitting words in mode $01$ have positive pairing by their strict prefix condition. Each remaining word is its own representative, since it is a union of the final classes. Its shifted membership gives nonnegative pairing. Thus every marked facet is still avoided.

Choose $`\delta`$ small enough for **all** words and **all** $`z\in Z`$ by [the exposed-list inclusion](../../reports/2027-01-01-exposed-list.md). For a row $w$ as above and any winning $`z\in Z`$, follow [the witness proof](prefixes.md#4-why-the-promised-winners-survive), stopping at the actual terminating length at $w$. Its final integer arrays have *exactly* the transposition symmetries of $w$. Forward inclusion follows from contraction and integrality on equal coordinates. Conversely $w$ is a linear combination of the arrays by termination, so every common transposition preserves $w$. All splitting mode $01$ words therefore have positive loss and satisfy the strict prefix test. All shift tests hold at $z$. This proves retention. Support in a neighborhood follows from finiteness of $Z$. For the other rows of the class union, perturbation towards the uniform law still gives support at the row by closure.

## Controls with several kinds of ties

Take the three centers from [KERNEL](../om-kernel-radial/contacts.md#the-centers-and-the-claim) at `8fcfcaa0df573e22a28b9f08aafcd6a1dcc832aa`. Each is invariant on two label classes, a set $V$ and its complement, so $`K=(k+1)^2`$ suffices.

1. Average equally the one-hit and two-hit uniform layers at $`2\le|V|\le2r`$. The only mode $01$ zeros are $V$ and, when $r=3$, its complement. To see this, write $a,b$ for the numbers selected inside and outside $V$. If $`a\ge2`$, two hits inside force $b=0$ and one hit forces all inside labels. If $a=1$, avoiding a miss with an unselected inside label needs at least two outsiders, permitting three hits with the selected label. If $a=0$, avoiding a miss on the second layer needs at least three outsiders, permitting three hits on the first layer unless $r=3$. In that case the second layer requires all outsiders. Transposing an inside and an outside label cannot take $V$ to either allowed alternative, so every preserving transposition fixes $V$.
2. On a set of size two average equally the zero-hit and one-hit layers. Any mode $01$ word never missing on the zero-hit layer needs at least $`2r-1`$ outsiders. It can then hit three on that layer. The pair itself has zero pair loss.
3. Take the uniform law on masks avoiding $V$, with $`1\le |V|\le2r-2`$. At least $r+2$ labels remain. Avoiding zero hits requires at least three of them, also allowing three hits. There are no mode $01$ zeros, even though many pair losses vanish.

The classifications are the [two-layer calculation of KERNEL](../om-kernel-radial/contacts.md#which-forms-occur). Its body is a different centered negative body, and its result supplies a quantitative radius. Here the new point is retention by a single intermediate lift within the fixed uncentered outer polytope. A pure row can have mode $01$ zeros splitting classes. The test above still keeps that row, with no general neighborhood claim there. The [tilted low layer](cone.md#5-a-limit-even-after-adjoining-the-class-test) still obstructs this implementation because the first prefix must obey the class budget.

## Verification of both extensions

[The exact tests](cone.py) check 4,608 word inequalities on nonsymmetric laws at $r=3,4$, including the mass, singleton and pair budgets of [the cone test](cone.md#2-the-cone-for-a-partition). The dense averaging coefficients and a uniform-layer control are separate checks. On 62,464 center words the zero counts are 10 and 7 in the first family at the two sizes, and zero on both other families. Nine scaled residual fixtures check earlier-vector projection, and twelve growing-core controls check the rare-count obstruction. These verify individual identities. They do not instantiate V4 or test every possible lift.

[Cone.lean](Cone.lean) verifies the first-integer estimate, two bit-link implications, the miss demand bound, the aggregated rare-label budget inequality and the dense averaging step. All six axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The selection of witnesses, cone geometry, coverage, class argument, and assembly are by hand. The [previous source and coverage notes](checks.md) apply. Priority and independent review remain open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/cone.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cone.lean")
node graph/github_math.cjs "$d"/*.md
```
