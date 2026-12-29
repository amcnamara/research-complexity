# Verification boundary and replay

**WINDOW · circuit · author checks.** The deterministic size bounds, probability calculations and circuit assembly are hand arguments. The tests isolate the new interactions between projections. They are independent of any favorable labels on the full-size matrix. They do not constitute an independent verdict.

## Reproduce

From the repository root with Python 3, Lean 4.19.0 and the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification
for file in "$d"/*.py; do python3 -B "$file"; done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && for f in "../$d"/*.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f"
done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Formal scope

The following 18 local results print their axioms.

* [Boundary.lean](Boundary.lean) abstracts a bandwidth bound on the projection and its inverse. `queryAgrees`, `queryAvailable` and `sameRecord` establish the [point query](scan.md#ask-for-one-new-coordinate) and agreement of a responding vector in the allowed set under the stated prefix injectivity. `readWhole` isolates the membership implication and `shift` checks that one fresh coordinate suffices. `midpoint` and `secondBlock` give the deterministic rank inequalities for mixing. All use `propext` and `Quot.sound`. The first three and `midpoint` also use `Classical.choice`.
* [Decode.lean](Decode.lean) proves `sound` and `complete` for the flagged threshold test from distance and the stated good-position hypotheses. Both use `propext`, `Classical.choice` and `Quot.sound`. The exceptional-line inequality `lines` uses `propext` and `Quot.sound`. The integer product identity and size inequality `price` use `propext`. The finite-line argument is applied recursively by hand.
* [Replace.lean](Replace.lean) proves `changeRow`, the existential replacement of an equation after subtracting the contribution in the shared kernel. It uses `propext`. It assumes a correcting vector for each prescribed value of the dropped row. The hand proof obtains it for one binary row by independence. `mixedRank`, `restore` and `splitErrors` verify retention, rank recovery given the random rectangle bound and the combined sender budget. They use `propext` and `Quot.sound`.
* [Stages.lean](Stages.lean) treats a stage by its dependence on coordinates within a stated displacement. `twoStages` proves that the shifted boundary suffices for the next row of the two-stage product. `keepThroughTest` proves the more general inclusive bound when retaining the outgoing coordinate. `tight` proves the three-coordinate counterexample for dropping it early. All three use `propext` and `Quot.sound`.

The proofs do not formalize the entire active-state induction, the existence of matrices or codes with the required properties, the code wiring, the affine transforms, the composition of all probability events or the cost of a complete Boolean circuit.

## Finite controls

[**Faults**](faults.py) uses a two-bit code with six positions given by the three nonzero linear forms twice, distance four, requiring five matching flags. On all words of bit flags with neither, either or both values asserted it checks 1,792 cases of the upper guarantee and 76 of exactness. In the two-axis product it tries all 16 messages and all sets of three faulty senders, 114,240 cases. It tests the two extremes of the faulty flags, all absent and all asserted. Monotonicity confines every intermediate choice. Four erasures in a square can erase all output. This tests the strict inequality in the recursive budget. The proof at growing side length uses the specified longer code.

[**Translation**](translate.py) uses four fixed columns whose low five bits span the even subspace and whose later bits provide coded observations. It tests all masks of sizes three and four with two targets, including one outside the largest span. It also merges all four lower tables at rank three on the larger mask. This leaves the vector using all four columns absent. Use the first one or two coordinates as the common equations and two out of the next four as the changeable equations. The six choices give the six different projections. A boundary and an auxiliary bit serve as exact labels in this control. Each table retains just that boundary, the auxiliary bit and one encoded bit. Full vectors are confined to input fixture generation and comparison with the specification.

The test moves through intermediate projections one row at a time and checks all 28,644 resulting name tables. It computes the alternative [direct query](scan.md#ask-for-one-new-coordinate) separately. At each requested row, for each method, it lets each sender in turn give any of the four replies, including contradictory or silent, with one further reply suppressed on the low-rank guess. All 271,344 checks passed. There were 31,272 silent outcomes, all allowed on false guesses. Using the same name without matching the represented vector produced 3,204 wrong flags. The exact membership tests across the six receivers saw 12 hits and 48 misses. This control assumes distinguishing boundary labels. It does not need, or test, the random coverage event.

[**Hybrid addresses**](hybrids.py) works at a fixed replacement of an equation on three bits $`(a,b,c)`$. The old label contains $`(b,c)`$, the new one $`(a,c)`$. For each choice of correction $a$, the new equation requires $`b=0`$ and $c$ is free. Across 28,224 pairs of invertible address transformations, 2,880 had an intermediate collision. The circuit operating on flags and voting separately after each branch gave the exact result. OR before routing merged two different records having identical old addresses. It gave false bits even after a vote over all basis pairs. A second check gives each list a different rank-one image. Trusting the first, faulty map, or combining the two lists before testing all names, certifies a missing rank. The separate-list guard with map votes rejects.

[**Mixing**](mixing.py) tests an eight-position coordinate space with active directions $`1,2,3,5`$. At the cut after four, all 576 permutations within two disjoint blocks of length four keep the deficit. Of the 13,824 extensions using a second overlapping four-position permutation, 576 repair it. This test diagnoses the moving boundary. The probability proof uses all invertible matrices. The script also checks uniform restriction of boundary forms on all 29 subspaces of a four-bit space embedded by its last two coordinates, and 5,346 instances of the scale inequalities for binary logarithms of the length from 256 through 2,048. No elapsed runtime or empirical probability is used in a gate estimate.

[**Full prefix replay**](trace.py) follows all count and rank branches on the 35 masks of sizes two and three on six columns, with each of the six versions in turn giving both flags on every response. The two generators have base images $`(a,b,a+b,a,b,a+b)`$ for the two unit inputs, and the target is their sum. The projections permute the first three coordinates, with the six code positions as in the fault test. The model uses injective boundary and auxiliary labels and explicit indices. At every prefix it checks containment in the true fiber, exactness at the true count and rank and both rank inequalities. This tests the scalar read, count guards, all three branches, changes of list and final decisions together. It does not test packing or the selection of random constants.

In each of two runs there were 162 positive and 48 negative mask and fault combinations. All five intact receivers agreed with the truth on every combination. Each run had 2,610 active underestimates of rank with strict containment, 2,010 overestimates and 60 failed activations. With $`\Lambda=2`$ the first run uses three different permutations of displacement at most one, each twice. It makes 34,680 local requests after sharing within one extension. The second run uses all six permutations, allowing displacement two. It makes 34,640 requests and tests the next equation **before** dropping the departing coordinate.

### Which boundary the next equation reads

In the [two-stage construction](codes.md#nested-projections-that-move-only-a-short-boundary) each stage moves at most $`4s-1`$ positions. Thus both the projection and its inverse have displacement at most $`8s-2\lt\Lambda`$. Every nonzero entry of row $`r+1`$ has index strictly greater than $`r+1-\Lambda`$ and at most $`r+1+\Lambda`$. This strict bound is what justifies testing with only the [new boundary](scan.md#update-at-a-single-permission). The first run compared both test orders on every update and found identical results.

The coarser inequality allowing equality at $`\Lambda`$ would be insufficient for that order. In the second run a premature drop would let through 12,620 spurious contributions at the row test, counted before combining branches. These are local discrepancies. For example the permutation reading coordinates $`2,3,1`$ can still need coordinate one at rank three. The general implementation can retain $`J_r\cup J_{r+1}`$ through the test, then drop the outgoing value. It already has this union when extending the old record. One extra coordinate at this step does not change any displayed price.

For the original label collisions, whole-trial obstruction and a failure at one live state, see [the mask-level comparison](pressure.md). None of the tiny examples is asserted to satisfy the full large-matrix hypotheses.
