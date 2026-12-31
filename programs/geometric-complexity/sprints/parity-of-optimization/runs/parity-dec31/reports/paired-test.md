# Every paired restriction detects the local failure

**Supervisor check.** The fixed comparison in [the anchor test](anchor.md#the-two-child-faces) at `2de14f5184095ff3a06eb16240f82d47e2ebc864` passes the named contact patches but fails the [reduced two-hull equality](anchor.md#a-consequence-even-for-the-balanced-family-alone) for **every** within-bank pairing, including every allowed choice of spares and representatives.

Use the notation there, with $`m\ge2`$. After restricting at the common center, expose the paired face by the sum of the negative squares from that test, with constants removed. All singles are one except a possible spare fixed off, which has price minus one. The paired edges have price minus two and other pairs zero. Each matched pair contributes one at a prescribed word. The two spares together contribute one if present. Hence the anchor price is $m$.

Take the input difference $`P-(a+U)`$ at this price. Write $`u=s_1`$ and $`v=f_{12}`$. There are three cases.

* If $`v=-2`$, then $`u=1`$ and all markers $`A_i\le4-4m`$. Every entry takes its second arm strictly in both lists. The difference is $`m-2\binom m2-m=-m(m-1)`$.
* If $`v=0`$ and $`u=1`$, the markers are $`2s_i`$. The base gaps have magnitude at least four, and the shifts at most two. Exactly the entries avoiding the off spare take the first arms. Without spares the sum of all selected fields is zero. With spares it is $`2m-1-2(m-1)=1`$, and the inactive singleton supplies another one. Subtracting $`Z+a=2m`$ gives $`-2m`$ or $`2-2m`$, both strictly negative.
* If $`u=-1`$, position one is the off spare, so $`v=0`$. The same selections give one from the active fields and minus one from the inactive singleton. Now $`Z+a=0`$, so the root ties. Project to the retained positions. The reference single and pair disappear since both involve the off spare. Every retained single and mutual product occurs in the active fields. Thus the difference on this last projection is the all-ones word score minus the anchor price. Give each retained single price minus one, all pairs zero and the anchor zero. The empty word and apex tie, but the comparison is strict by $`2\lfloor m/2\rfloor`$.

In each case all earlier comparisons are strict at the paired price, including the comparison defining $C$. Consequently no wire on the indicated refinement has two winning heights. The opposite parity class cannot tie even if projected interior points are retained. This checks that the reduced test excludes this particular adverse example. It gives no size bound for passing the test.

[Exact checks](paired_test.py) cover all pairings and spare placements for $`2\le m\le8`$. The last case uses both members of every pair so the choice of representative is immaterial. The [earlier strict arm lemmas](Anchor.lean) apply directly. The case analysis and projection are hand arguments. Independent review and priority are open.
