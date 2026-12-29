# Verification of the two-way lower bound

[Density.lean](Density.lean) proves the lower half of (1) in [the boundary lemma](prefix.md). The main declaration `PrefixParity.Tree.bit_lower` states the following, using natural number division.

Let $`4\le n`$, $`r\ge0`$ and $`2(2n)^{2^r}\le 2^{\lfloor n/4\rfloor}`$. Each party has a list of $`2^r`$ strings of $n$ bits. Consider any finite rooted binary protocol. A node asks an arbitrary Boolean function of one side's input and branches on its value. The speaker and the function are part of the node, so they can depend on the whole previous transcript. A leaf carries a natural number. Suppose that whenever $`0\le t\le 2^r`$ and the two lists agree in exactly the first $t$ positions, the leaf gives $`t\bmod2`$. Then **some such pair** costs at least $`r\lfloor n/4\rfloor+1`$ bits. There is no correctness or depth assumption on the other pairs.

## What is checked

1. `half_words` proves the dense-fibre alternative, including the slice count via injection, selection of separating bits and pigeonhole over their values.
2. `restrict_half` splits a finite set of lists. It produces two maps on the surviving indices with a common additive shift of the prefix length. This implication holds for **every** boundary pair of surviving indices. Only membership and the boundary implication of the maps are needed.
3. `descend` selects one more transcript block and retains crossed pairs by rectangularity. `adversary` iterates the restriction, carrying the parity offset, down to two conflicting promised inputs. `lower` applies this to the full set of lists.
4. `Tree.trace` proves rectangularity and common decoding for arbitrary deterministic binary trees. Short paths are padded. `Tree.pack_eq` translates between bit prefixes and blocks. `Tree.bit_lower` combines the counts and applies the block theorem to a decoder truncated at $`r\lfloor n/4\rfloor`$ bits. Only promised pairs need to fit the hypothetical budget for that decoder.

The upper protocol, the embedding into descriptions, the size translation and the rank and signed bounds are separate hand arguments. [Clock and slot coverage](prices.md#direct-checks-of-the-graph) concerns other formal lemmas. No claim of an end-to-end formal proof about the serialized graph problem is made.

## Replay

Run from the checkout root with Lean 4.19.0 and the pinned Mathlib build in the sibling math checkout. The search path uses the package dependencies and excludes the sibling project's own build. No repository build products need be written.

```sh
work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring"
(
  set -e
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH |
    tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean -t 0 -j 2 -DwarningAsError=true --root="$work" "$work/Density.lean"
)
```

All 13 `#print axioms` reports passed. `Tree.trace` is axiom-free. The other 12, including `Tree.bit_lower`, use only `propext`, `Classical.choice` and `Quot.sound`. This is author verification. Independent review and priority are separate questions.
