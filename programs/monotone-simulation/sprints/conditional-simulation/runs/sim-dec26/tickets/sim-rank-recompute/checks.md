# What was checked

The [construction](graphs.md), [profile comparison](profiles.md), [rank argument](bound.md), [edge controls](edges.md) and [prices](price.md) are hand derivations. Independent review is open. The first proof checkpoint was `bbd8f75eed4ba85554c74391dbefc7055ccb41d6`. Use the **final** incident capacity argument below and in [the incident proof](profiles.md#incident-pairs). The intermediate uniform internal-degree bound failed a subsequent test.

## Replay

From this ticket directory use Python with assertions enabled. The scripts use the standard library. The first command also requires the sibling math checkout and its installed Lean toolchain. The second uses full component rows and can take a couple of minutes.

```sh
python3 -B verify.py
python3 -B replay.py
python3 -B capacity.py
python3 -B edges.py
```

### Formal coverage

[verify.py](verify.py) pins the bytes of [Survival.lean](Survival.lean) to the first checkpoint, checks Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and builds the dependency in a temporary directory. Lean 4.19.0 with trust zero and warnings as errors checked the following results.

* `obsMono`, `replaceObs` and `keptObs` compare every closed threshold by row inclusion or a replacement injection. `retained`, `pruneMono` and `one` prove the one-round alternative given the minimum and growth hypotheses. `thin` and `dichotomy` propagate the indicator through the full finite expression, including both set operations. Rows are finite sets. Symmetry is unnecessary if the hypotheses apply separately to both orientations of every lost edge.
* [Orders.lean](Orders.lean) proves `transfer` and `paid`. Given the raw loss, gain, remaining pointwise inequalities, monotone maps and a comparison in the masked order, the **whole sum** after pair-specific expressions weakly increases. `windows` proves both shifted interval counts. `offsets` checks the eligible ranges, missing indices, closeness hypotheses and arithmetic cancellation in (7).
* [Capacity.lean](Capacity.lean) proves `gap` and `room`. A fresh nonwrapping interval misses an element from the original interval at any other position. Given nine disjoint lists with those incidences and the observed main outside the common set, there are at least ten units available above the internal degree.

All fourteen `#print axioms` outputs use at most `propext`, `Classical.choice` and `Quot.sound`. In particular the two new capacity lemmas assume the concrete row incidences. There is no formal derivation here of the entire graph, its clique number, the nested profile realizations, the permutation estimate, rank induction, edge control or gate prices.

### Three histories

[fixture.py](fixture.py) stores the two components as bit rows, the private sets by independent twin classes, and supply neighborhoods by their exact lengths on the given side. The joined clique, supply biclique and isolated labels are implicit. [observations.py](observations.py) builds the complete minimum histogram by traversing the common labels in decreasing degree. It handles recomputation using the surviving rows. In these particular filter calls both supply sides and the joined clique always survive.

[replay.py](replay.py) fixes sampled distinct vertex names on the two components, extendible to a full permutation. The chosen masks and scores use the public position and those names. For these small sizes it directly chooses compatible matching slots and a deletion, checking the masked inequalities. The triples fit the construction. These tests are below the asymptotic size hypothesis of (13) and make no estimate of the uniform permutation probability.

| $v$ | $b$ | Steps per block | First weight | Final synchronization weight | Responses |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 786,432 | 1 | 1 | 140,389,831,629 | 140,392,581,045 | 3 |
| 1,572,865 | 1 | 2 | 561,560,463,453 | 561,569,628,133 | 8 |
| 2,359,296 | 3 | 1 | 1,263,508,603,629 | 1,263,527,849,429 | 7 |

* All 389 main and 83 matching profiles matched the references. All 80 minimum bands passed. One omitted position and one rank overshoot advanced without deleting. All 25 tested insertions retained the same profile after the unrelated deletion. The assigned masked differences at the deletions were positive five times and zero twenty times. Seven raw guards survived.
* Across the 18 responses, first passes were unchanged 36 times and ordered 36 times. The 72 second passes were ordered, with 36 further removals on the old input. The labelled deletion and insertion checks used 28 unchanged terms and 22 ordered terms. Only the former require numerical score comparisons. No summation over all labelled maps was attempted.
* The new private-observer split passed on 144 classes representing 983,040 labels with multiplicity. The two directions gave 36 checks of the prerequisites of switch (9). Common-candidate row unions covered 7,599,257,849,574 pair occurrences counting multiplicity. These are bit-set coverage checks. The count measures the pairs represented by those sets.

### Adverse test for incident capacity

In the first version a bound of $`180d`$ on internal degree in $L$ counted only a quarter of the private set. An eligible main on the same side sees **all** of it when the other observer is in $S$. The corrected proof reserves the observing main and a missed cyclic neighbor per list. This uses no changes to internal edges.

[capacity.py](capacity.py) uses both orientations through all blocks at $`d=48,96`$, checking the largest $L$ (observer in $S$) for internal space. Among 2,182 same-side rows, including 30 advanced rows, there were 66 violations of the old cap. All 19,638 cyclic differences were nonempty and the least slack was 15, above the required ten. At the same 26 orientations it checked the feasible first-row interval (11) for every other observer seeing the opposite endpoint, with one representative per twin class.

| Allocated rows | 2 | 4 | 6 | 8 |
| --- | ---: | ---: | ---: | ---: |
| Split checks | 104 | 2,182 | 190,360 | 7,590 |

The checks represent 18,707,582 observer occurrences with multiplicity. They test the incidence inequalities and capacity needed for padding. They do not materialize the spare edges of every nested realization.

### Controls

Replaying the [preceding control](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/rounds.py) on its own family checked 39 intact cases and 117 deletions, plus the three isolated-clique cutoff failures. On the new family the old two-round vertex rule kept all edges and accepted the no in all 18 responses above.

[edges.py](edges.py) overestimates first-pass incidences by vertex classes at 39 sizes and checks the upper exclusions in (17). It then computes the next three rounds exactly on the guaranteed subgraph, retaining each moving partner individually, for 48 cases at $`d=48,72,96,144`$. These include even and odd orders, the two extreme block parameters, and empty, single-triple and completed sets of advances. All outputs of the second pass matched (18) and all fourth passes left exactly the clique. This is a check of the two bounds used in the proof, with no assumption of equality between the two first-pass graphs. Four isolated cliques were fixed and four balanced eight-partite no inputs were also fixed by the induced-edge rule.
