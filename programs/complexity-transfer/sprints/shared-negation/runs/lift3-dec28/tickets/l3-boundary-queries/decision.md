# What survives conversion to one bit

**REDESIGN · compare · candidate.** The [reviewed pair](../l3-review-projections/review.md) leaves both signs at $(F_-,F_+)=(0,1)$. On that remaining promise a single output forces **linear information across every balanced physical cut** on a specified set of raw ports. There is also one distribution of remaining positives that challenges the two positive comparisons of a transcript even when the two circuits are separately redesigned. The unbounded NOT gains below apply to restricted conversion classes. The unrestricted comparison stays open.

## Decision and scale

Use $P=16v$, $\ell=\log_2 P$, $L=\log_2\ell$ and $K=2^k$. Keep the [brief](../../../../SPRINT.md) and Lift2 references at `c060812c806717c8acbca153a2de1d39121b3dfc` with the [updated targets](../../../../SPRINT.md#remaining-work-in-lift3-dec28) at `4a9e1c986fc8867fb1ffb30b66a26de69ce10d5c`. Fix the labelled ordered split host including matching and first-core singleton charge. Require zero error on both full closures. The lower experiment uses their restrictions to the remaining promise. Inputs are raw tuple ports only. Charge physical binary AND and OR gates and unary NOTs once including complements and shared producers. The [main proof](residual.md#promise-and-budget) gives the exact local predicates and retained hypotheses.

1. [One circuit](residual.md) has a square with $d=\Theta(P)$ independent binary choices. All regional predicates and the weight selector are fixed. The forward and return records together carry $d$ bits on the matches. With $f$ forward sources the actual return record has min-entropy at least $d-f$. This survives deletion of all auxiliary outputs. The [physical graph](conversion.md#physical-width-even-with-all-nots-removed) has linear treewidth even after removing the NOTs when $k=O(\ell)$.
2. [Two independent partitions](game.md) can be challenged by one law. For any pair agreeing on remaining negatives, each joint crossing record accounts for at most $2^{-\Omega(P)}$ mass of hits on that law. Each member may use its own cut. The bound tolerates ignoring the answers of polynomial banks of monotone filters accepting all remaining positives or rejecting all remaining negatives. Their other internal uses remain charged. The common failure and success laws for these filters use induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree. The cut argument without the filters uses the host and packing geometry alone.
3. For **any** signed decision at $k=O(\ell)$, the two positive comparisons per transcript have at least one pair hitting mass $1/K$ or more. One member of that pair requires linear crossing entropy on hits at every balanced cut in every implementation. In particular even after reoptimizing both comparisons there is no cover by $K$ pairs whose members all admit the cheap descriptions below. This counts no producer twice across separate cuts.
4. [Overlapping boundary queries](controls.md) alone do not force the desired sign count. With a common match word and no pure NOT at the binary query rows, the [sharp chain bound](chain.md) is $2d$ ordered patterns without a paid fall. One shared NOT realizes this length on a fixed failed square. It also works for a blank that leaves each zero tuple enabled and keeps the test inside the remaining promise. [Growing connected regions](boundary.md) permit comparable matched and identical blank records with no fall. Two supplied selector controls force respectively zero and one distinct fall per stage despite overlaps. The redesign overheads are additive and require room at the literal cap.

The [counter calculation](conversion.md#scaling-at-one-exponent) allows arbitrary local computation, reuse, actual two-way feedback and $o(P)$ further bits and adaptive raw probes. Suppose each member of every pair has some balanced cut described by $O(K)$ nonnegative integers with the indicated total mass. Then the bounds below hold at $P^8$ and every fixed polynomial degree, on all sufficiently large orders including every subsequence.

| Restriction on total mass per description | Necessary NOT count | Improvement over the lower comparison |
|---|---|---|
| $O(P)$ | $k\ge\ell-O(1)$ | $L-O(1)$ |
| $P\ell^{O(1)}$ | $k\ge\ell-\log_2 L-O(1)$ | $L-\log_2 L-O(1)$ |

Thus both $\ell-L/2+O(1)$ and $\ell-L+O(1)$ fail in these classes. At the former saving and that number of counters their total allowance must reach at least $`P\,2^{\Omega(\sqrt\ell)}`$ or some other premise must fail. The bounds refer to the information model of the actual cut. They do not count unary copies of an integer as physical gates.

**First missing premise.** Neither a small number of NOTs nor a small number of final answers forces both comparisons to admit such a cut. A raw linear record already escapes. The [fixed-square decision](conversion.md#try-the-cheapest-decisions-first) costs $4d-1$ positive gates once the failed exterior is known. The [reviewed full decision](../l3-review-windows/review.md) costs $O(P^6)$ and at most $\lceil\ell\rceil-17$ NOTs for all large orders. It is itself a countercheck to any assertion that *all* polynomial positive comparisons have small crossing records. No full upper improvement, degree-specific unrestricted lower gain or unbounded subsequence gain is established.

**Next decision.** Test how much information in a high-mass pair can come from a common positive subcircuit whose outputs are already determined by the raw labels. Require an obstruction that survives retaining this entire subcircuit and paying once for the distinct additional producers depending on the proposed NOT digits. First challenge it with the [binary register escape](conversion.md#the-missing-step-and-an-escape-at-the-half-saving), which transmits a linear label at exactly the predicted large count range. This is a proposed test only.

## Prior work and scope

The [actual return comparison](../l3-redesign/feedback.md), [mixed gates](../l3-mixed-cuts/triple.md) and [matched and blanked test](../l3-scalar-decoder/erasure.md) at `015a464f8935aa45d34778848a2e6b083213a95c` are the starting point. Equality in the old test continues to force an ordered rise for clean changed queries. Comparability permits an increase between two negatives, which [the interval calculation](cuts.md#counting-only-the-forced-transitions) cannot charge. The monotone preprocessing of affine lists in [Lift2](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/affine.md) is related to [the full-fiber test](boundary.md#full-closure-proof), where an enabled full fiber makes untouched incident tables constant.

Use `742a003ff80d4894f57b6ccc0c96526086a40e6a` for [the direct pieces](../l3-product/product.md), [the review of both regional tests](../l3-review-projections/review.md), [the residual reduction](../../reports/2026-12-29-000129-remaining.md), [the path control](../l3-residual-cost/paths.md) and [the shared stem](../../reports/2026-12-29-003129-core.md). The new junction lets one hard piece bypass **all** comparisons, while a second hard piece is required together with the comparisons on the other branch. The [two-use obstruction](../l3-two-uses/record.md) concerns cuts in sufficient evidence after unfolding. Here each partition cuts the physical DAG. The [two-test law](../../reports/2026-12-29-013129-game.md) at `4a9e1c986fc8867fb1ffb30b66a26de69ce10d5c` gives the hit test, fixed-word necessity and the comparison goal. Our distribution controls its value only under the cut hypotheses.

[Hromkovič et al., 1992, Definition 2.1 and Theorem 2.4](https://istina.msu.ru/media/publications/articles/e0f/617/3238652/LowerBoundsOnTheAreaComplexity.pdf#page=3) use input subsets and partition communication for layout area. [Bova et al., IJCAI 2016, Theorem 6](https://ijcai.org/proceedings/2016/147) use balanced rectangle covers for DNNFs. [Amarilli, Monet and Senellart, v1, Theorem 3.3](https://arxiv.org/pdf/1709.06188v1#page=5) compile a tree decomposition into a structured deterministic representation. The present calculation uses a direct crossing-value argument, two independent partitions, one common physical cross and a promise-specific choice of distributions. It assumes no layout, decomposition or bounded fan-out. The [chain and path proof](cuts.md) identifies the classical Lubell and integral flow inputs separately.

I searched the program and historical records, semantic index and offline citation graph for mixed interfaces, balanced communication, treewidth, negation complexity and the counting and flow arguments. I inspected primary statements and sampled citations and references for `10.1016/0304-3975(92)90079-U`, `1709.06188`, `10.4230/LIPIcs.ICDT.2018.6` and the IJCAI title. The joint coverage is partial. The local history index reported staleness. S2AG CS v2 is dated November 10, 2026, with citing years from 2020, Crossref matches from July 2026 and arXiv metadata through December 25. Some reference lists were empty, and neither classical counting nor flow citation searches supplied a complete local lineage. No priority claim, independent verification or premise from Logic3 is used.

## Replay

From the root with Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` run

```sh
set -eo pipefail
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-boundary-queries
for f in boundary cuts residual game chain controls; do python3 -B "$d/$f.py"; done
pin=015a464f8935aa45d34778848a2e6b083213a95c
for f in selector cross; do git show "$pin:$(dirname "$d")/l3-scalar-decoder/$f.py" | python3 -B -; done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
t="$PWD/$d"
for f in Promote Splice Chain Residual Game; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$t" "$t/$f.lean")
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

All six Python checks and both pinned controls passed. Finite coverage is stated with each proof. Lean verified 21 local declarations including the comparison, counting, splicing and agreement implications, with axiom union `propext`, `Classical.choice` and `Quot.sound`. The geometry, full physical circuits, probability estimates, asymptotic bounds and transfer of the lower premises are hand arguments. The computations do not certify the full theorem.
