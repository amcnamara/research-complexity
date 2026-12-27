# A threshold over all the live inputs at a prescribed polynomial price

A second use of [the restriction argument](consequence.md#fixing-the-scale-without-losing-the-rule) keeps the **weight guard**. This comparison does not use the guard-domain transfer.

Fix a real $`A\ge1`$ and $`1\lt\alpha\le\sqrt 2`$ with [the stronger seed](spread.md), or $`1\lt\alpha\le 2^{1/5}`$ with [the first seed](transfer.md). There are unbounded lengths $N$ and increasing bits $h$ depending on **every** input for which

```math
 S_0(h)=N^{A\alpha+o(1)},\qquad s+C+1\le \begin{cases}N^A & A\gt 1,\\[0pt]
 O(N\log^2(N+2)) & A=1.\end{cases}
```

The supplied guard tests the total weight of the same $N$ inputs. In the witness for the price upper bound each physical matrix has a cover by at most $`N^{o(1)}`$ rectangles. The cost includes the two supplied children, the guard, the one-NOT decision, the exact producer and its covers. The upper bound is for a particular witness, which suffices for the minimum. No universal lower bound on that minimum is needed.

## Making every input matter

Start with the restricted $g$ on at most $n$ inputs in the cited argument, where $`n=k^{o(1)}`$, $`k^{\alpha-o(1)}\le S_0(g)\le k^\alpha`$ and the two child sizes are at most $k$. Pin all inessential inputs to zero as well. The size is unchanged since a decision on the remaining inputs also works before this last pinning. Write $m$ for the remaining count and $p$ for the adjusted threshold. We still have $`1\le p\le m`$, since a constant guard would give a decision at cost at most $k$. The old witness has price $`O(nk)`$ and at most $`n+1`$ rectangles per matrix after all the pins.

Set $`N=\lceil(n^2 k)^{1/A}\rceil=k^{1/A+o(1)}`$. Eventually $`N\gt m`$. Let $E$ be the OR of the $`N-m`$ fresh inputs and take $`h=g\lor E`$. The old inputs matter with the new ones set to zero and each fresh input matters on the all-zero assignment. In fact

```math
 S_0(h)= S_0(g)+N-m .
```

The OR gives the upper bound. For the lower bound, set the new bits to zero one at a time. Each is still essential when pinned. Its wire must have a binary parent, since the output still depends on the old bits. Its parent simplifies to zero or the other child, removing at least one physical gate even with arbitrary sharing. This proves the equality and hence the stated size estimate.

## Paying for the full guard

Use $`H'=[|x|+|y|\ge p]`$, with $x$ old and $y$ fresh. If $L,U$ are the old children, the new ones are exactly

```math
 L'=L\lor E,\qquad U'=H'\land(U\lor E).
```

At zero fresh weight we recover the old split. Otherwise the target is one. Supply the children by these formulas and charge the full threshold once. For clarity, sorting $N$ bits takes $`O(N\log^2(N+2))`$ positive gates. Pad to a power of two with zeros, sort each half recursively and merge sorted halves by recursively merging their odd positions and their even positions separately. In each sorted half the number of ones at odd positions minus the number at even positions is zero or one. Thus after interleaving the two merged lists the only possible inversion is an even position followed by a one at the next odd position. Compare all such pairs in parallel using OR and AND. With a single comparator at length two, merging costs $`O(N\log(N+2))`$ per level of the sort.

For the producer use the old doubled producer OR the new $E$. Extend the support rule by accepting every support with a fresh label. Each proof takes just one branch. The old answers and covers on that branch are unchanged, and all new proofs are accepted. The fresh leaves, the gates in $E$ and the new root cost at most one rectangle each. These are support-only answers even when proof occurrences coincide on all old labels. We obtain

```math
 s+C+1\le O(nk+N\log^2(N+2)).
```

Here $`nk\le N^A/n`$, where the original $n$ tends to infinity. This gives the asserted strict budget for fixed $`A\gt1`$ eventually. The length choice is related to [the earlier price review](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#choosing-the-length-last). Adjoining ignored bits directly would change a threshold on the whole input. The OR makes the extra inputs essential and pays for the affected branches.

This calibration gives polynomial decision size at each prescribed polynomial budget. It does not show a superpolynomial loss in that budget.
