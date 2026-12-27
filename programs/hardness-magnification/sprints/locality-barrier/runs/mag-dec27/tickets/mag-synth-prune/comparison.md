# What single-gate pinning rules out

SYNTH · Cost obligation · Candidate. The decision requirement holds on every word of length $N$. Fixed recovery is required on the accepted set only. Both levels use paid De Morgan gates unless an outer bit oracle is explicitly allowed. Take $`N=2^n`$, $`s=n^2`$, for all sufficiently large $n$. All gate counts charge shared physical gates once.

**Result.** [The construction](pinning.md) gives full fixed width $N$ at additive cost at most $`7N-6`$, starting from any exact decider. Pinning any one nonconstant gate globally to either constant changes the predicate. The [opposite-polarity version](dual.md) even rules out any equal-function pair of vertices at additive cost at most $`17N/2-8`$. Both allow simplification if deletion and rewiring are allowed together.

| Proposed consequence of single-gate irredundancy | Test |
|---|---|
| A fixed selection of $`o(N)`$ old signals recovers every accepted word | Fails already on zero and the units. The old labels are nested or disjoint. |
| Add $R$ binary or lower arity gates, then select $D$ outputs | Necessarily $`R+D\ge N`$ in these examples, even for arbitrary Boolean gates of those arities and free postprocessing. |
| The same price for polynomial-arity bit queries | [Fails at the matched packed budgets](oracle.md). Even after pinning to irredundancy, old width is $N$ but $`R+D=o(N)`$ suffices with fresh calls to the same oracle language. |
| A linear lower bound on one adaptive path | The [previous adaptive upper bound](https://github.com/amcnamara/research-complexity/blob/329f7b6c46732de6523a107f4344d905458e4bc1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive/adaptive.md) still applies. The product variant also forces $`(1-o(1))\sqrt{Nn\log_2 n}`$ reads on the zero path. |

The new ordinary gate price concerns a particular transformation of a given circuit, observing it and adding gates after it. A circuit allowed to replace the whole computation need not simulate this observation task. If a near-linear ordinary decider exists, an irredundant one lacking narrow fixed recovery also exists at that scale. The premises still leave open whether a minimum implementation has a cheap recovery property. There is no new unrestricted lower bound on the exact decision bit.

## A quantitative consequence for lists and paths

For the larger product variant, put $`d=R+D`$. Take one input law **before** seeing any taps or processing gates, uniform on $A$ from the proof, with zero or one 1 in each bucket. Balance bucket sizes to within one. Let a decoder output a list of size at most $J$.

On $A$, every signal is constant or a test of the chosen leaf against a subtree set within one bucket, possibly complemented. This includes the raw inputs and the dual version. The expanded old boundary has at most $d$ signals. If $`d_i`$ nonconstant signals come from bucket $i$, at most $`1+d_i`$ patterns occur there by laminarity, including the choice of no leaf. The entire vector has at most $`\prod_i(1+d_i)\le(1+d/t)^t`$ patterns. There are at least $`(1+\lfloor N/t\rfloor)^t\ge(N/t)^t`$ inputs. Therefore
```math
\Pr[\text{the true table is listed}]\le
\min\left\{1,\ J\left(\frac{R+D+t}{N}\right)^t\right\}. \qquad (6)
```

The same bound holds with independent random coins by conditioning, provided the observation list is fixed before seeing the table and each realization obeys the budget. In particular, for every fixed $`\epsilon\gt0`$, the success probability tends to zero exponentially in $t$ if $`R+D\le(1-\epsilon)N`$ and $`\log_2 J=o(t)`$. This uses an explicit law and an image count. A lower bound on average transcript entropy alone does not give this assertion.

For an adaptive identification tree allowed to read the new gates as well, take only the $D_0$ questions along the zero path. Expanding them to old signals still distinguishes zero from every unit representative. Thus $`R+D_0\ge tq`$ for that construction. The full $N$ bound uses a common list. The last path inequality needs only isolation of zero.

## Transfer and prior positions

The supervisor's control before the new comparison was that the previous guard could be pinned to resume the original decider, and suggested two necessary branches and the reverse expansion price. The [previous construction](https://github.com/amcnamara/research-complexity/blob/329f7b6c46732de6523a107f4344d905458e4bc1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive/redesign.md) masked to zero. The present test masks to **all ones**, using a partition that puts both partially filled words in the rejected part of the normal image. This is the reason subsequent pinning of the tail cannot erase the witnesses.

* MERGE had adopted the earlier [prescribed fixed-width construction](https://github.com/amcnamara/research-complexity/blob/299f3dd4b5eab629908470ef8a76f72a9c746abb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/recovery.md) at cost $`N+o(N)`$ and was testing feedback. Its [outside-zero example](https://github.com/amcnamara/research-complexity/blob/4715a565a10821401f82bd710a507757afc1e583/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/answer.md) permits large sparse fibers. The present price includes making every single gate pin detectable. It gives no protocol for a mixed observation across a cut.
* ORACLE had separated [physical cones](https://github.com/amcnamara/research-complexity/blob/d977e7202cd80dcd9e6368906aab699fa7a29d84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-selector/ports.md) from [two semantic affine exterior bits](https://github.com/amcnamara/research-complexity/blob/6415e0358ab76b03691ee2273c29e4efe3dac5f0/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-two/branches.md). The controls here depend on the raw block itself, even at zero complement. The result does not weaken a theorem requiring exterior-only control bits.
* Neither role supplied a pinning-specific prior prediction. The preceding positions are context from before the comparison, with the supervisor receiving the new test. No receiving verdict or independent replication of this claim is assumed. The earlier quantitative adaptive oracle proposal is separate. The fixed-wire oracle comparison here uses only the packed decision interface and two elementary activity trees.

## External comparison

The pin condition is the **single stuck-at fault model at gate outputs**, with raw inputs and constants exempt. See [K. A. Popkov, Diskr. Mat. 30(3), 2018, pp. 99–116, definitions p. 100 and Theorem 1 p. 102](https://www.mathnet.ru/eng/dm1509) and the [2019 English publication](https://doi.org/10.1515/dma-2019-0030). His Theorem 1 gives at most two test inputs detecting all single output faults for a suitable realization of any nonconstant Boolean function in a basis with AND, NOT and ternary parity. The **test length** counts how many chosen raw words expose all faults, a different resource from how many internal values identify one unknown accepted word. [Romanov and Romanova, 2017, 2019 translation](https://www.mathnet.ru/eng/dm1451) also consider faults at gate inputs, and [Popkov, 2025](https://www.mathnet.ru/eng/mzm14492) studies short tests in the Zhegalkin basis. No such detection-length upper bound is used in the proof.

That further optimization can remain possible despite detectable faults is a classical distinction. Compare [Chakraborty and Bhattacharya, ASP-DAC 1998, introduction](https://cecs.uci.edu/~papers/compendium94-03/papers/1998/aspdac98/pdffiles/08a_2.pdf#page=1). Here the deletions with rewiring are explicit. Likewise [Zhang, v1, Theorem 1.1](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=3) concerns a physical output map injective on a sparse ball. No use of its gate lower bound is needed. A proposed application after normalizing the decision DAG by single pins would still have to supply narrow simultaneous outputs.

Searched the program and public indices lexically and semantically under gate pinning, irredundancy, single stuck-at faults, signal recovery and guard replacement. Searched the academic graph in both directions for the Russian, English and preprint records of the 2018 Popkov result, the Russian and English records of Romanov and Romanova, both 2025 identifiers, the 1993 logical-redundancy paper, arXiv 1309.3993 and Zhang's deposit. The snapshot uses S2AG CS v2 dated 2026-11-10, Crossref-to-arXiv 2026-07 and arXiv metadata through 2026-12-25. The local graph omits many earlier citations and failed to resolve several Russian DOIs, both 2025 identifiers and the Zenodo record. Checked primary definitions, the original 2018 theorem and published abstracts directly. No priority claim is made for the construction or the survivor count.

## Verification

[Formal replay](verified.md) covers chain site faults, preservation under arbitrary correct downstream substitutions, finite terminal pinning and the fixed binary boundary price using the previous laminar theorem. The sparse count, gate instantiation, dualization, oracle and list arguments are hand proofs.

[controls.py](controls.py) evaluates every input of nine small circuits comparing the conjunction of the even positions with that of the odd positions. One case ignores the last input. Four ordinary, two oracle and three dual controls use 6 to 10 input bits. They check both global pins at all 454 surviving gates, including output designations. All 908 changes are detectable, with weight-at-most-two witnesses for all 612 guard pins. Ordinary checks also remove a zero detector that can safely be pinned on the normal image, verify an actual change off that image, and retest the guards. The dual checks compare entire truth columns for distinctness. The oracle checks treat internal query operations as opaque. Further tests check all 32,768 triples of binary messages on five symbols for the repeated-pattern incidence argument and conservative parameter inequalities for $`64\le n\le1024`$, with the packed checks starting at 128. These finite controls do not decide MCSP.

Replay from the repository root with

```sh
python3 -B programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-prune/controls.py
```
