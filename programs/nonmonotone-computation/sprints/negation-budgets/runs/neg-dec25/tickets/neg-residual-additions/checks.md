# Evidence and review boundaries for added cells

**Candidate for `reuse`.** The [repair theorem](repair.md) applies to one output on the full matching cube, using the same legal continuation at every call. It charges all external binary gates and all calls. The adverse continuation works simultaneously for all finite input-independent laws, even those designed for it. The error bound is pointwise. Budgets for gates and calls can be in expectation. The allowance for new cells is per call on **every actual input of each draw**.

* The [exchange estimate](exchanges.md) gives a direct proof for $`b=o(n)`$ and the polynomial cutoff even for $`b\le n/64`$. The [joint estimate](linear.md) preserves the sharp leading constant through that linear allowance for $`t=w/n\to\infty`$ and $`t=o(n)`$. With the [fixed-mask upper](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#achieving-the-constant-one), log minimum total cost in the worst continuation is $`(1+o(1))t`$ when $`t=o(n^{1/16}\ln n)`$ diverges. For $`t=\Omega(n^{1/16}\ln n)`$ the total budget premise in (4) is itself ruled out by the exponential call bound. No sharp attainable cost there is asserted.
* For $`L\gt n+b`$ the polynomial cutoff is $`w=O(n\log n)`$. For $`L\le n+b`$ the [star tests](repair.md#upper-bounds-and-the-new-bottom-interval) give polynomial exact repair even near $`L=n+1`$. Thus the second threshold regime really changes. No minimum deterministic call count is asserted there.
* [Oracle costs](oracles.md) preserve the directed comparison in the high case. Exact equality at the least favorable interpretation can cost extra if keeping the small rectangles. Locality can be one. The direct closure proof needs no locality hypothesis.

The [independent verdict](https://github.com/amcnamara/research-complexity/blob/350ce60dbef541bbb1dc06f3e02ff2c0664c69f5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-subgraphs/review.md) confirms the **subgraph** result. Its evidence on closure, paths, common completion and averaging applies here. For this new claim the essential checks are the order of conditioning in (2) and (12), using the same matching to avoid all eligible labels, the marginal with exceptional degrees in (10), and spending the missing-cell budget only via the directed implication (6). The new proofs await independent review.

## Why the budget is pointwise

1. On permutations and negatives **alone**, two additions do not give (2). Consider the monotone map obtained by exchanging the first two rows of $x$ and gating every output by $`T(x)`$. A permutation changes both partners, and a negative produces the empty board. Yet if rows one and two have complementary nonempty neighborhoods and all other rows are full, a matching exists and the map can add $n$ cells. This refutes the counting implication under a two-layer budget. The gate computing $T$ may be large.
2. With only an **expected** allowance of one, choose the constant identity permutation as the query with probability $`1/n`$ and unchanged data otherwise. The expected number of added edges is at most one on every board. The chance of changing at least $`n/2`$ partners on a uniform permutation is at least $`(1-2/n)/n`$, precluding the uniform tail (3) for $`t=\sqrt n`$ up to rounding. This is a failure of the estimate, with no conclusion about total repair cost.
3. At $`b=n`$, take a constant permutation as data with control one and $`L\gt2n`$. The call replies one on both layers for $`H_*`$. At the empty record the zero data labels already certify $`n^2-n`$ missing cells, so the current per-call error bound can fail on **every** permutation. This particular call can just be replaced by one. A distinct further test would first simplify calls that always give the same answer on the test layers and then examine whether large exchanges can persist at calls still needed to separate a pair. The constant example gives no upper construction for total repair.

## Reproduction

Use Python with assertions enabled and a Lake project with Lean 4.19.0 and the [pinned Mathlib](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b) already built. From the repository root, with elan on PATH and `mathlib_project` set to that project's absolute path, run

```sh
ticket="$PWD/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-additions"
python3 -B "$ticket/replay.py"
(cd "$mathlib_project" && lake env lean -t0 -DwarningAsError=true "$ticket/Switch.lean")
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

[Switch.lean](Switch.lean) proves the dense-board bound $`(4/n)^m`$ for any prescribed map on $m$ rows, $`4m\le n`$. It also proves the conditional union bound for **any** fixed common pool $A$ of candidate new cells, with a different witnessing permutation allowed for each input. Multiplying by the number of permissible permutations and $`n^m`$ avoids division and covers impossible prescriptions. Both `AddedCells.prescribed` and `AddedCells.change_bound` print only `propext`, `Classical.choice` and `Quot.sound`. The planted law, concentrations, reveal, four-row asymptotics, circuit arguments and total conclusion are hand proofs.

[replay.py](replay.py) uses exhaustive truth tables for sides two through four. It checks the specified star menus at every positive gap through $`n-1`$, including the extension using up to $n$ masks. The tight count is the number of negative board and gap pairs passing $`n+1`$ stars. It also tests the two Hall deficiencies at each possible added hole cell, checks the oracle comparisons, and weighs every superset of each permutation at retention probability $`7/8`$ for an adaptive two-cell map. Enabling either diagonal of the first two by two block adds the other one. We count permutations permitting a change.

| Side | Board and gap pairs | Tight | Deficiency one additions | Deficiency two additions | Permutations permitting change |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 16 | 4 | 8 | 4 | 2 of 2 |
| 3 | 1,024 | 166 | 54 | 36 | 2 of 6 |
| 4 | 196,608 | 27,252 | 320 | 240 | 4 of 24 |

The two descriptions of legal ordered four-row switches agree in all 147,456 instances at side four. On the board of side eight missing the diagonal, 1,563 of 14,833 permutations allow a two-row change using two of the first four diagonal cells. The individual conditional counts and the union inequality pass. These tests do not establish the asymptotic estimates.

## Comparison and discovery limits

The programs index links [the subgraph argument](https://github.com/amcnamara/research-complexity/blob/cef87522689c0e09f50c4f1655518a6194c8d03d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/sharp.md) and [SYNTH's simulation](https://github.com/amcnamara/research-complexity/blob/a24d83cfe662a51c8434b60d36ae68fb8dbb4922/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-oracles/transfer.md). The present test permits extra cells selected by positive wires even after shared earlier replies. Prior confirmation covers the subgraph theorem. The fixed-mask upper uses no additions. The test layers retain every permutation, including the sparse positives that a dense-interval promise could drop.

* [Radhakrishnan's presentation of Brégman's theorem](https://doi.org/10.1006/jcta.1996.2727) gives the fixed-mask input to thinning in [the elementary treatment](repair.md#a-permutation-hitting-at-most-a-few-certified-zeros). The polynomial cutoff can also use a weaker elementary estimate. The proof of (9) uses switching and concentration.
* [Kim, Kühn, Osthus and Tyomkyn, Theorem 4.3](https://pure-oai.bham.ac.uk/ws/portalfiles/portal/43085047/blowupdecomposition_16Jul2017.pdf#page=10) gives the local edge estimate for super-regular pairs. [Granet and Joos, Theorem 1.1](https://arxiv.org/pdf/2301.10131#page=1) addresses regular robust expanders. The sequential deletions used here allow individual degrees far below the nominal density, and the marked cells may occupy just a few rows. [Equation (10)](linear.md#an-edge-marginal-with-exceptional-degrees) handles this directly with two endpoint degrees.
* [Krajíček and Oliveira, section 2](https://cjtcs.cs.uchicago.edu/articles/2018/1/cj18-01.pdf#page=5) supplies the semantics of the oracle comparison. Their clique lower bound is not used as a matching theorem.

I checked the local programs index and academic graph and looked for related results on matching marginals, dense graphs, switching and oracle circuits. Local metadata reaches 25 December 2026 for arXiv, November 2026 for the CS subset of S2AG and July 2026 for Crossref to arXiv. I sampled references and citations in both directions under `arxiv:1604.07282` and [the published DOI](https://doi.org/10.1090/tran/7411), `arxiv:2301.10131` and [its DOI](https://doi.org/10.1002/rsa.21172), `arxiv:1704.06241` and [its DOI](https://doi.org/10.4086/cjtcs.2018.001), and Radhakrishnan's DOI. The local graph lacks a resolved S2AG endpoint for the first paper and older reference lists have gaps. The theorem numbers here refer to the linked PDFs. A search miss and these comparisons leave priority open.
