# Verification and transfer from the grouped tests

All checks here are by the author. Independent review is open.

## Which experiment Lean checks

In [Choice.lean](Choice.lean) and [Layers.lean](Layers.lean), an entry consists of a row, two masks and an unused field inherited from the [earlier row model](../bit-semantic-depth/Adaptive.lean) at `26c4206ee9e6e3f2ef9e775d62817c18f2145c06`. Use the first mask for data, including distinct virtual indices beyond the row range for the public clock requests. Use the second for pool bits. All masks can be arbitrary. Indices in the formalization start at zero.

* `parameters` gives the numerical inequalities with $`b=n/8`$ and $`t=8(2^k)^2`$. `pickRow` bounds the exceptional incidences and selects a light row after an arbitrary block, good for the following block and admitting two classes larger than $t$. `spare` matches a parent outside an excluded set. `pool` gives a matching pair among more than $`2^k`$ available names against the entire previous log for any light row.
* `placeList` spends three distinct fresh indices per signal including both spares. `allScales` supplies the nested choices of whole layers, including the last guard and spare, against all subsequent blocks. A singleton layer generates a repeated target solely for selecting the single guard input. Each requested layer has one fewer entry than its predecessor.
* In [History.lean](History.lean) a row has one of three states, blank, two data taps or one guard tap. The two nonblank states are exclusive in this subfamily since we choose a fresh guard index. An observation gives the three XOR values on the supplied data mask, treating absent taps as zero. From the $`(k+1)`$-st test of a row onward it also gives that row's entire state and non-pool names. This **extra** disclosure helps handle the physical pool. A decision tree chooses a test from the list of earlier addresses and replies. `lengthUnique` gives determinism at a fixed transcript length, `records` preserves every earlier reply when installing a layer, and `playMore` permits arbitrary adaptation within the block.
* [Branch.lean](Branch.lean) proves `TwoUses.branch`. For every $`k\ge1`$, any initial $k$ pairs of seed requests and any such adaptive tree, two completed assignments obeying `Built` yield the identical history of length $kn/8$. The first assignment has only the triangular data and the second adds the terminal guard. `wideBranch` extends this to any $`n=8b`$ with $`b\ge32(2^k)^4`$. The physical printed layout uses powers of two for $n$.

## Why the grouped experiment covers physical tests

Here are details of the hand translation to the [printed maps](maps.md). Simulate a purported physical bit tree with a grouped tree. A variable test chooses its row, uses the given word on data and pool positions and sets virtual seed positions to the requested physical clock bits. Use the grouped reply corresponding to the requested address. Before any disclosure an absent tap returns zero. A public test can be computed directly, even on an inconsistent vertex. It can consume an ignored grouped test to keep lengths equal.

On the first disclosure in any row, assign separate pairs for **all three** potential pool XORs there, including any unneeded ones. In a fixed order choose the first two unused names matching across the first $k$ pool masks of that row, then remove them before the next choice. Equivalently choose the lexicographically first available matching pair. This rule uses the masks already seen, without the new one. The pool lemma applies at each choice because at most $6n$ names will be removed altogether. Starting at this very test, replace an absent tap's answer by the actual pool XOR, including on the disclosure query. A disclosed non-pool tap always uses the ordinary data reply. Ignore disclosures and test values in the physical tree when its test was public. The grouped simulation can reconstruct all these choices from its history. If needed, extend the tree with dummy tests past a leaf.

At the end commit the remaining rows by the same rule, with at most $k$ earlier masks each. Thus every absent tap has the correct physical replies even on its early tests, and every present tap always had the correct replies. Both completed books can use the same reservations since the grouped histories agree. Unneeded reservations do not appear in the print. In particular the single changed guard can have no disclosure on this history. This proves the physical transfer without allowing a physical query to inspect the unknown names. It also shows why no assumption about consistent auxiliary assignments was used. The [direct proof](depth.md) can dispense with even the extra disclosures.

## Local lemmas and remaining steps

[One.lean](One.lean) uses row support and Hamming lemmas from [Two.lean](../bit-occurrence/Two.lean) at `35be748c1f539418f2a954ecfce889e1b1f267cc`. `oneBound` and `noThird` prove the single-use obstruction for arbitrary supported maps from a first edge with distinct endpoints. [Links.lean](Links.lean) checks the clock-width identity, the load bound for the specified copy counts, the cyclic equalities with a gated first copy, the extra copies, the two threshold taps, the guard's complete truth condition, the cutoff and the opposite endpoint bits. The identification of those counts with the actual rows, assembly of the clock and full graph, source, occurrence totals and serialization are hand arguments. The conversion of the grouped history, the asymptotics and comparisons with other observations are also hand arguments.

[replay.py](replay.py) reads the two dependencies at their cited revisions directly from Git. Lean 4.19.0 compiled both and all six current modules with trust zero and warnings treated as errors. The printed axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`.

## Finite tests

[instances.py](instances.py) implements the binary encoding and the copy allocation. [edges.py](edges.py) decoded every record of 30 descriptions, checked table and arity agreement, essential inputs, the exact named count, cap and printed name test. For each pair it joined equal clock bits using only the decoded copy equations, pinned constants and enumerated **all** remaining assignments before checking the ANDs. The remaining data equations determine both words by dependency order. The guard test enumerates all possible local values including the forbidden bit. This factorization verifies every possible edge without iterating over the entire vertex cube. Across the 15 pairs there were 43,692 compressed clock assignments and 201 edges counting both graphs. For $k=1$ through seven it used reduced widths with and without eleven extra bits. It also checked the first full scale $`(k,n,m)=(1,4096,65535)`$ with 36,893 names.

[transcript.py](transcript.py) constructs adaptive branches, including masks isolating newly selected signals, intentionally inconsistent auxiliary bits, repeated probes forcing pool assignments and public probes. It verifies both completed graphs and replays every physical address and value on both. It also separates the answers on an unasked mask isolating the final signal. The deterministic seeds are for testing only.

| $k$ | $n$ | Tests | Heavy rows | Chosen live or guard rows with earlier probes |
|---:|---:|---:|---:|---:|
| 1 | 4096 | 512 | 39 | 0 |
| 2 | 512 | 128 | 6 | 1 |
| 3 | 1024 | 384 | 3 | 2 |
| 4 | 8192 | 4096 | 5 | 4 |

Only the first line uses a size guaranteed by the proof. A separate trial with $k=4$, $n=4096$ exhausted the sufficient selection rule at the final step after 2,048 tests. The threshold for a small class there is already half the data positions. Even one balanced mask makes both its classes small. This failure is preserved in the replay and gives no upper bound for that smaller instance. The general theorem depends on no numerical experiment.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-binary-uses
python3 -B "$d/replay.py"
python3 -B "$d/edges.py"
python3 -B "$d/transcript.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
