# Verification and comparisons

[Decision](result.md) · [Coupling](channel.md) · [Transfer](transfer.md) · [Lists and wires](lists.md) · [Adverse test](contrast.md)

## Reproduction

From the repository root, with the existing Lean toolchain and built sibling mathlib dependencies, run

```bash
ticket=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-mean
bash "$ticket/verify.sh"
python3 -B "$ticket/tilt.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

[verify.sh](verify.sh) accepts MATH_PROJECT and LEAN overrides. It checks the two Lean files and runs the first two Python replays. The last Python replay concerns the adverse example only. These checks are by the author.

## Machine-checked steps

Lean 4.19.0 (6caaee842e94) with mathlib at c44e0c8ee63ca166450922a373c7409c5d26b00b, trust zero, warnings as errors. The five axiom reports below contain only propext, Classical.choice and Quot.sound.

* [Coupling.lean](Coupling.lean) proves marginal preservation and nonnegativity in (2) with residual mass $`r=1-\rho`$ positive, zero on edges absent from the retained matrix and blocked on at least one residual side, and the bound $`\epsilon+\epsilon^2/r`$ for the centered bilinear form from the three bounds on the retained matrix. The declarations are LiftMean.marginals, LiftMean.compatible and LiftMean.centered_bound. For the last, use the exceptional form on the two test functions and on each test against one.
* [Blocks.lean](Blocks.lean) verifies the trimming of the probability of including a fixed support by an extra-length bound (LiftMean.Blocks.trim), and the weighted aggregation behind (10) (LiftMean.Blocks.aggregate). In the first lemma the weights include the event of containing that support. Use the added length of other large blocks as cost, and $`K/4`$ as the threshold. In the second use the subprobability of sampled collections passing the cap, inclusion as incidence, the product of squared block norms as rate, $CQ$ as total, and $`e^{-a_0 K/2}`$ as tail. This yields $`2C+CQe^{-a_0 K/2}`$.

The type-divergence estimate, choice of the coupling, application of the tensor decomposition, orbit arguments, projected signed estimates, list and circuit reductions, and growing family in the adverse test are hand proofs. These Lean statements check algebraic steps under explicit premises. There is no formal or independent verdict on the complete argument.

## Exact finite checks

* [counts.py](counts.py) uses $`p=1/16,q=15/16`$ and the stated tolerance in (2). It enumerates the five-edge multinomial types for block sizes $`8,16,24,32,48,64`$. At the first two sizes it reconstructs even the zero entries of the replacement coupling and checks both marginals and support. All six tests enclose the squared Frobenius norm of the centered normalized count matrix using integer floors with denominator $`10^{18}`$ and an exact rational product contribution. The printed decimals are approximate. The centered square at length $64$ decreases from about $`0.076212`$ to $`0.030164`$. This checks an upper bound for the squared centered operator norm, not the exponent in (1).
* [words.py](words.py) uses eight signs split into two equal blocks, $`p=1/8,q=1/4,h=3`$. It enlarges the typical interior at this tiny length to **all** count pairs with at least one of each sign on the input and at most one of each on the output. This still permits every pairing in the interior. It checks each intermediate output marginal, every retained edge, and the common final column weight on $1792$ columns, with retained probability $`58077/65536`$. The reference law balances the first block. Requiring the first sign to equal the product of the four signs in the second block retains $48$ of $96$ rows. All projections through four are preserved with cap $`8/3`$, while the support is not permutation invariant. It checks the projected error square on the two laws, (4) at degree one on the chosen tests, and all $16$ rail restrictions. With row mass $`2/3`$ and column mass $`219/224`$ the signed integral in this replay is $`68609241/117440512`$. The events here test the algebra and need not form a disagreement product.
* The same script separately uses columns having no supported completion to test marking on $13824$ pairs. The number of matched labels averages $`5/2`$ and the number of matched copies averages $`739/216`$. On the actual binary formula for balance of the first block, the common-wire count is one and the mean common-vertex count is $`53/34`$ on $13056$ pairs. These small examples do not satisfy the asymptotic mass requirement.
* [tilt.py](tilt.py) uses rational sine and cosine at block sizes $`64,100,144`$ in the adverse test. It checks conditional trigonometric averages for each count of prescribed or erased positions, the tilted mean lower bound, the weighted odd-degree sum, the numerical inequalities for the rates and the sufficiency of the union estimate at $`m=4096`$. Existence of the list of sign vectors and the moment compression are proved analytically. The replay does not construct that large family.

## External comparisons and attribution

* [Csiszár, 1998, Lemma II.2, equations (II.4) and (II.5)](https://iest2.ie.cuhk.edu.hk/~whyeung/post/manuscript/06_SAEP/method%20of%20types.pdf#page=2) gives the classical type class estimates. Here the strict exponent for a normalized exceptional entry comes from equality in **both** marginal divergence comparisons on the connected five-edge support.
* [Anantharam, Gohari, Kamath and Nair, arXiv version 1, 2013, Theorem 2 and proof](https://arxiv.org/pdf/1304.6133v1#page=4) present Witsenhausen's maximal correlation tensorization and the finite singular-value argument. For (10) we keep the product on each specified centered block support. Taking only the maximum over supports would lose the decay in their total length. Tensorization by itself does not change the count channel.
* [Høyer, Lee and Špalek, version 2, 2007, Theorem 7 and Lemma 8](https://arxiv.org/pdf/quant-ph/0611054v2#page=10) give the signed spectral partition method, crediting the rectangle step to Laplante, Lee and Szegedy. Our directional rectangles require a known opposite sign. We use a partition of trimmed inputs only after constructing the transcript of the position lists. Overlapping copies in the given cover enter through the earlier marking bound.
* [Hoeffding, 1963, Theorem 1, (2.3)](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf#page=3) controls bounded independent summands after rescaling. In the growing example, the selection of a list uses independence across sampled vectors. At a fixed mask, testing a single component uses independence across blocks even when the erasure counts differ.
* The [receiving decision](result.md#receiving-decision-and-scope) identifies the pinned internal arguments used. The count replacement, weighted sum over support sizes, transfer on the original law after constant losses, and adverse example are deductions here. No priority is claimed for the classical ingredients.

I searched the scoped program index, public lexical and semantic collections and the offline academic graph for private lists, projection density and symmetry, maximal correlation, erasure channels, couplings and the method of types. The academic snapshot reports partial S2AG CS v2 dated 2026-11-10, arXiv changes through 2026-12-25 and Crossref to arXiv from 2026-07 with selected updates. I checked primary texts and the local reference and citing records for arXiv 1304.6133, quant-ph/0611054 and the type paper (DOI 10.1109/18.720546). Several have empty reference lists in this shard. The local lookup did not resolve the [Hoeffding journal DOI](https://doi.org/10.1080/01621459.1963.10500830). Publication status of the maximal correlation comparison is not needed beyond the linked manuscript. Coverage is incomplete and priority remains open.
