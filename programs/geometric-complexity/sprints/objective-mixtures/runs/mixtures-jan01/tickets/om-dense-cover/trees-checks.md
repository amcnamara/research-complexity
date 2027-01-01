# Verification of the partial matching construction

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author checks of [trees.md](trees.md) and [the price correction](order.md#1-prices-and-contacts) at `69919e1d112886c28b83a9d12c2c33b32cb283e2`. Use [the replay commands](checks.md#replay) with [trees.py](trees.py) and [Trees.lean](Trees.lean), and repeat [check.py](check.py) for the corrected prices.

## Finite evidence

* The singleton $`(s,t,j)=(1,0,0)`$ gives zero on both sides of the corrected display. All 1,028 mode and count cases through 256 hits agreed. At $`(s,t)=(0,1)`$ and zero through three hits the results were $`1,0,0,1`$.
* All four-leaf fractional marks on the half-unit grid gave 5,184 triangle checks at the simultaneous edge caps. On eight leaves all 40,320 placements were used in each of the three target cases, including unpaired copies and a constant pair. The 6,773,760 physical triangle checks included upper bounds everywhere and equalities on all matched triples.
* Counting ordered pairs of placements by score multiplicity includes both possible strict orders and all ties. The exact target means were $`3268/11025`$ with both bits paired, and $`2/7`$ in each other case. Every tested outside interaction had zero mean. All placements here are deterministic tests of the expectations. The uniform guarantee on the finite number of layers uses the hand concentration argument.
* On five bits the 3,840 signed actions averaged the test vector's outer product to a scalar identity. The 14,400 pairs of additional permutations on a three-dimensional coordinate example gave mean intersection dimension $`27/100`$, including 10,908 zero intersections.

## Formal and external inputs

All eleven `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`. The pinned toolchain passed with warnings fatal and trust zero.

* `binary_price` proves the corrected price identity for every real hit count under the two idempotence equations. `singleton` checks the previously failed factor at the specified values.
* `fractional`, `root` and `choose_two` check the local cap and two-tree mean arithmetic. `outside`, `positive` and `budget` check the pattern-versus-background inequality and the cost of large readings.
* `transfer` checks strict improvement when transferring available mass. `scalar` and `contraction` check the last scalar equality and the dimension threshold assuming the intersection estimate.

The geometric description and lift size, random placement, count of local contexts, use of common preimages, face dimension, trace averaging, signed identifications and four-atom result are hand arguments. The concentration estimate is [Hoeffding, Theorem 2, p. 16](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf#page=5), [journal](https://doi.org/10.1080/01621459.1963.10500830). Its short proof for these bounded finite variables is included in section 3.

The [earlier comparison](split-checks.md#comparison) describes the distinction from approximating an entire matching polytope. Additional local semantic and academic title searches for binary hierarchies and the matching and triangle inequalities supplied no result with these hypotheses. At [the stated snapshots](checks.md#comparisons) the CS graph did not resolve the original Hoeffding DOI, with no local arXiv version identified or references recovered in the Crossref subset. Literature coverage is incomplete. Priority and independent review are open.
