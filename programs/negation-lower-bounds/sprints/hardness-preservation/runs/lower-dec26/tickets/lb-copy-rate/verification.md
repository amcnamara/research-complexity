# Reproduction and coverage

## Two local proofs in Lean

I checked these eight declarations with Lean 4.19.0, Std, warnings as errors and trust zero.

* [Layers.lean](Layers.lean) treats a directed matching as a list of pairs of zones. For a fixed level the zones are $`T_j`$, $`S\setminus T_j`$ and $`B\setminus S`$, in the chosen orientation. `HallLayer.count` proves both signed balances by induction on the edge list. `nonnegative` proves nonnegativity of each multiplicity. `balance` proves [the exact identity and bound (5)](layers.md#two-words-bound-all-used-entrances-to-a-middle-band). `entrance` deduces positivity of the layer capacity and bounds the two reverse counts. The context supplies equal vertex excesses on the two zones for both lists, the two restrictions on outgoing edges, the bounds by available capacity and positive excess on their union. The graph proof supplies these premises for every pair of compatible opposite words.
* [Record.lean](Record.lean) models a deterministic tree asking for the matching restricted to any edge set at each step. `HallRecord.recordsUsed` proves that the union of positive answers is contained in the matching. `sandwich` proves that any intermediate set between the record and the matching gives the same leaf and record. `replay` takes the record itself, and `injective` shows distinct words have different records under correctness of the leaves for the assigned witnesses. This formal argument even permits repeated queries. The hand bound on length uses the fact that used edges are only charged once.

The reported axioms for the first file are `propext` alone for `nonnegative` and `propext`, `Classical.choice`, `Quot.sound` for the other three. The second file reports `propext` and `Quot.sound` for each theorem.

## Finite controls

[Audit](audit.py) starts by listing all nine-entry tables of nonnegative edge counts of total size one through nine on the three zones. For pairs of tables require equal source marginals and equal target marginals, positive excess in the first two zones together and the two outgoing restrictions. Use the least common bound on the two **used** internal cut sizes as capacity. All 11,198 ordered pairs passed (5), including 5,027 with positive correction and 468 attaining the capacity upper bound.

The second test constructs five groups on a graph of maximum degree three. Each has two cycles of length 258, with the choices on opposite boundary edges of an interval of 129 vertices starting and ending on the left. Each also has a four-cycle with one right vertex in the Hall set, joined by a pin to a midpoint of the first interval. The two intervals have combined excess two and the additional vertex reduces it to one. The labelled boundary edges are all the outgoing edges. Additional **whole** groups in some Hall sets preserve these facts. Each one-choice word takes the corresponding alternating matchings, using both occurrences of each chosen name. The alternating matching in the four-cycle depends also on a different bit. This varies the entrance without changing the Hall premise. The outgoing restrictions and these explicit witnesses imply the Boolean test by monotonicity.

The script checks distances of 128, the bipartition, the Hall sets, the prescribed witnesses, refinements, entrance charges and exact adaptive replay. Two different first split thresholds exercise the proof steps. They are test parameters satisfying the growth condition, chosen to produce both kinds of initial partition. The numerical choice in (4) need not hold for these smaller thresholds.

| Threshold | Initial blocks | Distinct records | Bands over all words | Complement orientations | Used entrances |
|---|---|---|---|---|---|
| 384 | 2 | 32 | 96 | 64 | 32 |
| 32,768 | 1 | 32 | 128 | 64 | 64 |

For each record the replay checks the entire list of questions and answers as well as the word. These examples test the mechanism and give no asymptotic evidence by themselves.

## Replay from the repository root

Use Python 3.12 or later and elan with the checked-in toolchain.

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate"
python3 -B "$ticket/audit.py"
(
  cd lean
  LEAN_PATH='' lean -t0 --trust=0 -DwarningAsError=true "$ticket/Layers.lean"
  LEAN_PATH='' lean -t0 --trust=0 -DwarningAsError=true "$ticket/Record.lean"
)
```

The Hall reduction, termination and correctness of leaves for the constructed tree, band selection and total charge, word count, physical and logical partitions, asymptotic argument and [control on distances](limit.md) remain hand proofs. This is author verification. An independent check should target the survival of positive excess after removing endpoints, especially when taking a complement side, and the order of sampling and pair selection in (9).
