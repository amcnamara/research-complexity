# Verification record for the rewrite charge

These are author checks of the [candidate proof](rewrites.md) at `7e8df39af64fc3b1a9cc647afd583ef52068a11d`. Run from this directory, with assertions enabled and the version in the repository's `lean/lean-toolchain`.

```sh
lean +leanprover/lean4:v4.19.0 -DwarningAsError=true Paste.lean
python3 -B visits.py
python3 -B blanks.py
```

## Local transfer and timing

[Paste.lean](Paste.lean) at `dafc9447ca8bb123d63f9b781ba3b5bb43ae8e47` formalizes part of [visits.md](visits.md) at `634253c652fd35ae90822766973573cd971ead64`. Work positions are integers. States and work symbols are natural number codes. The table is a relation on the scanned data, next state, new symbol, work movement and input action. The post-advance letter is absent from the table arguments. A port specifies the position, state and held bit or marker. For an entire configuration one also specifies the tape.

| Declaration | What it proves | Output of `#print axioms` |
|---|---|---|
| `Pasting.transplant` | A visit that leaves each symbol unchanged and reads within a region can run between the same ports on a different tape agreeing throughout that region. | No axioms |
| `Pasting.paste` | Given a chain of slots with prescribed endpoints, any choice of an available word in each slot replays on the flattened input when the final port holds the marker. The replay checks the unread input at every step, including stationary steps. | `[propext]` |
| `Pasting.distinguish` | If any two different options of a slot have different prefixes of length $L$ and both are at least that long, equal flattened inputs imply equal choices of words. A fixed slot can be arbitrarily short. | `[propext, Quot.sound]` |

In the application the ordinary intervening paths supply singleton slots. For each selected arc the menu consists of the consumed words in its class, using transfer to the receiving tape. Permutations preserve total input length. The legal ends are the original initialization and accepting state, with first held bit preserved. Separation follows from uniqueness of factors of length $L$ and disjointness. These links to the selected arcs, the number of permutations, the tree assignment and its bound, the blank argument and the asymptotic conclusion remain by hand.

## Physical trace replay

[visits.py](visits.py) checks all 523,603 factors of length $`3b`$ in the addressed words for $`4\le n\le18`$. It checks uniqueness within each length and uses the three aligned columns to recover the phase.

A fixed local relation permits choices of move, flip and consumption, with the next state depending on both scanned symbols. The marker halts. Its language is deliberately unrestricted. The experiment tests the trace implications on actual transitions without making a sparsity claim for this relation.

Three scripted schedules at each of $`n=11,12,13,14`$ supply witnesses, including changes on advancing steps. An ordered tree with 32 leaves suffices for the visited coordinates. The program finds the smallest containing node, splits epochs on changes inside that node, selects the visit or pivot arcs, and groups by ports. The counts are 83 dirty units, 346 pivot arcs and 612 whole visits. At 23 depths counted across the schedules there are 128 disjoint pairs within classes. In 17 pairs the consumed lengths differ and in 45 pairs some change elsewhere intervenes.

At each such depth the test shuffles each full class once and exhausts independent swaps of up to four disjoint pairs. It checks the observed control, position, input bit and work symbol step by step, and the final tape and port. All 219 replays pass and all independent swap choices give distinct words within their tests. In the negative control, deleting just the exit letter gives five tested pairs whose exchange reads the wrong bit on a trailing pause. The control checks the other port fields and scanned work symbol immediately before each discrepancy.

## Unbounded blank excursions

[blanks.py](blanks.py) constructs walks using the reduction of [blanks.md](blanks.md) at `0bb8f3c76ba3f3735c8641bb2e1d881c8e2bde2c`. It uses one through four states, two or five consumed bits and every pair of positive cycle magnitudes from one through the state count. Self-loops interrupt the cycles, and the two letters allow opposite directions. In each case the transition rules are fixed before the path.

For the 720 large displacements the test constructs the least qualifying magnitude in the same residue class, the original displacement and a larger magnitude. For 360 small displacements the walk already fits. Another 180 overshoot upwards and 180 downwards, including 240 with different periods for the two pieces. For all 2,880 replacements the replay verifies graph edges, vertex continuity, endpoints, displacement and the permitted extension at both ends. These examples do not exhaust all possible layered graphs.

Independent verification of the theorem and literature priority remain open.
