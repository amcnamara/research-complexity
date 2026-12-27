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

## Stored catalogue

Run `python3 -B "$D/trie.py"`. The offline encoder emits a list of binary digits. The two nested transition functions use only state, scanned cell and exposed input. The outer physical table makes one move or stay per call. The harness inspects the input cursor and position, tallies steps and checks all scratch marks were cleared on every halt. The bounds in [the argument](storage.md) are asymptotic hand estimates.

The run tested all 2,040 dictionary–query combinations on nonempty dictionaries of three-bit rows. It then checked 1,794 trials for the permuted pairs, using unbalanced, balanced and reproducible random catalogues. These include every continuation of the promised prefixes for $`m=1,8`$, and larger tests with correct pairs, an incorrect last digit, a different row's continuation, outsiders and length errors. Observed maxima are sample data only.

| Half length | Catalogue size | Maximum steps observed | Maximum skips observed |
|---:|---:|---:|---:|
| 1 | 1 | 73 | 0 |
| 8 | 2 | 1,789 | 1 |
| 27 | 3 | 9,500 | 2 |
| 64 | 4 | 32,050 | 3 |
| 125 | 5 | 80,967 | 4 |
| 512 | 8 | 565,759 | 7 |

I also compared `trie.permute(tuple(range(m)))` to `tuple(order.middle(m))` for every $`1\le m\le700`$. The local [order.py](../tape-reuse-order/order.py) matched the pinned source digest `93b1e84d93c9c74039bde054bd306a22147e45402daa019dcd04bd6f7bbf6f74`, and all maps agreed.

## Continuation filters

Run `python3 -B "$D/filters.py"`. This checks the arithmetic in [the radius comparison](radius.md). Each catalogue must reject every other row's continuation at its own prefix as well as errors in the specified ball. For all 32,640 two-word catalogues at length eight with radius one, enumeration of every continuation at each promised prefix gave 585,472 required rejections and 4,703,044 acceptances of unspecified wrong continuations. All correct pairs were accepted. At radius two the four reproducible samples per length rejected all 4,560 prescribed pairs at length 27 and 33,328 at length 64. The simulation checks the comparison arithmetic and residue update. Physical costs for the filters and the [timing comparison](timing.md) remain hand proofs.
