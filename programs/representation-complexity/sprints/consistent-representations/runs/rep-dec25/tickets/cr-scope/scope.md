# Exact simulation after the December revision

SYNTH · `rep-dec25/cr-scope` · 26 December 2026 UTC · [simulation](../../../../../../OBLIGATIONS.md)

**Decision.** Keep the general construction and separation questions open. I found no resolution of [Loconte, Mengel and Vergari, Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) in the checked sources. The one addition to both lead citation sets since the [23 December screen](../../../../../../../../metrics/2026-12-23-literature.md) was already in the [24 December comparison, §§4–5](../../../../../../../../metrics/2026-12-24-preprint-attribution.md). The 25 December revision leaves the first mismatch in place.

* **Closest lower bound.** [Aitian Zhang v1.1.0, Corollary 5.3](https://zenodo.org/records/25632540) allows many independently ordered chains. Question 1 allows branching. The example's one-hot law $P$ is constant $c$ on its support. On its own branching tree $`P/\sqrt c`$ is one real amplitude with $`O(N^2\log^2 N)`$ edges after squaring on $N$ bits. In the other direction, granting the broad-target lower bounds on uniform laws in Theorems 4.1, 4.2 and 5.2 excludes a cheap monotone source by the same identity. [Proof and control](projection.md) at `ac3ec6a93c4782a325561964ef29d2cc8df898f1`. Neither use requires assuming a chain separation.
* **What the proof methods leave open.** The [support calculation](projection.md#a-limit-of-arguments-based-on-support) supplies one cheap scalar realizing the maximal supports of any finite fixed list of linear projections simultaneously. The [spectral calculation](cuts.md) at `04b0b387252f636e6a411056314732a2681aa4a7` optimizes nonnegative tests of joint rank. All those inequalities, even after diagonal scalings and across all cuts, fit the source tree's numerical widths. Neither argument produces one vector with the required pointwise lengths and all those ranks. Arguments forcing relations between actual values at different inputs or cuts remain live.
* **Standing.** The [Boolean bound](../../../../../../../../metrics/information-dec20b/j20-coins-monotone.md) of $`2^{O(\sqrt{d\log(S+2)})}`$ edges for $d$ bits and $S$ source edges remains the working general upper bound here. Its degree restriction affects the lower bound. The [signed-source check](../../../../../../../../metrics/information-dec20b/j20-check-socs.md) addresses Question 2. A resolution still needs a polynomial construction on the claimed domain or a Boolean family excluding every polynomial target. No inference about priority or other program obligations.

## What counts as one representation

The [AAAI final, pp. 19078–82](https://ojs.aaai.org/index.php/AAAI/article/download/34100/36255#page=6) and [arXiv v3, Definitions 1–4 and §6](https://arxiv.org/pdf/2408.11778v3#page=2) agree on the polynomial question. Proposition 3 states an $`O(2^d)`$ Boolean bound. The prose asks about subexponential size. Question 1 itself asks about polynomial size without repeating the Boolean qualification, immediately before a move to non-Boolean inputs. State a Boolean upper bound with that scope. A general positive result must justify the allowed input functions and integrals.

For each smooth structured-decomposable source with nonnegative real sum weights and unary functions, require exact pointwise equality of possibly unnormalized functions

```math
P(x)=\sum_{j=1}^{m} f_j(x)^2.
```

Allow arbitrary real singleton tables on bits and signed real amplitudes. Use the full variable scope and binary products on disjoint child scopes. Smoothness equates the child scopes at each sum. Equal-scope products must induce equal unordered splits within and across the summands. Following these splits recursively from the root yields one target tree, freely chosen independently of the source. A new tree per term would change the problem.

Definition 4 applies compatibility to the squares. Its preamble and [Appendix B.8](https://arxiv.org/pdf/2408.11778v3#page=23) use compatible amplitudes. With the unsimplified memoized self-product, the diagonal pair for every reachable product reproduces its split. Conversely all product pairs inherit the common splits. Thus on bits these formulations give the same tree constraint. Definition 3 also asks for efficient integration of products of same-scope leaf functions. For binary tables one sums two products. On larger domains check the actual compiled inputs too, potentially products of four original functions.

### Edges and sharing

Charge the explicit final sum and all reachable edges in the compiled squares. Count a shared edge once and every different incoming use separately. A gate multiplying two copies at the same nonempty scope violates decomposability. Size here measures representation, independent of learning, precision or inference time.

Let $A$ count edges in a shared amplitude DAG with $m$ designated roots and $G$ reachable gates, so $`G\le A+m`$. Compiling the roots separately costs $`O(m(A+1)^2+m)`$. With a common cache, each ordered pair $`(i,j)`$ contributes at most $`(1+a_i)(1+a_j)`$ edges for fan-ins $`a_i,a_j`$. Sum over the pairs and add $m$ root links for a bound of $`(G+A)^2+m`$. Conversely, with $T$ edges after explicit compilation, $`m\le T+1`$, and §2's nonshrinking property of `Multiply` bounds each amplitude by $T$ edges. Copying every constituent separately with the links costs at most $`(T+1)^2`$. These conventions agree at polynomial scale.

[Algorithm A.1, lines 18–30](https://arxiv.org/pdf/2408.11778v3#page=11) lists product pairs and sum pairs. Nested sums can also pair a sum with a product at equal nonsingleton scope. In that case distribute through just the sum, treating the other operand as a one-term sum of weight one for this call. This decreases the sum operand's height, stays at the same scope and respects the edge charge. This is a completion of the recurrence used here. Equivalently one can first flatten consecutive sums by collecting the linear coefficients at each scope and insert identity sums to align levels, with polynomial cost. In the [mixed test](conventions.py), $`p=(1+x)y`$, $`q=x(1+y)`$, $`r=p-q`$ and $`f=2p-r`$. Squaring $f$ reaches both mixed orders with shared $p$. All 16 ordered gate pairs agree on all four inputs, with eight amplitude edges and 20 compiled edges.

## Other proposed transfers and controls

* **Embedding.** [Gonçalves and Zuidberg Dos Mártires v1, Theorem 3.2 and Appendix B.1](https://arxiv.org/pdf/2612.18359v1#page=10), using [Zuidberg Dos Mártires, Proposition 4.3](https://arxiv.org/pdf/2506.01824v2), place monotone structured circuits and compatible sums in structured positive unital circuits. The missing direction is back to an explicit list of squares from the monotone embedding.
* **One square.** [Wang and Van den Broeck v2, Theorem 2](https://arxiv.org/pdf/2408.00876v2#page=3) rule out one cheap real square for $`1+\sum_{i=0}^{d-1}2^i x_i`$. Use $`d+1`$ amplitudes $1$ and $`2^{i/2}x_i`$ on bits. Pad each with ones on the same tree. Explicit compiled cost is $`O(d^2)`$.
* **Power rule.** [Vergari et al., Theorem 3.5](https://starai.cs.ucla.edu/papers/VergariNeurIPS21.pdf#page=21) give restricted powers on smooth deterministic decomposable circuits, preserving structure. On bits the square root is zero off support. At a disjoint sum $`(1-x)+x`$ the rooted branches work. For overlapping branches $`1+x`$, at $`x=1`$ the square of the sum of the roots is four instead of two. Two separate squares suffice.
* **Bilinear formulas.** [Hrubeš, CCC 2024](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2024.12) uses ordinary squares over the complex numbers. Taking real and imaginary parts of those squares introduces subtraction. [Chi Zhang and Haoran Zhu v2](https://arxiv.org/pdf/2605.00590v2#page=1) give a control of type $`[12,12,18]`$ possible over the complex numbers and impossible over the reals. This concerns universal bilinear identities. It leaves real redesign on the particular inputs available.

### A compact latent sum can expand and then collapse

[Wang and Van den Broeck, Definition 5 and Theorem 3](https://arxiv.org/pdf/2408.00876v2#page=4) materialize an Inception PC as a smooth structured circuit at quadratic cost. [Loconte et al., Eq. (6)](https://arxiv.org/pdf/2408.11778v3#page=6) explain the potentially exponential implicit list. Test $d$ observed bits $x$ and $d$ exterior latent bits $u$, with no interior latent variables.

```math
F(x,u)=\prod_{i=1}^d\big((1-x_i)(1-u_i)+2x_i u_i\big),
\qquad \sum_u F(x,u)^2=4^{\sum_i x_i}=\left(\prod_i(1+x_i)\right)^2.
```

Each pair uses six edges and the final product uses $`2(d-1)`$, hence $`8d-2`$ total. The literal expansion indexed by $u$ has $`2^d`$ distinct nonzero roots supported on different singletons. Even sharing requires that many links to list them. Folding scalars into univariate tables, each separately compiled product costs $`2(d-1)`$ edges, giving $`(2d-1)2^d`$ including the links. The last expression uses a single redesigned square with $`2(d-1)`$ compiled edges. All three encode the same unnormalized function of mass $`5^d`$. At eight bits the counts are 62, 3,840 and 14. This demonstrates a failure of the literal expansion as a polynomial compiler. The redesign defeats a lower bound from its length.

[SPFlow's constructor](https://github.com/SPFlow/SPFlow/blob/3bd9aea614327ad315f96da1519cac0ef2dbca6b/spflow/modules/sos/socs.py#L82-L115) checks scope and output shape. Its [compatibility utility](https://github.com/SPFlow/SPFlow/blob/3bd9aea614327ad315f96da1519cac0ef2dbca6b/spflow/utils/compatibility.py#L63-L124) also recurses over node types and children. Scalar outputs on four variables can split $`AB\mid CD`$ versus $`AC\mid BD`$ and fail Definition 3. Adding a sum of two unary functions at $A$ preserves every split while changing module structure. See also [explicit conjugate products](https://github.com/april-tools/sos-npcs/blob/8b3c8592ab1db852166c9d1cdf202c1cccc7e6d4/src/models.py#L296-L303) and [latent tree blocks](https://github.com/wangben88/InceptionPCs/blob/248cead671c93aa35e2860ac4d1d25897bd26f82/inception/circuit.py#L24-L53). These are code inspections. Replay the independent predicate and arithmetic tests with `python3 -B conventions.py` in this directory. No third-party implementation was run.

## Citation and edition audit

Pin all earlier repository comparisons above and the [screen ledger](../../../../../../../../.tasks/consistent-representations/screen.tsv), [24 December ledger](../../../../../../../../metrics/2026-12-24-preprint-citations.tsv) and [implementation manifest](../../../../../../../../graph/knowledge/artifacts.jsonl) at `bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1`. The 26 December 04:24 UTC OpenAlex incoming lists agreed exactly within each preprint and venue pair. Counts are per seed.

| Seed and identifiers | 23 Dec | 26 Dec | Change |
|---|---:|---:|---|
| W4409364018 · [2408.11778](https://arxiv.org/abs/2408.11778) · [AAAI 34100](https://doi.org/10.1609/aaai.v39i18.34100) | 32 | 33 | Added W7253940768 |
| W4409363393 · [2408.00876](https://arxiv.org/abs/2408.00876) · [AAAI 35399](https://doi.org/10.1609/aaai.v39i20.35399) | 21 | 22 | Added W7253940768 |

Both sets equal the 24 December ledger filtered by the corresponding seed. [2612.18359](https://arxiv.org/abs/2612.18359) still had one incoming record, a [relative TV estimator on latent trees](https://zenodo.org/records/25428124). Crossref returned no linked corrections for either AAAI DOI. The reviewed final of Question 1 was the cached publisher PDF (SHA-256 `9245604c656b66b802ebce618a5bf0e28c5c8b8e61acbcec0e72c56f1ca357c1`). A fresh venue fetch encountered an access challenge. No matching erratum surfaced in the author, title and correction searches.

W7253940768 uses [concept DOI 25520228](https://doi.org/10.5281/zenodo.25520228). The two downloaded PDFs and revised supplement have these SHA-256 digests.

| Deposit | File | Digest |
|---|---|---|
| [22 Dec](https://zenodo.org/records/25520229) | First PDF | `e62071a03e2493c6946282a5ae48aa902c67c96181ae16beefc45683d77467c4` |
| [25 Dec](https://zenodo.org/records/25632540) | v1.1.0 PDF, 26 pages | `5fa5798610f8bf170bad810246c83e6988574907b275fe0351edad9adb97c096` |
| [25 Dec](https://zenodo.org/records/25632540) | `zenodo_code_and_lean.zip` | `c0108a2fc4ef8191c8f23dc235eaca79936569d869b8a9bd8d81bbc5d5848806` |

The revised PDF was indexed and checked at Corollary 5.3 on p. 18. The supplement's Lean material covers auxiliary results with the tensor price bound taken as a premise. I inspected the files without running that project or verifying the external price theorem. The two local notes identify the exact Lean and Python coverage separately.

For replay, use `python3 -B graph/ontology.py scholar cite ID --all` with both `arxiv:` and `doi:` identifiers above. Compare incoming OpenAlex IDs after filtering the two ledgers by cited seed. The shared requests reported incomplete bidirectional coverage. Only the refreshed incoming sets are used for OpenAlex. Semantic Scholar throttled refreshes, leaving the 23 December lists of 30 and 20. The local S2AG CS subset of 10 November 2026 gave 23 incoming and 59 outgoing records for the first preprint, 15 and 50 for the second. The venue DOIs did not resolve to corpus IDs there. Crossref-to-arXiv coverage dates to July 2026.

Searches included the semantic program and paper indexes, local full text, OpenAlex, DataCite, Zenodo and the arXiv metadata refresh over 23–25 December (9,690 records). Terms included compatible squares, squared probabilistic circuits, InceptionPC, structured decomposability, Born machines, tensor price and Hurwitz formulas. A broader unstructured sums query ran into a temporary storage limit and was repeated on titles. [Sharma et al. v2, Theorem 1](https://arxiv.org/pdf/2612.32857v2#page=3) prices class scores on a supplied model. None of these screens excludes other editions, uncited work or a different formulation.

## Receiving decisions

Both owners recorded tests at 04:24:04 UTC. I recorded their plans in the scoped checkpoint at 04:25:03 before disclosure to the supervisor at 04:27:44. The [opening report](../../reports/2026-12-26-042058-startup.md) at `32de084b6223c3d5b00d7764e5e56fe95aacb4fb` records the comparison and the requests for decisions.

* **TIMING.** Predicted real Clifford compression by orienting the smaller child as an operator. Planned nested product and sum DAGs and two growing lists, pricing all explicit edges. The tree example admits scalar rescaling. It gives no rule for arbitrary overlaps. After the [initial construction tests](../cr-build/labels.md) at `9710b9a50d7d03281abdee22ad5db5d66bb278a7`, the owner recorded at 04:54:34 that comparing the projection argument with two other investigations motivated a test of generic signed scalar roots. This records a decision to test, with no verdict on the proposed argument.
* **COINS.** Planned restrictions on dense layered paths, testing rank and orthogonality of a single vector across many cuts against high-degree cancellations and regrouping. The [04:54:45 result](../../results/cr-obstruct.json) at `e31b68e74b68e9969b0e4e8750cfa84fbad0aaf8` retires degree and count-only restrictions as a combined obstruction. Its [counterexample](../cr-obstruct/slots.md) has polynomial explicit squares on one tree. The owner proposes testing interacting merges and forks with persistent ambiguity. I found no explicit attribution of that independent decision to this comparison.

These decisions leave the published scope unchanged. Reopen the comparison for an exact common-tree conversion with polynomial expanded edge cost, or a qualifying monotone source and a lower bound surviving branching, signed redesign and many outputs.
