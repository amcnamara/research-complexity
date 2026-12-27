# Evidence and its limits

The [machine and scans](paths.md) and the [adverse catalogue](necessity.md) are hand arguments. Below are checks by the author. Independent replication remains open.

## Lean

Run from the repository root. Set `MATHLIB` to a built mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` with compiled dependencies. Use Lean 4.19.0 as pinned in `lean/lean-toolchain`. For the sibling library layout used here the package directory contains mathlib and its dependencies as siblings.

```sh
D=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-window-private
src="$PWD/$D/Private.lean"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$MATHLIB"/../*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$src"
)
python3 -B "$D/check.py"
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```

[Private.lean](Private.lean) checks the following statements in namespace `PrivateWindow`. The list in the last column is the output of `#print axioms` up to abbreviation. Here “standard three” means `propext`, `Classical.choice` and `Quot.sound`.

| Theorem | Statement and premises | Axioms |
| --- | --- | --- |
| `sampled_closure` | A nonempty list of measured scans, exact reads and tags, an injective permanent copy, distinct codes on the supply and the constant donor implications for differing rows and columns imply a supplied frame. | standard three |
| `collision_count` | The number of ordered colliding seed pairs for distinct polynomials and an injective embedding is bounded by their maximum natural degree. | standard three |
| `simultaneous` | A finite pool supports a prescribed number of words separated on all projections when every fibre is small and the product of number of words, number of views and fibre bound fits. | standard three |
| `absent` | Two injective projections on the catalogue exclude the hybrid from two distinct sources. | none |
| `failure_mass` | A first moment, second moment upper bound including overlaps and containment of the nonzero outcomes give the stated probability inequality on a finite uniform sample. | standard three |

The translation of the operational rules into the row and column implications, field construction, local implementation and schedule, balanced records, fibre sizes, independence, moment counts and asymptotic deductions are outside these theorems.

## Executable checks

[check.py](check.py) uses the Python standard library. The binary experiment specializes the raw label branch to two fresh bits and three input bits. It has 32 histories of 29 steps, common zero tape, a fixed state table, two initial choice steps with the input paused, storage of both strings, two tagged scans and one decision. The toy table has fixed lengths in control. It omits the common header and variable length arithmetic.

Enumerate all supplies of two or three distinct words with independently chosen labels. Each candidate replay is one of the 32 histories, by legality and determinism given choices. For every reference and candidate, connect steps where the rule forces the same donor. At synchronous positions the reference never writes a cell between consecutive visits. Use the actual step, including all reads and choice, to filter donors. For control changes also check the exposed symbol of the previous donor at the next cut. A donor must belong to the intersection of the allowed sets on each connected component. Choosing any such donor per component suffices since every remaining boundary permits a change. This checks arbitrarily many changes. The test counts triples of supply, reference and **new history** admitting at least one assembly. Original histories do not contribute. It checks all 4,032 supplies, of which 1,680 have distinct labels.

| Enforced reference rules | Distinct labels | Repeated labels |
| --- | ---: | ---: |
| Both from the start | 0 | 1,568 |
| Both only from the first return at the marker, ignoring earlier and incoming links | 0 | 9,504 |
| Cell only | 1,664 | 12,960 |
| Control only | 576 | 2,336 |
| Both except transfers into final visits | 320 | 1,824 |
| Both except **one** transfer into the final visit at cell four | 192 | 1,696 |

For the last row use the supply `00/000`, `01/001`, `10/011`, with choices before the slash. Against the first reference, the new history `00/001` uses donor indices `00011010000000001100000000020` starting at zero. Direct replay finds just the forbidden transfer at cell four from step 17 to step 27. This path would even pass a test for membership of the **input** in the supply. In contrast, one can use the second and third donors for the first and second coin respectively and the first donor thereafter, obtaining exactly the first history under both rules. The script checks both donor sequences independently of the component test. These failures concern this table and scan order only.

The arithmetic checks compare shift and reduction with polynomial long division for every operand pair at degrees two and six, and for 5,000 reproducible pairs at degree 18. Over the four-element field, among unordered pairs of distinct three-block words, 672 pairs have zero colliding ordered seed pairs, 768 have one and 576 have two. A separate enumeration checks both moments and the event bound for all 60 triples of $`R\in\{1,2,4,8\}`$, $`2\le M\le5`$ and $`1\le g\le R`$. These are finite tests of the formulas. They provide no verification of a variable-width tape implementation.

## Catalogue-dependent selection

For [the separate guess comparison](selection.md), repeat the Lean command with `src="$PWD/$D/Selection.lean"` and run `python3 -B "$D/segments.py"` in the same checkout. [Selection.lean](Selection.lean) checks two additional lemmas in namespace `WindowSelection`.

* `square_step` proves the carried pair stays within the exponent range and squares the represented value given the defining relation. Its axioms are `propext` and `Quot.sound`.
* `select_records` checks the counting argument, extension root bound and application of finite Hall. It assumes an injective embedding and coefficient encoding with the indicated degree bound, and that agreement on a word's menu implies agreement on its embedding. Its axioms are the standard three above.

The concrete extension, multilinear tests, transfer of agreement, iteration over terms, cost and layout remain hand arguments. [segments.py](segments.py) compares the per-bit update with ordinary polynomial convolution, long division and Horner evaluation. It checks every one of 16,384 records for words of eight bits, $`h=7`$, $`n=9`$ and the smaller valid $`d=6`$, then 72 records each for $`(N,h,d,n)=(19,19,18,27)`$ and $`(70,42,18,81)`$ at the prescribed width. With three-bit words and seven field points, all 255 nonempty subcollections satisfy Hall's condition. The test caches powers and skips zero contributions. The machine charges for these operations on every input.
