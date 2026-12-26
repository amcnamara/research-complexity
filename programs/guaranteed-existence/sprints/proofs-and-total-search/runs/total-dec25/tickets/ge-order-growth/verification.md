# ORDER handback · growth beyond every fixed power

**Candidate for independent review.** The [main argument](growth.md) at `121e1d8c9e3aa4d51ec03bffa0349758e22ef145`, using [rank completion](ranks.md) at `34295c8d76d51498e16d900390eeff5eacdbf030`, gives

```math
\sum_W |c_W|\ge n^{(1-o(1))\log_2\log_2 n}
```

for every real identity on the original ordering columns. The two cited revisions suffice for this result. The [placement refinement and support comparison](support.md) at `d09bd087e75798d05c24a083e9fa158db5993650` and the [nested-law converse](nested.md) at `85186e987bb30bdd06592deeacb7e89474d34bcd` are separate deductions. No threshold converse or earlier lower bound is a premise of the main argument.

## What to check

The input has $\binom n2$ Boolean comparisons. There are $n$ minimum axioms and $`C_n=2\binom n3`$ cycle axioms. There are no additional variables or inferences. The test family includes every literal conjunction times a violation, with either polarity, up to all comparisons. It suffices to evaluate one identity pointwise even when a proof includes other terms killed by Boolean evaluation. One mass-one functional $Y$ is used simultaneously against every multiplier expansion. It vanishes on minimum inputs pointwise. For $`L=\log_2 n`$, choose

```math
d=\lfloor\log_2(L/(\log_2 L)^2)\rfloor,\qquad m=2^d,\qquad
s=d-\lceil\log_2(2d+1)\rceil,\qquad r=s-3 .
```

For sufficiently large $n$, the following checks give the claim.

1. The prescribed gap moments extend to a strict order. In particular, test a same-gap double contraction, a short allowable suffix and a tuple whose previous-level entry is zero. A zero right side need not imply pointwise vanishing.
2. Deleting a marked label must preserve the observation common to **both** original row sets. The degree budget covers the number of distinguished labels in the deleted label's gap. In contrast, [one crossing edge](nested.md#a-forced-disagreement-on-a-single-edge) already breaks nesting alone at the least feasible size.
3. The Fourier construction controls the absolute signed mass of a subcube. It does not claim a small sum of absolute point weights on the entire tournament space. After deleting minima the bound is $`K=(m+1)(2m)^{2m}`$, with one fewer row of cancellation available.
4. Given a specified cycle, the endpoints of **one** maximal matching among the other fixed comparisons on outsiders cover those comparisons. An internal test is zero below $r$ selected endpoints, regardless of incoming edges. Above that threshold the disjoint comparisons still wholly in the tail supply the probability bound. Equation (2) of the main argument bounds the absolute mass by

```math
\frac{C_m}{C_n}K\,2^m\left(\frac{4rm}{n-3}\right)^r .
```

The stronger separate estimate (4) replaces the last two factors after $K$ by $`\min\{1,(5(m-3)/(n-3))^r\}`$. Every supporting tournament has all its nontrivial components in a leading block of size $m$. The reciprocal of either error bound is a feasible objective, with no subtraction for approximation. The integer arrays and finite averages give a rational witness with common denominator dividing $`n!2^{\binom m2}`$ before rescaling. The proof is existential and enumeration may be exponential.

For an identity with $a$ nonzero distinct expanded columns and maximum coefficient magnitude $b$ after merging, the lower bound also holds for $ab$. It does not by itself force superpolynomial $a$, binary description length or construction time. It bounds unary multiplicity for integer coefficients. The argument gives no separation of ordinary complexity classes and no answer on general binary-to-unary simulation.

## Checks and their scope

* [Rank replay](ranks.py) checks all stated moment equations through depth five. At depth five there are 225,960 equations over all levels including empty gaps.
* [Shared comparisons](crossing.py) checks two marked rows on each side at 4, 8 and 16 labels and the forced discrepancy of the nested example through 32 labels. The four-label disagreement is intentional.
* [Small independent construction](seven.py) checks 297,360 relabelings and 4,096 incidence matrices by integer sums. Using the placement bound it gives $`\Omega(n^4)`$ at cap seven. This improves upon the asymptotic order of the [five-slot witness](../ge-order-components/five.md) at `6e3bce68b0daec0e930bfacfdd791f081a9f43bf`, at a different cap.
* [Lean](Completion.lean) at `d38f97bd15eaf19f592d96367fac26a1516b5e8a` checks the simultaneous interpolation step over the rationals. In `OrderedRank.polynomialStep`, the earlier slices give $p$, arbitrary feasible last-line realizations give $u$, and $h$ indexes the earlier line constraints. Assuming the allowed suffixes are nested with the terminal stencil and the double contractions agree, Lean constructs an allowed array preserving the earlier constraints and realizing the last moments. The proof includes Lagrange reproduction for a full stencil and the short interval case. The three declarations report only `propext`, `Classical.choice` and `Quot.sound`.

The induction supplying those inputs, magnitude and integrality estimates, row consistency, tournament extension, placement, growth rate and threshold comparison remain hand arguments. The tests are finite and the formalization is partial. No independent verdict on this candidate is claimed.

Run from the repository root with Python 3, Lean 4.19.0 and the sibling Mathlib tree at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-growth
for f in ranks crossing seven; do python3 -B "$d/$f.py" || exit 1; done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Completion.lean")
```

## Published comparison and priority

[Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9 and 30, give the model. Section 4 question 2 asks for a superpolynomial lower bound or an improved upper bound. Appendix C, Theorem 32 supplies the published $`2^n-n`$ upper bound. Their [preprint §4.2](https://arxiv.org/pdf/2205.03577v1#page=15) reports small LP computations including the restriction to minimum-free inputs. The present lower argument uses neither the experimental optima nor a lift from a restricted proof system.

In this run the [reviewed comparison](../ge-check-two/review.md) covers the upper construction at `bd69bae5f5b897701484e3b7e60b639450b4a55f`. The [later insertion difference](../ge-primal/record.md) at `6b36e56d4ff6c3b8ebf5eacf6c41572b155493fe` gives a candidate signed integer upper bound of $`2^{(L^2+L)/2+O(1)}`$ at degree $n$. There is a substantial gap to the lower bound here.

The [supervisor's row-cover report](../../reports/2026-12-26-050558-row-covers.md) at `acb5817c2d2818bc8bedafd2ea5b4e2fceb60efb` gives a separate candidate threshold $`m\ge 2^{s+1}-1`$ for a single tournament measure annihilating all violation columns covered by $s$ rows, and a sharper total coefficient lower bound $`n^{\log_2\log_2 n-O(1)}`$. Its reverse double-contraction argument overlaps with [the nested-law derivation](nested.md). The strengthened sufficiency and norm estimate need separate review. The threshold $`m\ge 2^s`$ here concerns just a family of laws consistent under forgetting rows.

Nearby results require distinctions in both encoding and cost. [Potechin, CCC 2020](https://doi.org/10.4230/LIPIcs.CCC.2020.38) studies sum-of-squares degree with auxiliary variables. [Fleming et al., CCC 2026, Definition 8 and Theorem 12](https://doi.org/10.4230/LIPIcs.CCC.2026.37) give a degree obstruction for a second-level Sherali–Adams system with DNF weakenings. [STACS 2026](https://doi.org/10.4230/LIPIcs.STACS.2026.52) studies the complexity class associated with linear ordering search. [The tree-like semantic bounds](https://arxiv.org/abs/2604.28172) concern length under restrictions on proof lines. None of these comparisons supplies the unrestricted-degree coefficient bound used here.

I checked the programs index, historical search, the [citation ledger](../../../../../../../../metrics/2026-12-25-circuits/citations.tsv), references and citations for the preprint and DOI, and public searches on ordering, least number, total coefficient size and unary proofs. The academic graph reports S2AG CS v2 from November 10, 2026, Crossref to arXiv from July 2026 and an arXiv metadata window through December 25, 2026. It resolved the preprint but no S2AG record for the conference DOI. The citation ledger is partial. Some local and public vectors were stale. Priority remains open.

**Next decision.** Check the two-file lower bound independently before using it as an input. A distinct follow-up would ask how much mass must survive on cycle refinements after deleting minima and placing the block. A large rank entry or a large signed norm on arbitrary subcubes before deletion alone does not give a witness against that final estimate.
