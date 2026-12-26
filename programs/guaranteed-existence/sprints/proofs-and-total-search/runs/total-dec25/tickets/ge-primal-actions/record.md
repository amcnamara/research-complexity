# Two single symmetries are affordable, their combination forces factorial support

**PRIMAL transfer to the [surplus obligation](../../../../../../OBLIGATIONS.md) · candidate for independent review.** On either the $`(n+1)\times n`$ or the $`2n\times n`$ Boolean pigeonhole board, one can keep **all row permutations** or **all hole permutations** at integer mass $`2^{O(n)}`$. Keeping both independently forces at least $`2^{\Omega(n\log n)}`$ terms and that much integer mass, even with no degree cap. One appropriately coupled rotation already suffices alongside the other full group. One can also add exponentially many independent swaps to a full action and still pay singly exponential cost.

## Cost comparison

Use one exact signed list on all Boolean boards with $`n\lt m\le2n`$. Each term fixes an empty row, a pair sharing a hole or, with functionality, a pair sharing a row. Allow any additional positive and negative literals, charge every fixed cell and merge across all sources. There are no auxiliary variables, accuracy parameters or promises. Support is the number of nonzero merged terms. Mass is the sum of their absolute coefficients. Support closure requires the whole orbit of each such term. Invariance also requires constant coefficients on it.

| Constraint in the functional model | Minimum integer mass and support, separately | Integer degree |
|---|---|---|
| Arbitrary | $`2^{\Theta(n)}`$ | Minimum $`2n`$ |
| All holes | $`2^{\Theta(n)}`$ | Minimum $`2n`$, with mass at most $`(3n+8)n!`$ there |
| All rows | $`2^{\Theta(n)}`$ | Greater than $`mn/2`$, exactly $`mn`$ when $m$ is a prime power |
| Both | At least $`2^{\Omega(n\log n)}`$, at most $`2^{mn}`$ | Same stated lower bounds as for rows |

The minima in different columns need not occur on the same proof. The unrestricted-degree integer bounds in the middle column also hold in the plain model. The support lower bounds apply to explicit binary lists, irrespective of coefficient height. The single-axis upper bounds use $`O(n)`$ bits per merged coefficient and $`O(mn)`$ bits per dense mask.

* **Single actions.** [The row and hole constructions](single.md) at `383308e24364d7e694154972f7a6edaefafa63d7` handle the entire overloaded side and the product of mixed-hole events, respectively. [Permutations inside parts](parts.md) at `5f43d99e34b4768aa9bed20160935c1733570748` retain a full axis and arbitrary permutations within named opposite parts of size at most $b$ at price $`2^{O(bm)}`$.
* **Closed supports, arbitrary real weights.** [The completion argument](support.md) at `2a8610beeb92b1225a7ecf5d9209c85c3a5f28e5` forces empty-row support at least $`2^n/(n+1)`$ under rows and $`(2^{n+1}-1)/(2(n+1))`$ under holes at one surplus. At twice as many rows the respective bounds are $`2^n`$ and $`(4/3)^{\lfloor n/2\rfloor}`$. The test even bounds the size of the closure of an arbitrary support. A matching completion can use a negative cell. Forgetting those cells would invalidate the argument.
* **Degree.** [The degree profiles](blocks.md) at `447acdc8d932a63e49e680f329805e8bee583ea3` give the support lower bound $`n!(n/(D-n))^n`$ at cap $`D\ge2n`$ for either closure. At hole symmetry the logarithms of support and mass, real and integer, each equal $`n\log(n^2/D)+O(n)`$. The [surplus mass lower bound](../ge-surplus-degree/width.md) at `630d0afc5f1a1e5fd9e7af1756c500c24d6f0719` already forces factorial mass at linear cap without invariance. This is why the comparison in the table uses unrestricted degree.
* **Joint action.** [The fixed-column criterion and layered inputs](action.md) at `0a53e5ee263d0f569cda090216ab3b379c75536d` give the factorial separation for every surplus. The argument needs a large orbit for **every** fixed active refinement, with no named source retained. Using one common hole fails this test. Full joint invariance is sufficient, and the evidence distinguishes several smaller groups without classifying them all.
* **Reals and common denominators.** [The joint functional list](rational.md) at the same revision achieves support $`2^{O(n)}`$, denominator dividing $`\mathrm{lcm}(1,\ldots,m)^2`$ and the known order of mass. Real mass is unchanged by averaging. The [one-surplus order](../ge-check-six/review.md) is $`\Theta(n^2 2^n)`$. At $`m=2n`$ the [sharp comparison](../ge-check-eight/review.md) is $`(3\sqrt{\pi}/2+o(1))n^{5/2}`$. At this second board even one closed axis forces at least linear denominator bit length for polynomial mass. Under both actions even subfactorial mass requires $`\log_2 L\ge n/2-o(n)`$ for the common denominator $L$. In the plain case the real mass is exponential at both board sizes by [Tripodo, v1, Theorems 1–2 and Corollary 5](https://hexagonmath.org/pdf/2611.01187v1#page=1).

## Prior results and independent status

I wrote the [ordering parent and the original paired example](../ge-primal-integral/symmetry.md) at `957e18ece95a824199682a4d806969a73fbb4373`. At the initial checkpoint from `c1b8b70df6972639874e9df075e5420a55a7995b` I predicted the joint lower and singly exponential single-action upper bounds. The competing possibility was a divisibility obstruction across multiple inputs even with one axis fixed. The new single-action constructions decide that test. The receiving obligation is the cost of pigeonhole proofs as the surplus changes. No new ordering bound or general rounding algorithm is inferred.

**Shared literature deduction.** The [whole-list support comparison](arbitrary.md) at `83395b406d5b1e3b5216fb8df6889cfbe5b199fb` and the parallel [SURPLUS record](../ge-surplus-unrestricted/verification.md) at `8efb2165427260a5199ea0a8a669903801bc1ce9` both use [Mikša and Nordström, JACM Theorem 5.8](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=38) and [Braulov, Filmus and Smal, v1 Lemma 3.1(a)](https://arxiv.org/pdf/2612.37676v1#page=10). The graph theorem is Theorem 4.9 in the preprint. The complete-board Theorem 5.9 addresses one surplus. The graph hypotheses and formal twin completion are necessary steps at twice as many rows. Treat this implication as shared prior work. SURPLUS separately gives a stronger candidate for unconditional empty-row support at twice as many rows and smaller nonsymmetric first-overflow counts. The explicit one-axis rates and (9) do not use those claims.

**Closest constructions.** [Potechin and Zhang, ICALP 2024, Definitions 5–9, Proposition 12 and Appendix B, Theorem 29](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=17) give the cost conventions and the plain upper bound. In the induction on p. 18 they take an initial segment on the overloaded side. [Tripodo, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6) supplies the reciprocal and line-count method used for (15).

[Dawar, Grädel, Kullmann and Pago, MFCS 2025, Example 6 and `6.3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol345-mfcs2025/html/LIPIcs.MFCS.2025.40/LIPIcs.MFCS.2025.40.html) give a related orbit obstruction and a rational symmetric linear IPS upper bound. Their [workshop table, PDF p. 16](https://www.cst.cam.ac.uk/~btp26/slidesPC25workshop.pdf#page=16) updates the circuit upper bound to polynomial. [Zhou, 23 December 2026, v2 Theorem 1](https://hexagonmath.org/pdf/2612.06604v2#page=2) proposes a cubic total gate count. Those proofs use row-sum equations, formal placeholders and symmetric arithmetic circuits. Our charge is the explicit coefficient vector of literal refinements of violations, merging even terms justified by different sources. The circuit bounds do not price that vector.

**Priority open.** Searches of program records, papers and local history used pigeonhole, symmetry, total coefficient size and Nullstellensatz. Local history vectors were stale. The academic graph used the 10 November 2026 S2AG CS snapshot, July 2026 Crossref links, arXiv metadata through 25 December and selected OpenAlex updates. Citation and reference queries used arXiv 2205.03577, 2504.16820, 1505.01358 and 2612.37676 and the ICALP, MFCS, CCC and JACM identifiers. The conference identifiers and final preprint in this list lacked resolved S2AG keys. The recent Hexagon manuscripts required external lookup. Version and citation coverage is incomplete. This is author evidence, pending independent review of the new claims.

## Replay and next decision

Run from the repository root with Python 3.14 and Lean 4.19.0. Each note gives the tested sizes and scope.

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal-actions
for f in single support blocks endpoint action rational parts; do
  python3 -B "$d/$f.py"
done
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 for f in Split Errors Sparsity Prefix Rotation; do
   ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
 done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The 19 printed Lean declarations use at most `propext`, `Classical.choice` and `Quot.sound`. They cover the split identities, error counts, pivot and prefix identities, and local rotation arguments. The complete constructions, asymptotic prices, matching extraction, use of the graph theorem and application of the group criterion are hand proofs. Finite checks include full multilinear identities and counterchecks of the lost symmetries.

**Decision.** Prioritize an independent test of the two main single-action recursions and the coupled projection (13), allowing arbitrary extra positive and negative literals. An exact joint upper near factorial order and a criterion for intermediate permutation groups remain open. The obstruction concerns symmetry-preserving integer replacements. It does not give a separation for proofs with small explicit binary support.
