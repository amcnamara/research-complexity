# Intersecting the reading spaces of multiple column sets

**Final INTERSECT test.** The [ten-label obstruction](common.md) at `873a153b8f05dcef04ca0c0ff29d2d50ae19e34f` extends to a necessary inequality even when each column set has more slots than its rank. The inequality is strictly stronger than [the subset rank tests](rank.md). Adding all these inequalities to that relaxation still gives order $`N+pm^{3/2}`$.

## A shared pool

In one test use one vector per available slot to read the mixed entries, or a common list of any vanishing affine readings as in [the sampling proof](sampling.md). Take $`k\ge1`$ arbitrary sets of columns. Write $`V_j`$ for the span of the required output readings on set $j$. A pool of $h$ available slots can be chosen arbitrarily. For each set use either of two budgets $`l_j`$ **outside** the pool.

1. Count distinct available slots positive somewhere on that set.
2. Take the real matrix rank of the actual available slack rows outside the pool restricted to that set. Then

```math
 \sum_{j=1}^k\dim V_j
 \ \le\ \sum_{j=1}^k l_j+(k-1)h+\dim\bigcap_{j=1}^k V_j .          \qquad (7)
```

Indeed let $C$ be the span of the pool's vectors. Each $`V_j`$ lies in the sum of $C$ and a space of dimension at most $`l_j`$. For the second budget, the contribution from outside the pool is a linear image of the restricted slack columns, giving the asserted dimension bound. Consequently $`\dim V_j\le l_j+\dim(C\cap V_j)`$. Inside $C$ the codimension of an intersection is at most the sum of codimensions. Thus the sum of the last dimensions is at most $`(k-1)\dim C+\dim(C\cap\bigcap_j V_j)`$, proving (7). This is elementary finite-dimensional linear algebra. The count version works even with arbitrary replacement coefficients on the same supports. The rank version uses the particular coefficients in the slack table.

At the distinguished test in [the example](common.md) take the ten lists, the mixed readings, and the one common slot. This would require $`90\le80+9+0`$. Thus (7) detects the simultaneous failure even though (R) holds everywhere.

## What duplication costs

Use the [rank construction](rank.md) without the optional ten-label modification and repeat each inequality once, keeping the same section. For every test and column set the new number of positive available slots is at least twice the reading rank, since both copies have identical supports. Now impose (7) solely as a support test, using all positive available slots for $`l_j`$ outside the pool. For every pool and every $`k\ge2`$,

```math
  \sum_j \dim V_j
   \le \frac12\sum_j(l_j+h)
   \le \sum_j l_j+(k-1)h .
```

For $`k=1`$ the inequality is automatic. Repetition alone cannot justify the second budget, because copies of the same row have rank one together.

## Even the numerical rank test saturates

Take the same construction **without** the ten-label modification. Its proof of (R) uses only the auxiliary lower slacks. Install two separate boxes per auxiliary slot and keep all zeros of the original section. At positive entries choose independent parameters strictly between one and two for the lower slacks of both boxes. These can be prescribed separately on every binary atom. This costs at most twice the previous size and leaves all upper slacks positive. Choose the parameters simultaneously so every square minor of these lower slacks whose support admits a perfect matching is nonsingular. Each such determinant contains a distinct monomial from the matching. Their finite product is a nonzero polynomial, so cannot vanish on the entire open parameter box. The zero pattern of availability throughout all tests is unchanged apart from the duplication.

Fix any test, any pool of $h$ slots and any column set. Choose columns forming a basis for its reading span of dimension $r$. Any $s$ of those columns have at least $2s$ available auxiliary neighbors by (R) before removing the pool. After removal they still have at least

```math
               \max(0,2s-h)\ge s-\lfloor h/2\rfloor .
```

Add $`\lfloor h/2\rfloor`$ dummy neighbors adjacent to everything for the matching argument only. [Hall's theorem](https://doi.org/10.1112/jlms/s1-10.37.26) matches all $r$ columns. Deleting the dummies leaves a square minor of size at least $`r-\lfloor h/2\rfloor`$ witnessed by the surviving matching. The generic choice makes this a numerical rank lower bound. Hence $`\dim V_j\le l_j+h/2`$ for the second budget as well. Summing as above proves (7) simultaneously for every family. This is the classical matching-minor argument, also used for transversal representations in [the Mirsky–Perfect comparison, section 2](https://arxiv.org/pdf/1707.06727v1#page=3).

Thus (R) and (7) with **both** budgets still cost exactly order $`N+pm^{3/2}`$ in the value-preserving relaxation. We charge $h$ by cardinality. There is no claim that one list of vectors recovers the prescribed values, or that the auxiliary lower slacks vanish on full lifted faces.

## Verification and decision

[Shared.lean](Shared.lean) proves `FiberShared.shared` over any field for a nonempty finite family in a finite-dimensional space. Inputs are inclusion in the sums of subspaces and the two dimension budgets. The theorem includes the codimension argument and does not formalize the construction. Lean 4.19.0 with warnings fatal and trust zero reports `[propext, Classical.choice, Quot.sound]`.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-intersect
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Shared.lean")
```

The author bound for the exact faces at balance remains $`\Omega(D^{5/4})`$. The [opening review](../mf-check-banks/review.md) at `e88d46b42c17f94dfaf95b866ca3c144477e4e36` covers only the historical weaker bound. Independent review of the sampling gain takes precedence. A distinct successor test is to exploit **linear dependencies across columns**. A common decoder forces every relation among available slack columns to hold among their reading columns with the very same coefficients. The subset ranks, even the numerical estimates here, never compare those coefficients. The missing cost is a lower bound for all choices of the section with that relation property. No conclusion here charges changes of optimizing translate or signed computation.
