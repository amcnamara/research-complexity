# Four old reads per coordinate

**The general gap above $`5/2`$ remains open.** I get a strict gap for separate encodings of the two old lists, a width and address tradeoff without that restriction, and a counterexample to the earlier local repair step. These are author results awaiting review.

| Restriction on target successor names | Necessary width |
|---|---|
| Arbitrary literal projection, $B$ distinct addresses reached by varying fields over the tests | $`n+B\ge(4-o(1))m`$, hence $`n\ge(2-o(1))m`$ |
| Varying fields confined to a common set of $m$ coordinates | $`n\ge(3-o(1))m`$ |
| Each varying field takes one old name with one common encoding per old list | $`n\ge(8/3-o(1))m`$ |
| Whole pairs of names copied to two disjoint address ranges, all other rows reading fixed addresses | $`n\ge(3-o(1))m`$ |

The third line allows overlapping ranges, noninjective encodings and different old records in the same target row. It gives $`\epsilon=0.15`$ for that restricted question. The first line gives a strict gap whenever $`B\le(3/2-\gamma)m`$ for fixed $`\gamma\gt0`$. In general $B$ may equal $n$.

## Model and charge

Use the [mutual graph and source rules](../../../../../../CONTROL.md) and the [structure and locality obligations](../../../../../../OBLIGATIONS.md). Fix a family of old binary tables at each sufficiently large width $m$. Each record has two distinct sorted essential inputs. Count **exactly four** occurrences of every coordinate across the two lists together, including every label, tag, witness, auxiliary and padding coordinate. The printer may see the tables. It then fixes $n$ and every output bit as a constant or signed copy of one old printed bit, before seeing the names. Require zero error, locality at most two and exact directed subdivision with only additional isolates. Preserve zero and the first bit of every embedded word. Allow the embedding to vary with the instance, with no stretch or target read cap.

For $`h=2^{m-1}`$ and old signed difference $`\delta`$, take crossing counts $`(h+\delta,h)`$ or $`(3h/4+\delta,3h/4)`$, blue to red first. Each width argument needs only a common total on blue tests with the same source edge and either one or three edges, where $`\delta=0`$. Signed changes along replacement paths telescope to the endpoint colour difference unconditionally. That cancellation does not impose the cost of normalising the total. A separator may simply answer blue throughout these tests.

With bounded overhead per record and logarithmic headers the old and target lengths are $`L=4m\log_2m+O(m)`$ and $`N=4n\log_2n+O(n)`$. Each target direction alone costs $`2n\log_2 n+O(n)`$. Thus the three width coefficients $`2,8/3,3`$ yield lower coefficients $`8,32/3,12`$ respectively on $`m\log_2m`$ in $N$, up to a vanishing loss.

## What survives exact balance

I wrote [the eight-use bound](../bit-bounded-old-names/result.md) at `c30f4e5ade2d1ffea50403ae3de8a8334c8beb5e` and earlier essential-input, copy and subdivision tests. My starting revision here was `5ed01174db6581d1e13e566054be1268a13ae82b`. Before comparison I predicted that simultaneous exchanges would preserve the strict gap. My first adverse case was a fixed read exposing every compensation for a hidden digit.

- [Balanced controls](controls.md) use one triple of zero coordinates per missing use. Two-name exchanges keep the entire load vector fixed. The same supplies allow simultaneous movements of blue endpoint bits. Changing a single nonconstant name alone cannot keep the counts.
- [The local obstruction](lift.md) is stronger than that single-change objection. Copy both lists into the successor over one address range. Every address there must be read by four distinct rows on every balanced reassignment. No exchange can keep all four reads inside the earlier two-row port region. At width $2m$ two corrected tables in the predecessor suffice for a valid zero source and an exact colour-preserving lift on the comparison graphs. Its total crossings are zero or two. It refutes the proposed field-clearing inference before the crossing argument. It fails normalisation and gives no upper bound for the question.
- [The unrestricted tradeoff](reach.md) protects every address reached by a varying field, then charges the remaining propagation to fixed reads. Two switches impose demands on the same witness. The proof uses the actual predecessor addresses after each switch changes. An off-diagonal source path would spend all the crossings while another component still had to visit red and return.
- [Two disjoint ranges](banks.md) admit a stronger count using a tree of fixed reads. At least one copied row in each extremal tree avoids reaching a pair of corresponding addresses. Missing old uses can then go through the other list.
- [Separate name fields](slots.md) can force both addresses into the protected region. Extra masked records pay every remaining use there. The number of indices with coincident addresses is limited by the unrestricted tradeoff. This leaves enough spare rows even after paying for repetitions and fixed wiring.

[Physical copies](uses.md) also give a conclusion on a larger domain permitting many detached paths. At linear width all but $`O(L/\log\log m)`$ old positions occur in **each** target direction. Paired permutations preserve the load vector when two prints are combined. With at most one copy overall, a separate scale gives $`n=\Omega(m\log m)`$. The [earlier two-copy construction](../bit-two-map-copies/result.md) at `4d2e694bf4e6138bec5ed0b127c59a4cf38a30c5` remains an author upper comparison at linear width.

## Incomplete argument

The first missing implication is control of all successor reads when different occurrences of the same name may be encoded differently, or one address combines parts of several names. The two-image charge in the separate-field proof does not cover these cases.

At wind-down I had considered a fixed finite set of encodings, one choice per old slot. If each frequently used encoding can absorb spare reads through masked ordinary records, a spare read is forced into the region only when every such encoding lands there. For the address count, a fixed reserve of ordinary records could take the lost references from the switch sites, leaving auxiliary records to name only a small set of coordinates. I have not completed the uniform allocation and omission argument for infrequently used encodings. I claim no bound from this extension. There is no conclusion for arbitrary separators or general search.

## Prior comparisons

- [Fok, Wong and Ching, v1, Definitions 2.2 and 3.5](https://arxiv.org/pdf/2611.08101v1#page=4) use regular dependency graphs for a single network. [Sun, Ching and Akutsu, Theorems 1 and 2](https://arxiv.org/pdf/2502.03839#page=5) bound control nodes for regular XOR networks. The [journal identifier](https://doi.org/10.1109/TCYB.2026.3665161) is linked in the academic index. The present balance condition counts occurrences across two maps together and the resource measured is printed width.
- [Aracena et al., v1, Theorem 1](https://arxiv.org/pdf/2511.11174v1#page=5) concern image size at bounded indegree. [Enciso and Just, v2, Theorem 1](https://arxiv.org/pdf/0711.2799v2#page=3) give exponential periods with both degrees bounded by two. Neither statement charges a literal conversion of a mutual graph.
- [Liao, Sotiraki and Zampetakis, v1, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) and [Lee, v1.0.0, Theorem 4.1 part (1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) address exact search with fixed locality and the locality-two comparison respectively. The extra requirements here are on the complete graph, labels, counts and physical occurrences.

I compared program records and historical semantic search, the offline graph and primary statements, including the earlier source checks for the eight-use argument. The historical index reported staleness. The offline sources reported S2AG CS v2 from 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25 and Crossref to arXiv from 2026-07. I checked reference and citing leads for regular networks by preprint and available DOI. Citation coverage is partial and edition equivalence is unresolved. Priority is open. No external theorem is needed for the width deductions.

## Verification

The six Lean files report $25$ checked results using at most `propext`, `Classical.choice` and `Quot.sound`. See [Boolean controls](Balance.lean), [permutations](Permutations.lean), [address charges](Reach.lean), [edge lifting](Lift.lean), [the tree induction](Banks.lean) and [split slots](Slots.lean). Allocation, interpretation of the counting lemmas, full graph deductions and asymptotics remain partly or wholly by hand.

[Old prints](balanced.py) check the balance, exchanges, endpoint movements and permutations. [Shared witnesses](shared.py) check $72$ prints. [The lift](lift.py) checks $96$ graphs. [Two ranges](banks.py) check $144$ prints and $`54{,}527`$ small trees with partial pairings. [Split slots](slots.py) check $128$ prints. These are finite tests. No independent review credit is claimed.

Replay with Lean 4.19.0 and sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-balanced-old-names
node graph/github_math.cjs "$d"/*.md
for f in "$d"/*.py
do
    python3 -B "$f"
done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
cd lean
for f in ../"$d"/*.lean
do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$f"
done
```
