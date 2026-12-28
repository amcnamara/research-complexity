# Measuring a time with ties alone

Assume [the named laws and row calculations](ties.md) with sufficient slack. Write $`J=j+2`$ and take $s$ large compared with $`J+L`$. Use precisely the [joint ledger](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger), [scan choices](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) and [head tests](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#transition-counts-including-zero). The aim is a unit-mass representative for each individual time and the row and head counts needed at that time.

## The two prefixes

The short-return proof for $Y$ in [the row calculation](ties.md#returns-and-strips) works also with $J$ in place of the short length bound $`2L`$. At a corner a horizontal return of length at most $J$ is impossible too. The closed list would contain the unique $X$ in $Y$, and its complement in $Y$ would have positive mass $`s-l`$ for a list of length $l$. This complement would be invariant without a cut, excluded by the strip proof. At any other $X$, a horizontal return in at most $J$ steps is a bounded error inherited backwards by commutation with $v$. Thus it is impossible by (1) of that calculation.

For any retained $X$ we may therefore read positions through $J$ in its row without wrapping. Consecutive prefixes correspond by $v$, testing one diamond at a time. Also retain a positive path from the corner through time $`j+1`$ at $X$. Its tags are fixed and propagate across each tied row. A bounded assertion can use the identities of these particular names. During a nonwrap step the only way to enter a noninitial position of that list is from its recorded predecessor, by the inverse join.

## A count before locating the heads

We need to rule out too many marks. At this point we have not obtained conditional unit mass for a head at an arbitrary $X$. Count instead a tuple $a$ consisting of one first-column root $z$ and, in fixed tape order, a tied head root for every tape. Coinciding names are allowed. Write $`\langle F\rangle`$ for the sum over these tuples. We use the same external conditioning in every term.

On a nonlast row move $z$ to $vz$ and send the heads to their legal destinations in that next row. Each horizontal displacement stays within an uncut segment. Conversely every target head away from $Y$ has a unique source by the arrival test with the common indexed instruction. This gives a change of variables on tuple sums using only one-step incidences. It also carries an additional tied root $x$ bijectively by $v$ when required. The tie to the reference is preserved and reflected even for a displaced head, by horizontal ties and the simultaneous step rule.

The initial tuple has mass one, with every head at the corner. Equating nonlast and noninitial totals gives last-tuple mass one too. On the sums with an additional tied $x$, use $N(x)$ from the sign rules. The initial contribution is zero. At a last row $`N(x)+Z(x)=1`$ by the vertical sign test. Subtracting source from target over nonwrapping steps gives

```math
 \langle [Z]_{\sim z}\rangle
   =\langle {\bf1}_{\rm last}[N+Z]_{\sim z}\rangle .
```

The inner notation inserts a tied root **in the joint sum**. The left side uses the vertical change $Z$ at nonlast rows, then adds the last $Z$ contribution to both sides. Horizontal sign transport and the first-column normalization give conditional tied $Z$ mass one in each tuple. The right side equals $s$ since the last tied class has mass $s$ under any last-tuple reading. Indeed its vertical image is precisely $Y$ by preservation and reflection, and $`[Y]=s`$. Thus

```math
 \langle 1\rangle=s,\qquad
 \langle {\bf1}_{\rm last}\rangle=1 . \qquad (3)
```

There is no inference here from uniqueness on support to normalized conditional probabilities.

A useful variant excludes a bounded error on these tuples, absent initially and inherited backwards on nonwrap steps. The target error mass off $Y$ is the entire error mass. It is at most the nonlast error mass, so there is no loss along steps and no last error. Repeat the weighted sign sum with the error included. Its right side is zero and its left side is the full error mass. This also works with an additional tied cell advanced by $v$, or on $X$ alone as in (1).

## Pricing the late case

Suppose the retained list has Begin and $`J-1`$ marks without End. At the following row timer heads are at $J$ and positions zero through $`J-1`$ have the left delimiter and the marks. These facts follow by comparing two prefixes at a time starting at $Y$. On any later row the right delimiter cannot be in these positions. During further marks and at the source of End, a timer head is outside this prefix. A right move cannot enter it across the left cut or from its right. End writes at the old head, and later the timer delimiter is never created anew. Also any left timer delimiter is at $X$. Begin writes it there and no later step writes one. These are bounded inductive assertions using the retained list for the initial exceptions, with a tied test cell for the left delimiter. Apply (1), or the tuple variant above. At entry to the test the timers are at zero by the required left delimiters.

Use the [clipped digit](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/measured.md#pricing-a-late-guess) at the **actual head in the tuple**. On test and hold sources, use the position clipped at $J$ for a rightward timer and $J$ minus that position for a leftward timer. Else use zero. Denote this potential by $`p_i`$ for timer $i$, the running indicator by $`r_0`$, successive relay indicators by $`r_i`$, and write $`b=J+1`$. A nonsignalled timer stays. On a signalled move the increase is at most one, including entry from outside at position $`J-1`$. Relaying requires the destination delimiter, so the potential drops from $J$ to zero. All timers relay on the final transition. Thus on every nonwrapping edge

```math
 \Delta p_i+b r_i\le r_{i-1},\qquad 1\le i\le d .
```

Initial and last potentials vanish. The last row requires a stop and its only incoming transition is the first final relay. Thus the relay has tuple mass one by inverse transport. Summing and using (3) yields

```math
 (j+3)^d\le\langle r_0\rangle\le s-1=2j+3+(j+2)^d ,
```

contradicting the elementary power gap for $`d\ge2`$. The argument does not assume that the trial guess has a prescribed length.

## Time on an ordinary first column

Keep the retained list through End, at source $`g+1`$ for $`1\le g\le j`$. Now use **only** the first column and a horizontal prefix through $`g+1`$ for the timer projection. Apply the [short-guess projection](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/time.md#a-short-guess-supplies-a-readable-clock) with (1) in place of order induction. In detail, on the recorded rows demand the prescribed timer fields, and on every other row the indicated post-End projection. Begin and the marks force the timer head bits and letters in the prefix. During setup the data tape has the same setup moves. End writes the right delimiter at $`g+1`$ and returns left, Return sources have positions $`g,\ldots,1`$, and Start stays at zero. A head outside the prefix cannot contribute an additional arrival. Indeed two different tied heads of the same tape form an error on $X$ with two extra tied names, impossible by the tuple variant using the two distinct arrivals and their distinct inverse sources. This variant uses only the initial vanishing and on-step bijection on distinct pairs.

On the running projection each timer head remains in the prefix. Every enabled tag uses its actual read and implements the deterministic move or relay, also through a hold. Successive digits are the distances travelled from the respective departure delimiters. Number them least significant first in base $`g+2`$. Thus the projected index is the known index on the retained list, the indicated Return or Start index thereafter, and

```math
 \tau=2g+3+\sum_{i=1}^d(g+2)^{i-1}\mathrm{digit}_i
```

on a running row. The final relay forces a terminal halt at index $`S(g)-1`$ and only an accepting stop is permitted there. A missing required instruction contradicts the local test. These conditions are initialized at the corner and preserved on each nonwrap edge. By (1) they hold at every $X$.

Vertical transport of $`\tau`$ now gives $`0=s-S(g)`$ since exactly the arrivals into $Y$ subtract $`S(g)`$ from the unit increase. Hence $`g=j`$. Each index has unit first-column mass by transport from the corner. A pair of readings at the same index must refer to the same name by conditioning on them and using that unit mass. This remains true after every further conditioning in budget. An additional measured anchor cannot lie strictly between the ends of a nonwrapping step since the increment is one. This excludes a skipped anchor **when tested**, without any comparison of unmeasured indices.

For any measured index include its first column once in each sum over that row. The mass of tied roots is $s$ and that of each tape head is one. Start at $Y$ with these masses. Transport one step at a time with both measured first columns, using inverse head arrivals for the head sum. Since each index is conditionally normalized even after the extra readings, this is a numerical induction at a fixed conditioning. Conditioning on a particular measured name and path gives the same conclusion there by uniqueness.

## What can now be simulated

A constant number of these readings costs $`O_d(j+1)`$ names including retained initial and disputed prefixes, trial strips and an extra test of (1). Tuple heads use a fixed number of names depending on the physical machine. Each measured row now satisfies the hypotheses of the [one-tick stack argument](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/rows.md#transfer-of-the-tape-assertion) checked in [the order review](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md#sharing-one-time-reading-through-a-tape-step). Internal horizontal comparisons cost $`O((p+1)(L+1))`$ for $p$ simultaneous positions, by sharing the two measured references, using one pair of trial strips per position and testing any one disputed comparison at a time. With $`p=O((j+1)/\lceil\log_2(j+2)\rceil+1)`$ the [marker cutoff](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#an-effective-cutoff) is unchanged. Enlarging the effective constants in the two nested conditioning limits covers all these uses since $`L=O_d(\log(j+2))`$.

In particular a deterministic physical continuation is forced through arbitrary waiting and a bounded number of choices can be retained by reading their actual times. For unrestricted branching, this statement alone still charges a prefix per retained choice. It does not permit sorting unmeasured names by their expected times.
