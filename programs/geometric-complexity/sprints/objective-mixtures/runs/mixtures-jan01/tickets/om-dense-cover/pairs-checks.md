# A second verification of the signed row bound

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author checks of [the two-copy obstruction](pairs.md) at `837ab83049e5d9c00260c6a29155999b75112e38`. Use [the replay commands](checks.md#replay) with [pairs.py](pairs.py) and [Pairs.lean](Pairs.lean).

## A recurrence proof

In (2) of the proof one can replace 20 by eight. Let $`p(n,r)`$ be the supremum of the survival probability for a space of rank at most $r$ on $n$ coordinates, with $n$ even. For positive $r$ choose a coordinate carrying a nonzero evaluation, dropping the zero-space case. As before, at most $r$ mates allow a nonzero solution supported just on that pair. Otherwise project the solutions of the signed equality onto the other coordinates. For at least one sign the dimension falls by at least one. The remaining matching and signs are uniform conditional on this exposure. Thus

```math
           p(n,r)\le\frac r{n-1}
                  +\frac{p(n-2,r)+p(n-2,r-1)}2 .
```

For $`n\le 8r^2`$ the desired bound is trivial, and $`p(n,0)=0`$. Otherwise use induction on $n$, with the two terms on the right bounded by $`8r^2/(n-2)`$ and $`8(r-1)^2/(n-2)`$. After multiplying by $`n-2`$ the resulting bound is at most $`8r^2-7r+4`$. This is at most $`8r^2-16r^2/n`$ since $`r\ge1`$ and $`n\gt8r^2`$. The published constant is sufficient for all applications.

## Scope

* Exact rational recursion passed on 2,176 cells through 256 labels. The enumeration used 32,052 signed pairings of four through ten labels on each of three lines and three planes. At ten labels a dense constant vector survives with probability $`1/32`$, a fixed two-position equal vector with probability $`1/18`$, and the coordinate plane on those positions with probability $`1/9`$. Seven overlapping edge sets were tested on all 11,445 matchings of eight, ten and twelve labels, checking disjointness of matched rectangles and the expectation bound.
* All five `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound` with trust zero and warnings fatal. `mates_independent` checks independence at the selected coordinates, `sign` checks the existence of a nontrivial sign and `step` checks the inductive arithmetic. `losses` and `rectangular` verify the two final bounds under the stated dimension estimates.

The exposure argument, the matrix selection before the row estimates, the law perturbations and the grouping of projected spaces remain hand arguments. [The earlier tests](trees-checks.md) instead use independent signed actions on whole banks. The single-row estimate applies after pairing the largest row images first. No external premise on random subspaces or matching polytopes is used. [The baseline and literature limits](checks.md#comparisons) apply. Independent review and priority are open.
