# Evidence, scope and prior work

The [decision](proof.md) concerns one output and the charged gate model. The new price calculations and comparisons are hand proofs, pending independent review. No solution of the unrestricted elimination question or claim of priority is intended.

## Reproduction

Run from the checkout root with Python 3.10 or later and the pinned Lean toolchain.

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-distance
python3 -B "$d/check.py"
python3 -B "$d/fixed.py"
for name in Transfer Section
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$name.lean")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

Both Python runs passed. [Finite checks](check.py) use increasing truth tables from the two half tables ordered pointwise.

* For each cutoff through five bits, compare (3) of [the price calculation](price.md#thresholds-on-the-entire-cube) with direct minimization over **all** increasing representatives. This visits 38,652 representatives counting repetitions across cutoffs. Boundary counts use one-bit edges. Longest disagreement chains use the immediate predecessors, valid by convexity along chains. The independent covering computation tries block subfamilies in increasing cardinality. At 60 bits and cutoff 30 the rounded random-cover bound at height six gives 98,478,101,752,465,604, below the unchanged 114,449,595,062,769,121.
* Check 15,556 padding fibers and 672 fixed sections for forced values and projections. On three bits check 46,372 mixed factorizations with compatible branches and 45,760 height repairs with both orientations of the final masks. Check the essential extension on 202,496 words in 1,582 cases, including the restricting assignment and all one-bit increases.
* Directly check 30 binary guards and duals and two equal-count fillers. Apply the disjoint composition rules to 312 matched parameter choices and 21 inverse-volume examples. These last tests use integer arithmetic on counts and lengths, including prices at the limits of the chosen ranges.

[Fixed-degree checks](fixed.py) test ten filler truth tables and 7,935 length and boundary calculations with radix powers and their immediate neighbors. The first sweep on thresholds of at most 32 variables exercised only a tie and the shorter hard side. An added OR on twice the radix plus one variable exercises the reverse order. Directly minimizing the additive cost over residual covers gives 197 comparisons to the product price through four bits. The tests include 2,018 forced core projections from the two orientations through nine core bits. These finite tests do not verify an asymptotic hardness assumption.

## Formal coverage

Both files import only `Std` in Lean 4.19.0. The commands above passed. The rows give the full `#print axioms` reports grouped by dependency.

| File | Result | Axioms |
|---|---|---|
| [Transfer](Transfer.lean) | `eliminate` | `propext`, `Classical.choice`, `Quot.sound` |
| Transfer | `absorb` | None |
| Transfer | `restrictCore`, `increasing` | `propext` |
| [Section](Section.lean) | `forced` | None |
| Section | `liftMin`, `liftMax` | `propext`, `Quot.sound` |

The first file checks the mixed identity given term and clause descriptions, monotonicity of the second factor and total monotonicity of the output. It also checks the extension identity, monotonicity and recovery at the indicated selector values. The second file takes the chains and height bound as hypotheses, forces agreement and proves that witnesses project to the right core words. The equivalence of the undirected chain bound with the maximum of the two directed heights uses increasing guards. The existence of the chains, extremal counting, entropy estimates, cost bounds, arithmetic of the matching construction, essentiality, probabilistic arguments and lower-bound transfers remain hand arguments.

## What was already available

* The [BAND transfer](../neg-band-guard/height.md) and [SHARE restrictions](../neg-share-eliminate/masks.md), pinned in [price.md](price.md), already give the sufficient direction. [BAND's full-cube answer](../neg-band-distance/transfer.md) at `ab05faa20400f8c36cb2f7fc9d5e143bbebd20bb` improves the certificate charge to an additive one and explains why the guard must be counted. [The face comparison](../../reports/2026-12-26-073558-face-price.md) at `749202db790f1740daa549284699c6136f56f90b` already implies nonnecessity, even for fractional face prices. Its two directions of masks are a special case of [the control](matched.md#the-mixed-control). In that application the separate copy of $A$ can be omitted when $`A\le B`$ and $A$ is increasing.
* [Gordon, Kuperberg and Patashnik, §1](https://arxiv.org/pdf/math/9502238#page=2) give the classical covering-design setting and volume lower bound. Only direct finite counting and the displayed random-cover argument are needed. The exact reduction of the disagreement price to two such covering numbers and its central rate concern the present objective.
* [Kardeş v1, Lemma 5.1, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) gives a width-dependent clipped interval simulation. [Fathi v1, Lemma 29 and Theorem 30, pp. 21–22](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21) uses this operation and follows the more expensive child in an interval bisection. The Fathi PDF retrieved for this comparison matched the SHA-256 in the [source ledger](../../../../../../../../metrics/2026-12-25-circuits/documents.tsv) at `9f5c64745ac45eeb9dc2031bb00307cb5daa2ed9`. The [fixed-depth estimate](../../reports/2026-12-26-070558-linear-tape.md#stop-the-split-at-a-constant-depth) at `394af06e7b32732bdc504957785569f8553e7453` supplies the exponential margin used here. [SHARE's application](../neg-share-joint/branches.md#sharp-order-for-free-complements-under-the-sparse-premise) at `9aca932d07d911ef0e50e64ac5fd89ab5a717de2` concerns the number of complemented random inputs.
* The [earlier pair separation](../neg-sign-pairs/saving.md) and [weight comparison](../neg-share-eliminate/price.md) were known before this test. Their reviews and exact revisions are in [matched.md](matched.md). The [external theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107) is the selected-host lower bound in Cslib Frontier on 25 December 2026. I used the pinned statement and [HOST build receipt](../neg-host/build.md) at `bf6b132256758aaf731d17ec3d3ff73bc102461d`. I did not rebuild that external dependency. None of those reviews certifies this ticket's new comparison.
* The new step at fixed degree is to spend a fraction of the linear gap in **log size** to force a logarithmic core relative to the padded length. The large-radix factors, unequal-length fillers and free section then give prescribed matching prices and counts at a constant number of control masks. This is a statement about the power loss hidden by those statistics.

I searched program and historical records for the disagreement, mask and elimination operations, and the academic index for covering designs and negation-limited circuits. The historical lexical index reported stale data. The local academic coverage included arXiv through 25 December 2026, partial Crossref links and the 10 November 2026 S2AG computer science snapshot. Queries in both citation directions for the covering-design and recent negation sources gave no usable local neighborhoods. Direct checks of primary texts and the pinned proof records above are the basis for the comparisons. Priority remains open.
