# How many tests certify that a table is nonconstant?

A path suffix can specify which test to run. This calculation prices those tests when the only access to a Boolean table is by queries. It will apply inside sets of relabellings, where **any change of value within the set** is a legal disagreement.

## Exact cost for one set

There are $t\ge2$ entries. Fix $q\ge2$. A test is a deterministic decision tree of depth at most $q$ with no access to the table during its construction. Require that some test accepts iff the table is nonconstant. Count tests, allowing unlimited deterministic computation between queries. For a nonadaptive test all queried positions are fixed in advance. The minimum numbers are

```math
A(t,q)=\left\lceil\frac{t}{q}\right\rceil
\qquad\text{and}\qquad
F(t,q)=\left\lceil\frac{t-1}{q-1}\right\rceil
```

for adaptive and nonadaptive tests respectively. Both costs are zero for $t=1$.

**Fixed positions.** Compare a common entry with batches of $q-1$ others, allowing a short final batch. For necessity, join all entries queried by each test into a single connected component. A test can reduce the current number of components by at most $q-1$. If any two components remain, set a different constant on each of two components and set all others to zero. Each test sees the restriction of some constant table, so none accepts.

**Adaptive positions.** Run all tests on the zero table. They must collectively touch every entry. Otherwise flipping just a missed entry preserves every transcript, though the table becomes nonconstant. This proves the lower bound even with arbitrary adaptation.

For the matching upper bound place the entries in $m=A(t,q)$ rows of length $q$, repeating any entry to fill unused positions. Take the first entry $`a_i`$ in each row as its head and call the other $q-1$ entries its tail. Index the rows cyclically. The test for row $i$ reads $`a_i`$.

* If the head is zero, read the tail of row $i$.
* If the head is one, read the tail of the preceding row.

Accept when any entry read differs from the head. A constant table passes every equality. Conversely, if there are no differences, a zero head followed by a one head would force the same nonempty tail to be all zeros and all ones. Thus the cyclic head word is constant. Either branch then covers every tail, so all entries agree. This uses only two rounds. With $t=4$ and $q=2$, two tests suffice where three nonadaptive comparisons are necessary. Omitting the wrap from the first row to the last can leave the last tail unchecked on all-one heads.

## Formal coverage

[Blocks.lean](Blocks.lean) checks `PathBlocks.cyclic_agreement` on arbitrary Boolean heads and tails with $r+1$ tail positions per row, i.e. $q=r+2$. It proves equivalence of all test equalities and constancy, allowing repetitions. For arbitrary finite lists of decision trees, `PathBlocks.Test.adaptive_lower` proves that the number of distinct single-entry flips detected relative to zero is at most the test count times the depth bound. It uses `point_coverage` and `query_budget`. Its premise asks that a flip change some answer. This follows here from the required disjunction. The nonadaptive counting argument, encoding into paths and application to graph orbits are hand proofs.

Run from `lean/` with the pinned Lean 4.19.0 toolchain.

```sh
lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path/Blocks.lean
```

`#print axioms` reports `propext` and `Quot.sound` for the cyclic lemma, point coverage and query budget. The final counting lemma additionally uses `Classical.choice`.

## Scope

The resource is the number of separately selectable tests at a query cap, with exact detection by their disjunction. The entry comparison and the all-zero transcript argument are elementary. [Canonne and Gur, CCC 2017](https://doi.org/10.4230/LIPIcs.CCC.2017.27) study adaptive rounds in randomized property testing with a distance promise. Their result supplies context only. No randomness, proximity promise or cost for a global inspector is assumed here. Priority for the cyclic construction is open.
