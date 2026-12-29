# Printer and exact replays

From the repository root use Python 3.12 or later with the standard library. These checks use the [printer](linear.py), [structural tests](check.py) and [composition test](compose.py) at `549941c34eb2a59a6b2f99bcc8646a2480b13cef`. The [formal check](formal.md) has its own command.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/linear-diagram
printf '%s\n' '{"strands":2,"crossings":[]}' | python3 -B "$d/linear.py" 2
python3 -B "$d/check.py"
python3 -B "$d/compose.py"
```

## Contract

The integer argument is $P$, positive and even. Supply the strand count and a literal signed list of one-based adjacent generators, read downwards with positive meaning right over left. The optional `start_down` gives one top port directed down, defaulting to one. Both cap matchings are consecutive. Use the common front basing of the [proof](proof.md). A supplied cap or direction array must agree with these data. Each even index must occur in a knot plat with more than one pair, so too large a width for the word length can be rejected before allocating the arrays. The printer also checks the actual number of components.

The output is a JSON object with both matchings, directions, starting port, sign convention, literal crossings and preferred slope `[1,15]`. It also includes `slot_cuts`, cumulative lengths starting at zero, and `source_start` and `source_count`, the number of slots before the old word and the number of old letters respectively. For a zero-based old letter $j$, set $s$ to `source_start` plus $j$. Its two cuts are `slot_cuts[s]` and `slot_cuts[s+1]`. The stabilized extra letter, if any, comes after all old letters. In the empty example the cuts are `[0,2,4,5,7]`. Inferring the cuts by looking for changes of generator would miss the one at five.

The diagram ignores scores, probes and actions. Parsing a JSON object containing extra fields also costs the length of those fields. One may omit them entirely. This implementation stores the literal output in memory. Its polynomial bound uses the **numerical** period.

## Two tests for cuts

1. For a connected multigraph, the binary span of the vertex-edge incidence rows is exactly the set of cuts. Two different unit edge vectors have equal remainders after elimination precisely when the corresponding pair is a cut. Parallel edges have separate coordinates. The test uses every middle index word of length zero through four, with one crossing at each even index in each end row. There are $27{,}189$ shadows including links, of which $25{,}946$ have cuts of size two. The computed answer agrees in every case with absence of at least one required interior odd index.
2. For a knot, read its actual cycle, recording each vertex twice. A two-edge cut is equivalent to a nonempty proper interval containing both visits to each of its vertices. Indeed the two color changes along the cycle isolate that interval, and conversely it determines a coloring with two changes. One of the interval and its complement avoids wrapping. Start a candidate interval at each first visit and store the number of unmatched visits just before it. At a second visit remove all starts later than its mate. The surviving starts have seen no second visit from before their start. The unmatched count returning to its stored value therefore detects closure. It suffices to compare the latest surviving start, since if an earlier interval closes then every surviving suffix closes too. This gives a linear traversal with a stack and a map of first visits. Both methods agree on every knot in the first census.

The signed test uses all words of lengths zero through three on $2,4,6,8$ strands, starting at the rightmost top port. It finds $353$ knots and rejects $3{,}987$ other links. For each knot at both $P=2$ and $P=4$ it checks the output size, slot indices, signs, residues, caps, directions, slope, physical alternation, absence of loops and two-edge cuts, and the three distinct neighbors of the first odd-row vertex. It also checks equality after adding mark data. The [cost comparison](cost.md) has a separate control. Exhausting every signing on the $2{,}435$ single-component shadows of lengths one through five on $4,6,8$ strands gives precisely the two parity signings in each case.

| Stress input | Period | Crossings out |
|---|---:|---:|
| One pair, 1,000 letters at index one | 60 | 1,239 |
| Two pairs, 10,001 letters at index two | 60 | 10,181 |
| Two pairs, 500 opposite-sign pairs and a final positive at index two | 60 | 30,181 |
| Three pairs, indices two and four followed by 500 negative letters at index five | 60 | 862 |
| 2, 19, 250 separated trefoils | 2 | 18, 171, 2,250 |
| 2, 19, 250 separated trefoils | 60 | 366, 3,477, 45,750 |

For the trefoil cases the actual traversal detects a cut in the input and in the control with the two even rows alone. Every full output passes the signed tests. Large outputs use the traversal alone for cuts.

## Composition on supplied tuples

The replay reads [the based source](../based-plat/plat.py) at `9d1a19ddd6e66811604dcea96859f04cf56db2f9` and [the framed walk](../framed-period/replay.py) at `db02bcb1da6574e877bec3ecf573867ea53c1534` from the local Git objects. The source revision allows omission of probes for checking $k=2,3,10,100$ summands at periods $2,60,120$. All twelve counts equal $(16P+10)k$.

For the tuples below the test compares the preferred longitude from the input to the stabilization, then compares the full permutation, directed tour, raw product and preferred longitude from stabilization to output. It checks writhe congruence, both colors at each slot and the translated internal words. Removing every extra field of the source gives identical serialized diagrams.

| Supplied case | Period | Crossings out | Source writhe | Stabilized | Output writhe | Fills on both |
|---|---:|---:|---:|---:|---:|---|
| Two strands, one negative letter | 120 | 362 | 1 | 2 | 122 | No |
| Four strands, two middle strands up | 120 | 365 | 5 | 5 | 365 | No |
| Six strands, no inserted twist | 60 | 962 | 8 | 8 | −472 | No |
| Six strands, 30 inserted twists | 60 | 992 | 38 | 38 | −442 | Yes |
| Three torus summands, padding alone active | 60 | 2,910 | 30 | 30 | 1,470 | Yes |

In the last case the first two local longitudes and all three probes evaluate to the identity. The padding longitude is the supplied double transposition. The [earlier test](../one-filling/checks.md#pinned-composition-test) on the same tuple took $579{,}870$ crossings. These replays test a finite set of inputs. The general transport implication uses the [framed-period proof](../framed-period/period.md), and hyperbolicity uses the theorems in the [geometry argument](proof.md#hyperbolicity-of-the-specified-filling).
