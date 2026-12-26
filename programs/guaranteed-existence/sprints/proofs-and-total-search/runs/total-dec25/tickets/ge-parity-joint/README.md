# Directed endpoints require linear combined access

**Yes.** For every finite correct graph in the [exact model](proof.md#exact-model), let $q$ bound row probes per pointer, $r$ row probes at the decoder and $`\ell`$ its additional residual queries. The two decoder query types can be interleaved adaptively. On $t$ sites the following two necessary conditions hold simultaneously.

```math
\begin{aligned}
2t &\le 12q+2r+7\ell+46 \le 7(2q+r+\ell)+46,\\[0pt]
\sqrt t &\lt \sqrt{2q+r}+\sqrt{(\ell+3)2^{\ell+1}}.
\end{aligned}
```

The [first proof](proof.md) gives the stronger $`t\le c(2q+r+\ell+1)+20`$ with $`c=\log(8/3)/\log(4/3)`$. The [second proof](comparison.md) matches the leading row cost of the existing nonuniform table when $`(\ell+3)2^{\ell+1}=o(t)`$. Then $`2q+r\ge t-o(t)`$ is necessary and $`2q+r\ge t`$ suffices. The endpoint decoder can output **any valid tag**, including a tag it never queried.

At 1,024 sites, with 64 row reads per pointer and 128 at the decoder, the [integer test](controls.md#necessary-budgets) requires at least 206 extra residuals. With just one extra residual it requires $`2q+r\ge841`$ by optimizing the second test. The earlier per-answer estimate gave 253.

## Two uses of signed balance

[The zero-row proof](../ge-parity-groups/proof.md) at `e5261a4265701768630c0cb4427c7cf1a926e530` chooses an endpoint before considering the decoder. Paid rows create two difficulties. Proposed names and all three associated residuals need no longer fix the sign. Even conditioning on nonzero imbalance can bias row statistics. [Both failures occur in small examples](controls.md).

Group the actual imbalance by the two proposed names and their three views including the label's own view. Each term after splitting by sign needs both proposals and one reciprocal call, so it depends on at most $`3q`$ additional rows. Charge that term's row set across all disjoint groups together. This gives a key with no valid span member and some nonzero imbalance. To extend a transcript, take a nonzero single-row difference if necessary. This removes one row from the dependence of every surviving term. Keeping failures away from that row allows a nonzero sign to be restored. Only a witness of nonzero imbalance has to persist.

[The earlier per-answer test](../ge-parity-extra/proof.md) at `36e1f09bba4e43c1ffc0ef63d00f2d0d2d7410d5` splits by output before taking the signed count. Each incidence now uses only two pointer calls and the decoder. The same accounting across disjoint groups charges $`2q+r`$ rows once. This test still pays for an exponentially large exceptional span. It is strongest for few extra queries. Both proofs use the same input throughout each transcript and the same exact output relation.

## Certificate and information costs

* Each of the $t$ independent rows has a target of two bits and $`6(t-1)`$ block bits. Set $`m=2+6(t-1)`$ and $`N=tm`$. A label's fixed tag and a reported answer each cost $`3t`$ bits. A pointer returns $`\lceil\log_2(L+1)\rceil`$ bits for $L$ labels and null. Label and table descriptions may be arbitrarily large but are fixed before the input.
* Each pointer and the decoder get the label's $`2t`$-bit residual. A row request costs $`\lceil\log_2 t\rceil`$ address bits and $`m-2`$ reply bits. Its target follows from that reply and the initial view. An extra residual request costs $`3t`$ address bits and $`2t`$ reply bits. Count repeated queries in the budgets. A decoder step also chooses between the two query types. For fixed initial view the padded tree has at most $`2^{r(m-2)+2t\ell}`$ leaves. Deterministic addresses and types cause no further branching. The linear bound forces $`\Omega(t^2)`$ combined worst-case reply capacity across two pointer budgets and one decoder budget. This counts full replies, without an entropy or single-execution claim.
* The first proof allows the tree to depend even on both proposed names and both extra neighbor views. This stronger interface would add at most $`2\lceil\log_2(L+1)\rceil+4t`$ bits. It does not expose the sign or the queried rows. The second bound is for the stated interface with just the own residual free. No randomness, errors, extension variables, dynamic inferences or input-dependent advice are allowed.
* The [existence identity](../ge-parity/proof.md) uses the binary field. The orientation identity uses signed integers and equals one pointwise. Label-specific observation literals and paid block bits form the conjunctions below. Use $`B_1=6t+3q(m-2)`$ for the first proof and $`B_2=2t(\ell+2)+(2q+r)(m-2)`$ for the second. Unroll each orientation separately, enumerating all reply strings. The first fixes proposals and one reciprocal check together with the three observations. The second fixes one neighbor label, both edge checks and the decoding path. Unit signed occurrence counts are bounded respectively by

```math
M_1=2(L-1)2^{B_1},\qquad M_2=2L(L-1)2^{B_2}.
```

For each expansion the number of distinct terms, total absolute coefficient sum and maximum magnitude after collection are bounded by its $M$. A coefficient uses at most $`2+\lceil\log_2(M+1)\rceil`$ bits. Each occurrence has observation degree at most its $B$ and can be recorded by the labels, orientation and $B$ replies given the explicit trees. Listing paths takes at most $M$ times polynomial overhead in the explicit tree description, input and path lengths. A raw residual bit may depend on $`1+3(t-1)`$ input bits. These observation conjunctions do not give the same degree over ordinary input literals. Validity is a property of the signed sum, with no claim that individual terms certify an answer.

For $n$ groups, the auxiliary weight has at most $`(1+8^t)^n`$ partial assignments, coefficients bounded by $`n!`$ and contrast products bounded in absolute value by $`3^t`$. This weight is a proof device. The [upper comparison](comparison.md#common-upper-comparison) separately charges its graph and full table and asserts no efficient construction.

## Verification

From the repository root, set `MATHLIB` to the built Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` with sibling dependency builds. The [replay script](verify.sh) extracts thirteen inherited modules from the pinned zero-row revision and rebuilds all twenty modules in temporary storage.

```sh
j=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-joint
python3 -B "$j/check.py"
bash "$j/verify.sh"
node graph/github_math.cjs "$j"/*.md
```

| File | Checked statement |
|---|---|
| [Restricted.lean](Restricted.lean) | Conditional counting with failures outside the fixed row set |
| [Differences.lean](Differences.lean) | Signed avoidance by reducing the number of rows per surviving term |
| [Interleaved.lean](Interleaved.lean) | Causal tree with both query types and unrestricted leaf answers |
| [Amortized.lean](Amortized.lean) | Disjoint group count with a different log and exceptional span per term |
| [Proposals.lean](Proposals.lean) | Three-call decomposition using the actual adaptive logs |
| [Joint.lean](Joint.lean) | `initial`, `informed_bound`, exact integer (1) in `tradeoff`, and `joint_linear` |
| [Comparison.lean](Comparison.lean) | `stable_tree` and exact integer (3) in `row_comparison` for the very same decoder |

The clean Lean 4.19.0 replay passed with `--trust=0 -DwarningAsError=true`. All printed declarations used only `propext`, `Classical.choice` and `Quot.sound`. Lean represents pointers by stability on their actual logs. Deterministic adaptive paths have that property by replay. The formal root premise is imbalance minus one, implied by the proper-source rule. Short decoder paths can be padded using repeated queries, and diagonal padding in Lean can be ignored by the original graph. The logarithms, real optimization, asymptotics, cost ledger and upper comparison are hand arguments. [Finite tests](controls.md) are separate. Independent review and optimal constants remain open.

## Published comparisons and decision

[Göös et al., v3, 22 July 2024, §6.1, Lemma 4](https://arxiv.org/pdf/2205.02168v3#page=21) ([JACM](https://doi.org/10.1145/3663758)) evaluate signed balance with four depth-bounded pointer calls and then the solution tree on common input bits. Their formulation of depth $d$ gives a unary Nullstellensatz refutation of degree $`O(d)`$ and size $`L2^{O(d)}`$ for CNF search. Here the three-call expansion is additive. It controls a signed sum even when the two reciprocal tests use different row sets. We use a different observation alphabet and an always proper distinguished source.

[Sun, Woodruff, Yang and Zhang, v2, 7 November 2019, §1](https://arxiv.org/pdf/1906.05736v2#page=2) ([ICALP](https://doi.org/10.4230/LIPIcs.ICALP.2019.94), [journal](https://doi.org/10.1145/3470566)) study adaptive matrix-vector queries. Given the initial view, $`R(a)=R(w)+B(a+w)`$ and $`Bv=R(v+w)+R(w)`$. Each extra view is equivalent to one right product. Each row probe additionally reads a selected pair of binary rows, equivalent to two left coordinate products. A general left product is outside this interface. The required answer here satisfies the original input's tag predicate at every reporting endpoint. Neither comparison supplies a premise of the proof.

Search on 26 December 2026 UTC covered local and program evidence, the public and Lean indexes, semantic search where available, and external sources under directed total search, adaptive row and matrix-vector queries, affine spans and signed counts. Citation and reference queries used both preprints (2205.02168 and 1906.05736), both journal identifiers and the ITCS 2023 and ICALP 2019 identifiers (10.4230/LIPIcs.ITCS.2023.30 and 10.4230/LIPIcs.ICALP.2019.94). The partial graph reported S2AG CS dated 10 November 2026, Crossref to arXiv from July 2026 and arXiv metadata through 25 December. Some vectors were stale, the ICALP identifier had no graph match and matrix-query reference lists were empty. **Priority remains open.**

**Decision for the parity obligation.** This rules out sublinear combined access for the specified graph simulations. The gap between the bounds begins when the exceptional span in the per-answer test becomes too large. A distinct question is whether $`2q+r\ge t-o(t)`$ still holds throughout $`\ell=o(t)`$, where (1) only forces $`3q+r\ge t-o(t)`$. The third pointer fixes the other proposal in each signed term. Dropping that cost requires a justification that retains simultaneous correctness for both signs. No unrestricted simulation or class separation follows here.
