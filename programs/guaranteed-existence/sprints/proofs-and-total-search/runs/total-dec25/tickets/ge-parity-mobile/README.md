# Adaptive residual queries inside directed pointers

**Yes.** On $t$ sites, every finite correct graph in the [exact tagged model](proof.md#model-and-reduction-to-a-signed-identity) satisfies

```math
t\lt64(4q+4a+r+\ell+3)\le256(q+a+r+\ell+1).
```

Here $q$ rows and $a$ extra residuals are separate budgets **for each pointer**, and $r$ rows and $`\ell`$ extra residuals are for the decoder. The two kinds of queries may alternate in any order inside each call. In particular at zero rows, even with no extra observations at the decoder, $`a\gt t/256-3/4`$. At 4,096 sites this requires at least 16 additional residuals per pointer as a budget. This is a necessary condition on the common cap. The two pointers need not spend equal amounts.

The [joint result](../ge-parity-joint/README.md) at `14ce11cb897bf068f580e5d4e9c9b1664f2b38c7` has better constants for $`a=0`$. It fixes the two proposals and three initial views while analyzing signed terms. A reciprocal call can now demand new directions even with both names fixed. The [adverse component](controls.md) shows that the earlier disjoint group tests can require exponentially many groups to cancel a single label, even before splitting by answer.

## What replaces the fixed span

Run the two local pointers, up to two reciprocal pointers and the decoder. Matching all observed values fixes the transcript. In particular the same input must support every proposal and answer. The successor and predecessor determine reciprocal edges, hence a signed balance of one over the nonroot labels. This integer equality is where orientation enters. A parity count by itself gives no such equality over the reals.

Group each nonzero transcript by the span of its lifted tags. Under a small budget, a single answer valid on every completion has to lie in that span. The [proof](proof.md) rules out even a real signed sum of functions of these observations which equals one and is supported term by term where the relevant span has a valid member. Orthogonal projection removes the part already accounted for by the other spans. The remaining Fourier coefficients can have **different** intersections of observation spans. [Equation (4)](proof.md#a-common-family-of-tests-for-all-intersections) uses the same projection tests for all those intersections. A test of dimension $j$ requires $j$ simultaneously valid tags with independent projected images. This pays for counting the maps at that dimension.

The [stronger statement](proof.md#a-reporting-transcript-with-no-valid-tag-in-its-span) charges only the actual rank of the lifted observations and the row union on reporting paths. If these are bounded by $k$ and $s$ with $`1\le k+s\le t/64`$, some reporting transcript has no valid span member on **any** completion. For each other suggested answer, some completion invalidates it. This covers both kinds of reporting endpoints without requiring that both kinds fail.

## Information and certificate costs

There are $`N=tm`$ input bits with $`m=2+6(t-1)`$ per row, including the two-bit target. For $L$ labels, storing the fixed tags costs $`3tL`$ bits. Label identities fit in $`\lceil\log_2 L\rceil`$ bits. Any other tables and decision trees are arbitrary, finite and fixed before the input. No randomness, error, sign advice, extension variables or dynamic proof inferences are used.

| Item | Address or output in bits | Reply in bits |
|---|---|---|
| Initial residual in each call | Own fixed tag | $`2t`$ |
| Extra residual | $`3t`$ | $`2t`$ |
| Block row | $`\lceil\log_2 t\rceil`$ | $`6(t-1)`$ |
| Pointer output, including null | $`\lceil\log_2(L+1)\rceil`$ | None |
| Decoded tag | $`3t`$ | None |

A step chooses its query kind or stops, encodable in two bits. The initial residual and block row recover the target at that row. Count every request, including repetitions. Each pointer has reply capacity $`2t(1+a)+(m-2)q`$ and the decoder has $`2t(1+\ell)+(m-2)r`$. Thus the sum of two pointer capacities and one decoder capacity is $`\Omega(t^2)`$ bits. This is a statement about worst-case budgets. Correlations can reduce entropy.

For a nonroot label the five calls separately receive up to $`2t(5+4a+\ell)+(m-2)(4q+r)`$ reply bits. In the joint expansion the three local calls have the same initial view. Reusing it for counting leaves gives

```math
J=2t(3+4a+\ell)+(m-2)(4q+r),\qquad M=(L-1)2^J .
```

Choices of addresses, query kinds, names and answers are deterministic functions of earlier replies and the fixed trees. Thus binary expansion of the replies has depth at most $J$. Any shorter path can be padded. Both polarities of observed bits are permitted. Each retained occurrence is a conjunction of observation literals with sign plus or minus one, supported on validity of its answer. The equality to one is pointwise on actual inputs. The number of distinct terms, largest absolute coefficient and sum of absolute coefficients after collection are each at most $M$. Signed coefficients fit in $`2+\lceil\log_2(M+1)\rceil`$ bits. Given explicit trees, a label, a sign and a padded reply string suffice to reconstruct each occurrence. Unrolling takes $M$ times polynomial overhead in the tree description, input and path lengths. Consistency of a fixed transcript is a binary linear condition.

Degree at most $J$ refers to observation literals. A residual bit can involve $`1+3(t-1)`$ raw bits. No raw degree preservation is presumed. The real projections and uniform distribution are used to prove impossibility, with no cost or information granted to the calls.

## Verification and scope

Run from the repository root with `MATHLIB` set to a built Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` and sibling dependency builds.

```sh
m=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-mobile
python3 -B "$m/check.py"
bash "$m/verify.sh"
node graph/github_math.cjs "$m"/*.md
node --test graph/test_markdown_math.cjs
```

The [replay](verify.sh) rebuilt all 18 modules from scratch with Lean 4.19.0, `--trust=0` and warnings as errors. Printed axioms were confined to `propext`, `Classical.choice` and `Quot.sound`. The [finite controls](controls.md#exact-checks) use separate exact arithmetic.

| Lean files | Checked step |
|---|---|
| [Uniform](Uniform.lean), [RankTest](RankTest.lean) | Uniform restrictions, invertibility, invariant tests, bound and mask identity |
| [Fibers](Fibers.lean), [Overlap](Overlap.lean), [Spectrum](Spectrum.lean), [Threshold](Threshold.lean) | Conditional averaging, charging maps across intersections, contraction at 64 times the budget |
| [Puncture](Puncture.lean), [Independent](Independent.lean), [Tuples](Tuples.lean), [Rare](Rare.lean) | Lost sites, translations preserving observations, and the conditional count |
| [Walsh](Walsh.lean), [Spaces](Spaces.lean), [Certificate](Certificate.lean) | Walsh isometry, support and overlap, `Mobile.no_identity` for arbitrary finite sums of layers |
| [Logs](Logs.lean), [Mutual](Mutual.lean) | Forced answers, signed replay, mutual edge balance and separate calls |
| [Model](Model.lean), [Adaptive](Adaptive.lean), [Defect](Defect.lean) | `Mobile.mobile_bound` for three-bit words, the adaptive tree instance and `Mobile.invalid_span` |

Lean uses an arbitrary binary linear map to a pair at each row. The puncture zeros the diagonal argument. To embed the original input model, read the target from the leading column and the off-diagonal blocks from the other sites, ignoring the padded diagonal. Every original graph works on these padded inputs by discarding the surplus row information. Paid vector observations can use the lift with leading bit one. Every genuine tag answer has that same leading bit. The root premise is imbalance minus one, implied by the prescribed source. In-degree and out-degree are each at most one by mutual agreement, so nonzero imbalance away from the root means exactly an endpoint required to decode. This interpretation, the bit ledger, literature comparisons and the family of adverse examples are hand arguments. Independent review is open.

## Published comparisons and next decision

[Göös et al., v3, 22 July 2024, §3.2](https://arxiv.org/pdf/2205.02168v3#page=12) ([journal](https://doi.org/10.1145/3663758)) keep exactly mutual edges and omit a predecessor for label one. End-of-Line admits that label if it fails to be a proper source and otherwise accepts other proper sources as well as proper sinks. Here the distinguished source is guaranteed, null proposals are explicit and every other reporting endpoint must decode on the very same input. [Their §6.1, Lemma 4](https://arxiv.org/pdf/2205.02168v3#page=22) also evaluates four pointers of depth $d$ and on nonzero balance a solution tree, at most $`5d`$ bit queries. Their CNF search conversion yields unary Nullstellensatz degree $`O(d)`$ and size $`L2^{O(d)}`$. We use the signed balance step. Their access to individual input bits does not identify our block and residual costs with that degree.

[Sun, Woodruff, Yang and Zhang, v2, 7 November 2019, §1](https://arxiv.org/pdf/1906.05736v2#page=2) ([journal](https://doi.org/10.1145/3470566)) allow adaptive matrix-vector products. In a call with initial tag $w$, $`R(z)=R(w)+B(z+w)`$ and $`Bu=R(w+u)+R(w)`$. Thus each extra residual is equivalent within the call to one right product. A block row gives two selected left coordinate products, with the omitted block already known. Arbitrary left products and other calls' observations are unavailable.

[Evra, Kindler and Lifshitz, v2, 19 December 2024, Lemma 2.13](https://arxiv.org/pdf/2404.00641v2#page=9) give the character restriction formula for spaces of linear maps, crediting [Ellis, Kindler and Lifshitz, v1, Lemma 25](https://arxiv.org/pdf/2209.04243v1#page=19). The revised [v2 of 22 January 2026, Lemma 3.6](https://arxiv.org/pdf/2209.04243v2#page=19) gives the same statement. The character acquires a phase and its index restricts on one side and passes to a quotient on the other. Our proof establishes its own character and averaging facts and handles row-dependent punctures and the varying intersections of valid-tag sets. None of these external comparisons is a proof premise.

The 26 December 2026 UTC search included shared program and local records, public and Lean indexes, available semantic matches and primary papers on directed total search, matrix-vector queries, Fourier restrictions and signed identities. Citation and reference lookups covered arXiv 2205.02168, 1906.05736, 2404.00641 and 2209.04243, the first two journal identifiers and conference records 10.1145/3564246.3585116, 10.1109/FOCS54457.2022.00111, 10.4230/LIPIcs.ITCS.2023.30 and 10.4230/LIPIcs.ICALP.2019.94. Coverage included S2AG CS of 10 November 2026, Crossref to arXiv of July 2026 and arXiv metadata through 25 December. Some semantic vectors were stale. The ICALP lookup had no match, some reference lists were empty and the third preprint had no resolved S2AG identifier. **Priority remains open.**

**Decision for the parity obligation.** Sublinear combined access cannot suffice in this model. The [existing comparison](../ge-parity-decoding/proof.md#existence-comparison-with-separate-budgets) at `4f31bc47216ac094fa61529db4e689c61ef7fbdd` gives sufficiency when $`2q+r\ge t`$ by ignoring extra observations, with arbitrary nonuniform tables. For a distinct next test, take $`a+\ell=o(t)`$ with $a$ growing. Does the [earlier leading row bound](../ge-parity-joint/proof.md) $`3q+r\ge t-o(t)`$ survive? The present estimate loses a constant fraction even for small ranks, since the two witnessing row sets and the puncture losses are counted together. A useful test would have to save this cost or exhibit a new barrier. No unrestricted simulation, class separation or optimal constant follows.
