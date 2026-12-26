# Decision on transferring the signed ordering gain

LIFT · [lift](../../../../../../OBLIGATIONS.md) · candidate obstruction · 26 December 2026 UTC

**Decision.** For the assigned two half tilts, retain the receiving bound. The ordering dual cannot independently supply the label charge in the tested translations. The new result is an upper bound on the strength of a class of lower-bound certificates. The minimum list size still has the previously verified linear order.

## Results

Let $`b_n=2^{-n}\binom n{\lfloor n/2\rfloor}`$. All bounds use one prechosen list, arbitrary component weights, all real visible quadratic interactions across both blocks and whole-word TV at most $`1/100`$. Include component limits. There is no query, communication or sampling cost in this comparison.

| Translation or test | Result |
|---|---|
| [Linear map of probabilities](transfer.md#first-failed-implication) | At most one as a label certificate. The explicit five-vertex pullback has directional price $`992/9`$ for target $27$. |
| [Absolute price and subadditivity per word](transfer.md#obstruction-even-with-nonlinear-word-scores) | At most $`41/4`$ as a certificate for any such direction, regardless of source size. |
| [Product sign with full miss penalty](ceiling.md#the-product-parity-prediction) | Certifies $`K\ge23/(225 b_{2n})`$. The mixed central slice attains the price and prevents multiplying the two individual parity gains. |
| [All fixed one-sided subadditive word scores](ceiling.md#the-claim-is-about-certificates) | Their best uniform TV guarantee is $`7/(150 b_n^2)+O(\sqrt n)`$. The achieving leading term comes from the receiving proof. |
| [Positive part taken after the word sum](expansion.md) | Dropping separability gives an actual approximate identity with at most $`27K`$ terms. The price $`486 b_n^2`$ per label includes the full ordering mass. Its factor $27$ cancels. |

[The profile theorem (10)](profiles.md) gives the analogous leading optimum for arbitrary real cell probabilities on any fixed number of unequal growing blocks. A pair of cells can be tested by a single quadratic label with equal centered counts on the changed blocks. Subdividing intervals compares the two scores at different heights. Random deletions test the full TV budget. This upper argument only needs specific allowed labels. The matching lower certificate requires the uniform upper price for **all** components, which is exactly the substantive receiving input.

**Scope.** Optimizing a fixed score before taking worst-case TV error differs from choosing a score after observing the approximating law. The result leaves room for smaller-order improvements, adaptive tests, interactions between words or labels and further restrictions on realizable approximants. It supplies no asymptotically sharp coefficient for the actual minimum $K$.

## Prediction and receiving verdict

I recorded the prediction at 07:43:04 UTC after the claim and before opening the receiving derivation. Starting main was `ee30ee3b520b1e54ab72b234a6e374dee33a4244`. I knew the sprint table, general transfer prompt and coefficient inequality, shared titles and earlier signed dual work. This is an author-side test. The source pins were `ge-order` at `94ce9877b6949f6ea80780128499609032b110fd` and the ordering control at `0973310e48aeda02d2b3d6c5df159930118f523f`. The receiving pin was [representation-complexity, reuse](https://github.com/amcnamara/research-complexity/blob/f58f52fcf891c10e613f490d27153018a5a28f02/programs/representation-complexity/OBLIGATIONS.md) at `f58f52fcf891c10e613f490d27153018a5a28f02`.

I predicted the point-mass failure of a linear direction, a possible square-root bound from clipping and testing $`XY`$, and an obstruction from a joint count to a linear product rule. The first and third predictions held. The middle prediction required a correction because capping negative words spoils composition. After reading the calibration I separately checkpointed the proposed optimality obstruction, then strengthened it from concave to subadditive scores. The leading constant comparison was a subsequent deduction. [Attribution and coverage](sources.md) distinguish prior results and the search limitations.

**Receiving verdict on this transfer remains pending.** The receiving review confirms the earlier calibration. It predates this proposed transfer. No independent check of the new ceiling or acceptance by the receiver is claimed.

**Suggested next decision.** Close the fixed-direction route for improving the leading term. If testing a different route, compare the two orders of optimization in (4). In the reversed order the score may depend on the approximating law. A single nearby law that bounds every admissible score would extend the obstruction. A strict leading separation would instead identify a benefit to using the pattern of deficient words. The expectation over deletions in (8) alone does not give a simultaneous witness.

## Reproduction and checks

The first publication is `b4b874ff41482929523c8b34442b8af205fe69ee`. The calibration and Lean comparison are at `5359bfdaf0b5152d4ea40759ee2fce2731431cd5`. The profile extension and full expansion are at `48fb026d6c89db54a039bbd4974d201de6c1119c`.

Run the following from the repository root with the pinned Lean 4.19.0 toolchain, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and its dependencies built in the sibling math checkout.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-mixtures
for check in source.py slices.py controls.py
do
  python3 -B -W error "$d/$check" || exit 1
done
file="$PWD/$d/Comparison.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Source](source.py) reuses the hash-checked ordering definitions and column enumeration. It checked 47,385 refined occurrences including repeats across anchors, the two signed masses and the pullback arithmetic.
* [Slices](slices.py) checked all translating shifts on 766 single cells or pairs for its small instances, 199 calibration cases and 5,100 subdivision tests with nonconcave integer functions. [Controls](controls.py) checked the full five-vertex partition, 2,351 differing sets across 209 length profiles and 272 balanced profiles.
* [Lean](Comparison.lean) checked `absolute` for the upper side of (2), `uniformCover` for averaging given incidence, `calibrated` for the final inequalities from (7) through rounding in (5), and `compareHeights` for (12) with a distinct argument. Each printed only `propext`, `Classical.choice` and `Quot.sound`.
* The support constructions, incidence counts, TV witness, aggregation across cells, parity argument and reduction to the ordering identity are hand proofs with finite checks where indicated. Lean does not verify those steps or the receiving induction. No priority or full formalization claim is made.
