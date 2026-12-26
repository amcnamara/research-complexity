# Exponential support and an exponential integer replacement cost

[Surplus obligation](../../../../../../OBLIGATIONS.md) · [Unrestricted argument](restriction.md) · [Prior theorem transfer](direct.md) · [Integer constructions](overflow.md) · [Resource comparison](cost.md)

**Decision · yes, even the empty-row terms alone require exponential support.** Take the full Boolean $`2n`$ by $n$ board. Use a single vector of real coefficients on conjunctions refining empty rows, same-hole collisions or within-row pairs. Both literal signs are allowed, with arbitrary degree and no invariance, auxiliary variables or approximation. The vector must equal one pointwise. Support counts distinct nonzero masks after merging. Mass sums absolute coefficients.

| Resource | Result for this family |
| --- | --- |
| Support over the reals | $`2^{\Theta(n)}`$. The lower bound already applies to equality only on partial matchings. |
| Real mass | $`(3\sqrt\pi/2+o(1))n^{5/2}`$ by the [earlier comparison](../ge-check-eight/review.md). Only its elementary upper bound is needed here. |
| Integer mass | $`2^{\Theta(n)}`$, even allowing every term to change. Thus the ratio of the two optimal masses is exponential. The functional upper uses distinct masks and unit signs. |
| Explicit encoding | Both integer and rational lists need $`2^{\Omega(n)}`$ entries and have $`2^{O(n)}`$ bit upper bounds. At polynomial rational mass, exponentially many coefficients require $`\Omega(n)`$ bits apiece as reduced fractions. A common denominator with $`O(n)`$ bits suffices. |
| Degree | The lower bound on support allows degree $`2n^2`$. The first-overflow integer lists have degree at most $`2n^2/3+8n`$. The real vector counted here has full degree. The [previous ticket](../ge-surplus-degree/verification.md) gives minimum feasible degree $`2n`$ and a separate polynomial-mass upper at degree $`n^2+3n`$. |

This resolves the unrestricted support decision. It leaves the optimal exponential rates open. The separation is by **absolute mass** on the same board. There is no small explicit binary list in this example.

## Argument, controls and scope

* [The planted restriction](restriction.md) simultaneously permutes an isolated matching and a sparse graph on the unused rows and holes. A surviving mask needs many disjoint free cells. Its negative cells also risk killing it at a planted one. The expectation and exchange bounds for the same statistic cover every mask size. Sparse restriction alone fails for the all-negative mask. The previous [fixed-live-hole test (10)](../ge-surplus-degree/support.md) at `862fa2450a5757a409f13fe3e07500c0e1ce6c72` fails on a mask excluding every live hole. Replacing exact equality by coverage permits the polynomial list of all bare violations.
* [The direct deduction](direct.md) uses the **whole** vector and formal complementary variables to invoke a known polynomial calculus resolution size lower bound. It applies at every degree. The separate empty-row proof uses a degree theorem on the sparse residual domain and avoids accounting for any of the original pair terms.
* [The two first-overflow lists](overflow.md) use the same split in opposite directions. The functional list can stop and pay a within-row pair when the row hits both sides. The plain version splits rows and gives an empty hole a third continuing branch. At $`64`$ holes their raw lengths require $`127`$ and $`154`$ bits respectively. These are the binary lengths of the **counts**. [The pinned one-axis implementations](../ge-primal-actions/single.py) use $`236`$ and $`262`$ bits on $`65`$ rows and $`448`$ and $`328`$ bits on $`128`$ rows. The new lists use the first $`65`$ rows and give up those symmetry guarantees. Comparing raw occurrences cannot decide optimal merged costs.
* [Precision and pricing](cost.md) count which masks merge in the reciprocal identity. Its least common denominator is $`\mathrm{lcm}(1,\ldots,2n-1)`$. At each fixed $n$ multiplying through by that denominator changes the right side. The integer identity in (9) keeps the target one.

## Exposure and attribution

I recorded the prediction before testing at starting revision `8a6bbfcbc474a0b1232e1460db0039790e3681e3`. I had written the earlier degree, padding, group and full-cube work, and had seen sparse polynomial calculus leads and a rectangular matching restriction. I predicted that exponential support would persist and proposed testing a sparse expander after partial assignment. The competing case was an intermediate mask with both many completions and a good chance of surviving a partial matching. The proof in (2)–(3) addresses both effects with one random placement.

**Known implication.** The [graph result in the 2015 preprint, Theorem 4.9](https://arxiv.org/pdf/1505.01358v1#page=20) is [Theorem 5.8 in JACM 71(6), article 37, November 2024](https://doi.org/10.1145/3675668). The complete-board Theorem 5.9 treats one surplus row. We check the graph hypotheses afresh with $`2n`$ rows for the direct proof and with $`2n-q`$ rows against $`n-q`$ holes for the empty-only proof. The sparse graphs have degree six on the row side and a linear unique-neighbor range. The variables, polarity, pair sources, field and charged monomials are matched in [the transfer](direct.md). [Braulov, Filmus and Smal, v1, 22 December 2026, Lemma 3.1](https://arxiv.org/pdf/2612.37676v1#page=10) supplies the sparse formalization. The proof here includes the quadratic bound over the reals. Their unweighted Corollary 3.2 alone would not suffice. The [parallel full-list calculation](../ge-primal-actions/arbitrary.md) at `83395b406d5b1e3b5216fb8df6889cfbe5b199fb` also gives this known consequence. Neither duplication of this implication nor authorship of earlier benchmarks counts as independent review.

[The plain constructions](../ge-primal-actions/single.md) at `383308e24364d7e694154972f7a6edaefafa63d7` already give exponential integer upper bounds with either single action. [The rates](../ge-primal-actions/support.md) at `2a8610beeb92b1225a7ecf5d9209c85c3a5f28e5` require closure of support under an axis to bound the list itself. They play no role in the unrestricted argument. [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9 and 13, Proposition 12, §4 and Appendix B Theorem 29 supply the model, surplus question and plain upper comparison. [Tripodo, v1, 27 November 2026](https://hexagonmath.org/2611.01187v1), Proposition 14 and Corollary 16 supply the functional polynomial construction and context. Its corrected leading price is recorded at `1f8e9beb7eb49563fc90a5f8b2ceae552a44a402` and reviewed at `18a4fce018db13d4aa7393dfa7f1f1cd96a1b0b7`.

**Priority remains open** for the stronger empty-only bound, ordered constructions and precise cost comparisons. I searched the program, semantic and academic indexes under functional pigeonhole, graph expansion, PCR size, negative literals, support, weighted hitting and Nullstellensatz, and checked primary texts and recent web results. Historical vectors were stale for part of the search. The local S2AG computer science subset is dated 10 November 2026, Crossref links July 2026, and arXiv metadata through 25 December. The graph paper returned 23 S2AG and 25 OpenAlex citing records with overlap and no local outgoing references. The [2022 pigeonhole preprint](https://arxiv.org/abs/2205.03577) returned 27 S2AG references and one indexed citation. The CCC and ICALP conference DOIs and the December Hitting preprint lacked resolved S2AG citation keys in these lookups. Recent references and other editions may be missing.

## Reproducibility

* [Restriction](restriction.py) checks all 352 compatible off-row masks at four rows and two holes with a fixed empty source and 24 distinct placements. It also tests 14 profiles against 540 placements, including hubs, large negative masks and both signs. It checks the projection on all partial matchings for two small rectangles. These finite templates test the statistic and algebra, without assuming the asymptotic expansion constants at small sizes.
* [Formalization](pivot.py) reconstructs exact formal polynomials from 2,187 generated identities and two rational pigeonhole examples. [First overflow](overflow.py) checks full truth tables through the used $`5`$ by $`4`$ board, legality, counts and merging through $`n=7`$, the functional reconstruction and raw recurrences through selected sizes up to $`n=256`$.
* [Rational pricing](cost.py) checks all boards through $`n=3`$, all merged terms through $`n=7`$ and binomial and denominator calculations at further sizes through $`n=128`$.
* [Matching.lean](Matching.lean) checks coefficient recovery on down-sets and loss from deleting endpoint labels. [Pivot.lean](Pivot.lean) checks (4) and the integer sparsity budget. [Overflow.lean](Overflow.lean) checks (7), the terminal identity and degree arithmetic. All eleven declarations print only subsets of `propext`, `Classical.choice` and `Quot.sound`. The global reductions, application of the graph theorem, concentration, recursion, uniqueness, asymptotics and bit counts remain hand proofs.

Use Python 3, the repository Lean 4.19.0 pin and built Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The following commands replay the evidence from the repository root.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-unrestricted
(
  set -e
  for f in restriction pivot overflow cost
  do
    python3 -B "$d/$f.py"
  done
  (
    cd lean
    export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
    for f in Matching Pivot Overflow
    do
      ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
    done
  )
  git show 383308e24364d7e694154972f7a6edaefafa63d7:"$(dirname "$d")/ge-primal-actions/single.py" | python3 -B -
  node graph/github_math.cjs "$d/"*.md
  node --test graph/test_markdown_math.cjs
)
```

## Next decision

Ask for an independent test of the empty-only result on mixed masks with many fixed negative cells meeting a common hole, and check whether a child correction can be confused with a parent empty row in the reconstruction. Any sharper support rate should keep the support unrestricted, or state the closure assumption separately. The known full-list deduction already decides exponential order.
