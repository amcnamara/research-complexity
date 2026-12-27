# Gate loss for shared circuits

[Loss.lean](Loss.lean) checks the lower bounds behind the NO entries of [the continuation matrix](crossed.md) at `f18ebdcd05c150313fe1afac74c09d9b35ffb4ba`. This is a same-author verification of specific implications. Run from the root.

```sh
ticket=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Loss.lean")
python3 -B "$ticket/cross.py"
node graph/github_math.cjs "$ticket/crossed.md" "$ticket/verification.md"
```

The pinned Lean 4.19.0 invocation reports only `propext`, `Classical.choice` and `Quot.sound` for all six printed declarations. No external mathematical library is imported beyond `Std`.

## What the file counts

A `Wire` is a Boolean function on the input domain. Choose `P` to be the primary input projections. `Has` permits free constants, primary wires and every earlier signal. `Trace` extends the available list by one binary AND, binary OR or unary NOT for one unit, leaving all previous gates available. The two inputs of the unary case are required equal and it negates that one signal. Any available wire can be designated as output. Trace length charges all gates even if two compute the same function. The usual translation from a finite acyclic circuit takes its gates in topological order. In reverse, choose any earlier producing wire at each occurrence. Equal functions are interchangeable for this purpose. This representation comparison is by hand.

For two assignments to a primary coordinate, `project` constructs **both** restricted traces. A gate with a constant input on one side needs no new gate there. The induction keeps track of the numbers saved in the two lists. If any available wire restricts to distinct functions with at least one nonconstant, both lists have saved a gate. If both functions are nonconstant the savings sum to at least three. A differing pair of constant inputs on one pin would make at least one output constant by absorption. This is where the particular basis matters. The count yields two separate conclusions about one original circuit. It does not add execution costs.

* `firstLoss` removes at least one gate for the specified nonconstant cofactor of an essential bit. `twoLoss` forces at least $C+2$ gates if two distinct nonconstant cofactors each need at least $C$.
* `changedBlock` and `equalBudget` iterate with a positive number $h$ of high bits (written `h+1` in the statements). The repeated block $f$ is nonconstant and has lower bound $C$. A changed block at the all-ones high address forces $C+h$ gates. A **different nonconstant** final block also having lower bound $C$ forces $C+h+1$.
* `newInput` uses a coordinate ignored by the repeated block and essential in the last block. Fix it on whichever side still changes the last block. This costs a gate and leaves the previous $C+h$ bound, hence at least $C+h+1$. The type lists this coordinate first for convenience. Reindexing primary wires to the desired address order does not change gate count.

In the application take $C=S-h$. The exact core sizes, label frequencies, address layout, conversion to paid constants, choice of primary predicates and sufficiency constructions are hand arguments. Lean does not assume the gate-loss claims. It also does not verify the full characterization by a choice of outgoing pins, a generator, the asymptotics or any machine bound.

## Coverage of earlier work

The first comparison used main `8ffb455fd5548b073053f8db6c36e0958c77749b`. Program, historical and library searches included private completions, essential variables, identity submatrices, index queries, MCSP and gate elimination. Semantic search had stale local and DOI vectors, so those shards used lexical matching. The separate historical Lean search requested a snapshot rebuild. I checked the earlier [exact-size](https://github.com/amcnamara/research-complexity/blob/4715a565a10821401f82bd710a507757afc1e583/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/answer.md) and [forcing](https://github.com/amcnamara/research-complexity/blob/5e54b69c36885afff1821865a14394a0f1c3ed76/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth/prefix.md) arguments. They use the first-reader loss. This file additionally implements the simultaneous two-restriction count in a shared circuit model.

As of 27 December 2026 the offline academic sources included partial CS S2AG v2 dated 10 November, arXiv 316 with changes through 25 December, and Crossref-to-arXiv links from July. Citation and reference queries resolved [CHMY's journal paper](https://doi.org/10.1007/s00224-022-10113-9) and [Glinskih and Riazanov](https://doi.org/10.1007/978-3-031-20624-5_38) with incomplete coverage. Neither Li v2 nor v3 resolved in that citation index. I checked the [v3 text, sections 1 and 4](https://zenodo.org/api/records/24054558/files/paper.md/content) and the Zenodo latest-version record directly. The [CHMY full revision, section 2](https://eccc.weizmann.ac.il/report/2020/103/revision/1/download/#page=8) specifies bounded fan-in, and the [CSLib cut module](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/MCSP/CommunicationCut.html) concerns communication. None supplies the gate-loss implication as a premise here. The searches and the finite replay leave independent review and priority open.
