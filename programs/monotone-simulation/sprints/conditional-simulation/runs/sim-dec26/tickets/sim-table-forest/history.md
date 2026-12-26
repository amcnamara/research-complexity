# Reading an edge and using its negative are different charges

Work under [the fixed low law (1)–(5)](law.md). Fix $`E\subseteq F`$ of size $m$, a signed answer rejecting every upper false graph, and a deterministic address rule. A rule may see the entire word outside $E$, the partition and the layout. Within $E$ it sees only past replies until it reads the next address. Repetition is allowed. Neither its computation time nor the complexity of its update matters to this lower bound. The rule is fixed before the low graph is sampled, with arbitrary dependence on the displayed side information.

For any prefix let $`Q\subseteq E`$ be the distinct priced positions read. The prefix may even be picked in hindsight. For a proof with positive and negative sets $`P,T`$ define

```math
\begin{aligned}
b&=|T\cap E|, &
z&=|Q\setminus Y|,\\[0pt]
u&=|(Q\setminus Y)\setminus T|, &
h&=|(P\cap E)\setminus Q|.
\end{aligned}
\qquad (6)
```

Here $u$ counts actual negative replies **missing** from the proof and $h$ counts distinct positive leaves outside the prefix on priced positions. Both quantities are observable from a proof and its genuine trace. Unpriced leaves are unrestricted. Put $`k=|A\cap E|`$ as in (3) and assume $`g+1\le\alpha m/4`$.

## Simultaneous prefix bound

For any fixed $`0\lt\delta\lt1/2`$, except with probability at most

```math
2\exp(-2\alpha^2 m)
 +(B+1)(m+1)\exp(-2\delta^2\alpha m),
\qquad (7)
```

**every prefix and every proof** with $`b\le\alpha m/16`$ satisfy

```math
 b+u+h\ \ge\ z+h\ \gt\ (1/2-\delta)k
 \ \ge\ (1/2-\delta)\alpha m .
\qquad (8)
```

To see this, condition on a good partition. Temporarily draw the $B$ data bits independently and fairly. After fixing the data outside $E$, the $k$ active bits within $E$ are still independent and fair. Delete repeated probes and probes outside $`A\cap E`$ from the answer sequence. Append the unused active addresses in fixed order if the rule stops. The resulting bit sequence is uniform on the $k$-cube. For instance the original active bits can be reconstructed from any prescribed sequence by replaying the rule, then completing the unused addresses. Off-promise behavior can be fixed arbitrarily using only the information already observed.

For any $`0\le j\le k`$, let $`Z_j`$ count zeros among the first $j$ of those bits and $`U_j`$ count ones in the suffix. Complementing the first $j$ bits preserves uniformity. Thus

```math
 \Pr[Z_j+U_j\le d]=2^{-k}\sum_{i=0}^d\binom ki
 \quad (0\le d\le k).
\qquad (9)
```

Union bound over $`k+1`$ possible prefixes. At $`d=\lfloor(1/2-\delta)k\rfloor`$ the single tail is at most $`\exp(-2\delta^2 k)`$. Restoring the conditioning that the **whole** data set has exactly $a$ ones costs at most $`B+1`$, since that binomial value is a mode. This conditioning is applied after averaging over all data outside $E$.

For the prefix in (6), take $`j=|Q\cap A|`$. Then $`z\ge Z_j`$, $`b+u\ge z`$, and (4) gives $`h\ge U_j`$. This proves (7)–(8). The argument takes no union over the possible proofs, visited states or leaves of the decision tree.

## Application to the explicit history

The [paid paired history and terminal word at 9d3a41d80, (12)–(15)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/weak.md) give a sufficient certificate. Its budget pays all distinct negative answers read in the priced set. It may also use the positive guard of a guessed subset $`I\subseteq E`$, with $`|I|\le h_0`$. Every priced positive used in the history enters through a selected probe, and (13) uses no other raw positive inside $E$ except the guard. Thus $`h\le h_0`$ at the actual end. If $z$ is small and this certificate works with only the read negatives enabled in $E$, then some genuine proof has $`b\le z`$. Repeated wire use does not change the count.

Take $`\delta=1/4`$. With $`z\le\alpha m/16`$ and $`h_0\le\alpha m/16`$, this contradicts (8) off the exceptional event. The same conclusion holds with an arbitrary terminal after the history if its winning proof has that few additional priced positives and its negative cost is small. It may be correct only on the two specified layers and use any functions of the paired replies, earlier choices and the entire unpriced input. In particular **changing the history threshold, address strategy or terminal guess rule cannot make the original low-read certificate work on one forest**.

A separate fixed upper-sound fallback is another entry if its proof obeys the test. An arbitrary signed fallback need not obey it. Likewise an OR of many terminal branches is covered whenever the selected proof has the stated form. An edge set priced for one branch need not be the price set for the whole OR. If the branches have different fixed address rules for the same price set, count those rules in the union bound too.

## Quantifiers, price and the remaining case

The order is one low law per $`V,w,F`$, followed by any fixed entries, sets and rules. A low graph chooses any entry, prefix and proof. For $`m_j\ge N^\beta`$, inverse-power request fraction and a polynomial number of fixed entry and rule pairs, the sum of (7) tends to zero. Thus some low yes defeats all such certificates. More quantitatively for fixed $`\delta`$ a covering by explicitly listed pairs with minimum set size $`m_*`$ needs at least $`\exp(\Omega(m_*))/((V+1)^2+2)`$ pairs. This is a list length bound. It does not bound the number of implicit traces inside a DAG of a given size. Paying for an unshared list of $L$ entry circuits of sizes $`s_j`$ costs $`\sum_j s_j+L-1`$ including the OR, and the obstruction still applies to polynomial lists with shared gates.

A genuine proof may omit many read negatives. Equation (12) of the earlier construction only establishes sufficiency of enabling the whole negative history. It supplies no necessity. With an inverse-power fraction and $`h=o(m)`$, (8) instead requires $`u=\Omega(m)`$. For example a fixed scan of all data followed by a positive threshold can use zero negatives, skipping every zero read. It computes (2) on the layout and witnesses exactly why a bound on $z$ alone is insufficient. It has no guarantee off the layout. The next test must allow these omitted answers.

[Formal finite implications](Pivot.lean) · [Exhaustive controls](prefix.py)
