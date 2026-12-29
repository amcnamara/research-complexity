# Handback for sharing

The **unrestricted transfer is unresolved**. There are three counterexamples to narrower claims and a necessary wiring condition. Each family has a fixed, fully readable locality-two print, $`r=\Theta(m)`$ data positions and a linear-size Boolean circuit for the promised bit. In fact all settings in each family are promised. A separator can choose all mixed answers freely, replace every gate, ignore the wiring fields or compute just one aggregate. We demand no representation of path labels, edge signs, endpoint lists, or answers to simultaneous queries.

For a proposed conversion, the question is whether a size $S$ separator on the family gives **some** choice of adaptive ternary pair sums of depth $`t=o(r)`$ and some binary trees at bond $`D\le(N+S)^{O(1)}`$. Only a complete trit enters the history. Within any chosen history, a completion may disagree with the bit on every input outside it. Any physical cost ceiling on the new calculation must be stated separately. The following tests use exact deterministic answers with no error or random tape.

**A conclusion without the conversion.** On the selectable-path prints [every ordinary separator](capacity.md) must have at least $k$ units of capacity between any two disjoint sets of $k$ data bits in its doubled graph. This holds with arbitrary sharing, access to the entire print, unrestricted mixed answers and no depth bound. The simulation charges a shared output once when it is exposed. For Boolean gates of fan-in $q$ and split communication $`O(\sqrt q)`$ the connection can be realized with vertex-disjoint paths at linear wire overhead. An explicit size-depth estimate then uses Drucker and Li's graph theorem. The necessary condition allows linear-size separators at general depth.

| Family | What can be changed by the designer | Conclusion at polynomial bond and sublinear trit depth |
|---|---|---|
| [Masked prefixes](proof.md) | All probes, trees and completions | Distinct mixed data pairs used on the zero input's history cost $`E=\Omega(r^2/(t+\log r))`$ even with reuse throughout. The proof also allows a low-dimensional shared linear part with a corresponding charge. |
| [Same prefixes with shared gates](wires.md) | Also the entire joint implementation of that history, subject to the gate conditions | At fixed depth with $`O(\sqrt q)`$ communication per gate of fan-in $q$, the wire count is superlinear even with free final affine mixing. A single layer with constant split cost needs $`\Omega(r\log(r/(t+\log r)))`$ wires. |
| [Dense observations](dense.md) | Every leaf tree and completion, with one fixed system of $`\Theta(r/\log r)`$ probes | Impossible. Even on a product with no large fully reached rectangle, $`\log_2 D=\Omega(r\log\log r/\log r)`$. The observations can share transforms in $`O(r\log\log r)`$ field operations. The product is selected after the tree. |
| [Selectable paths](routing.md) | All probes, trees, completions and joint circuits of arbitrary depth | Any two opposite sets of $k$ sites require at least $`k-6t-\log_2 D-1`$ units of capacity in the doubled circuit. For fixed read orders with $`w=o(r)`$ bits of state the number of reads must be superlinear. |

Here sublinear is measured against the data count. Since the full explicit length is $`N=\Theta(r\log r)`$, a linear wire budget in $N$ is already larger than one in $r$. None of the wire or read lower bounds above by itself rules out that larger budget. The costs of listing a controller, its possible unrolling and a leaf are [recorded separately](proof.md#observation-and-representation-costs). No size lower bound was obtained by multiplying the number of histories by a per-history cost.

The fixed dense experiment and the resource bounds have different quantifiers. A replacement circuit that reuses deep intermediate states and generates new dense probes may evade all three lower bounds. In particular, enumerating all mixed pairs costs only quadratic size before implementing the rest of the scheme. Conversely, a representation of many internal labels could cost far more than computing one bit. The proofs only constrain scalars on reached promised products. In the [control cases](../../../../../../CONTROL.md#cases-every-proposed-transfer-must-survive) a red source can cancel one red sink, a crossing two-cycle can change both gross crossing counts, and mixed endpoints can give signed difference one. No equality is imposed from such a count. The step from general Boolean gates to low bond remains open. There is no separation for the full promise and no conclusion about computation time for search.

**Next decision.** Test the selectable-path family against a bank of shared ternary linear forms of unrestricted depth followed by products and unrestricted linear recombination. First allow a linear number of wires in the linear forms, with a linear number of products and arbitrary final coefficients. Such a bank can have the required routing capacity. It can also have many mixed coefficients with few physical computations. Does the minimum binary rank on some reached restriction still exceed every fixed polynomial for $`t=o(r)`$? The test should allow the designer to choose the forms and the tree. It is separate from asking for a better implementation of the fixed Walsh probes.

## A small certificate using only the specified entries

On four matched sites with masks on, the bit is equality of two four-bit words. Take the two ternary probes $`(x-y)^\top M(x-y)`$, for

```math
M\in\left\{
\begin{pmatrix}0&2&2&2\\2&1&2&2\\2&2&1&2\\2&2&2&0\end{pmatrix},
\begin{pmatrix}2&1&1&2\\1&1&2&2\\1&2&0&1\\2&2&1&2\end{pmatrix}\right\}.
```

Each expands as a sum of functions of at most two records. Both have all off-diagonal coefficients nonzero. The two matrices, their sum and their difference have ternary ranks $`4,4,4,3`$. Index words by integers zero through fifteen in lexicographic order with most significant bit first. Exactly 50 cells reach the joint zero. No three rows have three common reached columns.

The minimum binary rank at this response is **three**. The reached off-diagonal zeros contain the cycle $`3,8,5,6,9,3`$ in both directions, with ones required on the diagonal. In a factorization of width two the two neighbouring rows at any vertex are nonzero vectors annihilating that vertex's nonzero column. In the binary plane they must coincide. Stepping by two around an odd cycle identifies all the rows, contradicting a diagonal one. This lower bound allows different row and column factors. For the upper bound, use equality of the following three-valued labels as the completion.

```text
0 0 1 2 0 1 0 0 0 1 2 1 1 1 0 0
```

Every off-diagonal reached pair has distinct labels. A one-hot encoding gives rank at most three. This finite example tests the use of zeros that need not all belong to a common rectangle. The asymptotic result uses its own construction.

## Replay and status

Run [the finite audit](audit.py) from the checkout with Python's standard library.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-transcripts
python3 -B "$ticket/audit.py"
node graph/github_math.cjs "$ticket"/*.md
```

* With one order and one site the circuit uses 15 vertex bits. The audit evaluates the printed tables on all 131,072 potential tails over four parameter settings. It checks that the complete mutual edge set equals the specified path. It also checks the canonical paths of 512 two-order instances and 13 schedules with all 48 orders. These last tests concern the schedule only.
* The general clock compilation is checked on 256 settings of the two-input direct network, including simultaneous arrivals, and 64 settings of two disjoint length-two paths with tied enables and output tests.
* All 65,536 possible supports between two groups of two sites on each side pass the common-offset deletion test.
* The four-site certificate is checked directly. The Walsh formula is checked on every length-eight Boolean input. The direct pair sums, zero-response diagonals and filtering identity are checked on 4,096 pairs of one-hot words in three pairs of four-slot blocks. These small computations give no sampling or expansion guarantee at asymptotic sizes.

Pinned Lean replays and the remaining hand proofs are specified separately for [groups, prefix equality and the rank price](proof.md#formal-coverage), [gate thresholds](wires.md#scope-and-checks), [the binary filter](dense.md#charge-the-forced-zeros-together), [block colouring](routing.md#boundary-of-the-implication) and [public equality transcripts](capacity.md). All are producer checks. The formal statements take the listed algebraic or finite combinatorial hypotheses as inputs. No complete proof of the printed construction or the unrestricted implication is claimed in Lean.

## Exposure and comparisons

I produced the preceding common-tree, paired-feature, ternary-test and reached-rank analyses. Before comparing this ticket against prior results, I predicted failure of a general transfer and identified dense unrelated equations with cheap completions as the competing possibility. The results establish only the scoped obstructions above. The proof and finite checks come from the same investigation. Independent review and priority remain open.

The main comparisons are [the earlier reached-rank result](../bit-reached-rank/proof.md) at `e34a0292db91d516237b1c41cb8b847b8d03a2b4` and [its all-cut limit on rectangles](../bit-reached-rank/tests.md#no-large-fully-reached-rectangles-across-any-cut) at `dfb324f053c5abc5e8a2c25ee075e914b1bb98f7`. The earlier one-trit bound and common subspace restriction are algebraic hypotheses on the trits. The new resource arguments use the structure of a joint computation, without assuming a proportionality relation among its mixed matrices. The earlier all-cut construction still leaves the rank of its particular random trits unresolved.

For the two-field issue, consider the binary completed matrix and the ternary transcript indicator on a square of $K$ reached diagonal labels after mask selection. They have nonzero diagonals and disjoint off-diagonal supports. If the ternary rank is $h$ and $`L=\log_2(h+1)`$, [Peng and Wu, Theorem 1.1(iii), revised 7 December 2026](https://hexagonmath.org/pdf/2612.00564v1#page=2) would give

```math
(\log_2 K)^2\le 9\max(D,L)L .
```

On $k$ matched sites at $`t=o(k)`$, grouping monomials of the indicator of degree at most $`4t`$ by their row part gives $`h\le\sum_{j=0}^{\min(k,4t)}\binom kj`$. Thus $`L=o(k)`$, using $`\sum_{j=0}^{d}\binom kj\le(ek/d)^d`$ for $`1\le d\le k/2`$, and $`K\ge2^{k-4t}`$ yields $`D=\omega(k)`$. This is consistent with polynomial bond. The displayed two-field estimate alone does not imply the needed superpolynomial bound. This comparison is with a recent preprint. None of the proofs here assumes its validity.

Program and cumulative semantic searches included partial matrix rank, completion, shared transcripts, matching vectors, prefix parity and circuit rigidity. The history index reported possible staleness. Academic searches covered these operations along with structured DNNFs, rank width, good codes, superconcentrators and read schedules. Local coverage was arXiv 316 through 25 December 2026, S2AG CS from 10 November 2026 and Crossref-to-arXiv from July 2026, all partial. Primary statements and locators are linked at the corresponding steps.

* For crossing matchings the comparison uses Bova, Capelli, Mengel and Slivovsky, arXiv `1411.1995` v3, Lemma 3. For shallow encoders it uses Drucker and Li, arXiv `2402.00378` v1, Theorem 1.2 and the [conference record](https://doi.org/10.1007/978-3-031-49193-1_30). These use different output or circuit conditions. The displayed quantitative corollary for selectable paths invokes their Theorem 4.3 directly on an auxiliary graph, using Definitions 2.1 and 4.1. It imposes no code distance condition on the bit. For [Pudlák's original paper](https://doi.org/10.1007/BF01215351) the local graph found citations but no references. The publisher's preview supplied the abstract. The precise graph statement used here was checked in Drucker and Li's preprint.
* The binary filter uses the same-field product argument of Lubetzky and Stav, arXiv `0806.1919` v1, Claim 2.5. Local citation and reference searches included the [FOCS identifier](https://doi.org/10.1109/FOCS.2007.48) and [journal identifier](https://doi.org/10.1109/TIT.2009.2023702). The two editions have different index coverage.
* For routing and segmentation the primary comparisons use [Valiant, MFCS 1977](https://doi.org/10.1007/3-540-08353-7_135) and [Beame and Machmouchi, CCC 2011](https://doi.org/10.1109/CCC.2011.35). The local graph resolves these conference records but had no S2AG references for the latter. The older [explicit construction record](https://doi.org/10.1016/0022-0000%2881%2990040-4) had no resolved citation endpoint in the lookup.
* Reference and citation queries included the three arXiv numbers above and the associated identifiers where available. A separate published edition of the DNNF comparison, preprint matches for the older proceedings, and an indexed version of the recent dyadic merging result remain unresolved in this comparison. These gaps preclude a priority conclusion.
