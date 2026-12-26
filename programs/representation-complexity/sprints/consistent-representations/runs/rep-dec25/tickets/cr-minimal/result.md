# Which interactions rule out a shortest violation?

**VALUE · cr-minimal · 26 December 2026 UTC · [transfer](../../../../../../OBLIGATIONS.md) · candidate.** Strict positivity on all nonempty marginal subsets excludes two classes of cross interactions with unrestricted strengths. This answers the alternative exclusion question. **Unrestricted equality is open.** I have neither a positive full score nor a proof that a compatible order for the full two-draw charges must exist.

## Decision

Take independent blocks with a fresh fair bit in each. Conditional on it the four visible bits have independent Bernoulli parameters $`(1/3,1/5,1/3,1/5)`$ or their complements. A single label selects a quadratic Gibbs law on all $4r$ visible signs, with fields, pair interactions and limits. The label is paid once before sampling the word. There is no other hidden sign, shared seed or access to the source's hidden bits.

For any fixed whole-word TV tolerance in $`(0,1)`$, in particular $`1/8`$, the minimum list size $`M_r`$ satisfies

```math
\lim_{r\to\infty}\frac{\log_2 M_r}{r}=C,\qquad
.0309486942\lt C\lt.0309486945
```

when the allowed components are from either or both of the following classes. Choices can vary across entries. Products are available for the upper bound.

| Condition on one component | Remaining freedom |
|---|---|
| Every block has a sign with at most one outside neighbor. | The other three signs can connect densely across blocks. |
| One sign per block is selected. Its outside neighbors are selected signs in the adjacent groups of a five-cycle. | Each group can be arbitrarily large or empty. Every bipartite graph and every cycle of length at least four fits. All other triples can interact freely with each other. |

Both allow arbitrary internal pairs. The label costs $`\lceil\log_2 M_r\rceil`$ bits at fixed length. Real parameters, precision, computation and private sampling are free. A dense component uses $`O(r^2)`$ real parameters. The upper construction needs $r$ ternary choices per entry and three shared tables. Graph inspection, order selection and the interval computation cost no message bits. No learning or efficient simulation claim follows.

## How the proof uses minimality

For one law $Q$ use the [one-block potential](../cr-rate/single.md) at `44cfc2b0fe188912fd4759b6561f4be0f43aead3`. In nats put $`V(X_i)=w_{Y_i}-\ln2`$, where $`Y_i`$ consists of the other signs relative to the first, and

```math
f(S)=H_Q(X_S)+\sum_{i\in S}\mathbb E_Q V(X_i).
```

For a shortest violation every nonempty $S$ satisfies $`f(S)\ge f([r])\gt0`$. To prove this, pin $`X_S`$ in $Q$. The **conditional** complement is a shorter quadratic, so has nonpositive score on every supported pin. The remainder in the chain rule is the **marginal** score $`f(S)`$. The proof below exhibits a subset with $`f(S)\le0`$ in the original law.

1. [One order and one pin per block](sweep.md) · `1cd30923d23c9cb4fac16cffd931ad36fb9efd5e`. After pinning a chosen sign in each block, a later connected component that misses one current sign adds at most a pair term to that triple's log marginal. We characterize the supports admitting this step throughout an order and construct the order with two sparse signs per block. One actual two-block law has positive scores on all nonempty proper subsets but fails the pointwise first step on a pin event of mass above $`.229`$ for **each** fixed order and pair of pin coordinates. Its total score is below $`-1.07`$ nats.
2. [Half the deficit](port.md) · `3c364aa04530465da6bbffe742c378e28f4efdb1`. For any distinguished sign $T$ with affine conditional log odds given the other three, the four-sign score is at most $`-(\ln2-H(T))/2`$. The joint log weight can have a cubic on the other three signs. This certified inequality pays for conditioning on a spin shared with another block.
3. [Composition on subsets](cycles.md) · `3c364aa04530465da6bbffe742c378e28f4efdb1`. Under the second graph condition, the sum of the selected signs' entropy deficits conditional on their neighboring groups is at most twice the joint deficit of the selected signs. Thus the halves in step two suffice. With one sparse sign per block, follow the unique outgoing neighbors. A directed cycle either exposes an ordinary subset or reduces to a reciprocal pair covered by the second condition. Dense interactions on the other triples are allowed even when **no** choice in step one works.

The proofs work for arbitrary pins of earlier whole blocks and normalized powers up to one. [The fixed-error argument](../cr-rate/dilution.md#from-a-universal-score-inequality-to-a-strong-converse) at `8ed1fa7b76c6fc0d67dc99149d545570f30f537c` therefore gives exponential loss of overlap below $C$ by a fixed gap. [Approximate graph conditions](cycles.md#price-for-approximate-graph-conditions) with uniform total allowance $`r\beta+o(r)`$ nats give a rate lower bound $`C-\beta/\ln2`$. The proof counts every component separately, so choosing a different grouping with hindsight for each one does not require a common order for the list.

## Contrary evidence and first gap

At 06:48:16 UTC on December 26 I recorded the prediction for one communicating spin at each endpoint. I had written [cr-rate](../cr-rate/result.md) at `e9d53bb62467ffa3ac6dfe97e66d7781abe9e3e9` and [cr-histories](../cr-histories/result.md) at `788aca6d9c4916a89e3aefbb0dcacc5d6c711b97`. Their incompatible prices came with negative total scores. I retired the separate history tests and used actual subset marginals here. The sharper conditions involving one sparse sign and a five-cycle arose during this investigation.

A [triangle of selected signs](cycles.md#triangle-control-on-a-single-quadratic-law) in a positive twelve-spin law exceeds twice the available joint deficit by more than $`.0067`$ nats. All block scores there are negative. Separately, an [actual marginal](port.md#a-stronger-payment-can-fail) refutes the two-thirds payment that would cover a triangle by direct summation. Neither example lowers the global rate. The [unrestricted bounds](../cr-rate/result.md) remain $`.0152145116`$ and $C$ bits per block for the lower and upper limits respectively.

A shortest violation must avoid **every** nonempty certified subset. A useful next structural decision is whether the actual loss in the entropy of the three remaining signs conditional on all selected signs pays the triangle excess in the same law. The proof drops this loss by subadditivity and by forgetting nonneighbor pins. Independently maximizing the local and graph errors would ignore that constraint. A universal exclusion or one positive score on the full physical spins would decide the rate by the [parent dichotomy](../cr-rate/dilution.md). This result does not settle a transfer to general circuits.

## Prior work and verification

[Asmussen and Edwards, Biometrika 70 (1983), Theorem 2.3](https://www.stat.cmu.edu/~brian/720/week04/asmussen-edwards.pdf#page=4) give the boundary criterion for collapsibility of hierarchical log-linear models. [Christofides and Markström, EJC 18 (2011), Theorem 6.2](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v18i1p192/pdf#page=14) use the two entropy covers for deterministic guessing on odd cycles. See also [Atkins, Rombach and Skerman v1, Theorem 3.4](https://arxiv.org/pdf/1602.03586v1#page=7) and the [published version](https://doi.org/10.37236/5964). Here the conditional entropies are retained, and the bound is used on a selected marginal of an interacting law. The affine log odds estimate for this particular potential is an additional calculation.

**Priority open.** Starting with the [prior screen](../../../../../../../../metrics/2026-12-23-literature.md) at `c662bba31cd8ee07de7cf95ef6b61984d015932c`, I searched the project, papers, mathlib and public primary sources for log-linear collapsibility, logistic conditionals, Gibbs entropy, cycle guessing and entropy tensorization. Academic coverage included S2AG CS v2 of November 10, July 2026 Crossref matches and arXiv snapshot 316 with updates through December 25. I checked citation links under `0711.4175`, `1602.03586` and the cycle article identifiers. The filtered graph lacks outgoing references for these seeds and failed to resolve the 1983 DOI and the journal identifier of the later odd-cycle paper. Some local vectors were stale. Citation, revision and correction coverage remains incomplete.

**Replay.** Run `python3 -B` on [single.py](../cr-rate/single.py), [graph.py](graph.py), [control.py](control.py) and [boundary.py](boundary.py). Follow the [integer certificate instructions](port.md#arithmetic-and-replay) for [table.py](table.py) and [port.cpp](port.cpp). An initial integer run and a replay with explicit range and undefined-behavior checks agreed on all $`57\,165\,368`$ visited boxes and both tails. [Sweep.lean](Sweep.lean) and [Cost.lean](Cost.lean) check five lemmas at trust zero with warnings as errors. Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` report `propext`, `Classical.choice` and `Quot.sound`. The analytic reductions, interval implementation and fixed-error implications await independent review. The investigation took about 44 minutes through the second publication, including source checks and local CPU verification.
