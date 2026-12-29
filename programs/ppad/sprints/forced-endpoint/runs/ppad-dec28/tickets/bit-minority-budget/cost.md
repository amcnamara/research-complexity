# One exceptional box can require many corrected graph answers

This bound allows an arbitrary redesign of the graph. It leaves the choice of answers and initial labels free. It distinguishes sharing a **word** from bounding the number of **answers** on which a word succeeds.

## Statement

A deterministic exact procedure, given only size, public fields and probe access, supplies a finite source-valid graph with the [mutual proposal convention](../../../../../../CONTROL.md), an initial bit at each nonzero endpoint and a test on an endpoint and a word. At each answer at most one word may succeed. A word can succeed at several answers. The initial bit XOR existence of a successful word must be the decision, on every answer. At most $e$ distinct answers may require a flip on any one input. Allow arbitrary functions, graph widths, finite name spaces and computation between probes, including advice fixed by size. No randomness or error. Include all input-dependent setup, width selection, verification and decoding.

Use $`q\ge1`$ to bound each of three transcripts, for checking the source, testing one given nonzero vertex for being an answer and reading its initial bit, or testing a proposed flip there including its setup. For instance $`q=\max(1,u+4v+c+r)`$ suffices with $u$ setup probes, $v$ per pair of proposals, $c$ per initial label and $r$ extra per flip test. For proposals charged per output bit multiply $v$ by twice the vertex width. We do not charge for finding an endpoint. All probe bounds are worst case.

There are signed grids at $t=4$ with the designated face in a **pure** box of odd parity. They have at most one mixed box. With $Q$ vertex-label probes per transcript one must have

```math
\begin{aligned}
(e+1)\max(1,Q)=\Omega(S) & \text{two possible locations},\\[0pt]
(e+1)\max(1,Q)=\Omega(\sqrt S) & \text{one specified possible location}.
\end{aligned}
```

The specified location can be **neutral** if there is no mixed triple. In either row the large flip count is forced on an input with one actual mixed box, at the **same** location in both proofs. The constructions work without any supplied face as well. These are access bounds. In particular the first row requires exponentially many corrected graph answers for a polynomial probe budget in the coordinate width. On ordinary printed grids there is also a [linear bound in individual description bits](#ordinary-printed-bits) for the first row at bounded $e$. Reading the entire description is consistent with that bound.

## Common inputs

Work first with tables on $n\ge3$ positions. A probe reads one specified table entry, with a conditional inner query implemented by first reading the enabling entry. Count that read too. We prove

```math
n-1\lt 8(e+1)q. \qquad (1)
```

The [group routing construction](flow.md#from-graphs-to-labels) gives a simulation with constant entry cost per vertex label. Use coordinates starting at zero. $X=(3,0)$ receives the inlet, $Y=(4,0)$ is its right neighbor. Reserve top groups $A=(3,3)$ and $B=(4,3)$ for the supplied face. Missing ports and unused vertices need no entries. The following are actual directed graphs within groups. A source or sink mentioned inside a group is an ordinary endpoint. Arcs at group walls always use the two prescribed local terminals.

**Outer table.** As in the [permutation controls](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/layout.md#two-tables-and-three-cases), a permutation $f$ takes columns to rows. The forward table has $F(f(j))=j$. The inverse table has $P(j)=f(j)$ only for $j\ne0$. A blue deletion replaces any chosen positive columns' preimages by missing, setting the corresponding forward entries to zero and those inverse entries to $n$. Include the unmodified blue controls. An exit control replaces only $F(f(0))$ by $n$ on an unmodified permutation. The inverse table does not change.

In $X$ use ordinary vertices $a_i$ for rows and $b_j$ for positive columns. Send the inlet to $a_0$, and always send $b_j$ to $a_j$. Send $a_i$ to $b_{F(i)}$ at ordinary values. Stop at zero. At $F(i)=n$ send $a_i$ to the east terminal for slot $i$, crossing into $Y$. With $h$ deleted images, $X$ has $h+1$ sinks and $h$ sources, one entrance, net one. On an exit control it has no ordinary endpoints and one port of each sign.

**Outer switch.** Only on the blue controls and deletions allow another table, blank or with a single activation $s$. If active, add two ports from $X$ to $Y$ in fresh slots $2s,2s+1$ of a separate block. Use private sources and sinks in the respective groups. This changes charges $1,0$ to $-1,2$. The sole mixed triple is in $X$. Each slot individually tests its one switch entry. This is the switch used to enforce the budget.

**Top supply.** Independently add one or three ports across $A,B$ at arbitrary distinct slots among $n$. If the lower part gives bit $z$, direct each toward the right for $z=1$ and left for $z=0$. Each slot record is absent or gives its own direction. Use private sources and sinks. Insert the fixed detached pair in $A$ as in [the router](flow.md#from-graphs-to-labels) and supply its lower triangle with odd parity. Both groups are pure and the right sum changes by $`(2z-1)`$ per port, preserving the threshold. This is a promise on the independent records. There is no free query returning $z$.

For reasoning only, fix the lower tables and **leave the top slots empty**, retaining the detached pair and all public fields. The resulting label table is not promised. Extend bounded deterministic tests arbitrarily on invalid transcripts, retaining their budgets. For example truncate a failed run at its budget, with fixed replies on failure. All uses below transfer to promised inputs, including any failures of syntax or termination.

## Two versions of the exit

**Hidden candidate.** End every exit of $X$ at a private sink in $Y$. On exit controls alone allow a further blank or singleton table. At active slot $s$ send two private sources of $Y$ along the following routes to private sinks in left groups.

```math
\begin{aligned}
Y&\to(4,1)\to(3,1),\\[0pt]
Y&\to(5,0)\to(5,1)\to(5,2)\to(4,2)\to(3,2).
\end{aligned}
```

Use slot $s$ at every step and a direct terminal arc in each intervening group. All those groups are neutral with two ports and no ordinary endpoints. Initially $Y$ alone below the top has charge one. After the change $Y$ has charge minus one, the two new left groups each have charge one and $X$ stays neutral. Thus a hidden change can reverse **either** control colour with one mixed group among $X,Y$. The return avoids a fourth port at $X$.

**Named candidate.** Only $X$ can be mixed. For every possible exit row $i$ reserve a private inner copy of the same permutation experiment in $Y$, using $n$ fresh rows and $n-1$ positive columns. Its vertices and slots are live only when $F(i)=n$. On that event the west entrance for $i$ feeds its $a_0$. Each inner control or deletion has the former sinks and sources, hence $Y$ has charge one, $X$ is neutral and the bit is red. An inner exit at row $j$ returns to a private sink in $X$ via a fresh slot indexed by $`(i,j)`$. Then $Y$ is neutral with no ordinary endpoints, and $X$ has two entrances, one exit and one sink. This gives blue with $X$ mixed. No other switch is used on outer exits. Inactive inner tables can be fixed arbitrarily, and their records are available only via the conditional local rules. The simulation checks the outer activation before any inner read.

The constructions take $O(n)$ ordinary vertices and slots per group in the hidden case and $`O(n^2)`$ in the named case. Pad to powers of two. A record at a named vertex can be evaluated from its indices, one gate $`[F(i)=n]`$ when needed, and constantly many table entries, including the inverse for a predecessor. In particular a probe outside a live inner block learns nothing from that block. There is **no** circuit testing for an exit by scanning every row. The sides produced by the router are respectively $`\Theta(n)`$ and $`\Theta(n^2)`$. The literal southwest bit can be fixed independently of the answer. All charges, including the cancelling pairs, obey coverage and sign agreement.

## Removing the top slots for the argument

Suppose to the contrary $`n-1\ge8(e+1)q`$. Source validity and the output width on the empty top must work. Any failure would persist after inserting an unread singleton of the appropriate colour. Finiteness of the source graph now gives a nonzero endpoint. Fix **any** such answer. Its status and initial bit persist on fillings outside at most $q$ observed slots. Let $I$ be the remaining positions, so $`\lvert I\rvert\gt 2q+2`$.

We claim on this empty top the endpoint needs exactly one successful flip word when its initial bit differs from the lower decision and none otherwise. If two words succeed, both survive a singleton avoiding their reads in $I$, contradicting uniqueness. A single success when no flip is needed is excluded the same way.

For necessity use the singleton conflict argument of [Spakowski and Tripathi, Lemma 3.1, base case of part two](https://arxiv.org/pdf/cs/0702047#page=10), with a further position because here the doubleton has no promise. Suppose a flip is needed but no word works on empty. For each $`i\in I`$ choose its successful word on the singleton there. That test must read $i$. Draw arrows from $i$ to the positions of $I$ it observes. At most $`q\lvert I\rvert`$ arrows cannot cover every unordered pair. Choose distinct $i,j$ with neither test reading the other position. Their words are distinct. Otherwise on the doubleton the same deterministic test would replay both transcripts, one reading $i$ but not $j$, the other $j$ but not $i$. Add a third position outside both read sets and the two positions. Both words now succeed on a promised triple, impossible. [The Lean proof](Budget.lean) verifies this finite step, including equality of observed sets on replay.

This use of unambiguity is essential to the argument. A required flip on a singleton could have pointed directly to that supplied slot. The triples prevent such a choice from being unique on all fillings. With known count three the sorted list itself works and the [single-answer construction](inlet.md#what-the-unique-witness-does-and-does-not-pay-for) applies.

## Forcing a read of the missing row

On an empty top over a blue outer control or deletion every raw answer must already be blue. A contrary one would have a successful flip by the preceding claim. Freeze its status, bit and that successful test. Activate an unread outer switch and fill a fresh top singleton with the new colour. The same correction now gives the wrong decision. The two transcripts cost at most $2q$ records. In the hidden case the same reasoning with the return paths forces every raw answer red on an exit control.

Choose any one raw answer per blue permutation control. Its status and initial-bit transcript must read $F(f(0))$. In the hidden case the exit control changes just this entry and permits no blue answer on empty top. In the named case assume it misses this entry. Then the answer stays blue and present for **every** choice of the inner tables after making this exit. Any evaluation depending on the inner tables at that row would first have queried the controlling forward entry.

The flip words at this very answer must now provide **exactly one** acceptance on every inner permutation and deletion and none on each inner exit, all on empty top by the claim. This is impossible by the [exchange bound](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/exchange.md#exchange-among-several-controls) with one deletion and capacity one. Indeed that bound gives $`n-1\le2(q-1)`$. The outer tables are fixed throughout this inner comparison. Thus the named candidate forces the same forward read. Merely knowing $X$ is the suspect does not license exposing a port when $X$ could be neutral.

## Exceeding the correction budget

On each empty-top blue deletion at most $e$ raw answers are possible. Otherwise freeze $e+1$ of them, all blue, at cost at most $`(e+1)q`$. An unseen outer switch and independent unseen top singleton preserve them all and change the bit. The promised board now needs at least $e+1$ distinct answers corrected, even if a single shared word can correct all of them.

For completeness, take $h=2e+1$ consecutive ordinary columns in cyclic order, with $n-1$ possible starts. For each permutation and start, exchange column zero with any one of those $h$ columns or leave it. Deleting the chosen block gives the same table from all $h+1$ controls. A chosen raw transcript survives if none of the touched ordinary columns, tracked through either forward or inverse reads, lies in the block on its own control. Each surviving answer reads exactly one distinguished missing forward row among the $h+1$. A fixed answer on the deletion determines this row by deterministic replay and so cannot survive from two controls in the group.

For fixed start and swap offset the operation permutes the controls. Count the $`n!(n-1)(h+1)`$ trials by the control on which the answer was chosen. It touches at most $q$ ordinary columns, losing at most $hq$ starts for each offset. Each deletion group admits at most $e$ survivors. Cancelling the number of permutations gives

```math
(h+1)(n-1)\le e(n-1)+(h+1)h q .
```

This contradicts $`n-1\ge8(e+1)q`$, proving (1). See [the earlier finite counting lemma](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/Exchange.lean) and [the arithmetic here](Budget.lean). No lower bound on the number of answers in a proposed redesign was assumed. Without a supplied face use the same lower groups and omit the top and detached pair entirely. Then every baseline is legal, so the empty-top claim holds directly.

## Ordinary printed bits

In the hidden case there are infinitely many ordinary gate-list lengths $N$ with

```math
(e+1)\max(1,Q_{\rm bit})=\Omega(N)
```

for bit probes per transcript. Here are details to avoid assuming a whole table entry costs its bit length. Use $`n=2^k`$ with $k$ a positive multiple of $32$ and $w=k/16$. Encode $F,P$ by the [five aligned address fields](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/printed.md#fixed-bits-and-variable-indices). Use every permitted encoding of each value. Fewer than $w$ observed bits in total at one entry leave equal numbers of encodings for every old and new value. The [two inverse lookups](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/printed.md#wiring-the-two-lookups) cost $O(n)$ gates for each of the constantly many queries including the zero and exit conventions. All low tap bits are shared consistently within their field.

For each of the two switch tables and each of the two possible top directions use a separate [aligned Boolean tap block](https://github.com/amcnamara/research-complexity/blob/270cf7a2ce46cf1dcf2308bf9dbb163a1d57979b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-hidden-ports/minority.md#individual-bits-of-the-printed-circuit). One tap per row reads the offset zero wire in an aligned block of $n$ wires, false at zero and true elsewhere. Each of its $k$ low bits alone activates that row when toggled. Gate this by the equality indicator for the candidate index and OR over rows. Copy the same variable indices on repeated uses of that table. All other printed bits are fixed by size. At most a constant number of such lookups is required, including for the router. Arithmetic elsewhere is polynomial in $k$. Thus the list has $`\Theta(n)`$ gates and $`N=\Theta(nk)`$ bits including wiring, dimensions and the supply fields.

Let $p=\max(1,Q_{\rm bit})$. Assume $`n-1\ge8(e+1)\lceil p/w\rceil`$. Use the empty-top argument on the $nk$ **individual bit changes** of the required direction. Count repeated appearances as a single observed bit. Choose positions missed by the raw transcript. For the arrow argument include the entire row of $k$ bits containing the singleton in its own read set. This costs at most $p+k$ per singleton and guarantees distinct rows in the pair and triple, so all promised transfers still work. There are more than $2(p+k)+2$ available positions since $`nk\ge128(e+1)p+k`$. A frozen answer and flip, or $e+1$ frozen answers, likewise miss both a switch bit and a supply bit in their independent blocks.

Call an entry of $F,P$ heavy for a transcript if at least $w$ distinct address bits were read. The missing forward row must be heavy. Otherwise some encoding of the exit control would preserve that transcript, impossible on empty top. There are at most $`\lfloor p/w\rfloor`$ heavy entries. In the deletion argument avoid the ordinary columns reached through heavy entries. The [encoding transport](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/printed.md#transport-of-an-accepting-run) works unchanged for arbitrary $h$. For each surviving transcript fix a bijection of the consistent control encodings with the consistent deletion encodings, using equal extension counts on every light changed field. The surviving name and its transcript on the target identify the sole distinguished heavy row, hence the swap, and then invert that bijection. The common encoding multiplicity cancels. This gives the last counting inequality with $`q=\lceil p/w\rceil`$, a contradiction.

For $e\le(n-1)/16$ this implies the displayed order after rounding. For larger $e$ the rounding term matters. In that range at least $w$ bit reads are necessary anyway. Otherwise no missing forward row could be heavy, while the source, empty-top and two-transcript arguments still work with $p\lt w$ independently of $e$. This proves the bound for all $e$. The ordinary family has polynomial side in the printed length. The bound leaves unrestricted polynomial-time many-one maps open.

## Checks

Run `python3 -B cases.py` here. [The test](cases.py) constructs the group graphs and checks every incidence, imbalance, neutral group, exceptional address and supply count for $n=3$, including all subsets of deletions, all exits and switch choices, and all one-slot and three-slot supplies. The hidden family has $304$ inputs, $156$ mixed in $X$ and $72$ in $Y$. The named family has $664$ inputs, $300$ mixed in $X$ and $312$ neutral there. The test counts $2384$ and $3920$ ordinary endpoints respectively before adding the detached pair. [Routing checks](flow.md#finite-routing-test) are separate. The asymptotic replay and the printed argument are proofs by hand with the finite formal steps indicated above.
