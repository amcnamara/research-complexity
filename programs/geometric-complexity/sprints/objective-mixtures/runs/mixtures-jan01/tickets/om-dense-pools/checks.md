# Checks for arbitrary real weights on core extensions

[Proof](pools.md) at `ab75eb34960cfc6992f7499042085ec3e2478f01`. Author evidence for the [direct model](../../../../MODEL.md), with independent review pending.

## Cost on the restricted union

The order $`O(D)`$ is sharp already for the requested one-label family. Every pure price occurs. Fix **one** vertex of any admissible negative body. Subtract the zero word's column there from the columns for $`s=t=0`$ and just two labels $`i,j`$ set. On pure rows the differences are the functions $`\mathbf1_{\{i,j\}\subseteq A}`$, independent of the body.

These functions are independent by the [layer exchange argument](../om-dense/segments.md#the-width-is-real-but-most-of-it-is-visible) at `ba570853c34418fbcf763174913c108e2cc76a42`. Indeed, for $`r\ge2`$ compare two $r$-sets exchanging $i$ and $j$ in a vanishing linear combination. The differences of incident coefficients sum to zero on every $`(r-1)`$-set outside the pair. They are equal by a further exchange and then zero, since $`1\le r-1\lt k-2`$. Thus all coefficients agree, and evaluating on any mask makes them zero. Ordinary rank forces joint width at least $`\binom k2=\Theta(D)`$. This applies to either union in the proof. It uses no lower bound for any other price.

The lift and all column vectors are fixed before any mixture is specified. The factors are exact over the reals. Product interpolation of a fixed preimage is a convex combination, with no observation of the row and no error. The cost counts inequalities plus width, with equations, real magnitudes and the lengths of column descriptions free. In particular (4) uses powers of two. Large constants in the number of alternative lists are harmless for this cost.

## Reproduction

From this directory run `python3 -B pools.py`. The [finite tests](pools.py) use exact integers or fractions. The weight denominators are common within each row.

* 891 rows with 34,588 positive mask entries passed the checks of the majority, last weight, residual marginals, assignment of the **whole** law and payment at the three gaps. The gaps were charged in 735, 151 and 98 rows respectively. The tests include zero, absorbed and pure contributions, tied weights and numerators differing by one at scale $`10^{100}`$. The proof covers arbitrarily close real weights.
* The 48 [same-support tests](../om-dense/repair.md#a-small-weight-change-restores-a-common-negative-optimizer) at $`r=32,t=8`$ use all 16 last masks, equal anchor weights and both orientations of the half-up half-down shift. In units $`1/(64kt)`$ the last weight is $t$ and the anchor weights change from $`64k-1`$ to $`64k-1\pm t`$. The earlier failure used a different prescribed body.
* Label examples here use indices starting at zero. For core $`\{0\}`$, pair weights 5 and 3 on $`\{1,2\},\{3,4\}`$ and last weight 3 on $`\{1,6,7\}`$, the two frequencies $`p_0=p_1=8/11`$ coincide. Conditioning on missing label 0 still isolates the last mask. For the same core and weights 40, 2, 1 on $`\{1,2\},\{1,3\},\{2,4\}`$ plus 10 on $`\{1,2,5\}`$, all four conditional patterns occur. There were 1,516 coverage tests in total, including 625 synthetic repeated-pattern lists for (4).
* The local algebra of (8) passed 73,728 identities on four coordinates, including 34,816 predictions overlapping the extra labels. Each possible remaining set is tested separately by linearity, in every mode. This is a check of the identity, independent of the scaling $`k=3r`$.
* For (7) a separate four-maximum example uses the rows on the three masks $`\{0,1\},\{0,2\},\{3,4\}`$ with $`r=2`$. All 81 columns formed by choosing either endpoint or the midpoint at each split are fixed before the seven rows. All 567 support identities hold, the support is attained on each row, and 81 fractional splits at binary terminals also check the residual charge. The all-vertex assertion for the whole family is proved by telescoping at **any** preimage in sections 4–5 of the proof.

To check [Pools.lean](Pools.lean) from the repository root with the pinned Lean 4.19.0 and adjacent Mathlib build, run

```sh
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true \
  ../programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-pools/Pools.lean
```

All nine theorems passed. Each `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound`. The lemmas prove the finite disagreement bound, binary clipping, the boosted maximum given score separation, exact last weight given a missing coordinate, the third group estimate (even $`6\gamma_j`$), the added hit identity, summation by incidence, payment and fractional terminal accounting. The four-pattern count, successful path through the bins, grouping, physical projection, combined factorization and total size remain written arguments. The [earlier independent check](../om-check-patterns/review.md) at `ed91402ecaccf0d4e955e51fd655cd6822818b95` covers its bounded-pattern statement only.

## Comparison and limits

The closest internal comparisons at `c9e4ddef8ada2220513290f1a20f8a72733c434b` are [repair](../om-dense/repair.md), [private labels](../om-descent/private-labels.md) and [profiles](../om-descent/profiles.md). The first body fails on the shifted weights. The second result needs an integral grid and a private label for each supported mask. The third pays for a bounded number of membership patterns. The present proof uses the common core with at most two remaining labels and one exception. The concurrent [order blend](../om-outer-blends/blend.md) at `507eaa6622873313af799eb2a5679e973fc72a88` adds two arbitrary masks to the specified convex stage family at cost $`O_L(D\log D)`$. Its premise on the rest of the row is different.

For context, [Faenza, Fiorini, Grappe and Tiwary, v3, p. 2](https://arxiv.org/pdf/1105.4127v3#page=2) recall Yannakakis' theorem identifying extension complexity with nonnegative rank of a polytope slack matrix. Here the cost also charges the chosen negative body, and its actual deficits enter a restricted joint table. Sections 4–5 show these entries directly.

The internal semantic index returned the earlier repair and had a stale shard warning. The academic comparisons used weighted sunflower, nonnegative rank, extended formulations and nested polyhedra queries. Local coverage included arXiv updates through 2026-12-29, S2AG CS v2 dated 2026-11-10 and Crossref/arXiv coverage from July 2026. Reference and citation checks for [the preprint](https://arxiv.org/abs/1105.4127) and [journal DOI](https://doi.org/10.1007/s10107-014-0755-3) gave incomplete coverage, including six incoming S2AG records and no outgoing S2AG references for the preprint. The journal and preprint editions were not fully reconciled. Priority remains open.

The first unpaid step toward larger families is keeping the predicted losses at quadratic cost for arbitrary triples of remaining labels. Merely listing all triples would exceed that budget. This is a limit of that list only. No claim follows for arbitrary mixtures, for several orders together or for the unrestricted price.
