# Polynomially many bits suffice for the ordered vote square

BALANCE · [realization](../../../../../../OBLIGATIONS.md) · owner candidate · [budget](budget.md) · [evidence and replay](evidence.md)

**Yes.** Fix the [physical universal scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) and the [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md). For an effective constant $C$ sufficiently large, take

```math
 j\ge1,\qquad s=S(j)=2j+4+(j+2)^d,\qquad n=2cs^2,\qquad
 k=\min(n,C(j+1)).
```

Use exactly the [ordered sole-isolate model](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data). For every set of at most $k$ names give nonnegative normalized joint laws of named induced closed balls of radius $`R=10c(W+5)`$ for the compiler walk bound $W$, including edges between boundary vertices, and the preorder on queried checked roots. Each supported tuple extends as balls to one simple subcubic graph at that order. Impose all [row comparisons](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test) and all restriction equalities exactly, with name one the sole isolate. Test the actual ballots. No inventory, fixed winner classes or vote mean is imposed. Let $B$ be the formal sum of votes and $L$ termwise expectation in these laws, using the singleton tables for diagonal terms.

On **every rejected schedule**, every such family, including families with arbitrary real entries, satisfies

```math
 Q=4L[(B-n/2)^2]\ \ge\ 2^{-n^{40}}.
```

On acceptance one actual graph with its row order supplies point laws with $`Q=0`$. Hence the existential test can allow $`Q\le 2^{-(n^{40}+1)}`$ with the structural constraints exact. Alternatively an estimate of $Q$ accurate to $`2^{-(n^{40}+2)}`$ suffices with that midpoint threshold. The constant 40 is a loose choice. The claim is a separation in **one scalar**. It does not round the tables, constrain the bit lengths of the probabilities given to us or compute the optimum.

## Proof

The [checked zero-score argument](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md) extracts one history. To control positive scores, we keep each observation's probability in its equations. For example a row count under an observation of mass $b$ must be compared with $`sb`$. Dividing by $b$ at every use could lose arbitrarily many bits. The following estimates are proved for all required observations simultaneously in the sense of separate assertions. They do not place all observations in a common experiment.

1. [Mass accounting](loss.md). An absolute error at most $`2^{\mathrm{poly}(n)}Q`$ can be added over all the labelled readings used in one step. A linear recurrence of such losses for polynomially many steps still has polynomial logarithm. To charge a rare reading to a better witness, it suffices to decrease a polynomially bounded integer rank. The extension projects to that better witness with no division.
2. [Geometry and clock](geometry.md). Use $`0\le P\le3Q`$ from the [scalar calculation](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md), where $`P=L[(n-2B)(n+1-2B)]`$. An eligible failure or a pair of defect units costs mass in $P$. The total corner mass differs from one by a bounded multiple of $Q$ in the preceding sense. Retain a corner answer and weight by $`s+W_X`$, where $`W_X`$ counts first-column roots. Leave this measure unnormalized. Tied pairs supply the second moment needed for weighting. Inverse joins and the observed order give row masses, head masses and strip comparisons with absolute errors. An interval excess propagates around only polynomially many residues. Clock projection either charges the initial path's mass to errors or recovers the correct guess, with consistent measured times up to small exceptional mass.
3. [Nearest tape cell](prefix.md). A wrong top letter may initially have very small mass. Add a whole list of up to $m$ markers, where $`m=\lceil(j+1)/\lceil\log_2(j+2)\rceil\rceil`$. Whenever an unlisted marker is nearer than the farthest listed one, replace the latter. The maximum key falls strictly. At a fixed list, allow errors proportional to the largest mass at a smaller rank. The resulting binomial inequalities use just $m$ feature values and one slack variable. Exact coefficient separation excludes zero slack. A determinant of order at most $`m+1`$ then bounds the mass of the wrong reading. The rank argument removes the allowance for smaller ranks. The errors remain linear in the input errors.
4. [One computation](path.md). Transfer stack counts and moments at each fixed external reading. Keep a list of marked decision sources in their observed order. Use separate time masses and pairs of readings to force the next entry. A missed choice either lengthens the list or, once it holds $`j+1`$ names, decreases the measured last time. These improvements use one rank at most $`s+j`$. A genuine branch cannot use $`j+1`$ decisions. On rejection even the empty decision list at a fixed initial path therefore has mass at most $`2^{\mathrm{poly}(n)}Q`$.
5. Sum the empty-list bounds over all initial paths in the weighted measures and over all corner answers. The initial paths with missing tests, wrong guess or early wrap were already charged to $Q$. The total weighted mass is at least $`sL[A]`$ for the corner count $A$, with $`|1-L[A]|\le 2^{\mathrm{poly}(n)}Q`$. Consequently $`1\le K_{\rm total} Q`$ on rejection. The [two budgets](budget.md) give $`\log_2 K_{\rm total}=O(n^{35})`$ with effective constants and only $`O(j+1)`$ simultaneous names. Take the advertised exponent beyond the effective threshold. Raise $C$ to reach full observations over the finite initial segment. At full level every atom gives an actual graph. Since $n$ is even and the schedule rejected, $`(2B-n)^2\ge4`$ on each atom.

This follows one genuine computation whenever the accumulated error is insufficient to pay for the current mass. It needs more than always choosing the highest-probability successor. A successor of large mass can still omit an earlier marker or decision. The two list improvements and projection are what bound the cost of discovering such omissions. The proof never assumes all positive choices are reasonably probable.

## Comparison with the two earlier error scales

Write $`g=n-2L[B]`$. Conditional on [the proposed mean comparison](https://github.com/amcnamara/research-complexity/blob/d49ad9d0221f07e53aa8f09d2bb105d67c82a987/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/mean_vote.md) with its extra observation slack,

```math
 \frac g2\le Q\le(n-2)g .
```

The gap above would give $`g\ge 2^{-n^{40}}/(n-2)`$ on rejection, so the same polynomial bit conclusion would hold for the mean. The new proof uses the checked split inequality alone and does not require this additional candidate.

For [the sparse three-tape family](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md) there is a stronger direct comparison. In that construction $`\rho=(1-\eta)\mu+\eta\nu`$. The [signed component](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/scans.md#applying-the-two-bounds) has exact first and second vote moments of a balanced graph by the deterministic winning slots before relabelling. In the [ordinary correction](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/copies.md#a-probability-family-for-the-correction) every graph contains a path component with at least $`2cs`$ uncovered nonisolated vertices, since it has no hubs. The [one-isolate count](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#why-the-allowance-cannot-pay-for-a-failure) gives $`n-2B\ge 2cs-1`$ and this deficit is even. Also the isolate wins. Thus on the correction support $`2cs\le n-2B\le n-2`$. By linearity

```math
 2cs\,g(\rho)\le Q(\rho)\le(n-2)g(\rho).
```

In particular that construction, subject to its own review, gives rejected schedules at every fixed level multiplier with

```math
 2^{-n^{40}}\le Q(\rho)\le 2^{-\gamma_C(\log_2 n)^2}
```

for sufficiently large $C$ and sufficiently long suffixes. Its [three-name event](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md#where-conditioning-loses-the-estimate) can leave only the correction distribution and hence a conditional scalar at least four. Small unconditional error cannot simply be assumed under every positive conditioning. The interval between the sufficient polynomial bit bound and the earlier necessary order $`(\log n)^2`$ remains open.

## Decision and representation

Use the [two empty-table controls](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/controls.md) as well as the [sparse frames](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md#arithmetic-controls-at-the-identical-compiler). The one-state table accepts initially, the two-state one is stuck, and the sparse stream rejects by parity. Use empty inner words and append an arbitrary unary suffix to each fixed prefix. The prefix families are disjoint by unique parsing. For each family the guesses satisfy $`j+1=J_0 2^a`$ for its own fixed prefix integer plus one $`J_0`$ and suffix length $a$. Division by $`2c`$, exact square testing, binary search for $j$ and testing the quotient for a power of two take polynomial time in the binary length of $n$. Thus both sides of the new separation occur on arithmetically easy controls at the very same compiler.

The [parent costs](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/cost.md) distinguish representations from deciding the answer. One record per queried set already costs $`\binom nk\ge(n/k)^k`$ indices at level $k$. In the explicit system of dimension $`D=n^{O_R(k)}`$, direct vertex determinants with small integer entries allow $`O(D(\log D+\log n))`$ bits. The symmetry enumeration bound $`2^{O_R(k\log(k+2))}`$ also leaves a potentially very large dimension. The determinant used here has just $`m+1`$ rows and only enters a **local implication** about a wrong tape symbol. The proof gives no small representation of optimal laws and no way to optimize the scalar in polynomial unary time.

The [complete instance](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) still has the direct $`2^{O(j)}\mathrm{poly}(n)`$ simulation bound. The precision result gives no lower bound on arbitrary size deciders and settles neither E versus NE nor P versus NP.

**Review priorities.** Check projection after replacing a marker that is still mentioned elsewhere, the shared time reference in the old and new stack sums, and the two forms of decision base when the measured last name changes. The proof is a candidate pending independent review.
