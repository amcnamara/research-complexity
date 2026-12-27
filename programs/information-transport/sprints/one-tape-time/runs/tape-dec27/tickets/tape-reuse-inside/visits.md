# Does the filter preserve the rectangle?

Two finite tests of [the signed record](inside.md#signed-sum-on-the-actual-cap) at `32d28dc8b6bb6335ca71d0ac06d79b85e5158cff`. Run `python3 -B visits.py`. The width and concentration threshold here are for testing the record identity. They need not satisfy the asymptotic choices in the lower bound.

## Four inputs defeat either unrecorded selection

Use two blocks of side two with fixed selectors and a selector after two bundles per block. Fix all data zero except $`x`$ at the first identity port and $`y`$ at its matching target. The correct bit is $`xy`$. A finite machine on this slice outputs zero. Its head starts at zero and performs only the following movements. No work cells are changed.

* Holding $`x`$, make the excursion $`0,1,0`$ if $`x=1`$.
* Holding the first selector, make the prescribed walk from zero to four.
* Holding $`y`$, make the excursion $`4,5,4`$ if $`y=1`$.

Each walk finishes in the same control state for that stage across the four inputs. Any other advances are stationary. A boundary just before cell $`a`$ has offset $`a\bmod 4`$. In each test all four inputs have the **same** original record at the candidate offset. The only crossing there is on a fixed step during the selector hold. All snapshots are blank, the cut before that selector has the same exposed symbol, and the source and target are on different sides.

1. Take the walk $`0,1,0,1,2,3,4`$. The four crossing counts are $`(1,3+2(x+y),1,1)`$. Bisection always selects offset two. The movement cap eight retains exactly $`x+y\le1`$.
2. Take the walk $`0,1,2,3,2,3,4`$. The counts are $`(1,1+2(x+y),1,3)`$. All paths meet cap ten. Bisection chooses offset zero exactly when $`x+y\le1`$ by its left tie rule.

Either raw filter removes precisely the unique incorrect corner. The retained set fails the product test. Its absolute signed mass $`3/4`$ exceeds the single-pair rectangle estimate $`2^{-1/2}`$ relative to this four-point cube. In both cases recording the side subtotals distinguishes all four inputs, allowing whole rectangles to be retained. No algorithm for solving the full problem is claimed by this experiment.

## Holds, data-dependent durations and snapshots

The second test uses two blocks of side two, insertion points two and four, selector lists $`(0,1),(1,0)`$, and all four tested offsets. For each parameter tuple fix the remaining bits and visit draw arrays using the seeded generator in the script. Vary ten data bits, five per block. These are the identity ports at vertices zero and one, the fourth nonidentity port at vertex zero, and the first two targets. All vertices here use row-major numbering. This gives 16,384 executions.

A bounded cursor in the control determines a route between cells zero and four with the target order depending on the selector. An inspected cell is changed by the scanned bit. A local excursion during an input hold can depend on that bit, the old cell and a draw. It consumes an extra draw. The last movement of a transfer advances the input and can coincide with a cut. There is also marker work. The route is defined on this bounded input size with no work-position query. Positions and visit numbers are checked or used to supply draws only by the observer.

The observer splits the most populated tile at each cut, logs the answer and required visit fields, and groups the full ten-bit cube at each tested offset by this record. For each class it checks that the advance labels agree and the product of the sizes of the label projections equals the class size. A submatching on free bits determines a bipartition. The script refines each side by its movement and child-interval crossing subtotals, tests the product on those sides, and checks constancy of total moves and the event of choosing this offset. It uses the median movement in the test cube as a fixed cap for that cube.

* 8,948 original product classes passed. Thirteen had more than one label projection of size greater than one.
* 1,915 refined rectangles passed the cap and selection test. Of these, 406 had multiple inputs and a nonempty separated matching.
* On every retained rectangle the squared signed sum times $`2^l`$ was at most $`2^{20}`$, where $`l`$ counts separated free pairs. The test fixes other data coordinates, so it charges only pairs with both ends in the free cube.

The simulation checks identities at fixed draw arrays. The proof that visit arrays give the correct marginal law, the large-cut lemma and the record count require separate arguments.
