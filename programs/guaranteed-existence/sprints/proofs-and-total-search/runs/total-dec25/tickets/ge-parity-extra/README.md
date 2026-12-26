# Extra residuals in directed endpoint decoding

**Decision for the parity obligation.** The [linear row obstruction](proof.md) survives one transcript-selected extra residual, even with unrestricted finite graph size. With $q$ rows per pointer and $r$ total decoder rows, at least one kind of call has worst-case budget

```math
\max(q,r)\ \ge\ \left\lceil\frac{t-15}{12}\right\rceil .
```

The stronger tradeoff is $`t\le 8q+4r+15`$. A graph exists for $`2q+r\ge t`$ by ignoring the new observation. The constants and minimum graph size remain open.

[The parent](../ge-parity-decoding/README.md) at `4f31bc47216ac094fa61529db4e689c61ef7fbdd` already permits a decoder that chooses any valid answer. Giving it a third observation on an edge causes a genuine failure of that proof. Together the three residuals can determine four. In the [two-vertex control](proof.md#why-the-two-group-calculation-fails), both endpoints decode correctly but the old weight has conditional mean six on one answer event. Four groups of rows restore cancellation. The restriction is imposed on all nondistinguished endpoints, including every additional source.

## What the proof uses

Each retained edge enters with opposite signs at its two ends. At a reporting label, correctness applies to the difference of the incoming and outgoing incidences on the event of a fixed decoder answer. Expanding that difference first and assuming validity separately for each incidence would be unjustified. Instead a recursive integer weight removes a valid answer on the support of the difference. The shared observation tag can then be exchanged for the removed answer. The four distinct remaining tags cannot all be determined by the three observations on a single incidence while avoiding the shared tag.

This argument extends to $`\ell`$ extra residuals selected successively. The [general bound](proof.md#dependence-on-the-number-of-observations) is

```math
t \lt 2^{\ell+1}(2q+r+\ell+3).
```

At zero extra observations it recovers $`t\le4q+2r+5`$. With neither extra residuals nor paid pointer rows the [parent's sharper result](../ge-parity-decoding/free.md) is $`t\le r+2`$. The proof here does not give that sharper constant at one extra observation. The [boundary example](boundary.md) shows that the factor $`2^{\ell+1}`$ in the number of groups is required by this family of tests for cancellation separately at each label and answer. It gives no lower bound on the number of groups needed by an arbitrary test.

## Costs and comparison

Use the same original input in all calls. No randomness, error, incoming sign bit, or access to another call's transcript is allowed. There are no extension variables or dynamic inferences. The [original existence witness](../ge-parity/proof.md) is a parity identity over the binary field. Orientation forces the unit balance identity over the integers. The new test has mean $24$ for four groups, so this particular contradiction cannot be carried over directly to characteristic two.

* A row has $`m=2+6(t-1)`$ input bits, including its target. The input has $`N=tm`$ bits. Each paid probe has a $`\lceil\log_2 t\rceil`$-bit address and $`m-2`$ response bits. The target is recoverable from that row and the supplied residual.
* Store a fixed $`3t`$-bit tag at each of $L$ labels. Each call gets its own $`2t`$-bit residual. Each extra residual request costs a $`3t`$-bit selected tag and $`2t`$ returned bits. The decoder can spend its $r$ rows before and after such requests, with the total charged once. The assigned case allows at most one request. Each pointer result occupies $`\lceil\log_2(L+1)\rceil`$ bits, counting null. Any decoded answer takes $`3t`$ bits.
* For one incidence and one decoder put $`B_0=2t(\ell+2)+(2q+r)(m-2)`$. For each tail enumerate successor paths, then the named head's predecessor paths, then either end's decoder paths. Skip nulls, disagreements and distinguished contributions. Path answers determine every adaptive address and tag, and the decoder can reuse the residual at its own label. Padding short paths gives at most $`M=2L\,2^{B_0}`$ signed unit occurrences. This bounds the number of distinct terms, total absolute coefficient sum and largest collected magnitude. A signed coefficient fits in $`2+\lceil\log_2(M+1)\rceil`$ bits. An occurrence takes $`O(B_0+(2q+r)\log(t+1)+\log(L+1))`$ bits with indices and tags. Enumeration from explicit trees takes at most $M$ times polynomial overhead in the tree, input and address lengths.
* Each refined term is a conjunction of at most $`B_0`$ bit tests in the observation alphabet. Correctness constrains signed groups of these terms. A residual bit may already involve $`1+3(t-1)`$ raw bits. The bound on observation degree yields no comparable literal degree for a common-bit CNF formulation. The functional used to test balance can itself be large. For $n$ groups its formal expansion has at most $`(1+8^t)^n`$ partial assignments with individual coefficients bounded by $`n!`$ in magnitude.
* In the [upper comparison](../ge-parity-decoding/proof.md#existence-comparison-with-separate-budgets), two successive pointer choices carry parts of the input in the label. Reverse checks enforce the first part and the decoder reads the remainder. With part lengths $`i=\min(q,t)`$ and $`j=\min(q,t-i)`$ the graph has $`1+2^{im}+2^{(i+j)m}`$ labels and permits a nonuniform table of $`3t\,2^N`$ bits. At $`q=0,r=t`$ one fixed edge and the table suffice. Existence of a valid table follows from the original parity argument. There is no claim of an efficient construction.

## Verification

Run from the repository root with `MATHLIB` pointing to the built Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, with sibling dependency builds. [verify.sh](verify.sh) retrieves the five parent modules from the pinned Git revision and builds into temporary storage.

```sh
e=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-extra
python3 -B "$e/check.py"
bash "$e/verify.sh"
node graph/github_math.cjs "$e"/*.md
```

| Lean module | Checked claim |
|---|---|
| [Weight](Weight.lean) | Removing a valid tag lowers the parameter. The initial total is nonzero and disjoint groups exist under the size hypothesis. |
| [Transfer](Transfer.lean) | The signed sum at a fixed label and answer is orthogonal to the weight given the stated translation property for its terms. |
| [AffineRows](AffineRows.lean) | Any finite list of observed tags has a bounded exceptional set. Every outside tag admits the required translations. |
| [ExtraGraph](ExtraGraph.lean) | `Extra.union_bound` counts the union of the three row logs. `Extra.many_extra` and `Extra.one_extra` prove the general and assigned inequalities for mutually retained edges and arbitrary valid answers. |

The proof of `Extra.exceptions` gives a second argument for affine separation. Given a tag $`z\ne w`$, choose a bit where they differ. Map each tag $x$ to itself if that bit agrees with $w$ and to $`x+w+z`$ otherwise. This sends $z$ to $w$. Apply induction to the remaining mapped observations. The preimage of the exceptional set has at most twice its cardinality. A separating row for the mapped tags can be pulled back by correcting its value using the chosen bit. This excludes at most one further site as a possible row. Repeated observations need no correction.

The complete Lean 4.19.0 replay with `--trust=0 -DwarningAsError=true` reported only `propext`, `Classical.choice` and `Quot.sound` for all printed declarations. Budget hypotheses require the outputs and actual logs to be unchanged on inputs agreeing with the transcript, including the ordered tuple of selected tags. Every deterministic tree satisfies this by following its path. This implication is by hand. Unused residual slots can repeat the shared tag. The formal inputs pad unused diagonal blocks, ignored when lifting an original graph. The exact factorial mean, boundary example, storage accounting and reuse of the parent's upper comparison are by hand. [Finite tests](boundary.md#finite-controls) include all two-site inputs and compare the recursion with direct partial-injection enumeration. No independent review is claimed.

## Prior work and disposition

[Göös et al., v3, 22 July 2024, §3.2](https://arxiv.org/pdf/2205.02168v3#page=12) include all additional proper sources and sinks, and accept the distinguished vertex if it fails to be a proper source. Here it is required to be proper on every input. [Their Lemma 4 and Theorem 7](https://arxiv.org/pdf/2205.02168v3#page=21) ([JACM publication](https://doi.org/10.1145/3663758)) already permit a solution tree. With common bit depth $h$, up to $`4h`$ queries check both directions and up to $h$ more recover a solution. On CNF search this gives unary Nullstellensatz degree $`O(h)`$ and size $`L2^{O(h)}`$. Conversely degree $h$ and unary size $L$ give depth $`O(h)`$ and $`O(L)`$ labels. The joint balance calculation here could see the reporting tag, two neighbors and the extra tag. The signed difference uses only one neighbor per term.

[Buss, Fleming and Impagliazzo, ITCS 2023](https://doi.org/10.4230/LIPIcs.ITCS.2023.30) charge maximum tree depth and the logarithm of target input length in [their decision tree reduction, p. 6](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/TfnpProofSystems/TFNP.pdf#page=6). These common-bit formulations do not supply a label-specific residual or a transcript-selected residual for one request. See the [parent's raw-bit comparison](../ge-parity-decoding/README.md#published-comparisons). Neither published simulation is needed as a premise for the lower bound.

On 26 December 2026 UTC the comparison covered the local, program, public and Lean indexes, including semantic retrieval where available, and external searches for directed endpoints, affine and parity queries and solution trees. Citation and reference checks used arXiv 2205.02168, DOI 10.1145/3663758 and DOI 10.4230/LIPIcs.ITCS.2023.30. The partial academic graph reported S2AG CS dated 10 November 2026, Crossref to arXiv from July 2026 and arXiv metadata through 25 December. Some vectors were stale and edition coverage differs. **Priority is open.**

**Next decision.** Changing the number of decoder queries by a fixed constant is covered. A distinct test would ask whether cancellations across different answers at the same vertex yield a stronger lower bound for a growing number of residual observations. The component here obstructs cancellation separately for each answer. It does not rule out that approach. The parity obligation stays open for unrestricted directed simulations.
