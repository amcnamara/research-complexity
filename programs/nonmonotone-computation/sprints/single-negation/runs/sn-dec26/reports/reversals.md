# Large reversed weights on an entire rectangle

**Supervisor candidate for [saving](../../../../../OBLIGATIONS.md), 26 December 2026.** A failure of the linear price bound for a unit margin would force more than an exceptional pair. For every cheap solution there must be many distinct minimal winners and many distinct maximal losers with large reverse weight on **every** cross pair. Their restricted separator cost remains a different question.

## Statement

Use [RANDOM's penalty model](../tickets/sn-slack/penalty.md#two-prices) at `1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b`. Let $h$ be a nonconstant increasing bit on $m$ raw inputs and $`M=S_0(h),s=S_1(h)`$ its minimum exact sizes with zero and at most one NOT. Count binary AND and OR and unary NOT once per gate including input negations, with free wires, constants, depth and unrestricted sharing and redesign. Take the minimal winners $Y$ and maximal losers $Z$. Give positive tests $`P_i`$ nonnegative weights $`w_i`$ with

```math
\begin{aligned}
T&=\sum_i w_i(s+1+S_0(P_i)),\qquad a(x)=\sum_i w_iP_i(x),\\[0pt]
g(y,z)&=a(y)-a(z)\ge1,\qquad
B(y,z)=\sum_i w_i(1-P_i(y))P_i(z).
\end{aligned}
```

The inequality holds on $`Y\times Z`$, hence on all winner and loser pairs by monotonicity. Pool equal tables to obtain a finite list. No cap on individual prices or on support is needed.

Fix $`b\ge1`$ and an integer $`1\le k\le2^m`$. Either there are $k$ members of each side with $`B(y,z)\gt b g(y,z)`$ on **all** $`k^2`$ cross pairs or, with $`d=m+1`$,

```math
M\le 14mk+O\big(d^3(1+b)(1+\lceil\log_2 k\rceil)T\big). \qquad (1)
```

Thus along any sequence with $`M/T`$ growing faster than every polynomial in $m$, for **every** polynomially bounded $b$ and sufficiently large $m$, take $`k=\lfloor M/(28m)\rfloor`$. The trivial positive term expansion gives $`M\le m2^m`$. The second alternative fails. The rectangle can depend on the tests and on $b$.

## Short paths through inputs close to the threshold

Call a pair good when $`B\le bg`$. Suppose no two sets of size $k$ have all their cross pairs bad. If one side has at most $6k$ elements, use the corresponding disjunction of minterms or conjunction of clauses, at cost at most $6mk$. Otherwise keep as anchors the $6k$ winners of lowest score and the $6k$ losers of highest score. Break ties arbitrarily. Consider the bipartite graph of good pairs on the anchors.

Delete from either side any nonempty set $S$ of size at most $k$ with fewer than $`2|S|`$ surviving neighbors. Delete only $S$, then repeat. Fewer than $k$ vertices disappear on each side. Indeed at the first violation the offending side has lost fewer than $2k$, the other fewer than $k$. In the original anchor graph the union of the neighbors of all deleted vertices on the offending side has size below $`2(2k)+k=5k`$. Count the neighbors at each deletion and include all previously deleted opposite vertices. This leaves $k$ nonneighbors across from at least $k$ deleted vertices, a contradiction.

In the surviving graph any two opposite anchors have a walk of length at most $`2r+1`$ between them, where $`r=\lceil\log_2 k\rceil`$. Starting at each, take simultaneous steps to the sets of all neighbors. Until a side reaches size $k$ it doubles. Thereafter using just $k$ elements keeps its next size at least $k$. After $r$ steps the two sets are on opposite sides and some edge connects them. This also works at $`k=1`$.

Set aside **all** original anchors and all remaining vertices with no surviving anchor neighbor. The latter number is below $k$ on each side by the same forbidden rectangle condition. Each remaining pair $`y,z`$ now has a good walk of length at most $`2r+3`$ with internal vertices all anchors. If either remaining side is empty, a constant separates what remains.

Define the weighted Hamming distance $`D(x,x')=\sum_i w_i|P_i(x)-P_i(x')|`$. Across any winner and loser $`D=g+2B`$. On every edge of the walk the gap is at most $`g(y,z)`$ by the choice of anchors, even if the scores tie. The triangle inequality gives

```math
g(y,z)+2B(y,z)\le(2r+3)(1+2b)g(y,z).
```

## Paying for the extension once

Write $`L=(2r+3)(1+2b)`$. On the remaining pairs take $`\eta=1/L`$ and double all weights. Then $`2(g-\eta B)\ge g\ge1`$. The [exponential moment proof of (9)](../tickets/sn-slack/penalty.md#why-a-little-extra-penalty-suffices) applies just to these pairs. To spell out the restriction, write $W$ for the doubled mass and $`\rho=1+\eta`$. A draw $P$ with the normalized weights satisfies

```math
\mathbb E\,\rho^{P(z)-P(y)}
\le 1-\frac{\eta}{\rho W}.
```

For $`J=\lceil8d\rho W/\eta\rceil`$ independent draws, a nonpositive total gap on any remaining pair has probability at most $`2^{2m}e^{-8d}\lt1/4`$. Expected total price is $`2JT/W`$. Fix a list separating all remaining pairs within four times this price. A common integer threshold separates them. For $`J\le2^m`$ binary sorting costs $`O(Jd^2)`$ as in the cited argument. Otherwise a direct term expansion for the entire bit costs at most $`m2^m\lt mJ`$. Since $`1\le W\le2T`$ in the nonempty case, this costs $`O(d^3LT)`$ in total.

For each set-aside winner OR into the answer the AND of the coordinates it contains. For each set-aside loser AND into the answer the OR of the coordinates outside it. These repairs cannot damage any correct opposite label since no winner lies below a loser. Each correction costs at most $m$ gates including its attachment. There are fewer than $14k$ corrections. Correctness on the two extremal sets gives correctness everywhere by positivity. This proves (1).

## Controls and scope

One bad pair alone can have arbitrary reverse weight. On $2j$ bits with $`j\ge2`$ use the threshold $`h=[|x|\ge j]`$. Fix one minimal winner $u$. Take $h$ with weight $`b+2`$ and the OR outside $u$ with weight $`b+1`$. The gap is at least one. On $u$ against each maximal loser meeting the exterior the gap is one with reverse weight $`b+1`$. Every other minimal winner passes the OR. The bad graph is a star, so no two-by-two obstruction follows. The test list is intentionally redundant.

Conversely a large rectangle need not be hard. On the same threshold replace the OR by one raw coordinate. Every minimal winner omitting it and maximal loser containing it form a bad pair, yet the threshold itself separates the rectangle cheaply. An implication about the **minimum separator price** of a bad rectangle would need a further argument. This is the question in `sn-reverse-box`.

[Finite replay](reversals.py) checks the graph step, both controls and the extension from extremal inputs. The argument uses the existing relative reverse-weight estimate after deleting endpoints. It is distinct from [low-rank rounding](../tickets/sn-reverse/rank.md) and from the [one-sided greedy test](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md) on a globally correct side. Those tests and the example here supply no verdict on the unrestricted ratio. No independent verification or priority claim is made.
