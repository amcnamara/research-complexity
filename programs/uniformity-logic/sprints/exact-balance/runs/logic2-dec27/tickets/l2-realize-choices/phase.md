# A short time reading from the multiplier

Use [the setup conventions](setup.md). In fact only the two fixed axis masses, local letter checks and preorder consequences are needed here. Use $s$ for the side. We will read an initial time interval of length $h$ without retaining any path of that length. This uses the actual multiplier and carry fields, independent of the simulated program and of the timer heads.

## A finite test

Let $`h\ge1`$, $`U=6h`$. Require $`U+2\lt s`$ and the following arithmetic condition for all indicated integers.
```math
 s\cdot|2^a-6^b|\gt 20(U+1)\max(2^a,6^b)
 \quad(1\le a\le U+1,\ 0\le b\le a). \qquad (1)
```

Retain one choice of the strip readings at the bottom endpoints specified below. In the resulting laws at level $`O_d(1+\log n)`$ there is a bounded observation of a first-column representative that either gives a time in $`0,\ldots,h`$ or places it later. The observation includes a bounded number of [vertical strips](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#horizontal-comparisons), each of length $`L=2\lceil\log_2(6s+1)\rceil`$, and unit-mass choices. It can be summed or conditioned on as in [the reviewed order proof](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md#what-a-comparison-determines). Every one of these times has representative mass one under every affordable additional conditioning. Its successor is at the next time through the stated horizon. When $`s\lt64`$ or the level reaches $n$, use a full law instead.

## Two integers from short observations

In a row $x$ use the first and last roots with their strips. Take the same vertical direction throughout the row, trying forward first. With heights indexed in increasing order, let $`D_i`$ denote a column's digit at strip height $i$. The [strip identity](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md#a-cut-and-a-cyclic-residue) selects one of $`D_0,D_L`$ as its positive length, and assigns an integer key to each observed column. It starts at zero, increases by that length at every uncut horizontal step and never wraps there. These facts use only the tested laws and imply the following two observations.

* The last key plus the last length equals the formal sum of all lengths in conditional expectation, by summing the horizontal changes. All lengths are between one and six, so this integer is in $`[s,6s]`$. By vertical reindexing it gives the total digit sum at the selected endpoint height. One may reindex a single additional column along the full strip, adjoining it to the endpoint strips. Inverse paths return to the original tied row by the forward and inverse tests.
* There is a unique zero-sign position in conditional mass in this row. Indeed the horizontal sign difference summed over the row gives the first-column mass one. The negative signs are exactly the strict prefix before that zero. This follows either by cut cancellation or by taking a least key of a violation with the zero and endpoint readings fixed. In detail, the negative indicator drops by one just on arrival at the zero on an uncut step, and is otherwise unchanged. At the first position it is one exactly if that position is not zero. Thus it agrees with the prefix indicator at the first position and on each step. Retain the zero and its strip. Its key $r(x)$ equals the formal sum of the lengths in this strict prefix. This follows by telescoping the key over the prefix, including the edge entering the zero when it is not first.

Write $`T(x)`$ for the formal strict prefix count of first-column representatives below $x$. It equals the formal number of negative signs in the tied row in every allowed conditioning. To see this, there are none at the first row by the vertical sign test, and that count increases by the mass of zeros, exactly one, on each nonwrap vertical step by the other sign difference. Sum from the bottom to $x$ by the segment calculation of [the setup proof](setup.md#what-can-be-summed). Consequently after the above reading,

```math
 \mathcal L[T(x)]\ \le\ r(x)\ \le\ 6\mathcal L[T(x)]. \qquad (2)
```

We need the digit sum at $x$ itself even if the length rule selects the opposite endpoint. On strip step $i$ sum the actual digit equation on the tied row. With $`p_i,q_i`$ the common multiplier pair, the digit totals $`W_i`$ satisfy
```math
 p_i W_i-q_i W_{i+1}\doteq B_i(\mathrm{last})-A_i(\mathrm{first}).
```
Here $`A_i,B_i`$ are the left and right carries. They cancel at every uncut join. The first and last endpoint columns remain the endpoints at each height, by commutation and invariance of the first flag. All the displayed coefficients and right sides are observed on the two strips. From the selected endpoint sum, solve this recurrence in the required direction. Call the resulting number at $x$ simply $`W(x)`$. It is a rational in $`[s,6s]`$ and equals the formal digit total in every further allowed conditioning. We need no integrality after division. Any two such readings agree by comparison on their union. In particular every tested nonwrap vertical step satisfies

```math
 |p W(x)-q W(vx)|\le3,\qquad
 (p,q)\in\{(2,1),(1,3)\}.
```

Use $`\theta(x)=\log W(x)`$ modulo $`\log 6`$ with circular distance. Each step differs from a rotation by $`\log 2`$ by at most $`3/s`$. This uses the derivative bound for the logarithm between $`pW(x)`$ and $`qW(vx)`$, both at least $s$. We have used a *total* over the row to make the error small. Individual column digits would not give this estimate.

## From a bound on mass to a time reading

Fix the bottom reading and its phase. A time $`t\in\{0,\ldots,U+1\}`$ is a candidate if the measured phase lies within $`3t/s`$ of the bottom phase plus $`t\log 2`$. There is at most one candidate by (1). Indeed for a difference $`1\le a\le U+1`$, the nearest multiple $`b\log6`$ has $`0\le b\le a`$, and the logarithmic distance is at least $`|2^a-6^b|/\max(2^a,6^b)`$.

Here is the main use of positivity. Under a retained observation of a representative $x$ and its phase, suppose $`\mathcal L[T(x)]\le U`$. There is a candidate through $U$. To prove it, form a finite directed flow on **phase values**. Give each observed vertical step from a representative strictly before $x$ its conditional mass, using the phases at both ends and summing over the source names. Endpoints are read using conditional unit mass. The divergence is one unit at the bottom phase minus one unit at the phase of $x$. In fact sources occupy the strict prefix of $x$, while reindexing through the inverse yields exactly the weak prefix less the bottom. This holds phase by phase even when the two phases coincide. The total edge mass is $`\mathcal L[T(x)]`$.

If the phases coincide use the zero-edge path. Otherwise, there is a directed path from bottom to the observed phase of length at most $U$. For example truncate directed distances from the bottom at $`U+1`$, assigning the truncation also to unreachable vertices. Each edge increases this potential by at most one. Weighted summation bounds the truncated distance of the target by the total edge mass. Along one such path the rotation errors add. This gives the candidate. The edges in this auxiliary path need not be simultaneously observable.

Now suppose the upper bound on $`\mathcal L[T(x)]`$ persists under the extra tests to follow, as it does for $`r(x)\le U`$. In this conditioning all representatives up to $x$ have candidates. For a retained earlier one, its own conditional prefix mass is bounded by the prefix mass of $x$ under this further observation. Apply the flow argument there. On every edge in this segment the target therefore has the source candidate plus one. Indeed that integer through $`U+1`$ passes the error test by adding one more step, and uniqueness applies. Summing these exact increments once more to $x$ gives

```math
 T(x)\doteq t(x)
```

with $`t(x)`$ the candidate read from the phase. This last summation makes the result exact even if some of the original phase flow went around cycles.

## The observable and its range

For arbitrary $x$, answer later if $`r(x)\gt U`$. In that case (2) gives conditional prefix mass greater than $h$ in every refinement. Otherwise use the phase candidate, returning later if it exceeds $h$. For measured times through $h$ the strict count is fixed after every refinement. Any pair is therefore ordered as claimed, since a strict inequality in the order increases conditional prefix mass by at least one. In particular two representatives at the same measured time coincide.

Time zero has mass one by the corner. A representative at $`t\lt h`$ cannot wrap, since the last one has strict count $`s-1`$. Its successor has strict count $`t+1`$, so its key is at most $U$ by (2) and its measured time is $`t+1`$. Conversely any representative measured at $`1\le t\le h`$ has a predecessor measured at $`t-1`$ by the same reasoning. Summing on either end of the bijection proves unit conditional mass by induction. This costs no additional level per tick. Whenever an earlier representative or the vertical neighbour of a measured position is used, include both measurements together before projecting.

The bottom endpoints are permanent, at cost $`O(L+1)`$. Each temporary measurement uses a representative and at most three strips in either direction, the third for the zero. Even the nested prefix argument retains at most the compared pair, the earlier anchor and an edge at which to test the flow, plus the bottom. One additional strip and the endpoint strips at adjacent rows suffice for digit transport. With the [earlier cost convention](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#horizontal-comparisons) an allowance of $`10^7(d+2)^2(L+1)`$ beyond any fixed observations suffices for a pair of readings, all comparisons just used and the initial setup argument, increasing to twice that allowance when also using the weighting in [setup](setup.md). Terms at different times need no joint experiment unless they occur in the same test. As elsewhere truncate at $n$.

## Separation and deterministic waits

The finite condition (1) uses only integers. It can be checked in time polynomial in $s$, using $`O(U+\log s)`$ bits per integer. To classify the actual phases one can also use an exact rational ratio test. Compare $`W(x)/W(\mathrm{bottom})`$ to $`2^t/6^m`$ for integer $m$ using relative difference divided by the larger number, allowing $`3t/s`$. Try $`-2\le m\le t+2`$, enough because the ratio lies in $`[1/6,6]`$ and (1) makes the tolerance small. A true candidate passes. Any extra pass would have logarithmic distance at most $`6t/s`$, still incompatible with the true candidate by (1). Use this only where existence was proved.

For scale, [Bondareva, Luchin and Salikhov, Theorem 1, p. 18](https://www.mathnet.ru/eng/cheb619) give the bound $`|u\log 2+v\log3+w|\gt H^{-4.116201}`$ for integer coefficients with $`H=\max(|u|,|v|)`$ sufficiently large. This is a published input to the asymptotic comparison only. Taking $`u=a-b,v=-b,w=0`$ gives separation for (1) of order at least $`(U+1)^{-4.116201}`$ before the factor $s$. Indeed $`H\in[a/2,a]`$, the finitely many smaller differences are nonzero, and a logarithmic distance $z$ gives relative gap $`1-\exp(-z)`$. Compare [Fan, Queffélec and Queffélec, v1, p. 9](https://arxiv.org/pdf/2303.06850v1#page=9) for the earlier exponent. Thus for $`h=O((j+2)^p)`$ and $`d\gt5.116201p`$, (1) holds on all sufficiently large schedules. In particular the entire setup fits for $`d\ge7`$. The whole pre-hold time bound from [CLOCK](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#exact-outer-times) fits by this estimate if $`d\ge31`$. The displayed theorem of the source does not print a numerical threshold. Use (1) directly for a concrete test. We do not increase an already fixed timer exponent.

When using this initial-time method, it suffices to force the stored answer before the horizon and before the first possible final relay. The hold preserves that answer until the final relay. This follows by cut induction on the later representatives. A forced false answer cannot be followed by the required accepting stop. The result does not require measuring the individual times of an arbitrarily long hold. As a standalone measurement it does not say how to read back an arbitrary work tape at those times.
