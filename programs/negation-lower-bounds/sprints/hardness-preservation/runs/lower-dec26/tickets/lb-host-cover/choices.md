# Sharing a polynomial list of clauses

[The cover bound](cover.md) charges **all** literal occurrences. Here are two consequences if one relaxes that price and allows repeated use of a polynomial list of clauses. This addresses the distinction between a small list of paid alternatives and the number of conjunctions one can obtain by choosing among them. It gives a necessary condition on the [raw score route](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/boundary.md), which remains open.

## A hard distribution for a fixed list

Fix $`p\in[m/32,m/16]`$ and a list of at most $`n^A`$ distinct signed clauses on the raw bits. Also specify at most $`n^A`$ alternatives, each a CNF formed from the list. A **selection** is any conjunction of clauses from the list. In particular conjoining an arbitrary subcollection of alternatives gives a selection after flattening. All lists, including any list of allowed selections, are fixed before the draw. The choice of which selection to use can depend on the entire draw.

Use the construction of [the winner and its exchanges](cover.md#an-accepting-path-must-read-many-positions). Say a selection serves a draw if it accepts $X$ and either

* rejects every $`X\setminus\{v\}`$ for $`v\in K`$, or
* rejects every $`Y_{v,w}`$ for $`v\in K`$ and $`w\in R\setminus X`$.

These are separate ways of serving the draw. In the second, no condition on deletions alone is imposed.

There is a conditioning of the draw of probability $`1-o(1)`$, depending only on the two paid lists, on which the following statements hold.

1. For **each fixed selection**, the conditional probability it serves the draw is at most
```math
2^{-(3/2-o(1))c\nu},\qquad
\nu=\log_2\log_2 m.
```
2. On **every** remaining draw, each serving selection obtained by conjoining alternatives must use at least $`\Omega_A(k\nu/L)`$ distinct alternatives. Repeating a chosen alternative costs nothing in this count.

Thus covering all draws needs at least $`2^{(3/2-o(1))c\nu}`$ different flattened conjunctions, even with a free input-dependent choice. It is enough to cover any fixed positive fraction. The distinction between the two statements is the number of possible choices across inputs versus the number needed together on one input.

## Proof with the two prices separate

Use the same $`q=3k/m`$ and $`f=p-k`$ as in [the switching estimate](switching.md). For each possible live size $d$, take $`\rho=f/(m-d)`$ and

```math
H=(A+2)L,\qquad a=\lceil32H/\rho\rceil,\quad
b=\lceil32H/(1-\rho)\rceil,\qquad
s=\lceil L/\nu\rceil.
```

Here $`s=o(c)`$ and $`\rho,1-\rho`$ are bounded below by constants. Mark the clauses and truncate once for the entire list. The probability of a failed truncation or a marked set with at least $s$ live positions is $`o(1)`$, even after the factor $`(m+1)^2`$ of the exact weight comparison. Indeed the two wide clause errors per clause are at most $`\exp(-16H)`$ each. For the marked set estimate, $`(a+b)q=O_A(L/k)=O_A(\ell^{-3/2})`$ and $`\log_2 s=\Theta(\log m)`$, so the error per clause is at most $`2^{-\Omega(s\log m)}`$. Recall $`\ell=\log_2 L`$.

The query factor in (2) there is

```math
Q=O_A(L/k),\qquad
\log_2(1/Q)\ge (3/2)\nu-O_A(1),
```

since $`\log_2 m=\Theta(\ell)`$. First use the path estimate with $`t_0=\lceil 2(A+2)L/\nu\rceil`$ and take a union bound over the paid alternatives. We have $`t_0+s-1\le c`$ and the path failure probability on successful truncation is at most $`(m+1)^2n^A\max_d 2Q^{t_0}=o(1)`$. Condition on the good witness and pool events, successful clause and live count tests and short paths for every paid alternative. The joint probability is $`1-o(1)`$.

For any selection serving a draw, an accepting path must query all of $K$ in the deletion case. In the exchange case it must query all of $K$ or all of $`R\setminus X`$. In either case the depth exceeds $`\alpha k`$. Take $`t=c-s`$ for this selection. Even if the selection did not occur on either paid list, all its clauses passed the common tests. The path part of switching gives probability at most

```math
(m+1)^2\max_d 2Q^{c-s}=2^{-(3/2-o(1))c\nu}
```

for a deep path jointly with successful clause tests. This is an **unconditional** estimate before dividing by the probability of the good event. It has no factor for choices of other selections and incurs no new truncation error per selection. Division by $`1-o(1)`$ proves statement 1.

If the selection conjoins $u$ distinct alternatives, concatenate one accepting path at $X$ in each of their short trees. This yields an accepting certificate of fewer than $`u t_0`$ queries for $`u\ge1`$. The empty conjunction serves no draw. If the certificate misses one position on each side then it persists under their exchange. If it misses any essential position then it persists under that deletion. Hence $`u t_0\gt\alpha k`$, proving statement 2. No disjointness of supports or independence between alternatives was used.

## Consequences for rank comparisons

A promised signed cover would serve the exchange case by any accepting CNF. Thus even charging distinct clauses separately from the number of CNFs, both counts cannot be polynomial.

For the [raw positive form](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/consensus.md), a term is an AND of requirements, each an OR of CNF alternatives. Take all paid clauses and alternatives across all thresholds. Suppose a nondecreasing score rises on every boundary edge. At a required $X$ take the threshold equal to the score at $X$. It rejects every $`X\setminus\{v\}`$ for $`v\in K`$. The same conclusion holds directly for the odd comparison $`[2r+h\ge2r(X)+1]`$ of **any** nondecreasing rank $r$. In either case choose a true term and a true alternative at each requirement. Their conjunction implies acceptance at the chosen threshold on every input, so it serves by deletion. This works for any such choice.

It follows that the number of distinct selections used to serve these inputs must be superpolynomial, and some winner forces every successful term to have $`\Omega_A(\ell^{3/2}\log_2\ell)`$ requirements even when a different alternative can be used in each. If each threshold were itself just an OR of polynomially many signed CNFs at polynomial total price, the first bound alone would exclude the score regardless of its polynomial span.

The full five layers can make more than this many different selections at polynomial binary gate price. For example, use $p$ disjoint groups of 16 bits, with one requirement per group choosing any one of its 16 positive unit clauses. Every exact transversal has a unique choice and loses every single deletion. This gives $`16^p`$ distinct flattened conjunctions at linear gate price. Adding the OR of each group to the clause list would even let one new CNF implement the same predicate. This example is a control on the counting implication only. It imposes no seed correctness. The two necessary conditions give no lower bound on unrestricted rank width.
