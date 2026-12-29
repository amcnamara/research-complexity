# Choosing the recipe after seeing the table

GEOMETRY · 29 December 2026 UTC · [Observation bound](observations.md) · [Finite checks](selector.py)

The fixed observation theorem extends to a **table-dependent** choice among sufficiently few recipes. For the method of finding an affine slice, there is also a limit at logarithmically many selector bits. A selector naming an absent pattern realizes that obstruction with linear wires.

## Small menu with arbitrary selection

Keep the [fixed observations](observations.md#result-and-order-of-choices), including $`p=b^2`$, $`n=b/2`$, $`w=\log_2 p`$ and $`\tau=1/(64\cdot 4^d)`$. Before the low permutations, prescribe a menu of at most $`2^{p/w^{32}}`$ possible families. In each family allow one common space of dimension at most $`p/w^{32}`$ and at most $`M\le p^\tau`$ entries with separate fixed observation lists of length at most $`p^\tau`$ per bit. Fix one family and any attainable common values after the names are chosen. For each entry fix the functions of its observations with the names and common values as parameters.

Suppose that on **every** true table with those common values, **some** entry in this family gives an accepting history. Selection may depend arbitrarily on the whole table and all reports. As always soundness is unconditional on the supplied string. Under the same physical hypotheses of depth $d$ and at most $`p^{1+\tau}`$ ports, the probability over the low names that any such family and choices work remains at most $`\exp(-\Omega(p/w^8))`$.

To prove it, start with the common nonempty true slice. Run the [marked gate restrictions](observations.md#finding-a-common-slice-for-the-large-gates) for each of the $M$ entries in turn on the remaining slice, including the acceptance gate for that entry. At no step does this require that this particular entry accepts on the current slice. The argument fixes its marked values, whatever they are. Further restrictions preserve these constants. At the end there is a true word left, and therefore one entry whose fixed acceptance value is true throughout the final slice. Take $C$ to contain the original common space and all observations fixed for **any** entry during this procedure. Only the successful entry's individual port spaces are needed for the [dual argument](observations.md#why-all-report-relations-must-be-visible).

The extra common dimension is $`O_d(Mp^{1-2\tau})`$, and the log number of records including the successful index is $`O_d(M w p^{1-3\tau}+\log(2M))`$. Both are $`o(p/w^{32})`$. The family count and initial common dimension still fit [the permutation estimate](permutations.md#statement). There is no physical copying of this verifier. Repeating the analysis consumes only the stated common rank and the union bound.

In particular a selector using $`\lfloor\tau\log_2 p\rfloor`$ bits may depend on the entire sample. A longer selector depending only on the names can first choose the family. A selector with an arbitrary polylogarithmic bit bound may have far more entries within a family.

## Conjunctions of small tests

Suppose the verifier instead has at most $`p w^c`$ tests for a fixed $c$, all required to pass. Each test sees at most $a$ physical input pins, including any supplied fields. A field has at most $r$ fixed observations, and put $`A=a\max(1,r)`$. For this statement $a$ and $r$ are polylogarithmic. Include all internal gates in the physical budget if implemented. The tests in the proof can be arbitrary predicates. Their supports are fixed before the low permutations. They may use the names as parameters.

The preceding conclusion holds for

```math
 M\le \frac{p}{(A+w) w^{32}} .
```

Indeed for each entry, if some test can fail on the current true slice, fix all observations of that test at a failing word. This uses at most $A$ new dimensions. Every subsequent word rejects this entry. Otherwise we already have an entry accepting the current slice. Since some entry must work on every word we cannot eliminate them all. The additional common rank is at most $`MA`$ and the log number of records is $`O(Mw+\log(2M))`$, specifying only the first failing test used per eliminated entry in a fixed order. Each surviving test uses a space of dimension at most $A$ and the total is at most $`p w^c A`$. The same [dual argument](observations.md#why-all-report-relations-must-be-visible) applies directly, because matching an accepted observation pattern at each test is sufficient. This proves the claim. Thus in this model a counterexample to the observation bound requires at least $`\log_2 p-O(\log\log p)`$ bits of free table-dependent selection.

## A guard with no large affine slice

For comparison, put $`m=\lfloor p/w\rfloor`$ and partition the first $`mw`$ table pins into disjoint $w$-bit blocks. Supply

```math
 u\in\{0,\ldots,m\},\qquad s=\lceil\log_2(m+1)\rceil
```

using $s$ pins. Require an in-range value and require **each** block to differ from the zero-extended value $u$. This can be printed by enumerating the $`m+1`$ legal values for the range test and comparing each block in parallel. This takes $`O(ms+mw)=O(p)`$ ports in constant depth with no free selector fan-out. The fixed low-level comparisons and range bits can also be expressed as a conjunction of small predicates, taking a single range predicate on the selector for the latter. Every table has a missing value among the $`m+1`$ choices. At each frozen choice all these new supplied bits are constants, hence permitted group sums with zero observations.

For a fixed choice $u$, every nonempty affine subspace of table words on which $u$ is always accepted has codimension at least $m$. Indeed if the projection onto any one block were full, some word would have that block equal to $u$. Failure of surjectivity gives a nonzero normal supported inside that block, constant on the affine subspace. The $m$ disjoint blocks give $m$ independent normals. Conversely fixing the bottom bit of each block opposite to the bottom bit of $u$ suffices. This proves equality. It applies at every fixed name list, since the true report map is linear in the table and the true word contains the table.

Nor can the selector itself be recomputed on a slice of codimension $t$ from $r$ fixed parity observations per selector bit if $`t+sr\lt m`$. Fix all $s$ lists at a point of that slice. On the smaller nonempty slice, of codimension at most $`t+sr`$, the selector becomes constant, contradicting the bound just proved. This includes the slice sizes and per-field observation allowances in [the theorem](observations.md#result-and-order-of-choices).

Attaching this test to any read verifier preserves exactly which public inputs have an accepting history, even for single-name changes. The new selector may use the original selector along with $u$. The added pins need no incidence charge by group. An original acceptance can have **several** extensions. Thus there is no implied preservation of a signed count or one-to-one endpoint projection. With no underlying test the guard accepts every false report after a suitable choice.

The example rules out extracting a fixed recipe on a large affine slice merely from joint coverage by a logarithmic number of selector bits. It does not rule out removing a redundant guard, changing the verifier or a different proof for arbitrary selection. The finite checks enumerate all four- and sixteen-bit tables and all encodings of $u$, check complete block projections on small affine spaces, and compose the additional test with both [recoded read schedules](prefix.md).
