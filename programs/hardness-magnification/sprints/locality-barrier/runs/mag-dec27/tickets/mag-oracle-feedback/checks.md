# Feedback test at the full projection interface

**Finding for locality.** [The layered theorem](layers.md) proves the candidate obstruction $`Q/T\to\infty`$ with two incoming owners per typical update and an ordered placement of the raw bins. It allows a linear number of reused nonlinear gates, unbounded ancestry and arbitrary answer feedback. [Small cuts](cuts.md#cutting-a-long-recurrence) settle the bounded-state recurrence at either control sign even for arbitrary address order. The full question at $`S\le 2N+o(N)`$ stays open. Neither the graph exhibiting failures of the structural conditions nor a decoder with free control is an upper construction at that price.

The required outputs are fixed lists of total width $d=o(N)$ identifying every live block or absence on **all** inputs and the exact decision for paid inner De Morgan size $`s=n^2`$. As in [the model](reset.md), $`B=\Theta(n^4\log n)`$, $N=2^n$, $L=N/B$, $`t=\lfloor s/32\rfloor`$, $T=Lt$. All physical ordinary binary gates are charged once. The lower tests use joint recovery and allow the answers even more freedom than the given arity $O(B)$, path bound $`O(n/\log n)`$ and $O(QB)$ input pins. All matching constructions in the free relaxations keep these three prices. A reading round with free computation has no automatic translation into one physical layer.

| Test | Price or limitation |
|---|---|
| [Three owners](reset.md) | A linear packing with two additive exits or one additive exit and erasure on failure costs $`\Omega(T\log\log n)`$ answers. The recorded bit changes meaning using only earlier reconstructed values. |
| [Sequential erasures](sampling.md) | Elementary bound $`\Omega(T\log\log n)`$ for predictable tests on whole bins, or for fixed-background erasures with $`o(Nn^2)`$ comparable candidate pairs. |
| [Switches](layers.md#a-separate-counting-lemma-for-switches) | Complementary switching cannot increase the support of a change. Apply corrections at the ordinary boundary before using that support bound. This part needs no layout. |
| [Private formulas](private.md) | If $M$ forcible pins use disjoint bounded private formulas, $`S-M\le(2-\epsilon)N`$ gives $`\Omega_{\epsilon,k}(T\log\log n)`$ answers. In particular literal masks cannot implement the free strategy at bounded ratio and $`2N+o(N)`$ gates. |
| [Causal omissions](causal.md) | A linear number of predictable omissions forces $`\Omega(T)`$ for arbitrary raw order. This is sharp with free prediction and exact lists. |
| [Fixed batches](batches.md) | For powers of two $`1\le R\le n^{1/4}`$, erasing exactly half per batch with free control has optimal price $`\Theta(T\log n/\log(2R))`$. The schedule may be designed for the upper bound. Pairwise reading constraints change this price. |
| [Fixed triples](triples.md) | With free processing and a conditional third reading, a fixed linear number of groups satisfies the stable-window test and permits $`O(T\log n/\log(2h))`$ answers in $h$ windows, $`3\le h\le n^{1/4}+2`$. |

## Comparison and next test

The previous [ORACLE return](../mag-oracle-incidence/checks.md) at `2389ddb54e666a36291c531eaa91ebeb2b1b6e63` provides the [incidence construction](../mag-oracle-incidence/incidence.md) and the earlier restricted converses. [CHECK](../mag-check-projection/review.md) confirmed the construction and the extra pin count at `a77fab2752678eaed3272ccf2134feeaa545c504`. It gives $`Q=O(T\log D)`$ for any integer $`D\to\infty`$ up to $`\sqrt n`$, using $`S\le2N+O(N/D)`$ and the required exact lists and decision. None of the new converses received that verdict. The [supervisor's bounded-ancestry extension](../../reports/2026-12-27-085444-reuse.md) at `9595e720bf8442041afebf4a21374a16e0298b76` prompted the irreversible test.

[CHARGE's original pairing](../mag-charge-hybrid/pairs.md) at `0345c16cba57bc4415808b39d9eb3345cea0df74` was [independently checked](../mag-check-hybrid/review.md) at `ee8ef6af1c1f0be8549f3c17504d317511ec4816`. The private-formula argument uses its laminar count, adding a move of the intercept along forced single exits. The sampling proof uses the binwise concentration from [CHARGE's tests](../mag-charge-hybrid/sampling.md) at `b0ed86a7d3fdcd82a107fbb1d27df9f3ef436c2c`. The [supervisor's combination](../../reports/2026-12-27-093944-sampling.md) at `5d5c6a19de77e6dd1386488ea383336d1ae580a1` separately upgrades both sampling cases to $`\Omega(T\log n)`$ and permits $`O(Nn^2)`$ comparable pairs. This is conditional on that hand argument. Its fixed-bin storage allowance $`68J+o(s)`$ fits $`J\le s/4096`$. The elementary proof used for (12) is independent of the upgrade.

The [round lower bound](../mag-charge-rounds/lower.md) at `cadf3cfb1727fdee46ad6fb5d6550804ae837d87` supplies the conditional sampling estimate for (25), and the [round upper bound](../mag-charge-rounds/upper.md) at `d63c99bdb3e4552b416356b2bfd91a5a9acaab00` supplies the counters and the idea of decoding the ends after the middle. The fixed batch variant uses one reference for the entire middle and reads every marked position.

The [supervisor's window proof](../../reports/2026-12-27-095444-windows.md) at `428ca324f68f4d44e68199ddfced89a57c578af2` combines the signed mismatch (23) and the conditioned walk. Under its hand argument, for the original $`\Theta((\log n)^2)`$ rows of [the scrambled graph](cuts.md#a-countermodel-to-three-structural-deductions), repairing recovery while preserving the private inputs costs $`\Omega(T\log n/\log\log n)`$ answers. That example still refutes the three structural deductions. The supervisor's premise requires one mark per fixed group, with at most a constant number lost per change in the window. The half-batch control alone would not have established its sharpness. The fixed-triple control supplies that premise with one possible loss per change. It also uses the counters of CHARGE, with a different local rule (32).

**Remaining test.** For the polynomial row count at the [end of the batch calculation](batches.md#a-polynomial-row-count-in-the-physical-graph), price the ordinary processing required to direct changes through a wide region of mixed signals. Even stable group erasures allow $O(T)$ answers with free processing at $h$ of order $`n^{1/8}`$. The graph example itself fails recovery. The missing step must use the physical computation or additional consequences of the projection promise. No decision-only claim follows.

## Sources and coverage

[Chen et al., Definition 62 and Proposition 63, last item](https://arxiv.org/pdf/1911.08297v1#page=51) provide the query conventions and a general MCSP comparison. [Zhang v1, Section 4.1](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=8) gives the single-exit compression. Here each answer is also charged to the transcript, and a source can be constant in its private bit at some predecessor settings. [Hoory, Linial and Wigderson, Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69) is the external spectral input to the walk comparisons. The manuscript and deposit references are used within those scopes.

The shared program index was searched for projection lists, resets, repeated gates and reversibility. The academic lookup for sparse injection had partial CS coverage through 10 November 2026 and selected arXiv metadata through 25 December. The returned quantum data encoding survey does not supply a statement about this ordinary gate budget. Search coverage and other editions remain incomplete. No claim of external priority or independent verification of this ticket.

## Replay

Run from the repository root.

```sh
ticket=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-feedback
python3 -B "$ticket/replay.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Feedback.lean")
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

[Finite checks](replay.py) gave the following counts.

```text
reset 163840 excluded table triples 6144
simultaneous subsets 101984
switch tables 16 network 1394 uncorrected failures 18
predictable flags 128 mask successes 3906 failures 882
batch decodes 80 marked 584 needed unmarked 66
private formula tables 112 unmoved failures 64
triple settings 256 choices 576 failed choices 72 rigid impossibilities for this predictor 56
derangement gains 116488 forced same colors 2 collisions 1536
```

The reset test varies the order of the two successors. The simultaneous subsets use a fixed answer and two consecutive stages. The 18 failures compare to an uncorrected all-zero baseline across an ordinary boundary. The mask counts include deliberately unsuitable names. The 80 batch decodes check replay when masks have room, leaving the probability of this condition to the hand proof. In the private formula control, using the value of $f$ as the intercept for $`g(f(x,y),x)`$ can fail after restoring the second pin. The corrected intercept is the output of $g$. The broad-row checks cover the derangement identity, a small relabeling and the sparse collision.

For (32) at most one choice per setting failed and no choice failed if all unprotected positions agreed. In 56 settings disallowing the third reading while retaining that predictor left no successful choice. This tests the specified predictor only.

[Lean 4.19.0 with Std](Feedback.lean) proved the following statements with trust zero.

| Lemma | Coverage | Printed axioms |
|---|---|---|
| `ConditionalReset.localReplay` | Both exit arguments in test 2 given the fixed earlier function and (4) | `propext` |
| `ConditionalReset.mismatch` | Failure of (23) implies a wrong control among the indicated three uses | `propext` |
| `SwitchBudget.motion` | Equation (13) for the complementary pair after absorbing signs | none |
| `SwitchBudget.total` and `support` | Sum and boundary cancellation from the per-pair inequalities, list permutation and agreement outside destinations | `propext`, `Quot.sound` |
| `SwitchBudget.uniqueReplay` | A fixed boundary correction and causal recurrence determine a unique evaluation if one exists | `propext`, `Quot.sound` |
| `TriplePolicy.atMostOne`, `safe`, `survives` | Rule (32) cannot fail for two legal choices, always works without an unprotected error, and ignores a hidden site when the other two are zero | none |

The graph extraction, joint simulation, circuit implementation and pricing, asymptotic estimates, sampling, counting and the bridge to exact MCSP remain hand arguments.
