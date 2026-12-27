# Preview information for a single parity on one tape

**REUSE · candidate.** For fixed advantage $`\eta`$ above chance and expected movement $`o(kp^2)`$, a target preview needs $`\Theta(kp)`$ bits of mutual information. The same order holds for the total cost of separately generated source and target previews when the record includes the shared coins. A joint preview has optimal limiting cost **$`1-h_2(1/2+\eta)`$ bits**, where $`h_2`$ is binary entropy.

## Claim and scope

Take $`p=k^2`$, $`m=kp`$ and $`0\lt \lambda\le1`$ fixed. In each of $`k`$ [grid blocks](layout.md), reveal the selector after $`\lfloor\lambda p\rfloor`$ complete source bundles. Finish the sources and then supply the targets. The $`5m`$ source bits $`X`$ and $`m`$ target bits $`Y`$ are mutually independent fair physical inputs. The selector vector is jointly uniform independent of $`(P,X,Y)`$, where $`P`$ is the charged preparation record. The machine starts from a configuration determined by this record and gets fresh independent coins. It has [fixed finite control and alphabet](charge.md), one local work head, a pausable forward input and one final parity answer at almost sure halt. Initial preparation is free in movement. Count every work displacement through halt. Success is averaged over everything and is at least $`1/2+\eta`$ for fixed $`0\lt \eta\le1/2`$.

| Available preparation | Necessary information at the stated expected movement | Achievable cost and steps of use |
|---|---|---|
| From targets alone | $`I(P;Y)=\Omega(\eta m)`$ | $`2\eta m`$ bits and $`O(m)`$ steps |
| Separate messages $`U,V`$ using shared independent $`R`$ and private independent coins | $`I(U;X\mid R)+I(V;Y\mid R)=\Omega(\eta m)`$ | Same by using just the target part |
| Arbitrary joint preview | $`\liminf I(P;X,Y)\ge 1-h_2(1/2+\eta)`$ | A single noisy parity attains the limit in $`O(p^2)`$ steps |
| Separate messages charging only their joint visible contents, omitting shared coins | Same as joint | Same limit with an additional sweep of $`O(m)`$ steps |

The separate cost is $`I(R,U,V;X,Y)`$. Charging only target information once a source part is allowed fails even for an exact sweep with a source-only preview. Information measures data dependence. It does not measure the number of prepared cells.

## Reason for the separation

* [Movement through the delayed answer](charge.md) · `669d03fcec2f568e6c873125e56768f20ea0e2e6`. Pair early sources at **every** common target. This keeps adjacent row comparisons when the target lies outside the early strip. A single forecast made from actual work positions applies to all offsets. Its errors force either movement or many separated targets. Earlier selectors can influence every later prediction.
* [Information proof](information.md) · `8ded0c69c491ef3d426558b751083701ea463a19`. Resample the arrays independently from their marginals given preparation. Bound the tails of the two densities on average. Form products of finite tape records on the full cube, including the test for the chosen offset and cost cap using separate movement counts. Keep one **direction** of separated pairs so each truncated density becomes a local weight when the other bits are fixed. This gives cancellation even with arbitrary dependencies within each array. For a joint preview the divergence to this comparison law is $`I(X;Y\mid P)`$. Testing the event of a correct cheap halt gives the sharp limiting bound. No cost or halting guarantee on impossible inputs is needed.
* [Prepared layouts](layout.md) · `86dd2062dfaa3be69c076d886318ee2f3fecb8f4`. A target copy in source order is read in one pass. Giving it only with probability $`2\eta`$ achieves the stated advantage. For joint access start with the parity for all selectors zero. The changes for selectors one cancel the identity terms. Folding opposite target diagonals together places both remaining shear families within neighboring groups of $`k`$ cells. Rotating flags implement the accesses with local sweeps. Noise on the initial parity transfers directly to the final answer.
* [Shared randomness](coins.md) · `9b7c9fe0eb88c74db5eb8fef53513d008934edfc`. The visible messages can give the noisy parity with independent padding. Restoring the shared coins makes the very same example cost $`2m`$ bits. An aligned scan reads both messages on one tape.

## Dependencies and external comparisons

The [inside-block claim](../tape-reuse-inside/result.md) at `2b05000a47210cfb7eb73ad6ca3ec81c5f86c821` is a **candidate** for data-independent preparation and more general selector laws. Here the selectors are independent and the data can influence preparation. [The new cut proof](charge.md#pairs-of-early-sources) restates the Fourier argument for a larger graph. It uses the [cone comparisons](../tape-reuse-inside/Cones.lean) directly and needs no induced-strip routing theorem. The [forecast argument](../tape-reuse-forecast/forecast.md) and [sign lemma](../tape-reuse-forecast/Sign.lean) are used at the same pinned tree. The [independent order proof](../tape-check-order/derivation.md) at `6966ce399a53c9731153b4da869d6fde832e0ff5` covers the full-grid order test. Its confirmation does not cover the partial strip or weighted records here.

The [guessing control](../tape-reuse-inside/controls.md#where-the-cost-disappears) at the inside-block revision still applies. A nondeterministic machine can guess an orientation before the block and check at disclosure, succeeding on a branch with $`O(p^2)`$ work for the stated grid format with prepared size marks. Selecting that branch with knowledge of the actual selectors breaks the prediction-tree averaging. Giving the selectors early also removes the obstruction. The theorem concerns a single actual run with independent future draws.

* Braverman and Weinstein, [v1, Theorem 1.1 and Remark 1.2](https://arxiv.org/pdf/1112.2000v1#page=3), give a discrepancy lower bound for distributional information complexity at error $`1/10`$, in particular linear for inner product. The constant-advantage remark concerns worst-case protocols. Here a preview can be followed by a full scan of the original data. The two sides of the signed calculation are chosen from the run itself. One still needs the movement record and directed cut.
* Cover and Thomas, [Chapter 13, Theorem 13.3.1](https://static.ias.edu/pitp/archive/2012files/Cover_and_Thomas_Chptr13.pdf#page=7), give the Bernoulli rate-distortion formula under Hamming loss. The limiting cost above is its fair-bit value. Identifying this value requires bounding the extra help from the input tape under the cost cap and actually computing the correction.
* Applebaum, Holenstein, Mishra and Shayevitz, [ECCC TR18-033, Lemma 3](https://eccc.weizmann.ac.il/report/2018/033/download/#page=12), give private simultaneous messages for inner product. The [hidden-coin example](coins.md) uses the same message model. Communication length and mutual information given the shared randomness are different costs.
* [Viola, Theory of Computing 18 (2022), Theorem 2.2 and Section 3](https://theoryofcomputing.org/articles/v018a010/v018a010.pdf#page=6), verifies canonical least-crossed boundaries. We need to certify the selected offset and total movement within products of halting paths. [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69), give the full shear graph and Fourier approach. The step using only early sources is separate.

I searched the shared history and academic index for conditional products, discrepancy, tape records and simultaneous messages and checked the primary versions above. Coverage includes S2AG CS v2 of 10 November 2026, arXiv release 316 with updates through 25 December and the July 2026 Crossref-to-arXiv linkage. I checked citation links using the discrepancy [preprint](https://arxiv.org/abs/1112.2000) and [journal identifier](https://doi.org/10.1007/s00453-015-0093-8), and journal identifiers for the [message result](https://doi.org/10.1007/s00145-019-09334-y), [tape simulation](https://doi.org/10.4086/toc.2022.v018a010) and [expander survey](https://doi.org/10.1090/S0273-0979-06-01126-8). Some historical embeddings were stale. An additional abstract search hit a temporary storage limit, so I used title and identifier searches. The message article had 32 local citing records and no local outgoing references. Edition numbering for the discrepancy and message results refers to the linked preprints. Priority for the combination remains open.

## Reproduction and decision

Run from this directory in the checkout with its sibling math environment.

```sh
python3 -B formal.py
python3 -B diagonal.py
python3 -B pairs.py
python3 -B controls.py
python3 -B adaptive.py
python3 -B ../tape-reuse-inside/visits.py
```

[The Lean runner](formal.py) pins mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and checks the parent bytes. Lean 4.19.0 with warnings as errors checked seven new statements on [diagonal geometry](Diagonal.lean), [directed cuts](Directed.lean), [likelihoods](Likelihood.lean) and [weighted signs](Weights.lean), plus two earlier cone statements and one sign lemma. The only reported axioms were `propext`, `Classical.choice` and `Quot.sound`. The full Fourier estimate, causal forecasts, path products, probability comparison and tape implementation are hand arguments.

[Layout checks](diagonal.py) include 11,370 basis cases and 1,616 selector and noise cases. [Pair tests](pairs.py) cover 594 strips and 5,390 offsets. [Shared-coin checks](controls.py) exhaust 279,616 tuples. The [adaptive test](adaptive.md) at `21ec9a925c6d7cbbfe03c9609dfe87c6e1c96e5c` checks 6,375 product classes across 32,768 attempts, half looping on impossible combinations, and 2,350 weighted endpoint slices. The [earlier visit tests](../tape-reuse-inside/visits.md) also replayed. These small checks do not establish asymptotic growth.

**Decision.** Retain the conditional-independence criterion and the one-bit joint counterexample for independent review. First challenge the construction of full halting rectangles under a posterior with zeros and the diagonal sweeps at self-inverse residues. A general lower bound for joint preparation would need to rule out a cheap correction after one selector-independent value. This grid permits that correction because the identity terms cancel. No circuit-table or complexity-class consequence follows here.
