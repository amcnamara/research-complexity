# Handback for the dense marginal test

**Status for obligation `amc` — candidate.** The [proof](proof.md) removes the depth hypothesis for **prescribed shifts**. The circuit computes the complete nonnegative formal coefficient tensor. The same argument applies at ordinary depth seven. We keep the graph and DNF conventions of [the depth-six comparison](../bt-nested/direct.md). For all sufficiently large members and $`2^{-hn/12}\le\epsilon\le1`$ the proposed gate or wire bounds are

| Selectors into one shared pool | Input bits | Log-size lower bound |
|---|---|---|
| Redundant | $`K=\Theta(m^2)`$ | $`\Omega(m)`$ |
| Original binary addresses | $`K=\Theta(m^2)`$ | $`m\exp(-120\sqrt{\ln m})`$ |

The graph has $n$ vertices, $`m=\Theta(n)`$ edges, constant positive edge expansion at least $h$, bounded degree and edge connectivity at least three. In particular the first row gives $`2^{\Omega(\sqrt K)}`$ size at all $`2^{-c\sqrt K}\le\epsilon\le1`$ for small fixed $`c\gt0`$. The bound for the ordinary binary family uses the same shift scale. There is no universal lower bound here on the **minimum over shifts**. A short proof may choose a still smaller one. Unshifted coefficient computation and signed subtraction are cheap. Ordinary Boolean evaluation is constant one. No Boolean lower bound follows.

## What changes the comparison

1. [Equation (A)](charge.md#one-mixture-without-selector-dependence) bounds the price of the exact joint marginal of a dense mixture by the number of labels and the maximum-to-mean ratio. It assumes an independent uniform sample. [The examples](controls.md) compare revealing labels with averaging just the unused data. A distribution with nearly full support and no singleton bias can still have nontrivial pair charge.
2. [Equation (D)](dag.md#recursion-and-the-number-of-labels) uses the known balanced product method twice. The top products have data scopes of at most a small constant fraction of the pool. Recursing to much smaller pieces costs too much if one enumerates and pays for each product. The logarithm of that second count fits into the density budget. The complement is another small shared circuit, so the calculation requires no bound on operation layers.
3. [Equations (B) and (E)](charge.md#two-levels-of-products) combine the prices despite local selectors. Counting the labels of all disjoint factors at once controls the entire high-density tail. Relax the indicator to a test of retained labels alone before removing the others. A light repeat and its earlier hit have to stay free together. This gives an upper bound on the charge under one common sampling law, without a simultaneous rank bound.
4. The supervisor also proposed leaving small blocks intact, selecting normalized labels in large ones and paying a tail using their log maxima and label counts. That suggestion overlaps the split and mean-weighted tail here. The present proof takes one cutoff for the whole product. The first balanced decomposition replaces any exceptional list that would depend on the realized hits. No enumeration of a selector-dependent list and no separate product-root case remain.

**Proposed independent review.** Pin the [four files at a9d72b53e](https://github.com/amcnamara/research-complexity/tree/a9d72b53e57aee7d5900ce9d4f34eee2c1955c91/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-dense). First audit the data-only split with arbitrary fan-out and raw-only siblings, including the size of the complement at recursive calls. Then check which sigma-algebra determines the fine blocks, weighted labels and relaxed threshold in (E). An estimate after conditioning on the full density cutoff would require a different proof. A separate next question is whether a shift can be so small that these very DNFs have polynomial certificates at some unrestricted depth. This handback gives no answer below its window.

## Sources and priority

* [Pavel Hrubeš, Proposition 2.6 and Theorem 2.7](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=10) relate AMC to a monotone circuit at **some** positive shift. [Fedor Part, arXiv:2611.01055v1, 31 October 2026](https://arxiv.org/abs/2611.01055v1), external preprint, [sections 2.1–2.2](https://arxiv.org/pdf/2611.01055v1#page=10), distinguish fixing the shift from minimizing over it. [Section 5, question 2](https://arxiv.org/pdf/2611.01055v1#page=54) targets ordinary depth four at any specified shift. [Proposition 4.5](https://arxiv.org/pdf/2611.01055v1#page=52) uses one-hot planting and a flattening. The present result uses different selectors and an unflattened cut functional. No extension of that one-hot rank estimate is asserted.
* [Yoon-Jong Lee, v1.0.0, 30 November 2026](https://zenodo.org/records/24668142), external release, [proof of Theorem 1.1](https://zenodo.org/records/24668142/files/Main.pdf#page=6). We use the cylinder estimate before replacing the maximum of each unary product by the maximum of the target. The [source comparison](../bt-nested/evidence.md#attribution-and-comparisons) pins both PDF digests and the exact earlier graph and planting inputs. These are recent sources without a peer-review assumption. The needed cut argument is repeated in the proof.
* [Martens and Medabalimi, arXiv:1411.7717v3, Theorem 38](https://arxiv.org/pdf/1411.7717v3#page=27) give the balanced sum of products for decomposable complete sum-product networks. [De Colnet and Mengel, KR 2021, Theorem 2](https://proceedings.kr.org/2021/20/kr2021-0020-de-colnet-et-al.pdf#page=7) state the binary-size version. We give the path recurrence to account explicitly for reuse when balancing a chosen subset of the variables at two different scales. The general splitting principle is prior work.
* The singleton estimate is a standard level-one bias bound. Compare [Impagliazzo, Moore and Russell, Lemma 1](https://arxiv.org/pdf/1205.0263v2#page=1) for indicators. The maximum-density form and the pair survival estimate already occur in [the original depth-six proof at b98083d4d](https://github.com/amcnamara/research-complexity/blob/b98083d4da4ed6462c98f0450cbef97c09066139/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-nested/direct.md) with finite lemmas in [Bias.lean](../bt-nested/Bias.lean) and [Pairs.lean](../bt-nested/Pairs.lean). The [rank counterexample](../bt-nested/dense.md) has small charge and is compatible with this proof. No independent verdict on the earlier proof is used.

Priority is open. On 27 December 2026 UTC, searches of the program shard and historical records covered balanced products, monotone circuits, decomposable rectangles and depth-independent AMC. Local historical vectors were stale. The academic index used S2AG CS v2 of 10 November 2026, arXiv metadata through 25 December and partial Crossref coverage. Title probes used monotone arithmetic circuit lower bounds, algebraic monotone calculus, balanced decomposable circuits and DNNF rectangle covers. The citation graph returned no citing records for Part and did not resolve the Lee version DOI. The [earlier search](../bt-nested/evidence.md#attribution-and-comparisons) records the separate OpenAlex link from Part to Lee. Web checks of recent AMC and fixed-shift results and the balanced-decomposition literature found the comparisons above. These sources have incomplete coverage of very recent work and differently named formulations.

## Reproduction

Run from the repository root. The Lean files use the repository's Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-dense
python3 -B "$d/dag.py"
python3 -B "$d/mixtures.py"
for name in Flow Labels; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true "../$d/$name.lean")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [dag.py](dag.py) reconstructs all 256 coefficient words for a sum root and 512 for a product root, the latter with a selector-only sibling. A common stop has $`3\cdot2^{100}`$ paths. Both cases give two coarse products and exercise complementary circuits in the second cut.
* [mixtures.py](mixtures.py) checks every marginal in the toy cases described in [the controls](controls.md). In particular an unread address has mass $`31/118`$ at zero under the original cutoff and $`1/4`$ after relaxing it. This is an exact conditioning control, not a numerical check at asymptotic widths.
* [Flow.lean](Flow.lean) proves `cut_identity` from the forward values and reverse propagation equations, `step_bound` from a chord bound, an address cap, a bias budget and a bound on the size of previously hit blocks, and `iterate` for a multiplicative moment with history-dependent prices.
* [Labels.lean](Labels.lean) proves `label_tail` from the individual mean-times-peak bounds, `retain_indicator` from the joint survival first moment and monotone cutoff, and `forget_labels` allowing arbitrary discarded-label laws given retained labels and unread bits. All six declarations report only `propext`, `Classical.choice` and `Quot.sound` at zero trust. Their interpretation in the circuit experiment, the construction and size of the DAGs, the complete conditional probability argument and the theorem are not end-to-end formalized.
