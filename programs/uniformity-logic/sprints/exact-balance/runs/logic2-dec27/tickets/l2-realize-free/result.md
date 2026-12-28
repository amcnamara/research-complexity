# No inventory is needed for the ordered universal scans

REALIZE · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof · [costs](cost.md) · [Lean](CutSquare.lean)

**Yes, including the single centred square.** Fix the [physical universal scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans), [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) and [row comparison tests](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test). For an effective integer $C$, put

```math
 j\ge1,\qquad s=S(j)=2j+4+(j+2)^d,\qquad
 n=2cs^2,\qquad k=\min(n,C(j+1)).
```

At this level **each** of the following feasibility questions is equivalent to existence of one balanced simple subcubic graph of size $n$. Supply no histogram and no conditional population equations.

* Fix names one through $`n/2`$ as exactly the winners.
* Keep only the isolate fixed and impose $`L[(n-2B)(n+1-2B)]\le0`$.
* Keep only the isolate fixed and impose $`L[(B-n/2)^2]=0`$.

Here $B$ is the formal sum of vote bits. Apply $L$ term by term on at most two named centres, including the diagonal. The last test is a single linear equation on the probability tables. Even the unconditional vote mean is left unspecified. No extra positivity on squares is imposed.

## Common data

For each set of at most $k$ queried names from $`[n]`$ give a normalized nonnegative joint law. The answers are the actual named closed induced balls of radius $R$, $`R=10c(W+5)`$ with $W$ the rule walk bound. Include all edges within the boundary. Each positive tuple must be simultaneously extendible **as balls** to some simple undirected graph on $`[n]`$ of maximum degree three. The graph can depend on the tuple. Apply the compiler vote tests at the queried centres with name one the sole isolate, which wins. Require that centre to be isolated and all other centres to be nonisolated when queried. At these sizes the fixed guards are correct in a full graph.

Include a joint total preorder of the queried checked roots. The first-row roots tie and strictly precede all other roots, and horizontal neighbours tie. Vertical steps increase strictly with no observed intermediate class unless entering the first row, in which case the source is maximal. Tied sources have tied successors, and strict comparisons are preserved on two nonwrapping steps. Use the inverse tests too. Require restriction consistency of the whole observation including all comparisons. There are no ranks or global order given.

## Implications

1. [The centred-square bound](scalar.md) is the additional step needed for the third test. At logarithmic cost in $n$, even before imposing any vote total, the geometry and preorder imply
   $`0\le L[(n-2B)(n+1-2B)]\le12L[(B-n/2)^2]`$.
   A broken vertical strip charges its first bad root, using the observed row to recover the inverse. On intact strips the carry digits give intervals on a large circle. Subtracting coverage at a remote residue from coverage at the observed one gives a signed identity. A second choice of arc after observing an extra start, end or overlap bounds its contribution. Averaging makes the remaining subtraction cheap in precisely the conditional laws used to test that identity.
2. [The incidence and weighting proof](reweight.md) gives the local rules and unit corner mass from the first test. The second test gives these after retaining one positive corner. The tied-row identity counts a pair of roots in both orders and forces $`L_E[W_X^2]=s^2`$ for the formal first-column total $`W_X`$. As proposed by the supervisor, weight each observation by $`s+W_X`$, expanding the sum with one further name and normalizing globally. This fixes both axis masses under all affordable further observations. Positive supports, simultaneous extensions and comparison tests survive.
3. [The order proof](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#proof) now gives a history of exactly $`s-1`$ transitions. In particular the [two possible ranks of one observed block](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/controls.md#an-accepting-frame-and-genuine-uncertainty-in-the-rank) do not have to agree after conditioning. The initial path either certifies End or gives a clipped timer contradiction. The measured indices then control the ordered list of decisions, and the head and marker counts used in transfer come from the local rules. The compiler turns the accepting history into one graph of the prescribed size.
4. Conversely a balanced witness gives a square by the compiler, with exactly one isolate and the actual time order. Relabel within the required convention and take point masses of the restrictions. These meet all three tests at every level. We conclude existence, without claiming a coupling of the supplied tables or attainment of their type means.

## Level

Use $`C_0`$ from the [effective level of the order proof](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#effective-level). In the fixed-winner argument, laws at level $k$ give the required second moment through $`k-3`$, reweighted laws through $`k-1`$ and the four required masses through $`k-3`$. Run the old proof at level $`k-2`$. For the two scalar tests reserve one further name for the corner. The logarithmic inequality uses the original laws separately and spends no levels of the later argument.

For instance, start with
```math
 C=C_0+10+10^5(c+2)(34+2\lceil\log_2(18c)\rceil+4d).
```
Indeed $`n\le18c(j+2)^{2d}`$ and $`\log_2(j+2)\le j+1`$. Thus this covers $`10^5(c+2)(l+2)`$ for the strip length $l$ in [equation (4)](scalar.md#choose-the-row). Increase $C$ so the test reaches $n$ throughout the finite initial range needed for that inequality. One can find a threshold by bounding $`l\le 32+2(b+1)`$ for $`2^b\le n\lt2^{b+1}`$ and comparing $`2^b-1`$ to the resulting quadratic in $b$. The exponential eventually dominates and from $`b\ge4`$ grows faster in ratio. At full level take an atom of the law with its extension. Both scalar tests then force exactly half the votes on each positive outcome by integrality.

[Decision costs](cost.md) apply to all three tests. The dense LP takes $`n^{O(j+1)}`$ bit time to decide by its explicit representation. Simulation gives $`2^{O(j)}\mathrm{poly}(n)`$. Subject to the cited premises, the binary decision problem is NE-complete and unary polynomial time is equivalent to $`\mathrm E=\mathrm{NE}`$. The earlier fixed-grid parity construction gives a conditional matching observation lower bound on a rejected subsequence, since its slot coordinates already fix every comparison. The two-mode control still has an arithmetic size test. These statements do not settle either class equality or the cost of arbitrary unary deciders.

## Comparison and attribution

* [CHECK's recount](https://github.com/amcnamara/research-complexity/blob/882902e43cfeb40c1533318bd29145617caa7783/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-upper/recount.md) removed the inventory for the side-length argument with fixed winners. [The supervisor's ballot moments](https://github.com/amcnamara/research-complexity/blob/54727d893f05e7bbf031e208c3806b22afcdaa17/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/ball_moments.md) used the split inequality with a corner search at that scale. [PRIOR](https://github.com/amcnamara/research-complexity/blob/088239cb8ff81f8b165a71eb0399d29b565dcec9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-laws/aggregate.md) isolated the split certificate, its limits and [the width comparison](https://github.com/amcnamara/research-complexity/blob/799d270a671ee31a64bb82a5872c0a05467a8e63/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-laws/comparison.md). The present proof uses their local counts. It replaces the corner search by a cut using the observed order, handles the lower level of the universal scans and proves the missing inequality from the centred square. The [earlier strip](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/strip.md) is used before knowing that all steps are good.
* [Burer and Letchford, Proposition 12, (7)](https://sburer.github.io/papers/037-miqp.pdf#page=14) give the exact split polynomial on the integer lift with all entries of their vector equal to $`-2`$ and scalar $n$. This does not give the upper inequality of step 1 on local tables. [Konstantopoulos and Yuan, v4, Appendix A.1](https://arxiv.org/pdf/1501.06188v4#page=22) describe the necessary covariance bound for a finite exchangeable extension. Our [abstract adverse example](scalar.md#why-the-graph-argument-matters) violates the bound at the larger number of positions.
* [Arratia, Goldstein and Kochman, v3, pp. 4–6, especially (9)](https://arxiv.org/pdf/1308.2729v3#page=4) describe bias by a nonnegative function and the expectation formula for size bias on genuine distributions. The calculation here is that familiar normalization with a **formal** sum. The conditional second-moment identity and preservation of a consistent family at reduced level need separate proofs.
* [Dantchev, Ghani and Martin, section 4, Theorem 9](https://arxiv.org/pdf/1911.00403v1#page=9) use an exact predecessor witness sum in the least number principle with equality. [Karlin, Mathieu and Nguyen, Theorem 13, (5)](https://arxiv.org/pdf/1007.1283v1#page=7) use a Lasserre solution with vanishing high subset moments. These hypotheses differ from the observed partial moves with failures and the single square tested here.

I searched the program and historical indexes, semantic paper results and academic graph for conditional inventories, bias by a size, marginal hierarchies, ordering principles and positivity of counts. I checked the cited primary statements and sampled references and citations under the preprints and publication aliases, including [size bias](https://doi.org/10.1214/13-PS221), [finite exchangeability](https://doi.org/10.1090/tran/7701), [split inequalities](https://doi.org/10.1007/s10107-012-0609-9), [least number](https://doi.org/10.1007/978-3-030-61792-9_27) and [knapsack](https://doi.org/10.1007/978-3-642-20807-2_24). The academic graph covers the November 10, 2026 CS snapshot with citing years from 2020 and abstracts from 2018, July 2026 Crossref links and arXiv release 316 through December 25. Several DOI identifiers lacked local matches, and some preprints had no indexed outgoing references. Historical indexing, edition resolution and forward coverage are incomplete. Priority remains open.

## Checks and status

[Tilt.lean](Tilt.lean) checks six facts including the tied-pair interchange, restriction and positivity after weighting, and the first mass. Its final auxiliary lemma records an intermediate test. If $`Q=0`$, expanding with noncorner defects of conditional mass at least two gives
$`1-L[A]+L[A(D-1)]+L[(D-A)(D-2)]=0`$
with the last term nonnegative. Hence some corner has conditional defect mass strictly below two. That weaker consequence alone was insufficient. [CutSquare.lean](CutSquare.lean) checks five implications including the charge algebra, averaging, the two moment substitutions on joint tables, the short-order estimate and the conversion to the split bound. All eleven declarations report only `propext`, `Classical.choice` and `Quot.sound`. Construction of the tested identities in the named laws and the graph and machine arguments are by hand.

[cuts.py](cuts.py) erases steps from all subsets of roots in three small wrapped frames. It checks the charge identity and the inverse map on 18,585 cases with an intact strip, including 559 with a charge more than one row away. These tests concern the partial maps alone. It also checks 443,358 single-interval arc identities and endpoint inclusions, and 1,552 exact exchangeable examples. Replay with Lean 4.19.0 build `6caaee842e94` and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free
python3 -B "$D/cuts.py"
node graph/github_math.cjs "$D"/*.md
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for src in Tilt CutSquare; do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../$D/$src.lean" || exit
  done
)
```

This is an owner candidate. The [compiler review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) and [layout review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) cover earlier premises. The order proof and the present steps require independent review. First challenge the inverse test for a broken predecessor with a bad target, then the second choice of arc under conditioning on a first cut. For the weighting check the extra name when the fixed answer already contains comparisons to both members of a tied pair. A proof of a smaller required observation level on this same implementation would also have to address the parity subfamily.
