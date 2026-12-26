# Joint endpoint observations force linear decoder depth

**Decision for the parity obligation.** With no paid rows, every exact graph on $`t\ge16`$ sites needs at least

```math
\ell \ \ge\ \left\lceil (t-1)\frac{\log(4/3)}{\log(8/3)}\right\rceil - 1
```

additional residual queries in the worst case. This is a linear bound, with leading constant about $0.2933$. At 1,024 sites it requires 300 extra queries. The earlier bound required six. See the [proof](proof.md) and [integer comparisons](controls.md#necessary-depths).

## Where the gain comes from

[The previous argument](../ge-parity-extra/proof.md) at `36e1f09bba4e43c1ffc0ef63d00f2d0d2d7410d5` tested each label and decoded answer separately. Its [two-vertex obstruction](../ge-parity-extra/boundary.md) forces exponentially many groups of rows as the number of extra observations grows. In the new argument all possible answers at a label are combined into its actual signed imbalance. Neither its value nor the three observations fixing it depend on the decoder's path.

Four groups suffice to find an endpoint and a nonempty set of inputs fixing the same imbalance on which every tag in the initial affine span is invalid. This is a statement about the pointers alone. The [conditional counting argument](proof.md#an-adaptive-decoder-cannot-escape-in-few-observations) then preserves invalidity throughout a short decision tree. At the leaf it handles every output, including one that was never queried. This works even if both named neighbors' observations and the sign are disclosed at the start of decoding. The lower bound for the requested model grants only the label's own residual for free.

## Certificate and resource accounting

* There are $`L`$ fixed labels and $`N=t(2+6(t-1))`$ input bits. A fixed observation tag and a decoder answer each have $`3t`$ bits. Each pointer output has $`\lceil\log_2(L+1)\rceil`$ bits, including a null option. Computation and the finite nonuniform description may be arbitrary. There are no extension variables, dynamic proof rules, errors or random choices. The uniform counting measure in the proof is only used to show a nonempty set of inputs.
* At each label the successor, predecessor and decoder all get the same $`2t`$-bit observation. No call can probe block rows. For each extra decoder query charge a $`3t`$-bit tag and $`2t`$ returned bits. Queries are sequential and may depend on earlier responses. An explicitly unrolled decoder of depth $`\ell`$ has at most $`2^{2t\ell}`$ leaves for each fixed initial observation. The lower bound holds with no tree size restriction. The response bits alone must total $`\Omega(t^2)`$ in the worst case, of the same order as the input length, counting full responses rather than their information entropy.
* At a label, three full residuals, at most $`6t`$ observed bits, determine the two names and both reciprocal checks. This is the partition used by the proof. The actual decoder need not have access to these extra two observations. With the stronger decoder, the fixed triple determines the sign, so disclosing it gives no more information. Both signs of imbalance must decode correctly. Isolated and balanced labels are unrestricted.
* The [parity identity](../ge-parity/proof.md) uses binary arithmetic. The directed balance identity uses integer coefficients and equals one pointwise. Expanding by label and fixed triple gives at most $`M=(L-1)2^{6t}`$ signed unit occurrences. Each column uses at most $`6t`$ observation literals, and the tags are determined by the label and the first residual. Distinct terms, total absolute mass and maximum magnitude after collection are each at most $M$. A signed coefficient needs at most $`2+\lceil\log_2(M+1)\rceil`$ bits. An occurrence fits in $`O(t+\log(L+1))`$ bits. Explicit pointer trees allow enumeration in time at most $M$ times polynomial overhead in the tree description, input and label lengths. The proof does not expand decoder leaves into this sum.
* For the auxiliary weight there are at most $`(1+8^t)^4`$ partial assignments, with individual coefficients of magnitude at most $24$. This is a lower-bound functional. The cells need not themselves certify particular answers. Instead, the proof shows that a short causal decoder working throughout a nonzero cell would force it to have a valid member of its initial span. A raw input expansion of a residual bit can involve $`1+3(t-1)`$ input bits. The observation degree is not an ordinary CNF literal degree bound. The [earlier table comparison](../ge-parity-decoding/proof.md#existence-comparison-with-separate-budgets) permitting paid rows does not give a comparison at zero paid rows.

## Verification and remaining premises

From the repository root set `MATHLIB` to a built Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` with sibling dependency builds. The [replay script](verify.sh) retrieves eight prior modules from the pinned parent revision and builds in temporary storage.

```sh
g=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-groups
python3 -B "$g/check.py"
bash "$g/verify.sh"
node graph/github_math.cjs "$g"/*.md
```

| Proof | Coverage |
|---|---|
| [Hull.lean](Hull.lean) | Members of the doubled span have fixed residuals. Every outside tag admits independent translations on all but one site per observed tag. |
| [Counting.lean](Counting.lean) | `bound_tag` and `extend` verify the conditional count and the existence of a reply keeping the new span invalid. |
| [Causal.lean](Causal.lean) | `tree_bound` handles the full adaptive query tree and an unqueried output. `linear` proves the simpler integral corollary. |
| [Endpoint.lean](Endpoint.lean) | `hard_cell` groups all outputs and finds the initial endpoint. `informed` grants both named views. `lower_bound` uses the requested observation access. |

Lean 4.19.0 with `--trust=0 -DwarningAsError=true` reported only `propext`, `Classical.choice` and `Quot.sound` for all printed declarations. The final theorem proves the exact integer inequality $`4^k\le 2^{\ell+1}3^k`$ with $`k=\max(0,t-\ell-2)`$ and $`2t\le7\ell+8`$. Taking logarithms is by hand. The Lean input pads unused diagonal blocks, ignored by the residual. A depth bound can be padded by repeating an earlier query. The formal graph needs only that root imbalance is always minus one, which follows from the proper source convention. All other nonzero imbalances are covered. The tree is explicitly causal. No converse from mere stability of completed logs is assumed.

[Exact controls](controls.md) combine the two source answers in the earlier counterexample, attain the single-tag probability bound on a small transcript, and compare the new and old thresholds. These calculations and the certificate ledger are separate from the Lean proof. The optimal constant is open. No independent review is claimed.

## Primary sources and scope

[Göös et al., v3, 22 July 2024, §3.2](https://arxiv.org/pdf/2205.02168v3#page=12) use mutual agreement and include extra sources and sinks. They allow the distinguished label as an answer if it fails to be a proper source. Here it is always proper. In [Lemma 4](https://arxiv.org/pdf/2205.02168v3#page=21) ([JACM publication](https://doi.org/10.1145/3663758)), balance is evaluated before the solution tree, using up to four depth-bounded pointer calls on common input bits. The present partition also fixes balance first. Its three distinct residuals come from label-specific observations. The subsequent conditional count concerns the decoder on a single such cell. The [parent comparison](../ge-parity-extra/README.md#prior-work-and-disposition) records the degree and size conversions for common-bit CNF search. They supply no direct lower bound here.

[Sun, Woodruff, Yang and Zhang, v2, 7 November 2019, §1](https://arxiv.org/pdf/1906.05736v2#page=2) ([journal publication](https://doi.org/10.1145/3470566)) allow adaptive right matrix-vector products chosen from previous responses. With $`R(w)`$ supplied, the two query alphabets for the decoder here are equivalent at one call per observation.

```math
R(a)=R(w)+B(a+w),\qquad Bv=R(v+w)+R(w).
```

Here $B$ is binary with zero diagonal blocks, the target is part of the input, and the output condition is the specific validity relation on the original input. Their matrix statistics and testing problems do not give this directed endpoint statement. Both published works are comparisons. Neither supplies a premise of the counting proof.

Search on 26 December 2026 UTC covered local, program, public and Lean indexes, semantic retrieval where available, and external sources for affine spans, adaptive matrix-vector queries, residuals, parity decision trees, directed endpoints and total search. Citation and reference checks used arXiv 2205.02168 and 1906.05736, DOI 10.1145/3663758, 10.1145/3470566 and the ITCS 2023 and ICALP 2019 identifiers 10.4230/LIPIcs.ITCS.2023.30 and 10.4230/LIPIcs.ICALP.2019.94. The partial graph reported S2AG CS dated 10 November 2026, Crossref to arXiv from July 2026 and arXiv metadata through 25 December. Some vectors were stale, the ICALP identifier had no match and matrix-query reference lists were empty. **Priority remains open.**

**Next decision.** A distinct test is whether the same argument can charge paid row probes jointly with adaptive residual queries. Pointer probes can constrain extra rows of the initial cell. Decoder probes can expose new rows after a partial transcript has been chosen. One must preserve enough free rows throughout both steps. The present result concerns only zero paid rows. The unrestricted parity obligation and ordinary class questions remain open.
