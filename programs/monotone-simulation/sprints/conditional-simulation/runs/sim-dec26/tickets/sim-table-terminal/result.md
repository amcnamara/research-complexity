# Matching terminals at the square-root logarithmic gap

**TABLE · reuse · candidate for review.** Boundedly many positive subset counts cannot suffice. With the whole matching priced, the exact order at which this restriction disappears is $`\Theta(M/\log M)`$ counts for a matching of size $M$. A polynomial positive decoder at that order preserves **every** low partial-mask evaluation of an arbitrary signed terminal. The remaining question is the existence of the terminal itself. I have no derivation from ordinary size alone.

## What is being decided

Assume eventual polynomial ordinary native HALF-CLIQUE size on $`N=\binom V2`$ labelled edges, with clique order $`K=\lceil V/2\rceil`$. At every large order allow one start $`N/3\le w\le 2N/3`$, one matching $F$, and a polynomial list of signed answers and fixed price sets $`E_j\subseteq F`$, $`m_j=|E_j|\ge N^\beta`$. Each answer must reject every false graph at exactly

```math
q=w+g,\qquad g=\lceil\sqrt{\log_2 N}\rceil.
```

Every true graph of weight $w$ needs at least one proof in one entry with at most $`m_jN^{-\gamma}`$ distinct negative leaves in $`E_j`$, for fixed $`\beta,\gamma\gt0`$. Charge binary AND and OR and unary NOT including input signs. Constants, wires and fan-out are free. Use arbitrary depth and one common polynomial size bound, allowing its degree to change in a conversion. This is [TABLE (16)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md#the-condition) on one matching.

## Which positive summaries can suffice

* **Necessity for the full matching.** [Equations (1)–(5)](counts.md) fix one outside graph realizing an AND of disjoint pair ORs. After a proof's actual negative leaves are fixed, each count is the number of high priced positions in a subset. Allow even adaptive sets, arbitrary outside logic and arbitrary decoding consistent with positivity of that partial evaluation. Mixing the shorter left word with the other right word leaves an empty pair. Adding the exact deficit and gap gives the contradiction at $q$. With $`E_j=F`$ throughout, any complete polynomial list of these explicit alternatives needs $`\Omega(M/\log M)`$ counts in some entry.
* **Sufficiency for preserving any terminal.** [Equations (6)–(13)](decoder.md) use one fixed family of $`O(M/\log M)`$ counts. The decoder uses only positive unary thresholds and binary positive gates. Each absent output loses at least one credit in each of $`g+1`$ disjoint neighborhoods. The sum prevents even inconsistent local reconstructions from creating a false bit throughout the interval. The additional cost per entry is at most $`O(N^2+M^7)`$, or the decoder may be shared. The original negative rails and all operating costs of a bypass rule remain. This gives equivalence with unrestricted terminals, conditional on their existence.
* **Different subsets.** [Equations (14)–(18)](subsets.md) use one layout against the whole list. If $l$ dyadic size scales occur, some entry requires $`\Omega(m_j/(l\log M))`$ counts even allowing arbitrary logic off its own set. The decoder works with $`O(m_j/\log m_j)`$ per entry. The possible factor $l$ remains open. Separately, at most $`g+1`$ fixed nonnegative weighted sums, even of unbounded precision, fail when acceptance is increasing in the sums.

The count lower bound allows all cheap masks and counts every explicit alternative. A DAG can encode exponentially many implicit choices. The bounds do not turn their number automatically into circuit size. An unrestricted nonlinear positive summary can even compute the pair predicate itself. The [earlier visible-role control](https://github.com/amcnamara/research-complexity/blob/5d4f7863ce58f98825ebe91c7fd48d45dbc98e54/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-forest/control.md) and the guarded control after (13) each cover their own support with zero matching negatives. Neither proves completeness on all low graphs.

## What would settle the unrestricted question

**One outside suffices after polynomial enlargement.** [Equations (19)–(22)](fiber.md) give a single outside graph at the middle start of order $`V=v^p`$, $`p\gt\max(2,2/\gamma)`$. For **every** old weight and **every** nonempty subfamily of true old words there, choose uniformly from that subfamily and lift by balanced groups in the matching. It would suffice that one polynomial signed entry, chosen for the subfamily, rejects every false upper graph in that layout and wins at least an inverse-polynomial mass of the lifts at the stated negative price. Both polynomial degrees must be fixed. A hidden-position argument preserves at least half of that mass. A polynomial number of fixed copies covers all old true words. Conversely positive bands give the local test with zero negative price.

**At unchanged order**, [the outside selector](outside.md) uses the ordinary premise to pay for one locally valid description per outside, with a common polynomial length and price slots fixed before the outside. Its interpreter also preserves suppressed rails. Thus the number of outside graphs presents no separate selection cost beyond polynomial size under this premise.

By [TABLE (16)–(22)](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md#pay-for-all-the-choices) and the converse above, the missing local test is equivalent as a family assertion to positive answers at every native interval of span $`\lceil\sqrt{\log_2 r}\rceil`$ for old length $`r=\binom v2`$. This would give an exact polynomial circuit with at most

```math
\left\lceil\log_2\left\lceil r/(1+\lceil\sqrt{\log_2 r}\rceil)\right\rceil\right\rceil
```

NOTs. That budget still needs the additional premise. No change to the ordinary-only budget or to K3 follows.

**Next decision.** Check the positive decoder at wrong subtotals and the conditioning in (21) independently. For a new construction test the single fixed layout with the subfamily chosen adversarially, even when the successful fraction is smaller than the unconditional mark-loss estimate. An obstruction there must defeat unrestricted positive processing of the counts at (8) with the allowed negative leaves.

[Sources, coverage, replay and limitations](evidence.md)
