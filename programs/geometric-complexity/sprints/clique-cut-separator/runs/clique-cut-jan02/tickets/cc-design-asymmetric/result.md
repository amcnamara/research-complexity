# Can directed reveals bypass a common triple?

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidates · [registered promise](../../../../MODEL.md)

**Decision.** In the proof model with charged auxiliary state and splitting after pooling, permitting different pair updates in different directions gives no new polynomial or quasipolynomial regime on the full grid. A directed proof on an explicitly enlarged instance yields a symmetric one on the original instance. At a particular input the distinction is real. The directed rule can defeat the old extraction even on a genuine tie.

| Result | Scope |
|---|---|
| [Directed correction on the earlier positive slice](redirect.md) | All nonfiller branches can have identically zero transversal loss while the filler branches inherit every smaller cut sign. On a pure old mask the latter cannot be genuine. |
| [Guarded instance](guard.md) and [local projection](projection.md) | One specified reveal forces a symmetric transition on arbitrary original pairs whenever the large proof expands. Every later data reveal retains the same invariant. Full groups force the equalities even under splits. |
| [Costed simulation](simulation.md) | Use $`R=3\binom{3r}{2}+2r+1`$ physical slots. For a graph with $B$ records the projected graph needs $`O(B^2+3rB+1)`$ records and polynomial local work. A shared closure proof composes with the stated local operations. Early terminal certificates are retained with explicit cut substitutions. |
| [When only the root test is needed](terminal.md) | With a standalone root test, a common low-degree numeric test for the vanishing of one pooled entry gives a polynomial-size common list nonuniformly in the indicated range. Quasipolynomial degree also permits a uniform quasipolynomial list. Few adaptive probes for that entry give a uniform polynomial list. |

## What forces the conversion

The larger array records the presence or absence of two labels at a time. Conditioning on the guard makes their records complete. The input includes no higher moments of the hidden law. A sparse background cancels them before the guard is revealed. Inside the child, a full group of mutually exclusive labels has joint mass with any outside label equal to that label's mean. This follows from one cut per outside label and the degree equations. Substituting either description of a label now forces the three orientations to agree. The data projection forgets the registers and uses only the original labels as reveals. The other block preserves every cut if the large proof stops before reaching the guard.

The input map uses the actual paired fields, including cancellations. It handles negative entries, zero, genuine mixtures and strict signs at exact precision. The free gap imposes no further answer. The argument uses one decision for all cuts and maintains the common winner. A realizing law is used only to prove completeness. Different hidden laws with the same observed pairs are sent to the same physical input.

**First remaining gap.** The comparison leaves the price of a symmetric rule and of a sound early terminal open. It does not give either one a cheap implementation. Preserving an externally fixed smaller terminal on unannotated states, forbidding splits, or extracting transitions from an arbitrary decision lift would require other arguments. The terminal-only comparisons do not address unrestricted bit rules reading all fields. A concrete next test is whether a proposed rule can certify the guarded roots with a standalone terminal, or can supply the forced scalar there outside both restrictions with a paid simultaneous proof. No unrestricted grid or mixture price bound or independent verdict is claimed.

## Checks

```sh
sprint=programs/geometric-complexity/sprints/clique-cut-separator
run="$sprint/runs/clique-cut-jan02"
ticket="$run/tickets/cc-design-asymmetric"
python3 -B "$sprint/controls.py"
python3 -B "$run/tickets/cc-design/padding.py"
python3 -B "$run/reports/proper_slice.py"
for src in "$ticket"/*.py; do python3 -B "$src" || exit 1; done
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/Groups.lean")
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

* First replayed [the two compulsory labels](../cc-design/simulation.md#plain-padding-and-limitations) at `1a09b51e203c6ab2dd6a100083a513243bec9937`. A conditional pair rises from $1/4$ to $1/2$ while exact recovery holds. [redirect.py](redirect.py) checks five directed updates, 10,240 transversal readings and a strict perturbation at $`2^{-40}`$ with reduced dilation.
* [guard.py](guard.py) uses 9,406 sparse patterns and 115 slots, two laws with identical observations and different triples, their pooled measurements, 13,824 pivot cuts, signed encodings and a strict perturbation at $`2^{-80}`$. [terminal.py](terminal.py) checks nine bases of rank 65, 23,584 cleared coefficient expressions on a line and 16 hidden triangles with 1,728 possible changed probe types.
* [Groups.lean](Groups.lean) checks five local identities with Lean 4.19 at trust zero. Only `propext`, `Classical.choice` and `Quot.sound` appear in their axiom reports. The induction on arbitrary proof graphs, the moment constructions, uniformity and the terminal cover are hand arguments. The finite examples do not certify those quantifiers.

## Context and attribution

The [earlier positive-slice transfer](../cc-design-closure/transfer.md) and [triangle test](../cc-design-closure/switches.md) at `2ec7274ebc5c49314ebbf684a5f199d51f7b19bb` use symmetric updates. The [proper report](../../reports/2027-01-02-proper.md) at `608eaafd4d17b252226883710401d01e0c3711fc` supplies the earlier fixed-mean family. The directed example isolates the failed mate identity. The guard changes the input so that full groups enforce symmetry instead. The stronger terminal comparisons use an independent test block alongside an arbitrary original row.

For background compare [Vorob'ev on compatible marginal families](https://doi.org/10.1137/1107014), [Drton and Richardson on binary moment inversion](https://arxiv.org/abs/0707.3794) and the [Balas formulation](https://arxiv.org/pdf/1711.00891#page=2). No general theorem extending local pair data to a full law is assumed. The guard and transfer are derived here. Searches on 2 January 2027 UTC covered overlapping pair marginals, symmetric conditioning, grouped moment lifting and binary marginal models in the program, cumulative and academic indexes. The local historical shard reported staleness. Academic coverage includes selected arXiv changes through 29 December 2026, partial S2AG CS v2 and Crossref to arXiv through July 2026. Title and citation searches were incomplete. No priority claim.
