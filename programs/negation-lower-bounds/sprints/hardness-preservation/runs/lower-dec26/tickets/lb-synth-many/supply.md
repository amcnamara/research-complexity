# Choosing a supplying region costs order one bit per clause

SYNTH · [family](../../../../../../OBLIGATIONS.md) · candidate density comparison. For soundness there is a second way to use the simultaneous report estimate. [HOST (4)](https://github.com/amcnamara/research-complexity/blob/a5b46b2af28859caf067c463a686fe3bd2bff08f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/choices.md#choosing-one-supplying-region-in-unrestricted-mixed-clauses) applies at a **larger** information scale when each choice specifies a supplying region. It does not by itself give the desired binary list estimate.

## Density result

On the [assigned law](law.md), let $F$ be a term of price at most $`n^A`$ and winner mass at least $`n^{-A}`$. Mark $J$ clauses of the form in the question. Each consists of a predicate in one region and a signed disjunction. We can also mark pure raw clauses by taking the predicate false. For each marked clause each entry must choose a **particular** region where some alternative of the clause holds. An entry works if all the chosen regions supply their clauses. The other conjuncts are still required on the inputs under consideration.

For $`J\le L\ell^{O(1)}`$ there is a list, fixed before the winner is observed, covering a $`1-o(1)`$ fraction of the accepting mass with log size
```math
 O_A(J+L). \qquad (33)
```
Even $`O(J+AL)`$ holds with an absolute implied constant. No restriction on raw incidence, repeated literals or signs enters (33), and this comparison would allow overlap with the predicate region too.

**Proof.** First use independent bits of bias $`\beta`$. Scan the marked clauses in order. In each raw part test literals until the first true literal or exhaustion, remembering every bit across **all** clauses. At the first true literal choose its region. On exhaustion choose the predicate region. These choices all work on marked passers. For an empty clause there are no such passers. Each query to a fresh bit has conditional probability at least $`1/64`$ of satisfying its literal. Such a success settles a clause, so there are at most $J$ successes. Earlier answers reused at no cost can only shorten the scan.

Truncate after $`T=\lceil4096(J+(A+2)L)\rceil`$ fresh queries. The chance of needing another query is at most $`2^{-(2A+6)L}`$. Generate each favorable answer from an independent uniform number and continue the indicators with dummy Bernoulli trials after stopping. Continuation requires at most $J$ successes among $T$ trials dominating bias $`1/64`$, whose mean is at least $`64(J+(A+2)L)`$. The binomial lower tail gives the estimate.

There are at most $`2^T`$ completed leaves, each specifying one full choice. For the transfer, forget the paths. The event that the marked clauses pass and no listed choice works is observable from the predicate outcomes and the OR of the raw literals per region per clause. This takes at most $`2J`$ bits per region. [Equation (1)](law.md#the-comparison) gives actual missed mass $`o(2^{-AL})`$. The law need not make fresh answers independent on the actual scan. Intersecting with passage of any unmarked conjuncts can only decrease the absolute error. This proves (33).

## Strict difference from the binary test

For $`L\ll J\le L\ell^{3/2}`$ the worst log cost of supplying half the accepting mass is $`\Theta(J)`$, even on terms with $`M(F)=1`$. Here is an example. Reserve $`d=\lceil256\ell\rceil`$ large raw regions and one further large predicate region. Take one fresh positive literal from each raw region in every clause, and one fresh positive literal as the regional test. Use distinct positions for all the occurrences. The partition, occurrences and wiring cost $`m^{O(1)}`$.

Uniformly inject within the chosen regions. Except on mass $`2^{-\omega(L)}`$ of winners their individual fractions of ones are at least $`1/64`$, by the [regional estimate](cuts.md). At a fixed such winner, for any given clause all its raw bits vanish with probability at most $`(63/64)^d`$ over the injections. Since $`J(63/64)^d=o(1)`$, some fixed injection has all raw clauses true at once on $`1-o(1)`$ mass. Their conjunction is a single permitted binary entry covering at least half the passers.

In contrast, one fixed choice of supplying regions requires $J$ prescribed distinct ones. Under the independent law its probability is $`\beta^J\le 2^{-3J}`$. A list of $`2^J`$ choices therefore has successful probability at most $`2^{-2J}`$. Apply (1) once to the union to see that it covers a vanishing fraction of the winner mass. All the raw literals are outside their respective predicates. The density theorem and the lower example concern proof descriptions only.

## Consequence under the additional rejection premise

Suppose each term rejects every required loser and [HOST's region-choice bound (4)](https://github.com/amcnamara/research-complexity/blob/a5b46b2af28859caf067c463a686fe3bd2bff08f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/choices.md#choosing-one-supplying-region-in-unrestricted-mixed-clauses) applies. Assume every clause needing a choice is marked, or that all unmarked clauses have a fixed supplying region on passing inputs. Ordinary local conjuncts can remain. Use the uniform distribution on the list (33), extended by the fixed choices. On covered passers the probability of a successful choice is at least $`2^{-T}`$. Thus $`T\le c\lambda/8`$ contradicts (4), which allows only a $`2^{-\omega(L)}`$ fraction of passers at this success level. Since $`c\lambda=\Theta(k)`$ and $`L=o(k)`$, this gives the necessary count
```math
 J=\Omega(k). \qquad (34)
```
For counts already larger than the range needed for (33), the necessary order is automatic. One can likewise supply an extra list on the unmarked clauses and add its log size if the two lists still cover a common positive fraction.

In particular $`(c\nu)^2/L=\Theta(L\ell\nu^2)=o(k)`$. If **all** clauses requiring a region choice are the $N$ mixed clauses, (34) already excludes a dense sound term throughout that smaller range. But a separate, unbounded-count raw CNF across regions can require extra choices. It cannot silently be treated as an ordinary local conjunct of (4). In that case the binary [noncanonical list bound](https://github.com/amcnamara/research-complexity/blob/a5b46b2af28859caf067c463a686fe3bd2bff08f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/choices.md#which-lists-are-covered) allows including all pure raw clauses in every identifier and has the smaller budget $`2^{-19}c\nu`$ in log size. Equation (33) does not resolve the uniform question for $`M(F)`$. Neither (33) nor (34) gives a lower bound against unrestricted circuit redesign.

## Why the unmarked raw clauses matter

A separate pure raw CNF of the allowed price can force much higher region-choice cost by itself. Take $`s=\lfloor L/2\rfloor`$ disjoint words of $`d=\lceil\ell^2\rceil`$ bits each, with one bit per word in each of $d$ distinct large regions. Impose a prescribed parity on each word by one pure signed clause forbidding each word of the other parity. Choose the vector of $s$ parities with largest winner probability. This gives density at least $`2^{-s}`$ on the actual law. The $`s\,2^{d-1}`$ clauses, variable names and all local data fit $`n^A`$ since $`d=o(L)`$. One conjunction of all these raw clauses suffices for the binary model.

For a full supplying choice, each clause supplies just one literal. If consistent, the chosen literals fix **all** word bits. Otherwise a single free bit could be flipped without falsifying any selected literal, violating the parity in that word. This argument concerns the full Boolean cube on which the pure CNF is defined. A choice therefore has product probability at most $`(63/64)^{sd}`$. Even the union of $`2^{sd/128}`$ choices has product mass $`2^{-\Omega(sd)}`$. Its event needs only the $s$ word bits per region as reports. By (1) it covers a vanishing fraction of the passers. Here $`sd=\Theta(L\ell^2)\gg k`$. This density control precludes charging unmarked pure clauses for free in (34). It makes no claim of loser rejection.
