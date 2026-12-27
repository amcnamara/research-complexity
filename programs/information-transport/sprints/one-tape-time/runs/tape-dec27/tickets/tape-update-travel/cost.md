# Which travel costs are compulsory?

Use the [local model and preparation](travel.md) at `83fe75adaadc04108ea98028d338133211476ac5`. Put $`n=2^d`$, write $Q$ for the number of states and $`G\ge2`$ for the work alphabet size. Logarithms are binary. There are two different lower bounds. The first applies to every table. The second explains a loss in a particular search strategy, even after tuning its probabilities.

## The accessible part of the preparation

Let $T$ be the largest distance ever reached from the starting position through the answer. It is bounded by the total number of work moves, hence also by local steps. Any path with $`T\le t`$ sees only the state and the initial $`2t+1`$ work symbols about the head, plus the input and subsequent coins and changes. Translations of the head and this word are immaterial. Stop without accepting at the first attempted exit. For all queries together the probability of acceptance before exit is specified by one of at most

```math
QG^{2t+1}
```

profiles. This statement allows unbounded computation in the interval and arbitrarily many changes. Equal initial views can be coupled step by step through the first exit, including the action attempting it.

If all paths stay within $t$ for all queries and all arrays with their respective preparations, different arrays require different views. A differing row gives an acceptance gap of at least $`1/3`$ on a common query. Thus

```math
(2t+1)\log G+\log Q\ge dn .
\qquad (1)
```

There is also a bound on actual accepting trajectories. For a uniform array and any $`1\le r\le n`$,

```math
\Pr_A\left[
\begin{array}{c}
\text{some admissible preparation has at least }r\text{ addresses }i\\[0pt]
\text{with }\Pr[\text{accept and }T\le t\mid i,A[i]]\gt 1/3
\end{array}
\right]\le QG^{2t+1}2^{-dr}.
\qquad (2)
```

For each fixed view declare all pairs where the truncated probability is strictly above $`1/3`$. On a valid preparation no declared pair can be wrong, since truncation only discards accepting mass. Discard inconsistent declarations. A profile declaring at least $r$ addresses prescribes at least $r$ particular rows before the draw. Its probability of agreement is at most $`2^{-dr}`$. Union over views proves (2), including tapes selected after seeing the array.

For example take $`r=\lceil n/4\rceil`$ and $`t=\lfloor dn/(16\log G)\rfloor`$. Except with probability $`2^{-\Omega(dn)}`$, every valid preparation on the array has at least three quarters of addresses with probability at least $`1/3`$ of **accepting and traveling farther than** $t$ on the positive. Taking $`t=o(dn)`$ and $`r=\lceil( (2t+1)\log G+\log Q+d)/d\rceil`$ leaves a vanishing exceptional fraction of addresses and failure probability at most $`2^{-d}`$ for large $d$. These are movement costs for reaching information. The proof cannot require expensive updates inside the accessible region.

## Cost of the earlier full sweeps

In the [previous divider implementation](../tape-update-choice/choice.md) at `85f852c1bf7aee3ae7ca392739aadeb13dc4058c` fix the number $k$ of stages before increasing $d$. Write $a$ for the first stage's digit length, so $`a=d/k+O(1)`$. A child body has at least $`d2^{d-a}`$ row cells. The outer stage charges travel over these bodies even when it ignores all their nested headers.

* There is a path on which every test in the first range fails until the cap $`2^{12(a+k+2)}`$. The required full sweeps alone cost at least $`d2^d 2^{12(a+k+2)}`$ local moves. This path has positive probability. It shows why the earlier bound on every path cannot be replaced just by a sharper analysis.
* Even on correct searches, at the last genuine split of that stage just two children remain. Each sweep to the only divider passes a whole child and succeeds with probability $`2^{-6a}`$. The chance that any of the first $`2^{6a-1}`$ independent tests there succeeds is at most one half. On every positive query the previous proof gives probability $`1-o(1)`$ of completing the genuine splits and accepting. Thus with probability at least $`1/2-o(1)`$ there are at least $`d2^{d+5a-1}`$ moves and acceptance. Early termination can only decrease the chance of a quick success.

These statements price the specified layout and rule. Allowing $k$ to grow in that construction uses growing state to select the level. A choice budget by itself does not pay for a skipped child.

## An obstruction for any fixed divider probabilities

Consider $`2^a`$ children in order with the usual binary bisection. Internal nodes are at depths one through $a$, with a divider between their child ranges. A sweep of a genuine range tests its dividers from left to right until first success, with independent tests of fixed individual probabilities $`p_v`$ at the dividers $v$. These probabilities can depend arbitrarily on the instance and the position but are unchanged in all the enclosing ranges. Assume each genuine range has positive success probability and, conditional on success, its own middle wins with probability at least a common constant $`0\lt c\lt1`$.

**Claim.** Put $`\rho=1-c^2`$ and $`\epsilon=-\tfrac14\log\rho\gt0`$. Except for a fraction $`2^{-\Omega_c(a)}`$ of the child indices, the divider $v$ for the last split on their path has

```math
p_v\le 2^{-(1+\epsilon)a}.
\qquad (3)
```

In particular the conditional middle guarantee may be much weaker than a majority. Requiring any fixed positive share suffices.

**Proof.** For a range rooted at $v$ write $`s_v`$ for the chance that its sweep succeeds somewhere, and $l,r$ for the two child ranges. An individual child with no divider has success probability zero. Then

```math
1-s_v=(1-s_l)(1-p_v)(1-s_r),\qquad
(1-s_l)p_v\ge c s_v .
```

The event of winning in the left child excludes winning at the middle, so $`s_l\le (1-c)s_v\le1-c`$. All descendants of a left turn therefore have success probabilities at most $`1-c`$, since their tests form subsets. This eliminates the possibility of unit success before we introduce odds.

For such a node put $`u_v=s_v/(1-s_v)`$. The failure product gives

```math
1+u_v=(1+u_l)(1+p_v/(1-p_v))(1+u_r).
```

Thus $`u_l+u_r+p_v\le u_v`$. Moreover $`p_v\ge c s_v\ge c^2u_v`$. The sum of the two child odds is at most $`\rho u_v`$. Iterate this inequality down any subtree after a first left turn.

Set $`f=\lfloor a/2\rfloor`$ for $`a\ge2`$. A fraction $`2^{-f}`$ of child indices begin with $f$ right turns. All other final dividers lie under one of the $f$ disjoint first-left subtrees rooted at depths two through $`f+1`$. At each such root the odds are at most $`1/c`$. Hence the sum of $`p_v`$ over those final dividers is at most $`f\rho^{a-f-1}/c`$. Each final divider serves exactly two indices. The exceptional fraction for (3) is bounded by

```math
2^{-f}+\frac{2f}{c}\,\rho^{a-f-1} 2^{\epsilon a}
=2^{-\Omega_c(a)} .
```

This proves the claim.

**Application.** Suppose an accepting search on a positive must, except with probability $`o(1)`$, have obtained a successful actual sweep of its genuine last pair. Suppose each such test starts at the left of that pair and crosses at least $`d2^{d-a}`$ cells before testing its middle. Even if the times of those tests are chosen adaptively, the chance of success among the first $`\lfloor 2^{(1+\epsilon)a}/4\rfloor`$ is at most $`1/4`$ by (3) and fresh coins. For each nonexceptional index, completeness $`2/3`$ therefore implies at least $`5/12-o(1)`$ probability of acceptance with $`\Omega(d2^{d+\epsilon a})`$ moves. This is an extra exponential factor for a first digit of linear length. The restriction on starting each sweep excludes waiting next to the divider and tossing repeatedly there. The [new outer search](travel.md#a-round) needs no prescribed middle to win. It uses the old strategy only inside polynomial-size directories.

## Machine controls

* Deterministic local execution cannot meet both budgets on every array. The [short-address bound](../tape-update-address/address.md) at `6b522e2256723c9a8259acf6d72de4d7b1247a57` requires exponentially many changed cells on most positives for typical arrays even with unlimited travel. With deterministic execution and preparation the per-input error condition demands exactness. [The mixture extension](../tape-update-choice/sites.md) at `85f852c1bf7aee3ae7ca392739aadeb13dc4058c` also handles a distribution on initial tapes.
* If changes are unlimited, deterministic local execution can reach the same time scale. Lay out all literal pairs in order with a blank $d$-bit buffer at each. Keep the address in the first buffer and compare it with that record's number by marked shuttles. On a mismatch copy the address to the next buffer by shuttles across the adjacent records and continue. Each record takes $`O(d^2)`$ steps, including all marks, and $`O(d)`$ distinct changes. On a match use the remaining input to compare the row. Thus the additional cost of forbidding random choices appears in the edits here.
* A free nonuniform transition table can store the whole answer trie, read $`2d`$ bits and decide with no edits or physical search. It abandons the fixed local table. A sound nondeterministic branch can skip records and guess a matching literal pair, spending no edits and at most $`O(d2^d)`$ travel. The existence of a correct branch does not supply the required probability of acceptance.

Consequently (1) and the construction locate the joint worst-case time for all arrays within polynomial factors in $d$ of the cost of reaching explicit information. They leave open the best such factor. Neither the information count nor the restricted obstruction gives a further exponential movement charge for general local updates in this experiment.
