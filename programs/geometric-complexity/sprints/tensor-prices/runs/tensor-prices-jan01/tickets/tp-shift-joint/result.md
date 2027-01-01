# Two simultaneous counts cannot force a superlinear square

**Transfer decision · author candidate.** Let $`N=2m\ge2`$. Allow an arbitrary nonconstant Boolean table on the two counts of ones in disjoint halves. On the full accepting-by-rejecting Hamming table $L$ put $`X_e=L-eJ`$, where $J$ is all ones. With exact real nonnegative rank $r$ and the same shift in both copies,

```math
 \inf_{0\lt e\le1}r(X_e^{\otimes2})^{1/2}
 \ \le\ r(X_{1/m}^{\otimes2})^{1/2}
 \ \le\ 5N+2 .
```

The [direct proof](joint.md#an-explicit-small-shift-certificate) and [Lean theorem](Joint.lean) give the last bound for **every** $`0\lt e\le1/m`$ without any external input. The [unit-shift extension](joint.md#unit-shift-and-full-words) uses the earlier one-count candidate to give $`O(N)`$ for all $`0\lt e\le1`$. Each product is charged and may use the whole row pair and the whole column pair separately. Accepting exactly when both counts are odd gives [at least](joint.md#sharp-order) $`N+1`$ per copy for $`N\ge6`$ at every shift, so the order is sharp for this class.

## Why the common obstruction disappears

A fixed nonnegative matrix that works by restriction alone for every table at the same positive shift has [ordinary rank at least](joint.md#the-simultaneous-disagreement-test) $`m^2`$. Even arbitrary values within a count class cannot repair that. On a **specified** truth table $F$, take accepting counts $`(i,j)`$ and rejecting counts $`(k,\ell)`$. The value $`F(i,\ell)`$ determines which disagreement pays for the shift. The [two sums in (3)](joint.md#two-lists-of-products-for-one-cut) need just $`m+1`$ row labels for $i$ and $`m+1`$ column labels for $`\ell`$. A label supplies the missing count. All evaluations are local to their own side. Requiring the same factors across all predicates would miss this option.

## What was already available

**Small shifts.** The [reviewed threshold result](https://github.com/amcnamara/research-complexity/blob/a7d5ede1bc4903c2f753c98421448b65fd7a08c1/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-review-eight/review.md) already implies a linear ceiling on this infimum. Here is the application. The first layer computes $`[i\ge a]`$ and $`[j\ge a]`$ for $`1\le a\le m`$. Use differences of consecutive levels with constant endpoints to express exact weight indicators as affine forms. In the second layer use one gate for each $`0\le a\le m`$ testing

```math
 [i=a]+\sum_{b=0}^m F(a,b)[j=b]\ \ge\ 2 .
```

The third layer takes their disjunction. There are $`3m+2`$ threshold gates with at most $`2m`$ inputs each. Substitution in the reviewed estimate gives width $`10N+6`$ through shift $`(N(N+1)!)^{-3}`$. The direct proof improves this explicit guarantee to $`5N+2`$ through $`2/N`$. Then the one-count lift reaches the unit shift. No computational efficiency assumption on the truth table is used.

**The graph inequality.** In [Hrubeš and Talebanfard, v1, 25 May 2021, Lemma 5 and Theorem 6](https://arxiv.org/pdf/2105.11996v1#page=4), accepted pairs are edges on two alphabets of half-words. For the graph of accepting count pairs, the slack of their inequality (2) at vertex $`\ell`$ on edge $`(i,j)`$ is $`F(i,\ell)-[j=\ell]`$. This is exactly the second summand of (2) in [the proof](joint.md). The first sums the row indicators of nonneighbors of $`\ell`$ other than $k$. We use this identity with paid count comparisons on the original bit words. The [quadratic comparison](https://github.com/amcnamara/research-complexity/blob/5166a188f680c2e9bab9a9251c8bf4b05a683532/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/endpoint.md#two-elementary-products) is also prior. The argument for this particular joint shift is given directly.

**Scope.** [Hrubeš, 2020, Theorem 2.3](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) compares the minimum one-copy price to circuit size plus input length. [Theorem 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=8) concerns the minimum over shifts. No large-shift lower bound alone suffices. The [opening independent review](../tp-check-powers/review.md) covers its specified power and monotonicity results. It supplies no verdict on the [one-count construction](https://github.com/amcnamara/research-complexity/blob/3723beb60157075901f7528367d688b46d44e9fd/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift-two/counts.md) or on this argument.

**Next decision.** The general explicit superlinear question remains open. A distinct test is a table of three disjoint counts. Grouping two counts into one label in (3) can cost quadratically many labels. The first missing step is a linear price for the middle change of count, or an obstruction on a specified cut that survives arbitrarily small shifts. The present decision concerns the circuit test alone.

## Verification and search

* `JointCount.cutSquare` uses the actual subtype of all accepting words and all rejecting words. It proves the displayed bound with $`(5N+2)^2`$ labels, including all sign and nonnegativity checks, for real $`0\lt e\le1/m`$. `JointCount.throughUnit` proves the reduction (4) assuming the half-table width. All five `#print axioms` reports give only `propext`, `Classical.choice` and `Quot.sound`. The common-matrix obstruction, full-cube extension (5), ordinary rank lower bound and comparison with prior work are hand arguments.
* [Exact replay](checks.py) checks every Boolean table on grids of sides two and three, including all 41,728 ordered grid cases and 9,264 accepting-by-rejecting cases. It builds separate factors on all words for those tables and three six-bit examples. At shifts $`1/m,2^{-60}/m,1`$ it checks 430,848 full-word entries, 92,640 cut entries and 42,792 entries from actual pairs of labels on selected cuts. The unit tests enumerate each tiny half cube for the half-table factors. Their purpose is to check the joint identity, leaving the asymptotic half cost to the earlier proof.
* Starting revision `ec77a756a983bc41cdadded4829f2ad33a7406b2`. Program and historical searches included semantic matches, shifted Hamming rank, two counts, threshold gates and the graph of an arbitrary table. The local history index warned of staleness. I compared the offline academic graph with online primary statements and checked references and citing records for [Hrubeš by DOI](https://doi.org/10.1007/s00037-020-00196-6) and [Hrubeš and Talebanfard by DOI](https://doi.org/10.1007/s00454-022-00419-3) and [preprint](https://arxiv.org/abs/2105.11996v1). Local coverage included S2AG CS of 10 November 2026 with citing years since 2020, Crossref-to-arXiv of July 2026 and arXiv updates through 29 December 2026. Coverage is incomplete and editions were not reconciled line by line. Priority and independent review remain open.

Replay from the checkout root with Lean 4.19.0 and the sibling mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift-joint
python3 -B "$d/checks.py"
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "../$d/Joint.lean")
```
