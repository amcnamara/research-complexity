# Read one time from one horizontal prefix

Work at side $`s=S(j)=2j+4+(j+2)^d`$ in the [specified implementation](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/result.md), with $`j\ge1`$ and the fixed $`d\ge7`$. Use [the cut calculations](cuts.md). A row representative in this note means the unique first-column root tied to a tested root, included by conditional unit mass. Sum over representatives by summing over all $X$ roots. Their total is $s$. Each row has a common indexed tag and unit head mass per tape. A stop row has to be last and vice versa. This uses the test for a vertical successor flagged $Y$.

Set $`J=j+2`$. The first $`J+1`$ positions can be compared along either positive axis from the corner. Indeed consecutive vertical steps at $X$ cannot wrap prematurely. A first return within $J$ steps would exhaust every first-column root by [the short-return test](cuts.md#horizontal-comparisons), contradicting $`s\gt J`$. Similarly the horizontal walk from any first-column root has at least $`J+1`$ positions before a wrap. If a shorter prefix returned, the closed walk would contain the first column. Its complement in the tied row is horizontally invariant. The same cyclic-interval cancellation as for a tag disagreement excludes it. This test needs no strip for each position of the walk.

Retain one positive corner reading and the path of representatives through time $`j+1`$ inclusive, costing $`j+2`$ names. This path fixes their tags. We will only need a horizontal prefix of $`J+1`$ cells in **one or two rows at a time**, along with these retained names. A prefix in a successor row is the vertical image of the old one by commutation. Test any individual diamond with the two paths fixed. This uses a constant number of additional names. Thus deterministic consequences for the prefixes along the retained path hold by induction on the steps without ever retaining a rectangle.

## Exclude a longer guess

The [setup ledger](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger) starts with Begin, then a mandatory mark, then further marks or End. Suppose the last retained row still writes a mark and End has not occurred. The row after it has left delimiters at zero and marks in positions $`1,\ldots,J-1`$ of the timers. Their heads have reached $J$. We may include that one next representative as well.

These facts imply the following throughout the later observations.

* There is no right delimiter at any position $`0,\ldots,J-1`$ of a timer. Indeed during any remaining marks the heads move only right and remain outside those positions. A right shift cannot enter this prefix from outside, since the left boundary is cut and each other position has its own predecessor there. End writes at the old heads. No later transition writes a new delimiter.
* A timer left delimiter occurs only at the first column. It is written there by Begin and never created elsewhere. This is also true of the data tape during setup. The heads at Start are at the origin, as tested by the left delimiters. During setup the data and timer heads move together.

For precision, the first assertion is a test at an $X$ root. Test the prescribed actions and prefixes on the retained initial rows. On all later rows require no right delimiter in the indicated prefix, and no head there while still in the guess (including the source of End). This is preserved by the listed transitions. The initial rows are consecutive observed successors from the least class, so only the last retained setup prefix can exit that list. Apply [order induction](cuts.md#induction-on-the-order-with-no-fixed-ranks). The second assertion uses the same induction at an arbitrary cell for the letter implication, together with the common setup moves. In particular nothing here bounds the unknown longer guess by assuming a rank.

For timer $i$ at a test or hold source read the head's position clipped at $J$, by looking at the first $J$ positions and using $J$ if absent. Write it as $`x_i`$. Put $`p_i=x_i`$ when directed right and $`p_i=J-x_i`$ when directed left. Put $`p_i=0`$ during setup and at the terminal stop. On entry to the test this is zero as well. Write $`r_0`$ for a test or hold tick including the final one, and $`r_i`$ for the outgoing signal of timer $i$, all zero on other rows. At each step, with primes for the next row,
```math
 (J+1)r_i+p'_i-p_i\le r_{i-1},\qquad 1\le i\le d . \qquad (2)
```
An unsignalled timer holds. A signalled move gains at most one in the directed clipped position. This includes a move back into the prefix from outside, which can enter only at $`J-1`$. A relay requires the destination delimiter, hence $`p_i=J`$, and gives $`p'_i=0`$. At the final tick **all** timers relay. The inequality holds also on the wrap by the zero convention. These are tests on a pair of rows, with the actual head adjoined when needed by the unit mass rule.

Only the first final relay can produce the accepting halt, which has no continuation. Conversely the one stop class is entered by such a relay, as the initial state is distinct from the halt. Thus $`[X r_d]=1`$. Sum (2) over representatives. Vertical transport cancels the potential, giving
```math
 s-1\ge [X r_0]\ge (J+1)^d .
```
This is impossible since $`(j+3)^d-(j+2)^d\gt 2j+3`$. This proof includes holds of arbitrary length and only charges observable local progress.

## A short guess supplies a readable clock

Thus the retained list contains End at time $`g+1`$ with $`1\le g\le j`$. We can keep just the prefix through this End. From now on examine the timer projections of a representative and its horizontal prefix through $`g+1`$. In the retained setup rows the projection is the prescribed one, by induction with these prefixes. Begin writes the left delimiters, the $g$ marks fill positions one through $g$, and End writes the right delimiters at $`g+1`$ and moves left. Return then takes $g$ moves and Start takes one stay. The projection includes all timer heads and letters there. During setup the data tape has the same delimiters, marks and head motion. A missing required read would prevent the instruction.

On a running row a signalled timer moves one step toward its destination unless there, in which case it stays, reverses and relays on the same transition. Unsignalled timers stay. At a timer head at position $x$ use digit $x$ if directed right and $`g+1-x`$ if directed left. Each digit belongs to $`\{0,\ldots,g+1\}`$. A normal signal increments, a relay changes the digit from $`g+1`$ to zero. The elapsed test ticks at the source are therefore represented with the first timer least significant, in base $`g+2`$. The directions and letters are those of the projected run. Neither the ongoing simulation nor the answer stored during a hold affects this projection.

The following bounded test is true at every $X$ root.

1. On the named setup prefix through End use its known index and require the prescribed timer fields. At all other representatives require a post-End projection from the finite ledger just described.
2. The Return sources have heads at positions $`g,g-1,\ldots,1`$ in order, with Start at zero. These determine their indices after End. Test or hold sources have index
```math
 2g+3+\sum_{i=1}^d (g+2)^{i-1}\,\mathrm{digit}_i .
```
3. Require the final halt to give an accepting stop, with index $`S(g)-1`$. This index is separate from all running indices.

Indeed the test holds at the corner. The earlier named rows have their specified successors. From End onward every admissible tag advances the indicated projection exactly one step, since it must pass each head test, including in a hold. The final relay cannot be bypassed or followed by another instruction. If a required successor would reject or have no legal tag, that positive comparison cannot occur. These facts prove preservation up to a wrap. Apply [order induction](cuts.md#induction-on-the-order-with-no-fixed-ranks) to any alleged failure. The number of possible projected configurations plays no part in the number of names used.

Write $`\tau(z)`$ for this index at an $X$ root $z$. It is read using at most $`J+1`$ names starting at $z$ with the retained prefix fixed. Its increment across a vertical edge is one except for the step into $Y$, where it is $`1-S(g)`$. Consequently
```math
 0=[X(z)(\tau(vz)-\tau(z))]=s-S(g),\qquad g=j .
```
In the bracket the weight is the first-column indicator multiplying the difference. Each identity holds under any further allowed conditioning. In particular we have not transported a conditional expected rank by assuming it stays fixed.

## Compare computed indices

Each index $`0,\ldots,s-1`$ has representative mass one. This follows at zero from the corner, and at each subsequent index by vertical transport. To compare with a retained indexed representative $a$, let
```math
 B_l=[X(z){\bf1}_{\tau(z)=l}{\bf1}_{z\preceq a}] .
```
We have $`B_0=1`$. For $`1\le l\lt s`$, transport from the preceding index. Its successor lies at most at $a$ exactly when the preceding representative is strictly before $a$. The tied representative of $a$ is itself. Hence
```math
 B_l=B_{l-1}-{\bf1}_{\tau(a)=l-1}={\bf1}_{l\le\tau(a)} .
```
A conflicting pair is impossible by conditioning on that pair and its two readings. Thus the order of any two observed representatives agrees with their computed indices whenever tested, and equal indices force equal representatives. In particular after retaining a reading the expected number of representatives strictly below it really is its index, under all subsequent allowed conditionings. The reading is essential to this conclusion.

The scans of at most $`J+1`$ names above are temporary. Allow $`20(J+1)`$ names in addition to the bounds for local comparisons in [the cut proof](cuts.md). This covers the retained setup list, two simultaneously indexed representatives, two adjacent prefixes, a retained violation and tests for one suspected update, with redundant copies allowed. We have obtained a way to read **one or two times** at this cost. Reading $j$ unrelated indices per persistent transcript by this method could cost order $`j^2`$.
