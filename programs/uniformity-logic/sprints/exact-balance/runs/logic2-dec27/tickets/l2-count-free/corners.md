# Which observations can still reveal a corner?

COUNT · [three tests](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) · candidate · [finite mass lemmas](Mass.lean)

Fix the original compiler, $`n=2cs^2`$ and the radius and row comparisons of the parent. For a positive full observation $E$, including its comparisons, write $`[Z]_E`$ for the conditional expectation of a formal sum of local tests $Z$, evaluated term by term. Its size $`|E|`$ counts queried names. Each term uses the union of the requested names with the conditioning and sums over unspecified cross-comparisons. Keep repeated names once. All the identities below concern the **original** laws. In particular they apply before averaging by any permutation group.

## The three inputs

Let $B$ be the vote total. Write $`M,A,U,F`$ for the sums of indicators of checked roots, corner roots, uncovered nonisolates, and eligible positions missing a vote. Set $`D=A+U+2F`$. We use the [incidence calculation](https://github.com/amcnamara/research-complexity/blob/882902e43cfeb40c1533318bd29145617caa7783/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-upper/recount.md#a-second-way-to-count-the-roots)
```math
 2cM-A+U\doteq n-1,\qquad cM-A-F\doteq B-1,\qquad
 D\doteq n+1-2B .
 \qquad (2)
```
The equalities hold in expectation given any observation with two spare names. Every root lists $c$ off-tail positions and $c$ eligible tail positions less one if a corner. Each covered site recognizes its owner and slot, and the two readings agree in a common extension by [disjointness](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#disjointness-before-assuming-balance) and [the short corner tail](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test). Summing both ways gives (2), since the fixed isolate wins and no other noneligible position does. One may multiply the identities by another unary term at the cost of one further query.

* **Fixed winners.** Prescribing the winners gives $`[D]_E=1`$ through $`k-2`$. A single eligible failure consumes two units and is impossible. A neighbour of an uncovered nonisolate must itself be uncovered. Otherwise adjoin its owner and first eligible tail, whose success certifies all joins to checked cells, a contradiction. Two observed uncovered vertices also exceed the allowance. Thus all nonisolates are covered, every eligible vote succeeds, and $`[A]_E=1`$, $`[M]_E=s^2`$ through $`k-2`$. Distinct corners cannot coexist.
* **Split inequality.** Write $L$ for evaluation with empty conditioning. Require
```math
 P=L[(n-2B)(n+1-2B)]=L[D(D-1)]\le0 .
```
Use (2) against constants and one summand at a time for the two substitutions. In the expansion of $`D(D-1)`$ the same-site terms are $`d_i(d_i-1)`$ for the nonnegative integer contribution $`d_i`$, and all distinct ordered terms are $`d_i d_j`$. Every term is nonnegative on its own reading. Hence $`P=0`$, there are no eligible failures and no joint pair of distinct defects. The same neighbour argument excludes an uncovered nonisolate. Thus $`D=A`$ on the surviving readings and distinct corners cannot coexist. This uses no upper bound of one on the **sum** of corner probabilities.
* **Centred square.** Require $`Q=4L[(B-n/2)^2]=L[(D-1)^2]=0`$. Use the [parent cut bound, equation (1)](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md), $`0\le P\le3Q`$. Its hypotheses and cost are recorded below. Thus we get all split exclusions. A zero square in arbitrary consistent tables would be insufficient, as illustrated by the [exchangeable control](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#why-the-graph-argument-matters).

All exclusions are tested first on small sets. Once proved they hold on every projection of a positive answer, including at level $k$. A root can be checked with its first tail on a small restriction to force the letter tests, reciprocal joins, commuting moves and flag invariances. These then hold on the corresponding steps and diamonds in every positive tuple. The constant budgets here and below are covered by $`k\ge100`$ apart from the stated logarithmic argument.

## Diagonals force a corner with three names to spare

Use $`W_X,W_Y`$ for the counts of checked roots carrying the respective first-column and first-row flags. For an observation with at least two names to spare, summing a function of a root and the retained data at successors gives its original sum. Expand in the joint reading of a source and a target. For each supported step the inverse test recovers the source uniquely, and conversely, so summing in the reverse order proves the equality. Restriction retains all comparisons. In particular the [sign differences](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#the-two-transports) telescope to give
$`[W_X]_E=[W_Y]_E`$.

Retain a checked root $b$ inside $E$. The vertical move $V$ satisfies
```math
 {\bf1}_{Vx\preceq b}-{\bf1}_{x\preceq b}
    =Y(Vx)-{\bf1}_{x\sim b}.
```
An increasing step skips no observed class, and a wrap starts at a maximum and reaches the least class. Sum first without weights and then with weight $`X(x)=X(Vx)`$. The tied-root count at $b$ has conditional mass $`[W_Y]_E`$, and its first-column part has mass $`[A]_E`$.

Now let $E$ be **any** positive observation with $`|E|\le k-3`$. Write $`m_i,x_i`$ for the conditional probabilities of a root and of an $X$ root at name $i$. There is a useful diagonal bound
```math
 m_i\le[W_Y]_E,\qquad x_i\le[A]_E,\qquad
 0\lt[M]_E\le n[W_Y]_E=n[W_X]_E\le n^2[A]_E .
 \qquad (3)
```
Indeed retain the reading at $i$ on every branch where it is a root. Its own tie contributes one. For the second bound retain it when it has $X$, and its own tie contributes one even with the weight. Sum over the retained readings in each argument, bounding by the full nonnegative sum. Equation (2) with $`U=0`$ gives strict positivity. Only one anchor and two endpoints were needed.

In particular **every such observation** can be extended positively to a corner reading, possibly already present. After adjoining a corner, pair exclusion makes its mass exactly one at every further conditioning with one name to spare. This does not mean that a single chosen corner reading works for all observations. Nor do we assume an extension at $`k-1`$, where [a counterexample](last.md) survives even symmetrization. Bound (3) is enough for pruning with fixed winners and with the split test. It requires neither the logarithmic inequality nor reweighting.

## The scalar tests agree on every table

There is a stronger consequence at logarithmic level. Use
```math
 l=2\lceil\log_2(2^{15}n)\rceil,\qquad
 h=10^5(c+2)(l+2),\qquad
 n-1\ge3\big(2c((2l)^2+9(2l))+1\big).
 \qquad (4)
```
Assume $`k\ge h+4`$ and the last size condition, which holds eventually. The split test implies the centred test on the **same family**, and
```math
 [A]_E=1,\qquad [M]_E=s^2,\qquad [B]_E=n/2
 \quad (|E|\le k-h).
 \qquad (5)
```
To see this, apply the parent cut bound to the laws conditioned at any such $E$, taking observations on any set of at most $h$ names in the original universe, including previously retained names. Use their union with $E$ and project out the extra comparisons with $E$. This gives consistent laws by restriction, with all support requirements. The parent bound assumes **no** global vote equation. Pair exclusion gives $`P_E=0`$, so $`0\le Q_E=1-[A]_E`$.

For an atom $E$ of size through $`k-h`$ define
```math
 r(E)=p(E)-\sum_z p(E,z\text{ is a corner}).
```
The bound just proved makes these numbers nonnegative, also for null atoms by restriction. They are consistent without normalization. Sum over the refinements of $E$ in each term separately. The extra name $z$ costs at most one place even when it is a newly queried name itself. At a corner event the diagonal term uses the entire mass, and all other corner terms vanish.

If $`r(\varnothing)\gt0`$, normalize these residual tables. They inherit coverage, local step properties and all support tests from the original tables by domination. In particular the incidence and conditional transports work on these laws. Equation (3) at the empty observation forces positive corner mass, a contradiction. Here even four levels suffice in the residual family, because the local exclusions and step assertions already hold on the inherited small supports. Thus $`r(\varnothing)=0`$ and consistency and nonnegativity force every residual entry to vanish. This proves (5) by (2), and $`Q=0`$ at empty conditioning. In the other direction $`Q=0`$ already forces $`P=0`$. This is equality of the two feasible sets at level $k$, with no projection of their top-level laws. Equation (5) itself has a reserve. In particular imposing conditioned mean balance all the way through $`k-1`$ would remove feasible scalar families.

## Exact dependence on the cut bound

Here is the portion of [the argument at the pinned revision](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#choose-the-row) needed above. The budget (4) concerns simultaneous observations. It does not require generating an LP row per adaptive transcript.

* Retain a good uncut vertical strip of length $l$, or encounter two witnessed defect units, or exhaust at most $`2l`$ rows. In the short case summing the tied masses with charges for bad steps gives $`M\le((2l)^2+9(2l))D`$ in conditional mass. The size condition and (2) force $`[D]\ge3`$ there even under a further unary test. Thus $`[D^2]\ge3[D]`$ by multiplying via those tests. This and the two-unit expansion both give $`[(D-1)^2]\ge[D-1]/2`$.
* On a long strip, keep horizontal steps between intact parallel strips in its row except into $X$. The [charge identity, equation (5)](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#count-starts-even-at-a-broken-strip) expresses $D$ as the start count plus nonnegative terms witnessing defect mass at least two. For a broken predecessor the first bad root is charged only once. Its comparison with the retained list recovers the exact height and reciprocal ports recover the path. No factor $l$ multiplies this charge.
* The multiplier word encodes consecutive intervals of lengths at most six on a circle of size at least $`2^{l/2}`$. Summing changes in coverage and cutting behind the retained interval gives $`D-1\doteq R_*-Z`$ as in [equation (7)](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#average-the-cut). Both terms are sums of nonnegative tests. The remote coverage $Z$ averages to at most $`96n/2^{l/2}\le1/4`$ under each relevant conditioning. Each term of $`R_*`$ forces conditional mass of $`D-1`$ at least $`3/4`$ by the second cut, shortening the arc for a start outside it or lengthening it for an end inside it. The independent average for $Z$ is still available. Test the identity against $`D-1`$ and $Z$ to get
```math
 [(D-1)^2]=[(D-1)R_*]-[ZR_*]+[Z^2]\ge [R_*]/2\ge[D-1]/2.
```
For the lower bound, expand $`Z^2`$ in nonnegative products and bound the subtracted mixed term by conditioning separately on each term of $`R_*`$. Averaging the leaves gives $`P=Q+L[D-1]\le3Q`$. The [separate review](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md) confirms this graph-specific estimate, including the hand arguments on strips and partial maps. It is used for the centred implication and for (5). The support bound for the split test stands separately.

[Mass.lean](Mass.lean) checks the diagonal implication from the two pointwise inequalities, subtraction under marginalization, the diagonal at a corner, vanishing residual total, and the final return arithmetic used in the path proof. It assumes the stated transport and incidence identities. It does not establish the graph interpretation.
