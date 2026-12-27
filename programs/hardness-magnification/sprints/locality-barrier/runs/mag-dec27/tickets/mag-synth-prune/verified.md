# Formal scope of the pinning and boundary arguments

The formal files cover two implications used in [the construction](pinning.md). All imports use the repository's Lean 4.19.0 toolchain. The result is partial formal coverage of a candidate hand proof.

## Site witnesses and the normal image

For $`t=1,q=2`$, take one group of $`N-1`$ positions and the last position as the other group. Chain the first group's ORs from the left. Accumulate collisions in the order they are formed. This particular shape uses the same number of gates and leaves the labels nested or disjoint.

[Chain.lean](Chain.lean) reads the raw bits in order. After a prefix its first state bit means at least one 1, and its second means at least two. The next bit is ANDed with the first to form a collision, ORed into the second to accumulate collisions, and ORed with the first to form the next activity. The first input is its own activity. The first collision is its own accumulator. Omit the final unused activity. Negate the final accumulator.

* `scan_spec` and `cut` prove the weight predicate and the state at any split of the input.
* `Site` lists all physical sites by their position in this chain. On $N$ inputs there are $`N-2`$ prefix ORs, $`N-1`$ collision ANDs, $`N-2`$ accumulator ORs and one NOT. The suffix in `Site.pin` uses the same pinned activity for both downstream uses. At a pair site there is always one next bit by `Site.size`.
* `detects` constructs a word of exactly the required length and weight at most two for either stuck value at each site. The original and faulty outputs differ there.

[Prune.lean](Prune.lean) takes a two-bit interface $`m(x,a,b)`$ on words of length $n$ in the file, corresponding to $N$ table bits. It assumes that two false control bits pass the input, all words of weight at most two are accepted, and disagreeing controls on those words give rejected vectors. The original tail must be correct on the normal image. Those are the entire decision assumptions.

* `image` proves that every rejected word is in the normal image and must be rejected by every tail that is correct there.
* `guardNecessary` proves that either copy's fault changes the decision on a word of weight at most two. It only uses agreement of the current tail on the normal image, permitting arbitrary changes elsewhere.
* `irredundant` assumes a finite list covering the downstream sites. Each assignment of constants to any subset defines a tail function. An unassigned site can be pinned to either value, thereby updating that assignment. The proof chooses a further harmless pin when one exists and inducts on the remaining list length. At termination the state is correct, both choices at every surviving downstream site have a counterexample, and each of the two copies still detects every gate pin. The finite sequence proof does not need an algorithm deciding whether a pin is harmless.

The proof uses the two control bits as abstract inputs to a function. The masks, gate layout, interpretation of changing a physical wire as updating its site entry, partition count and specialization to MCSP are supplied by the hand proof. The general bucket version and the oracle construction have separate hand proofs of detection.

## Price of a fixed output vector

[Boundary.lean](Boundary.lean) imports the [earlier fixed-width theorem](https://github.com/amcnamara/research-complexity/blob/329f7b6c46732de6523a107f4344d905458e4bc1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive/Taps.lean). An old value reads a coordinate of a complete old trace. Each new gate computes an arbitrary Boolean function of two previous signals and adds that one signal to the available set. Duplicate or ignored operands give unary and constant functions since there are raw inputs. Fan-out and output designations are free.

`boundary` converts any list of $D$ available outputs after $R$ gates to at most $`D+R`$ original coordinates determining the list. When a new value occurs several times, the proof removes every occurrence and inserts at most two predecessors. `price` combines this with the earlier lemma on laminar labels, proving $`N\le R+D`$ given separation on zero and the $N$ unit traces. The label property, including the fact that the two copies use the same leaf grouping, is verified by hand for the construction.

## Replay

From the checkout root, use a scratch module directory. The two imported files in the sibling ticket are the ones at revision `329f7b6c46732de6523a107f4344d905458e4bc1`.

```sh
cache=$(mktemp -d)
(
  set -e
  cd lean
  root=../programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets
  src=$root/mag-synth-prune
  old=$root/mag-synth-adaptive
  export LEAN_PATH="$cache"
  for f in "$old/Inspect" "$old/Taps" "$src/Chain" "$src/Prune" "$src/Boundary"; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -R "$(dirname "$f")" \
      -o "$cache/$(basename "$f").olean" "$f.lean"
  done
)
```

The six axiom reports for the three new files list only subsets of `propext`, `Classical.choice` and `Quot.sound`.
