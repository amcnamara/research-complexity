# Even the boundedness question is undecidable under the promise

This is a further consequence of the [one-pair clock](onepair.md).
Use precisely its binary model, observation of heads $`1,2`$ and all-input
charging convention. For any fixed $`b\ge0`$, among descriptions satisfying
$`G(m)\le\lceil\log_2(m+2)\rceil+b`$ for every length, **both** of the
following are undecidable.

* Is the span bounded over all lengths (finite synchronization)?
* Is the accepted language empty?

Both problems remain undecidable even if every run halts, the
language has size at most one, and the second head ignores its symbol.
The reduction has zero allowance. The single-word case has bounded
span. The empty case has $`G(m)=\log_2(m+2)+O(1)`$.

## Force a check before allowing the next width

Use a deterministic machine on a blank semi-infinite tape starting at
the leftmost cell, with a fixed boundary convention and a single halt.
Blank-input halting for this model suffices. For example, fold a two-way
tape into two tracks, pairing positions $`i,-i-1`$ at cell $`i\ge0`$, with
the active track in the control. Switching tracks at the fold needs no
move out of the interval.

As in [the history check](onepair.md#global-emptiness-and-finite-inspection),
give each cell a unique binary code, fixed length $w$, starting with
one, and each row a single zero header before the cells. Include one
extra marker track. Choose $w$ large enough for these data. After the
traversal at width $d$, use the following **mandatory** rule, replacing
the optional branch in the first reduction.

1. Track $d$ modulo $w$ in finite control from width six. If $d$ is
   not one modulo $w$, require the ordinary one-bit expansion. Otherwise
   write $`d=1+kw`$, where $`k\ge1`$. Require a new initial row in lockstep
   against the root $`1^d`$. It must contain blank cells with the initial
   head and the extra marker both at the first cell.
2. After each whole verified configuration, check for halt first.
   On halt accept exactly at the leader's right marker, rejecting
   otherwise. No continuation is available. If still running and
   the marker is in the last cell, go to step 3. Otherwise require
   exactly the next configuration, shifting the extra marker one
   cell right. Repeat step 2.
3. Require a final reset row $`0\,1^{d-1}`$ in lockstep against the
   last configuration. At the end of that check the trailer and
   head $2$ are both on the reset header. Advance just those two
   heads once, removing the header and leaving $d-1$ ones. Then
   check and consume **two** ones with the leader alone. This is the
   new root $`1^{d+1}`$. Update the residue once and resume traversal.

No step uses $k$ as a register. In each paired check the new header is
required at the leader first. For the initial row, the trailer first
sees zero after exactly $d$ ticks. For later rows, after consuming the
old header, the trailer sees one at every old cell start. The next
block start with zero is the already checked new header, again after
exactly $d$ ticks. This includes the reset row. Interior zeros in a
cell cannot shorten a row. Only the verified old row determines these
stops. Incomplete cells reject. The marker at the last cell is detected
by remembering the most recent marker bit at the stop. The local step
test uses the neighbor buffers described in the linked proof, with the
specified left boundary. All required bits must exist, including both
advances of head $3$ alone.

## Soundness on any attempted continuation

At time $s$ of a check the marker is at cell $s+1$ in one-based
indexing. The source head is at most that far right. Hence the first
$k-1$ steps fit and each required next configuration is uniquely
determined. For $`k=1`$ just check the initial state before resetting.
A successful check without halt costs $k$ configurations, one reset
row and the two appended bits. There is no choice of origin, check
duration, encoding or halt time on a successful continuation.

The horizon $k-1$ tends to infinity along the tested widths. If the
source halts at time $s$, growth stops at the first tested width
with $`k-1\ge s`$. There is one accepting word, formed by the unique
required bits ending at that completed halting row. A shorter word
cannot complete it, a different bit rejects, and any extension fails
the terminal marker test. If the source never halts, every width has
a successful continuation and no word accepts. The extra cost per
width is $`O(d^2)`$ bits, preserving the clock's upper bound on first
hit lengths. Every run on finite input halts since productive ticks
consume leader bits and only bounded control work or single extra
moves intervene.

The histories and reset checks preserve width until stripping the
header. The last two leader moves restore width $d$ and then create
$d+1$. At that point the full cost of traversing width $d$ has
already been paid. The argument includes every malformed prefix,
truncation and final move. This gives both reductions.

**No total computable bound in the description** can dominate all
finite spans even just among the promised bounded machines. If it
did, test the proposed constant by finite relative reachability.
Record the control, named offsets and closed interval, offering
either a bit or the right marker on extension until that marker
appears. A first breach is visible on its incoming move. Relative
replay preserves the equality bit, so the test is exact. Such a bound
would decide finite synchronization on the reduction. The polynomial
inspection through a supplied unary length still applies.

For comparison, [the two-head construction](../logic-syntax-control/caps.md)
at `947a10518add9fc1b25c79baa276019ae5cfe5c7` derives a related
noncomputability conclusion without this unit promise. The cost here
comes from the single-pair traversal. The proof is independent of any
claimed lower bound on nonsensing automata.
