# Cost of mutual pointer checks

The [proof](proof.md) gives a linear lower and upper bound on the number of matrix block rows per pointer. It also exhibits a two-vertex component where mutual agreement uses no paid rows per pointer and recovering the actual imbalance from one end requires all rows. Consequently the lower bound for the [parent model](../ge-parity/README.md) cannot be divided by the number of pointer calls. The replacement proof tests both endpoint tags of an edge together. The constants leave a gap, and the upper construction permits a large graph and an unrestricted table.

## What changes relative to the published simulation

[Göös et al., v3, 22 July 2024, §3.2](https://arxiv.org/pdf/2205.02168v3#page=12) retain an edge when the successor and predecessor agree. Their End-of-Line relation accepts every other proper source as well as every proper sink. It also accepts the distinguished vertex if it fails to be a proper source. We require it to be proper on every input and charge its successor like the others. In the construction one can replace a null pointer at a nonroot label by the label itself if using a total pointer alphabet. Any new self-loop is at a previously isolated vertex, so it creates no answer.

[Theorem 7 and Lemma 4, pp. 20–22](https://arxiv.org/pdf/2205.02168v3#page=21) ([JACM, 2024](https://doi.org/10.1145/3663758)) concern CNF search with a common bit-query interface. From depth $d$ and $L$ labels the proof gets unary Nullstellensatz degree $O(d)$ and size $`L2^{O(d)}`$. Conversely degree $d$ and unary size $L$ yield depth $O(d)$ and $O(L)$ labels. In Lemma 4, two local pointer calls and two neighbor checks cost at most $`4d`$, plus at most $d$ for decoding. In the present model the decoder is fixed. The four calls would use at most $`4q`$ paid rows **and up to three different residuals**. Knowing the first residual does not furnish the other two. In particular, for the local example in the proof, the other tag exposes the sum of specified columns across the rows. Flipping a bit in any one of those rows can change retention.

Even the explicit signed test of [the parent proof](../ge-parity/proof.md) fails on a retained-edge occurrence. Take three sites and the two extra tags of the example. Condition on $`r(w)=(01,01,01)`$ and $`r(z)=(00,00,00)`$. Both are valid. Any third tag has a puncture different from both in some row, so its full product averages to zero by affine interpolation. The original weight has mean $`1-1-1=-1`$ on this event. The two incidences of this particular edge cancel in total. Its purpose is to disprove the single-occurrence cancellation, and the half-row construction separately disproves the old quantitative bound per pointer.

The new incidence expansion actually tolerates the paper's optional failed-source output **if that vertex too must decode its fixed tag**. With no incoming edge at the root, add $`V_{w_*}(1-\sum_u E_{*u})`$ to the displayed signed identity's right side when properness is no longer promised. On failure this contributes exactly one and the remaining imbalances sum to zero. On success it contributes zero. Its constant part uses just one residual, covered by taking the observed tags equal. The zero-row argument also survives, because an improper distinguished vertex in the fictitious graph would reproduce an invalid answer at that vertex. This observation is by hand. The Lean graph statements use the always-proper convention.

## Resource ledger

* The relation, tag validity and input are unchanged from `33aba738ae8456e3ed9201c0da2484d273d98b7f`. Binary arithmetic defines the residuals. Direction gives integer balance. The signed expansion has no extension variables, dynamic steps or extra observations. The characteristic-two parity proof uses only local validity indicators and does not certify mutual pointers.
* With $m$ bits per input row as in the proof, put $`D_0=4t+2q(m-2)`$. Enumerate successor transcripts per tail, then the named head's predecessor transcripts. Skip nulls and disagreements. Both validity tests are determined by the observed residuals. There are at most $`2L\,2^{D_0}`$ signed unit occurrences after distributing the two incidences per retained edge. This counts full answer strings with shorter transcripts padded. The adaptive addresses and head label are determined by the trees. The same bound holds for distinct terms, total absolute mass and largest collected coefficient. Signed binary coefficients use at most $`2+\lceil\log_2(1+2L\,2^{D_0})\rceil`$ bits each.
* A refined indicator is a conjunction of fixed observations, with at most $`D_0`$ bit tests in the observation alphabet. A list entry can use $`O(D_0+q\log(t+1)+\log(L+1))`$ bits including row and vertex indices, with tags supplied by the label table. Given explicit trees, enumerating the expansion takes the occurrence bound times polynomial overhead in the input, address lengths and tree description. This is an upper estimate on the uncollected expansion including skipped branches. In the raw alphabet a residual bit may involve $`1+3(t-1)`$ bits, and computing even one full residual can cost quadratically many bit operations. There is no claimed low-degree literal expansion on a CNF. The two-group test bounds row observations without a size restriction.
* For the upper bound a graph index needs $`O(t^2)`$ bits. The arbitrary table is part of the nonuniform pointer description. The proof charges its storage and assumes no efficient construction. The comparison says nothing about ordinary PPAD hardness or unary simulation on CNFs.

## Verification

From the repository root set `MATHLIB` to the built Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` with sibling dependency builds. The [replay script](verify.sh) reads the exact parent file from Git, compiles in temporary storage and uses Lean 4.19.0 with `--trust=0 -DwarningAsError=true`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-pointers
python3 -B "$d/check.py"
bash "$d/verify.sh"
node graph/github_math.cjs "$d"/*.md
```

| Checked declaration | Coverage |
|---|---|
| [Pointers.pointer_bound](Pointers.lean) | Integer obstruction for arbitrary sums of valid terms depending on two observed residuals and at most $`2q`$ rows |
| [Agreement.lower_bound](Agreement.lean) | Mutual predecessor and successor choices, signed imbalances, fixed decoding at both kinds of endpoint and the bound $`t\le4q+5`$ |
| [ZeroProbes.impossible](Zero.lean) | Simultaneous affine realizations on three tags and impossibility at zero paid rows for $t\ge2$ |
| [Split.upper](Split.lean) | Given a valid tag table, the prefix and suffix construction obeys both budgets and decodes every allowed endpoint |

All four `#print axioms` checks reported `propext`, `Classical.choice` and `Quot.sound` only. `Agreement.Budget` captures the property that the observed row set and pointer remain unchanged when the own residual and all logged rows are held fixed. Each adaptive tree has this property by induction along its observed path. That implication is by hand. `Split.upper` uses fixed row sets and the choices given explicitly in the proof. The formal inputs pad unused diagonal blocks. Lift lower-bound instances by ignoring that padding, and in the upper bound supply zeros there for free. The formal graph pads prefixes to full inputs. Labels with impossible prefixes are isolated and can be deleted for the stated size. The existence of the selection table follows from the parent's hand parity argument. No independent review is claimed.

[Finite checks](check.py) used about two CPU seconds. All 512 ordered triples in a one-block punctured domain had equal-size fibers for the compatible values. All 64 two-site fictitious tags failed validity. Exact conditional sums verified the failure of the old weight on the three-site edge. Checking the two-site construction, including both extra labels, covered all 65,536 inputs and 409,600 choices of a valid active table entry. All wrong prefixes were rejected independently of their table entry. The extra edge was present on 2,304 inputs. Across choices, 426,304 sinks and 16,704 additional sources decoded correctly.

## Prior work and disposition

The published comparison above is a source of the signed accounting, with no external theorem assumed for the new bounds. The closest local work is [ge-parity](../ge-parity/proof.md) at `33aba738ae8456e3ed9201c0da2484d273d98b7f`. Its imbalance model controls the result of checking agreement. [Cslib Frontier's query reductions](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/Complexity/Classes/TFNP/QuerySeparations.lean#L106) also use a common query type for the pointers and decoder. That source is for Lean 4.37.0 and was not imported. These comparisons do not grant a different free residual at each visited label.

Search on 26 December 2026 UTC covered pointer consistency, mutual agreement, signed endpoints, query separations and affine independence in the shared local, program, public and Lean indexes, with semantic retrieval where available. Citation checks used arXiv 2205.02168 and DOI 10.1145/3663758 alongside the [parent search record](../ge-parity/README.md). The partial graph included S2AG CS dated 10 November 2026, Crossref to arXiv from July and arXiv metadata through 23 December. Some vectors were stale and citation coverage differs by edition. Priority is open.

**Next decision.** Keep this as a linear bound for a particular pointer interface. A useful new test would charge or restrict the dependence of the solution decoder on observations. The present multiplication by a fixed validity indicator would then need justification. Refining the constant alone does not yield that transfer.
