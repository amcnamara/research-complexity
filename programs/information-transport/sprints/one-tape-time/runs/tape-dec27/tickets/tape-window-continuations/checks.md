# Verification scope

Run from the repository root. Use the Lean toolchain in `lean/lean-toolchain`, here Lean 4.19.0. Point `MATHLIB` to a built mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` with its dependencies built in sibling directories.

```sh
D=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-window-continuations
src="$PWD/$D/Promise.lean"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$MATHLIB"/../*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$src"
)
python3 -B "$D/products.py"
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```

## Prefix substitution

[Promise.lean](Promise.lean) works in source coordinates for both halves. The output of `#print axioms` for namespace `PrefixPromise` is summarized here.

| Theorem | What is checked | Axioms |
|---|---|---|
| `promise` | Acceptance of the single-label pastes and rejection localized to the original prefix and the changed label imply determination of continuation coordinates. | `propext`, `Quot.sound` |
| `global` | The same pastes with global rejection fix every split coordinate. | `propext`, `Quot.sound` |
| `recover` | Projecting onto a set of saved bits is injective if every missing coordinate is determined by lower ranks. | `propext`, `Classical.choice`, `Quot.sound` |
| `two_orders` | Forward and reverse recovery give $`\lvert S\rvert^2 2^F\le 2^{2m}`$. Supply any common upper bound on the finitely many prefix labels. | `propext`, `Classical.choice`, `Quot.sound` |

[products.py](products.py) forms the full products of pairs of local projections. It enumerates all 203 partitions of six occurrence slots and all 255 nonempty classes of three-bit words. Of 51,765 instances, 4,715 have sound products at the original prefixes and 3,843 are globally sound. Eighteen attain the two-order bound with a positive split count. It checks both projection characterizations, both reconstruction orders, the exact product of continuation counts and the list bound. This enumeration covers the abstract coordinate constraints, including partitions that need not arise from physical runs.

The [lower bound](lower.md) still uses a hand proof for the order inequality from the cited spectral input, conversion to actual visits, acceptance under pasting, the counts of records and descriptions, access to initial cells and the general list decoder. The [review of the parent](../tape-check-order/review.md) at `6966ce399a53c9731153b4da869d6fde832e0ff5` concerns the original three-copy recognition problem. This extension has no independent review yet.
