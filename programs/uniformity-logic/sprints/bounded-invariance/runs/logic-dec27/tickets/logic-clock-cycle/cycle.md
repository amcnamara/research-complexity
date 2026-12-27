# Which return would give a sparse unit clock?

CLOCK · [clock obligation](../../../../../../OBLIGATIONS.md) · 27 December 2026 UTC

**The return criterion is established. The sign of $`\limsup J_n/4^n`$ remains open.** For the assigned rule, a positive upper limit is equivalent to a statement about the consistency of short overlap equations. It would give one deterministic two-head binary machine whose externally eligible length set is infinite and contains no infinite arithmetic progression of positive step. The two alternative single triggers both fail. A fixed finite-state description of a small superset of the visited queues cannot prove failure for the original trigger.

## A test without a supplied seed

Take the [completed permutation](cuts.md) on $`4^n`$ queues, including the fixed zero queue. Its edges implement the given rule. In the nonzero queue $az$, copy the leading digit to the back, subtracting one modulo four only when the last nonzero digit in $z$ is two. The notes use the equivalent increment coordinates obtained by negating the digits modulo four.

1. Select the [marked words](marks.md) by comparing the lengths of runs of zeros following twos. There are $`b=\Theta(4^n/n)`$ selected words. Every cycle returns to these words in at most $n$ moves from any mark.
2. On a selected word $u$ form the [next overlap](lift.md) with endpoint $T(u)$ and label $e(u)$ counting twos emitted on that segment modulo three. Every edge is checked within one word of length at most $2n$.
3. For each selected $v$ consider the equations over $`\mathbb F_3`$ in one variable per selected word

```math
f(T(u))-f(u)=e(u)-[u=v]\qquad(u\text{ selected}).
```

Let $`q_n`$ be the fraction of choices of $v$ for which these equations are consistent. There are absolute constants $`c,C\gt0`$ such that

```math
c q_n^2\le \frac{J_n+1}{4^n}\le C q_n .
```

The equations isolate one cycle because the return just after each two is a base-four increment followed by rotation of a list of gaps. The digit sum rises by one modulo three except at the unique overflow. Exactly one physical cycle has nonzero total label. It contains $`0^{n-1}2`$, and the consistency correction works exactly at marks on that cycle. The two-sided estimate needs a second moment bound on clusters of marks. Coverage and the total number of marks would allow a [counterexample](marks.md#why-the-mean-and-the-coverage-bound-alone-fail).

A [three-copy determinant quotient](lift.md) gives the same limiting test. Including the actual durations gives the exact threshold at each width. These constructions reduce the number of states in a criterion, with no claim of faster evaluation. They still use exponentially many states.

## Acceptance and the adverse case

The predecessor of the seed is the exit $`20^{n-1}`$. In the actual control any continuation across the exit enters a different rotation and can never accept. Only EOF with the entire exit present passes. Thus $`J_n+1`$ in the estimates includes one artificial closing move. For a fixed cache of $`k\ge0`$ whole letters, the single raw word per width $`n\ge k+2`$ has

```math
m_n=2(n+J_n),\qquad d_n=2(n-k)
```

as bit length and peak separation, including the header, both markers, terminal motion and remaining queue check. The external cap $`d_n\le\lceil\log_2(m_n+2)\rceil`$ holds exactly if $`n+J_n\ge4^{n-k-1}`$. See [the endpoint proof](cuts.md#the-real-word-including-crossing-the-exit). The eligible lengths through $M$ number at most $`O(\log(M+2))`$. Therefore some fixed cache yields an infinite progression-free eligible set exactly when $`\limsup q_n\gt0`$. This conclusion concerns that machine family. Neither an all-input bound nor a compiler for arbitrary sources follows.

At width nineteen the [cut replay](cuts.md#adverse-data-and-checks) gives 712,108,426 trigger returns costing 2,836,372,520 single moves through closure. The raw word has 5,672,745,076 bits. Its cap is 33 bits and its peak is 38 before caching. Three whole letters suffice there. Width nineteen contradicts extrapolation of the uncached successes at five through eighteen. A bound on one independently initialized lap cannot settle this comparison.

## What is ruled out

| Trigger in increment coordinates | Proved consequence |
|---|---|
| One | [Parity and doubling](pair.md). For hitting time $`K_n`$, $`D_n=K_n+2\le2n\cdot2^n`$, $`D_{2n}=4D_n`$. |
| Two, the assigned case | [Early physical rows](prefix.md) give $`J_n\ge n(n-1)`$. Every fixed pair of a prefix and a suffix occurs together for all sufficiently large widths. Any $s$-state deterministic test covering these queues accepts a fraction at least $`4^{-s^2-s}`$ for large $n$ depending only on $s$. For permutation tests the fraction is one. |
| Three | [Exact rows](cuts.md#exact-solution-for-the-remaining-single-trigger) give hitting time $`n\cdot2^n-2`$. |

Only trigger two can still give this example at unit with a fixed cache. The early rows permit a large initialized prefix orbit for fixed prefix length and sufficiently large physical width. Substituting the full width for that prefix length would violate the proved range. The regular-cover restriction also gives no lower bound on the fraction actually visited.

**Next decision.** Seek a positive fraction of correctable coordinates or a bound tending to zero for these particular overlap equations. An independent check should target modular isolation including the exit, the two-sided estimate on marks, and the carry crossing between the two simulated rows of [the neighboring rule](pair.md#doubling-preserves-the-actual-control). The larger unit problem remains open even if this test tends to zero. [Source comparison](scope.md) separates known operations from these deductions. Priority and independent confirmation remain open.

## Verification

The four Lean files prove selected local identities and finite counting steps. Each proof note states the remaining hand arguments. Python tests cover the indicated small cases, and the C check targets the adverse width without testing further large widths. From the repository root run

```sh
dir=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-cycle
for item in pair cuts prefix lift
do
  python3 -B "$dir/$item.py" || exit 1
done
for item in Pair Cut Marks Active
do
  (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$dir/$item.lean") || exit 1
done
binary=$(mktemp)
cc -O3 -std=c11 -Wall -Wextra -Werror "$dir/cut.c" -o "$binary" && "$binary"
rm -f "$binary"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```
