# Full-spark block decision and verification

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · 1 January 2027. Author proof, independent review pending.

**No number of full-spark summands in the invisible space allows the proposed escape.** The statement concerns any addition admitting a representation of that form within budget. The blocks split the actual coordinate set of one lift. They do not represent separate bodies with separate factor counts. Use the [original table](../../../../TRANSFER.md#1-the-actual-table) for all laws, ties and losses.

| Hypothesis on one presentation | Independent score forced on $`m=\lfloor n/12\rfloor`$ bits |
|---|---|
| $`a=O(D\log D)`$, any direct sum of full-spark spaces | $`\exp(\Omega(n^{1/64}))`$ by [retiring two banks](blocks.md) |
| Same cost, [condition (13)](chain.md#1-intrinsic-criterion) on shared ranks and projection defects | $`\exp(\Omega(n^{1/128}))`$ by [reusing one bank](reuse.md) and [summing over the sequence](chain.md#3-what-can-be-paid-more-than-once) |
| $`a=O(n^{8/3-\epsilon})`$, $`0\lt\epsilon\lt2/3`$, exact products | $`\exp(\Omega(n^{\epsilon/64}))`$ by [the first proof](blocks.md#5-paying-for-all-the-stages) |

In particular (13) permits simultaneous deviation of the actual space from a product and failure of full spark within the model blocks. A sufficient bound on the sum of the two-sided subspace distance and **maximum** individual defect is $`o(n^2/(\log n\,(\log\log n)^2))`$. The cut formulation also allows separate couplings with no one close product specified.

All scores eventually exceed $`n^{2+\delta}`$ for every fixed $`\delta\gt0`$. The choices of signs, probes and true laws occur after the body is fixed. There is no communication or randomness in the two input maps once chosen. [The support test](../../../../TRANSFER.md#6-coordinated-recovery) restricts rectangles of one joint factorization and intersects across the tests. No addition of prices from different laws is required. The product of the selected entries is positive on disjoint inputs and a singleton hit kills its own group. There is no restriction on how other tests respond to that hit.

## What changed

[The single-block argument](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense/projection.md) at `0759c7afbe6553784e358db8c451cd68027496e2` and [the certificate split](../tp-tuple-budget/cut.md) at `872fa6bb14539ee15163ba7e15a0af83d62b8591` leave an adverse example at the level of ranks. Take two copies of a two-row matrix with columns $`(-1)^j(1,j)^\top`$, $`0\le j\le3`$, on disjoint coordinates. In either copy a positive relation with entries $`1,2,1`$ on the first three columns gives active nullity one while the other copy retains both dimensions. Alternating copies defeats a one-step inference. This is a rank example only. It does not assert feasibility of a cheap counterdesign for the whole table.

Here each new law must force use of a **previously unspent** large block, or in the robust version pay interaction rank on new indices. The earlier prices remain tight in the actual word probes. Random signs on the whole available pool control the preselected spaces while only the requested mask groups consume fresh labels. The [intersection estimate](partition.md) itself comes from the earlier signed cuts. The passage to support uses [the tied rank lemma](../tp-tuple-budget/dual.md#2-the-tied-word-argument) and [its selection proof](../tp-tuple-budget/selection.md). There is no numerical small-width premise. These earlier author arguments are dependencies.

An escaping unrestricted design at counting cost must violate (13) for every permitted partition and must supply the successive rank charges (17). General real equations need not give small parent cut ranks or small projection defects. This is the first missing implication for a stronger lower bound on the minimum $B$. The full price $V$ remains a separate objective. The result does not exclude general lifts of counting cost or change the unrestricted lower order for either minimum.

## Exact checks

[The fixture](blocks.py) uses integer elimination over the rationals and explicit sign and hit checks.

* The two-block adverse example leaves dimensions three then one in a space with one extra undivided dimension. With ten positions, the fixture tests all $`3^{10}=59{,}049`$ pairs of old and fresh supports on each of five matrices. Cases include proportional columns, one added equation joining the blocks, one extra direction and two-sided changes. Among pairs not crossing a threshold, the maximum rank of local restrictions on the remaining invisible space was respectively $`0,1,0,1,1`$ for the exact, proportional, extra equation, extra direction and combined cases. An early subset loop that only cleared one bit at each step was corrected. The rerun checks its enumeration count and the expected nonzero defect explicitly.
* Across two through sixteen right group numbers, all choices of target index, both earlier positions or absence, every earlier group and both switch values gave 564,664 valid old hits. Replacing the digit label with the common marker gave 36,720 three-hit failures. Omitting it gave 39,980 zero-hit failures. Four successive layouts on shared right labels gave 9,216 prior and 6,144 current contacts for the active difference probes. These local masks have size twelve. Common all-zero padding and word pins outside the masks do not affect the checks.
* On a six-column real configuration the 4,096 three-step histories crossed with 729 nested part-parent pairs passed 2,985,984 tests of (15)–(16) and the cumulative bound. Of these, 15,816 reached a positive upper bound, 9,576 had positive contributions both retained and omitted, and 486 would exceed the stated bound upon counting the exceptional stage too.
* The sprint controls passed including 504 mixtures and 87,360 entries. The earlier direction tests reproduced 24 fixtures, 1,032 batches, 2,616 changes and 95,488 contacts. The earlier span tests gave quotient sizes $`8,16,31`$ and checked 1,024 positive payments.

## Formal coverage and replay

[Blocks.lean](Blocks.lean) checks the residual payment identity, exhaustion in an exact block given extension and detection, the defective rank calculation by rank-nullity, the distinct-transition count, existence of the distinguishing digits, both telescoping inequalities given the local estimates, and uniqueness of the omitted stage. The cumulative bound uses the potential $`u_t+\rho(J)-z_t`$ before the crossing and $`2e(J)+\lambda(J)+f_t`$ afterwards. The eight dependency reports on Lean 4.19.0 with trust zero and warnings as errors use only `propext`, `Classical.choice` and `Quot.sound`. The twelve earlier reports from the two replayed files obeyed the same ceiling. Selection, mask layouts, genericity, the probabilistic estimate, passage from the lift to ranks and the asymptotic argument are hand proofs.

```sh
S=programs/geometric-complexity/sprints
P="$S/objective-mixtures/runs/mixtures-jan01/tickets/om-dense"
Q="$S/tensor-prices/runs/tensor-prices-jan01/tickets/tp-tuple-budget"
T="$S/tensor-prices/runs/tensor-prices-jan01/tickets/tp-tuple-blocks"
python3 -B "$S/tensor-prices/controls.py"
python3 -B "$P/directions.py"
python3 -B "$Q/spans.py"
python3 -B "$T/blocks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in "$P/Dense.lean" "$Q/Exact.lean" "$T/Blocks.lean"; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f" || exit 1
  done
)
node graph/github_math.cjs "$T/"*.md
node --test graph/test_markdown_math.cjs
```

## Comparisons and search limits

For the terminology and small example see [Alexeev, Cahill and Mixon, v2, Lemma 2, page 5](https://arxiv.org/pdf/1110.3548v2#page=5). Two distinct evaluation points give independent columns by subtraction, unchanged under sign flips. The digit marker property is the elementary case of a family in which one member has a point outside the union of two others, as in [Hajiabolhassan and Moazami, v2, page 1](https://arxiv.org/pdf/1008.3691v2#page=1). The construction here uses one distinguishing digit per other number. Neither external reference is needed for a mathematical step.

I compared the program and cumulative indexes and the primary arguments on hidden cuts, full-spark projection, successive active supports and rank across a certificate. The local history index reported a stale snapshot. The academic search used the partial S2AG CS v2 graph of 10 November 2026 with citing years from 2020, arXiv 316 through 29 December, Crossref–arXiv July 2026 and selected updates. Checking both arXiv IDs and arXiv DOIs returned 40 S2AG citations for the frame paper and none for the set-system paper, no S2AG references for either and one Crossref citation for each. These searches do not establish priority.
