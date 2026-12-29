# The same record test with a unique endpoint at distance six

**Intermediate strengthening.** Fix three input wires as in [the record test](records.md#format). Suppose we require a legal, source-valid target with every answer of the right colour **only** for source graphs consisting of a path of exactly six edges from zero and one isolated vertex. The distinct-record conclusion still holds. So does the obstruction to reopening many words after deleting unread coordinates, for the circuit family specified below. This is a promise on the source. We impose no path length, shape or uniqueness on the target.

Here is the key change from the [eight-edge example](../bit-three-copies/eight.md) at `023f23f66f04a04a6d6143758b0dc901b6c93072`. When one test fails, move the red endpoint into the first step of the path. With no separate label needed for this detour, three label bits suffice. All four cases used have seven vertices on the path.

## Three tests on eight labels

Let each query choose one of three roles and demand one bit of the corresponding triple. Use $a,b,c$ for the three conjunctions that all demands in that role are correct. An empty conjunction passes. At a particular label both proposals can access only the flag in their row. The entries below are pairs $(F,G)$.

| Label | Flag | Pass | Fail |
|---|---|---|---|
| $0$ | $b$ | $(3,0)$ | $(4,0)$ |
| $1$ | $a$ | $(4,7)$ | $(2,7)$ |
| $2$ | $c$ | $(0,1)$ | $(0,4)$ |
| $3$ | $b$ | $(5,0)$ | $(5,4)$ |
| $4$ | $b$ | $(2,1)$ | $(3,0)$ |
| $5$ | $c$ | $(6,3)$ | $(7,3)$ |
| $6$ | $c$ | $(7,5)$ | $(7,5)$ |
| $7$ | $c$ | $(1,6)$ | $(1,5)$ |

The array is valid for all flag settings. For $b=1$ the known edge is $`0\to3`$, and for $b=0$ it is $`0\to4`$. The complete mutual graphs for the settings used are as follows.

| $(a,b,c)$ | Labels in order | Isolated label | Colour |
|---|---|---|---|
| $111$ | $0,3,5,6,7,1,4$ | $2$ | Red |
| $011$ | $0,3,5,6,7,1,2$ | $4$ | Blue |
| $101$ | $0,4,3,5,6,7,1$ | $2$ | Blue |
| $110$ | $0,3,5,7,1,4,2$ | $6$ | Blue |

In particular on a wrong demand vector with all errors in one role, exactly one flag fails. Two failing roles can lead outside the promise. No use is made of the projected graph there.

### Wiring

Use the [same ordered intervals and controls](records.md#realizing-the-test-in-ordered-pairs), including the $t$ selectors, ordinary XOR gates and the pool with forbidden fields. Replace the label test for table entries by a constant-size decoder for the row's flag. Two multiplexers per entry still suffice. On that label each ordinary gate returns the XOR of the corresponding bit of two table entries. Excluding repeated selections, reopen one argument $`A_i`$ and keep the other pointing at $`z_i`$. For a demand $`d_i`$ at role $`\sigma_i`$, supply the selector comparison with the bit

```math
d_i\oplus T(z_i)_{\sigma_i}.
```

At that role the comparison passes exactly if $`T(A_i)_{\sigma_i}=d_i`$. Give each unvaried query an arbitrary fixed role and supply its actual XOR at that role from $T$. It always passes. No control depends on any reopened bit.

A selector needs two role bits (three valid codes) and one comparison bit, leaving $6t$ controls in total including the table. In the suffix use two comparisons and an AND for matching the role to the label's flag. Then use one equality, one implication and one conjunction. The last six outputs use fixed binary gates implementing the row table from the label and this conjunction. With constant overhead the $16t$ suffix suffices. This specifies the same layout of free and control positions as in the earlier test. The proposed ordered circuits differ only in fixed gates and the programming of controls.

## The promised version of the two-record test

Use this source and the following conditions along an infinite sequence with $m=O(s)$.

* The selectors have been set, and $`\Omega(s)`$ ordinary gates selected exactly once each have at least $dk$ reopened low positions in one argument, for fixed $`d\gt0`$. Freeze all other ordinary names. Each word ranges independently over its full subcube.
* Use the same fixed $R,D$ as for [erasure](records.md#erasing-answers-on-unread-coordinates), with avoidance required on promised cases only. Every reopened position occurs only in target names, in at most two retained records. No retained record touching such a position carries any control literal.

This is impossible. We detail the changes to the [two-record proof](records.md#two-record-test).

1. Use its common partition, designations and thinning. Freeze any dropped words and give them correct demands at fixed roles. All varying names in designated records are legal on every grid cell. Indeed the record is independent of controls, and giving every word its correct demand completes each choice to a red path. Restrict the grids to the same sampled sets. The restricted domains $`E_i`$ have size at least $`q^{31/16}`$ and inject into the common table. Here $`h=\Omega(s)`$ words survive and $`\log q=\Theta(k)`$.
2. The joint tests still use at most one bit per designated record, with at most two such records per word. The **whole collection** of at most $`2^{32m/k^2}=2^{o(h)}`$ filter tuples, over every vertex pair, is fixed before specifying roles. The table bits of any such record are fixed too. The absence of controls from these records is essential.
3. Apply the [three-request bound](../bit-three-copies/eight.md#1-three-requests-for-the-same-table) at the revision above, based on [the role rectangle proof](../bit-promised-copies/roles.md) at `191f8a425603db48e66d077b27dc1308cface816`. It gives a table and, for this collection, a fixed vector of roles. With the same rectangles and filter tests, and at most $h/12288$ pinned cells, covering every point by **hits** requires $`2^{\Omega(h\log q)}`$ witnesses. A hit is an acceptance with all demands correct. Only acceptances with a nonempty error set confined to a single role are forbidden. The bound uses that the three possible requests together determine a triple, then restricts the signed rectangle estimate to one role after fixing the other cells at a hit.
4. On a hit input, the target has a red sink. Indeed the mutual path from zero has a first step and cannot repeat because every vertex has at most one predecessor and zero has none. Its last vertex is an answer, necessarily red. Save the old vertices, failure coordinate, demand bits, retained outputs, tests and pins as in [the certificate argument](records.md#cover-contradiction). The $O(k)$ pins fit the smaller budget. For any illegally addressed retained record checked in the rectangle, let its equality check fail. This remains a one-sided constraint for each nondesignated record with demands held fixed.
5. Every original point is a hit for its witness. If a witness accepted an input with errors confined to one role and at least one error, this would be a promised blue path. All target names would be legal. The erasure argument would produce a red sink there, impossible. This proves exactly the required soundness, without inferring any target property on the other errors. The description length $`O(m+h+k^2)`$ contradicts the three-request bound.

In particular the [distinct-record count](records.md#consequence-for-distinct-records) applies with the same constants by using this modified source and $D$ empty. The old use bound under uniqueness already required almost all positions to be printed at least three times. Now these must generally be separate records, and in the indicated family we may even erase outputs never read by the opposite list.

### Short paths

The same proof also works for a separate guarantee restricted to unique paths of one to three edges with the other labels isolated. Use [the two-request path](../bit-promised-copies/promise.md#1-changing-the-colour-on-the-path-from-zero) and [its rectangle bound](../bit-promised-copies/roles.md#1-cover-problem) at `191f8a425603db48e66d077b27dc1308cface816`. A role chooses the common bit and one of two neighbours. XOR the corresponding pair of bits of $`T(z_i)`$ into the two demand controls, and use one control for the role. The suffix checks the common bit on label 4, the first neighbour only for role zero on label 2 and the second only for role one on label 3. This takes at most eight gates per selector plus fixed decoding. Hits give a two-edge red path and single-role errors a one- or three-edge blue path. The collection is fixed before roles as above and the pin budget increases to $h/8192$. No fixed-length promise on these shorter paths alone is asserted.

## Verification

[Six.lean](Six.lean) checks the first table using one flag per label, validity on all eight settings, and equality of the full edge relation with consecutive pairs of the four displayed paths. It checks distinctness, length, starting vertex and final colour. From `lean/` run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-leading-length/Six.lean` with Lean 4.19.0. The only reported axiom of `Leading.Six.alwaysValid` and `casesUsed` is `propext`. The XOR lemma `offset` has none.

Run `python3 -B six_check.py` here. The [script](six_check.py) builds 2,048-wire ordered arrays with four selectors, both argument orientations and independently sampled table entries, addresses and offsets with repetitions allowed. It checks proposals on all eight labels for 768 arrays and the complete graph in the 288 cases of correct demands or one failing role. For this small test it precomputes the two fixed alternatives per output before the table block and selects by the flag in the suffix. These are author checks. The cover and circuit size arguments remain handwritten.
