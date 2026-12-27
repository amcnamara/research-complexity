# What the count test can and cannot prove

**Decision.** The [three-bit protocol](https://github.com/amcnamara/research-complexity/blob/8cd51270787ef4dc1d23383f88765115c48cedaa/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/proof.md) handles arbitrary dependent normals, including the full [ordered-pair task](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md). Projection to two binary output coordinates converts a true restriction into membership in a four-element list. For a rank-one error it produces a member a quarter of the time. This leaves a strictly smaller allowance for accidental matches on nonmembers.

The [four-bit pair probe](https://github.com/amcnamara/research-complexity/blob/312495a66ce7521d00505a29e55e4032f14eef98/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/gate_cost.md#four-bits-for-the-linear-restriction-example) and the [independent probe comparison](https://github.com/amcnamara/research-complexity/blob/1c82382ee9d5fcaa24cb3bfdec61486b562eeaf9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/erased_symbol.md#a-simpler-four-bit-upper-bound) check directions in the hyperplane. Here the sender labels the **whole projected map**. The receiver counts the occurrences of its label on the extensions of the projected proposal. The three bits have a joint distribution.

## Why this method uses eight values

Use the same random projection and four-extension procedure as in the proof. Consider any distribution of labels, identical on each map and independent on up to five distinct maps, sampled independently of the projection. The acceptance rule can use the sent label, its occurrence count and independent randomness. Mixtures of these procedures independent of the projection are also allowed. We show seven labels are insufficient **within this method**, including nonuniform probabilities. The lower bound for arbitrary first codes used to prove optimal bit length is the separate six-value bound.

Write $P$ for conditional member acceptance including all thinning and $Q$ for nonmember acceptance. These rates are independent of the actual projected maps. Use a singleton observer set with a table of ones. The local test always passes. Compare a true proposal with one differing by a rank-one map on the hyperplane, with the same fixed legal supplier and reader. The two error requirements imply

```math
P\ge\frac23,\qquad \frac{P+3Q}4\le\frac13,\qquad
\frac35 P-Q\ge\frac8{45}.
```

For a label of probability $x$, let $j$ be its occurrence count. The joint mass of this sent label and count in the nonmember law is $`x\binom4j x^j(1-x)^{4-j}`$. In the member law, replace the factor $x$ outside the binomial mass with $`j/4`$. Indeed, one of the four entries is the sent map and three are independent. The best possible contribution to the last displayed score is at most

```math
F(x)=\sum_{j=0}^4\binom4j x^j(1-x)^{4-j}
   \max(3j/20-x,0)
   \ \le\ \frac1{35}-\frac{x}{40}.
\qquad (1)
```

The maximum gives the receiver every positive contribution and skips every negative one. Summing (1) over at most seven labels and using that the probabilities sum to one gives

```math
\frac35 P-Q\le\frac7{35}-\frac1{40}
=\frac7{40}\lt\frac8{45}.
```

Both score inequalities are linear and survive mixtures. This proves the restricted claim. The argument does not exclude seven values with another encoding.

**Certificate for (1).** Above $`3/5`$ every summand vanishes. On an interval $`[a/80,b/80]`$ below, only indices $`j\ge j_0`$ need be retained, using the linear term inside the maximum. Set

```math
x=\frac{a+bt}{80(1+t)},\qquad
U(t)=7\cdot80^5(1+t)^5\left(\frac1{35}-\frac{x}{40}-F(x)\right).
```

The following are the least of the six coefficients in powers zero through five. Positivity proves the inequality for $`t\ge0`$ and at the right endpoint by continuity. The [integer replay](seven.py) multiplies out the factors and separately identifies each polynomial from six exact evaluations.

| $a$ | $b$ | $`j_0`$ | Smallest coefficient |
|---:|---:|---:|---:|
| 0 | 6 | 1 | 41043808 |
| 6 | 9 | 1 | 22104097 |
| 9 | 12 | 1 | 22104097 |
| 12 | 18 | 2 | 8197792 |
| 18 | 24 | 2 | 8197792 |
| 24 | 36 | 3 | 167477248 |
| 36 | 48 | 4 | 256224256 |

The [independent-normal control](https://github.com/amcnamara/research-complexity/blob/7aad4bcae40470bc477607e9da3d7f19851ba3be/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/independent.md) encodes the word by a sum of per-coordinate labels. The [supervisor's six-value construction](https://github.com/amcnamara/research-complexity/blob/90fd425e508c4a8a246947570935548d04c86dc7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/six_values.md) improves that control for the erased-symbol problem. Both allow three bits in the independent case using a different representation. The failure of seven values in (1) concerns the four-extension count test only. For the full pair task the remaining possibilities for the optimal message alphabet are six, seven and eight.

## Prior work and limits of the comparison

The closest elementary communication subproblem I found is [Bille, Ettienne, Grossi, Gørtz and Rotenberg, v1, Lemma 1, p. 5](https://arxiv.org/pdf/1806.03102v1#page=5), also in the [authors' conference text](https://www2.compute.dtu.dk/~phbi/files/publications/2018cccolcpC.pdf#page=5). The sender has a string and the receiver has a set of $k$ strings. Their public linear fingerprint of $m$ bits gives perfect member acceptance and a nonmember error bound $`k2^{-m}`$. With $k=4$ and $m=3$ this gives only $1/2$. After a projected collision with probability $1/4$, even retaining just two thirds of passing tests would certify only $`(2/3)(1/4+3/8)=5/12`$ false acceptance. That is a limitation of the guarantee. The separate calculation in the [proof](proof.md#why-uniform-labels-miss-the-target-in-this-test) rules out uniform independent labels with a count rule, which is a different model from a random linear fingerprint.

For plain equality, [Jacobs et al., FSTTCS 2025, Corollary 32 and the error convention in Corollary 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol360-fsttcs2025/html/LIPIcs.FSTTCS.2025.37/LIPIcs.FSTTCS.2025.37.html) convert to a one-way comparison with one-sided error, adding the two error allowances. Here the receiver must handle a list with four completions and the projected false input may itself give membership. The projection and the two separate acceptance requirements matter. [Lalonde, Mande and de Wolf, v2, Theorem 1.6](https://arxiv.org/pdf/2107.11806v2#page=4) concern conversion of public to private randomness. The present construction keeps public randomness. [Mitsuya et al., v2, Section 3](https://arxiv.org/pdf/2103.03468v2#page=6) use repeated longest common prefix queries for Hamming distance on compressed strings. That communication pattern allows intermediate answers. Here only one label goes to the receiver.

**Search limits.** I searched the shared program and history index and the academic graph for one-way equality, partial match, erasures, linear sketches, subspace membership and set membership. I also used public searches and checked primary statements. The local and DOI vectors were stale. The graph reported S2AG CS v2 dated 10 November 2026 with citing years from 2020, Crossref to arXiv links from July 2026 and arXiv 316 updates through 25 December 2026. The Bille et al. preprint and arXiv DOI each resolved to one incoming paper and zero indexed references. The [SPIRE DOI](https://doi.org/10.1007/978-3-030-00479-8_7) did not resolve in that snapshot. The citing paper by Mitsuya et al. had seven incoming and twenty reference records under its arXiv ID, with the journal DOI unresolved locally. The equality preprint had three incoming and nineteen reference records. The FSTTCS paper had two and eighteen. These counts measure partial coverage only. Priority is open. The protocol and numerical bounds are direct deductions independent of these external results.

## Replay and verification status

Use Python 3 and Lean 4.19.0 from the repository root. [The script](verify.sh) accepts `MATH_PACKAGES` pointing to the built package directory and checks Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three
python3 -B "$ticket/independent.py"
python3 -B "$ticket/replay.py"
python3 -B "$ticket/seven.py"
sh "$ticket/verify.sh"
```

* [Independent normals](independent.py) checks all differences of two labels in each public coordinate type of the seven-value control and all two-residue tests. It tests independence and the triple relation at sizes three through twelve.
* [Full test](replay.py) sums exact integer masses over all 32,768 ordered label assignments. It checks all four possible member positions and an outside position. For binary domain and output dimension three, translate the true restriction to zero and vary the difference on a basis. There are seven hyperplanes, 64 differences per hyperplane and 64 ordered functional pairs. The 28,672 cases include 9,856 with dependent functionals. The 448 restrictions have ranks zero, one and two with multiplicities 7, 147 and 294. The worst false rate occurs at rank one. Evaluation rank is checked on all 6,884 nonempty subsets of at most five four-bit strings.
* [Seven-value test](seven.py) checks the polynomial certificate above. It uses rational and integer arithmetic throughout.
* [Four.lean](Four.lean) proves the list cardinality after splitting the domain as the hyperplane times a binary coordinate. For unequal maps on the hyperplane it proves the quarter bound by injecting four copies of the colliding projections into all projections. It also checks both error inequalities from the count recurrence. The printed dependencies of the four theorems are `propext`, `Classical.choice` and `Quot.sound` at trust level zero with warnings as errors. The probability law giving the recurrence, the five-wise label implementation, the application to the legal domain and the seven-label obstruction remain hand arguments with finite checks.

**Review decision.** The first independent test should check the four extensions when the two projected outputs are dependent, followed by the nonmember law conditioned on the entire projection. Then check that every zero-gate input still has zero error and that the optimal bit-length inference uses the erased-symbol lower bound on the same pinned domain. The three-bit upper bound is independent of the comparison of optimized message scores used in the chain lower bound. Independent review is pending. There is no change to a class-level claim.
