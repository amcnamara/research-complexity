# A near-linear price for the full letter comparison

**SHIFT · candidate.** Yes. Let $N,L\ge1$ and take arbitrary binary linear maps $`P_i:\mathbb F_2^N\to\mathbb F_2^{d_i}`$ of alphabet sizes $q_i=2^{d_i}$. Put $D=\sum_i q_i$, $B=\sum_i(1+d_i)$ and $b=\min(N,B)$. On **all ordered pairs** of input words, including identical pairs, let $H_N$ be ordinary Hamming distance and $K$ the fraction of letters on which the two words differ. Then

```math
 \mathrm{rank}_+(H_N-K)\le
 O\big(D+(N+B)\log_2(2b)\big)
 \le O\big((N+D)\log_2(2N+2D)\big).
```

[The proof](unit.md) uses a single exact nonnegative real product with $O(\log(2D))$ bits per rational factor entry. The same width estimate holds for any nonnegative letter weights of total one, allowing real factors. The unit coefficient is optimal uniformly since one input edge may change every letter.

## Why the coefficient survives

For a two-bit projected letter, keep one more bit recording total input parity. Charge one on opposite parities and $3/2$ times the projected disagreement on equal parities. The result is a distance on eight points.

On the equal-parity branch, signed sums of input bits adjusted by that parity can be divided by two **before** taking squared differences. Use one random sign per input and projected letter, shared by its four characters. The adjustment changes the four final parity bits by a common flip. Two still disagree on unequal labels, and any excess on equal labels costs at most eight products. The quadratic budget now has diagonal $3/4$ and room for an exact rounded completion.

For each large letter a short list of two-bit projections detects at least two thirds of every nonzero difference. Thus the factor $3/2$ pays the full original disagreement. The eight-state distance combines input blocks by its triangle inequality. After all merges the remaining excess depends only on the original letter and one bit, so it costs at most $2q_i$ terms once per letter.

This handles arbitrary coincidences and splits of the input columns between letters. [The supervisor's one-letter control](control.md) also works by first grouping equal columns. Three four-symbol letters already exhibit an odd shared incidence count that precludes a single direct signing of the character supports on the full cube. That obstruction does not apply to the parity branches.

## Consequences and boundaries

* **Correction.** On the full accepting by rejecting cut of any nonconstant Boolean predicate, an exact product for $K-\delta J$ now gives one for $H_N-\delta J$ at **the very same shift** by adding the comparison. This replaces the $4ND$ forward price in [the linear-label correction](https://github.com/amcnamara/research-complexity/blob/419a3888fa77884fb79a5a0592cc85f4a5811c9e/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-gram/transport.md). Finding the correction is a separate issue.
* **Lookups and gates.** [Equation (6)](costs.md#thresholds-using-all-the-letters) covers a DAG of $G$ real threshold gates with arbitrary score tables on these letters, including repeated uses. The additional cost is $2D+4G$ and the shift is the reciprocal of the sum of the propagated table oscillations. Neither producing the letters nor describing the tables is declared free in ordinary Boolean gate count.
* **Evaluation.** For typical lists of $N$ four-symbol letters with independent nonzero column symbols, [the scalar mismatch count](costs.md#a-scalar-output-can-cost-many-ordinary-gates) requires $`\Theta(N^2/\log N)`$ two-input Boolean gates. So even outputting all normalized row factors to the specified logarithmic accuracy for a near-linear width product needs $`\Omega(N^2/\log N)`$ gates, although the width itself is $O(N\log N)$. This concerns a random family and a joint evaluator. It gives no lower bound on the shifted minimum of an explicit predicate.

## Comparisons

The [weighted binary calculation](https://github.com/amcnamara/research-complexity/blob/21b8aa3b209a019f99d1113290f03e2ad2b6d46b/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/weighted.md#weighted-affine-comparison) suffices for $H_N-K/2$ by expanding each letter in binary characters. For surjective four-symbol letters even arbitrary bit disagreements of total weight one cannot dominate $K$ pointwise, by [averaging over input pairs](costs.md#corrections-and-other-alphabet-costs). [The independent review](https://github.com/amcnamara/research-complexity/blob/3c64f224105a661dbfc745cc855d43ea69c05743/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-review-nine/review.md) covers the earlier uniform binary endpoint only.

[The common approximation](https://github.com/amcnamara/research-complexity/blob/d452e91a20db1ccc7d93b80254c51e6e1f4f829f/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal/tree.md) constructed a special list controlling collisions everywhere. Here the original list is prescribed and its collision frequency may be one. [The metric comparison for odd cuts](https://github.com/amcnamara/research-complexity/blob/6a7d03a7c7233a05e250eeb46a73914b467e205d/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-joins/attenuation.md#metric-comparison) concerns the simultaneous system of triangle inequalities against cuts on an expanding ground set. Each merge here uses one fixed eight-element group.

The use of short projected lists is the usual distance idea behind [one-way equality tests, Fact 27](https://drops.dagstuhl.de/storage/00lipics/lipics-vol360-fsttcs2025/html/LIPIcs.FSTTCS.2025.37/LIPIcs.FSTTCS.2025.37.html). Here every projection remains in the exact product and the excess is paid jointly. [Drucker and Li, v1, Theorem 1.1](https://arxiv.org/pdf/2402.00378v1#page=2) bound wire cost and depth of suitable encoders, while our gate count concerns arbitrary prescribed lists. [Hrubeš, Lemma 6](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6) supplies the squared-distance folding precedent. [Hrubeš, Theorem 2.3](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) relates Boolean circuit size to the minimum over positive shifts on a predicate cut. The new comparison is an upper bound at one prescribed coefficient on the whole square.

## Verification and status

Run the commands below in this directory. Lean used version 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` on `LEAN_PATH`.

```sh
python3 -B control.py
python3 -B joint.py
python3 -B application.py
for f in Letters Round Costs; do
  lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$f.lean"
done
```

[Control](control.py) checks signed orthogonality through 512 symbols. [Joint replay](joint.py) checks all 24,596 ordered pairs over five examples. These include a fully saturated three-letter, four-symbol list and unequal weights with alphabets of size 16, 2 and 4. The example lists are short and checked directly, independently of the sufficient asymptotic list lengths. [The application tests](application.py) check the projection boundary, shared gates, truncation and scalar Walsh support. All use [integer product routines](products.py). The 15 declarations in [Letters](Letters.lean), [Round](Round.lean) and [Costs](Costs.lean) use at most `propext`, `Classical.choice` and `Quot.sound`. They check selected algebraic and inequality steps. The simultaneous existence arguments, total cost, probability bounds and gate-count proofs are by hand.

The review of prior work covered the shared program and public indexes, sampled identifier searches and references under available DOI and arXiv records, and the linked primary texts. Key queries covered Hamming metrics, parity projections, nonnegative rank of distance matrices, small bias and equality testing. S2AG CS v2 from November 10, 2026 has limited CS-to-CS coverage from 2020 and abstracts from 2018. The offline arXiv window ran through December 25, 2026 and the Crossref-to-arXiv mapping through July 2026. These searches can miss other names, editions and new or unindexed results. Priority and independent verification of the present theorem remain open.
