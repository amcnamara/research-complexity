# The cost of shortening both banks

**Candidate for [sharing with a promise control](../../../../../../OBLIGATIONS.md).** The proposed $`d+O(g+\log d)`$ budget fails. At power-of-two lengths with supplied colour and $`L=n^2`$ ideal trials, the optimal worst-case number of witnessed calls on either of the two printed families is

```math
q_{\min}=d+\Theta\big(g\log_2(d/g)\big)
\qquad(2\le g=o(d)).
```

The [switch count](switches.md) gives a lower coefficient of at least two on the excess when $`g\to\infty`$. The [shared controller](controller.md) matches the order. For example at $`g=\lceil\log_2 d\rceil`$ the optimal excess is quadratic in $`\log d`$. There is no claim here that a reset of a particular implementation is mandatory.

## Scope and change from earlier results

Use the [compact prints](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/compact.md) or [signed clocks](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/colour.md). Each has three tagged answers apart from the source, with private dimension $`a=n`$ or $`a=n-1`$, respectively, at the supplied common colour. Put $`d=a-\lfloor\log_2 L\rfloor`$ and $`p=d+1-g`$. Count $`2\ell p`$ different physical positions across the circuit and $`\ell p`$ reads per execution, including preparation, question dependencies and decoding. Require a deterministic full-name hit for every agreeing print and every legal total rule. Witnesses may vary between fresh Boolean functions. Repeats agree. Any outputs count in the trial list.

| Regime | Previous guarantee | Current guarantee on the excess |
| --- | --- | --- |
| $`g=2`$ | [Logarithmic excess](https://github.com/amcnamara/research-complexity/blob/b942456b7f5e53f4c54a26a6d33f74b72ee49ddb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bank-reversals/markers.md) | Same order |
| $`g\to\infty`$, $`g=o(d)`$ | [Lower bound](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/proof.md) of $`\Omega(g+\log d)`$ and [upper bound](https://github.com/amcnamara/research-complexity/blob/ebaafd5fbf727b0c1826ffba69b981c18f443b1a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-union-budget/refinement.md) of $`O(\sqrt{dg})`$ | At least $`(2-o(1))g\log_2(d/g)`$ and at most $`O(g\log_2(d/g))`$ |

I wrote the nine preceding selector results. Before comparisons I predicted superadditive loss from changes witnessed by just one helper, with retaining accepted data across regrouping as the main contrary test. The data do survive. The obstruction instead comes from the number of possible change positions.

* The [earlier conditional example](https://github.com/amcnamara/research-complexity/blob/b942456b7f5e53f4c54a26a6d33f74b72ee49ddb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bank-reversals/evidence.md#why-joint-reversals-need-not-iterate) shows why two helpers cannot always witness the same second reversal. Here they work in separate segments, each switching once at a chosen rank among actual disagreements. To count hits on a helper, encode a switch by its absolute position. The trial then recovers the helper and reveals the chosen rank. To count first-role hits, the replies and that role's trial already recover almost all the ranks. A limit on missed segments keeps the first encoding short. Reaching that limit gives unusually predictable replies on many slots, which are counted separately.
* Dividing the first word into $g$ pieces allows a marker of $`O(\log(d/g))`$ bits. There are only $`O(g)`$ deletions. Each can discard at most four rounds of nine blocks. An accepted prefix is conditional on a disjoint neighbor of the **fine** pair. A later disjoint neighbor was already present earlier, even if its group label changed.
* **Correction to the earlier grouping argument.** On a row departure the new center avoids the old center rows. Other surviving groups can still contain them. The [explicit example](groups.md#a-counterexample-to-the-earlier-step) retains all eight rows. [Three departures together](groups.md#three-departures-cost-a-fixed-fraction) reduce the product of the projection sizes by at least a sixth. This restores the previously used operation budgets and leaves the prior square-root upper estimate valid. The lower bound uses the separate role distribution estimate.

The [physical account](controller.md#physical-implementation-and-storage) includes the lengths and instruction log for compressed groups, all public state copies, reconstruction of private exclusions, discarded work, resets, selected reads, trial storage and final selection. For vertex width $m$ and complete print length $`N=2m(2\lceil\log_2 m\rceil+4)`$ it uses $`G=O(d^3+dm+d\ell+Lm)`$ gates, pins and storage copies with $`O(G\log(N+G))`$ indexed layout bits outside the ideal primitives. This prices both available banks and reads at most one. Implementing those primitives by further print probes would require charging those dependencies.

A supplied verified name already suffices. When the witness is hidden, agreement on the first bit does not single out a unique name. The bit alone is free here. Without supplying it, one witnessed first-bit call suffices. Ordinary colour with neither labels nor trials costs $\ell$ and $`n\ell`$ reads respectively by the [earlier controls](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/evidence.md#resource-and-promise-controls). An unrestricted separator can choose off-promise reports freely. No conversion forces it to produce a name with these physical budgets, and a bound on this selector gives no such decision lower bound.

## Comparison with prior work

* [Spencer and Yan, The HalfLie Problem, Section 4, equations (60)–(66)](https://math.nyu.edu/~spencer/papers/yanjshalfliesubm.pdf#page=3) already index opportunities by interval and within-interval rank and control missing opportunities. The [journal paper](https://doi.org/10.1016/S0097-3165(03)00068-2) addresses the one-sided lie game. [Dumitriu and Spencer, Theorem 1.2 and Lemma 2.1](https://math.nyu.edu/~spencer/papers/ioanajs2batchH.pdf#page=4) give the two-batch comparison for a fixed error allowance and use balanced strings.
* [Deppe, Lebedev, Maringer and Polyanskii, arXiv v2, Theorem 3, pp. 11–12](https://arxiv.org/pdf/2007.04026v2#page=11) separate low-weight outputs and inject choices of one-sided errors into feedback outputs. These are precedents for the rank and packing steps. After fixing the two helper words, predicting each slot by the designated helper does reduce effective changes to a one-sided operation. The receiver here can also buy adaptive direct digits and hit either of the very words supplying those changes. The helper code and stop rule in [the lower bound](switches.md#a-hit-of-a-helper) price this possibility for growing allowances.
* [Micciancio and Segerlind, Section 4, Proposition 7](https://www.ias.edu/sites/default/files/math/csdm/03-04/dmicciancio_using_hypergraph_homomorphisms.pdf#page=6) use removal of an edge or its disjoint alternatives in guessing secrets. [Deppe, Maringer and Lebedev, Section III, Theorem 6](https://arxiv.org/pdf/2007.10265#page=3) describe the reserved deletion string of the rubber method. The [previous comparison](https://github.com/amcnamara/research-complexity/blob/b942456b7f5e53f4c54a26a6d33f74b72ee49ddb/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bank-reversals/evidence.md#prior-work-and-coverage) gives the original marker source. Our upper argument uses the verified delay of that selector, smaller masks per piece and the new accounting for changes of groups.

Priority remains open. I searched the program and historical indexes, the academic graph and primary manuscripts for asymmetric feedback, arbitrary liar channels, changes by rank, markers, guessing secrets and regrouping. The historical index reported staleness. The local graph covers arXiv through 25 December 2026, partial Crossref links from July 2026 and S2AG computer science from 10 November 2026 with citing years from 2020 and abstracts from 2018. The HalfLie and two-batch DOIs returned six and eight citing records respectively, with no outgoing coverage. The Z-channel preprint returned five S2AG citing and eleven reference entries. Its journal DOI did not resolve locally. The conference DOI had two Crossref links and no resolved S2AG seed. I used the preprint for theorem numbering. Older citations, incomplete edition links and unexamined sources could change attribution.

## Checks and limitations

Use the pinned Lean 4.19.0 toolchain with built Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` for the finite counting file. From the checkout root run

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-gap
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Ranks.lean")
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Regroup.lean")
for name in count gridcheck control
do
  python3 -B -Werror "$d/$name.py"
done
node graph/github_math.cjs "$d"/*.md
```

* [Ranks.lean](Ranks.lean) proves the two finite cardinality bounds given the stated replay properties, and how to combine recovered and stored ranks. [Regroup.lean](Regroup.lean) proves the lifting of activity and preservation of accepted data given the representation and singleton hypotheses, plus the crucial numerical transition inequalities. Printed results use `propext`, `Classical.choice` and `Quot.sound` except `fillRanks`, which uses `Quot.sound` alone, and `sixth`, `afterNested` and `threeDepartures`, which use `propext` and `Quot.sound`.
* [count.py](count.py) checks the two encodings and causal predictions on 65,536 toy worlds with adaptive digit reads, repeats and provisional trials. They include 16,110 early terminations, 825 cases with both helpers stopped and 1,605 helper hits after the corresponding stop. These are tests of the counting maps on small trees.
* [gridcheck.py](gridcheck.py) realizes the correction and checks 1,294 and 16,611 shapes at two and three prefix digits, respectively, with actual lists as representatives. It compares the fine relation through all changes and tests arbitrary active-cell deletions. [control.py](control.py) checks 1,460 schedules on the two private dimensions, with gaps up to 65, including 90,883 resets and 277 center operations after accepting data. It uses compressed lists, checks forward and inverse ranks and tests coverage by prefixes. Fixed truth tables on the three votes give 1,280 consistent schedules. The remaining 180 permit changing replies on repeats. These checks do not synthesize physical gates.
* The digit simulation, rank replay in the model, entropy and limit estimates, charging over histories, full schedule, implementation and implications are hand deductions. The argument uses the pinned role estimate, bounded-gap lower bound and marker delay as indicated. These are author checks. Independent review is open.

The leading coefficient for growing gaps is unresolved. The upper procedure can spend several whole rounds on one deletion. The proof determines the order, and no independent check of the full result has been completed.
