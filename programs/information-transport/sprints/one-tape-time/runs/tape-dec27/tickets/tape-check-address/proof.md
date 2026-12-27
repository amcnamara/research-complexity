# Counting only the sites seen on selected positive histories

Fix the deterministic machine of the question with $Q$ states
including terminal states and $G$ work symbols. Let $`n=2d`$.
Fix an array $A$, an exact preparation and any $r$ distinct
addresses whose positive queries each change at most $e$ distinct
cells. Take just these $r$ finite histories. Each starts afresh
on the same prepared line, with the same head and state. Their
running times can differ arbitrarily.

I will give a short description with a single requirement. **If two
such selections have the same description, every query selected in
the first is accepted from the second preparation.** The selections
and even their sets of addresses need not agree. This implication
will be enough to count the arrays.

## A tree built from the selected runs

An event is a step that changes the scanned symbol, consumes a
real input bit or gives the final answer. It occurs at the scanned
site before any motion. A simultaneous write and advance is a single
event. A marker advance consumes nothing. Count a step entering
a terminal state as answering on that step. A preparation answering
before taking any step could not be exact for $`d\ge1`$.

In each run separately, start with the initial work position active.
Activate a site on its first event if it is still inactive. It then
stays active, including after any restoration. Thus at most
$`n+e+1`$ new sites are activated per run. This bound charges a
new changed site, a consumption or a final answer, regardless of
the number of later changes. Let $V$ be the union of these active
sets, including the common start, and put

```math
 s=|V|,\qquad h=n+e+2.
```

Give the start rank zero. Give each other site $v$ its least
activation number over the selected runs, numbering the new
activations in each run from one. Thus $`0\le\rho(v)\lt h`$.
Fix one occurrence attaining this minimum.

For the activation of $v$, let $U$ be the set of already active
sites in that run immediately before the event. Go back to the
last strictly earlier step scanning a member $u$ of $U$. Such a
step exists because the start belongs to $U$. Use $u$ as the
parent of $v$. At its scan $u$ either was active or became active
then. Otherwise it would have been scanned again before the event
at $v$. Hence $`\rho(u)\lt\rho(v)`$. These parent choices give a
tree rooted at the start.

Between that departure from $u$ and the scan at $v$ every intervening
scan lies outside $U$ and has no event. To see the latter, any
intervening event would have its site in $U$ by the time $v$ is
activated. Every changed site is active. Thus those intermediate
scans and the event scan at $v$ all see original symbols. This
argument allows visits to sites activated on other runs. It places
no restriction on what happens at $u$ itself, including a change
or an input advance.

### Crossing a cut

For a fixed cut of the integer line, consider the parent edges
from left to right. For each edge use the first rightward passage
across the cut on its chosen segment, possibly the departure
from the parent. Record the state and input letter **after** this
passage, at the first cell to the right. Here the letter can be
zero, one or the persistent marker.

From that landing up to the child's event, all scans see the
original tape and the letter stays fixed. Two equal records must
give the same child. Indeed on the original tape the next event
from this landing is deterministic. Both segments follow it,
regardless of any recrossings. It can occur at the landing itself.
Different edges have different children, so there are at most
$`3Q`$ such edges. The leftward case has the same bound. Thus at
most $`6Q`$ tree edges straddle any cut. This counts edges by
their endpoints, never the total number of passages along a walk.

## Distinguishing spatial prefixes by signed ranks

Add a formal incoming edge to the root from outside every prefix.
For any of the $`s+1`$ prefixes $S$ of $V$ in spatial order, let

```math
 B_j(S)=\sum_{\rho(v)=j}
 \left({\bf1}_{v\in S}-{\bf1}_{\mathrm{parent}(v)\in S}\right),
 \qquad 0\le j\lt h .
```

The second indicator for the root is zero. Each nonzero summand
comes from an edge with one endpoint in $S$. There are at most
$`6Q+1`$, including the possible root term. Internal cuts of the
ordered set can be realized between consecutive integer cells.
The empty and full prefixes also obey this bound.

Take $`S\subsetneq T`$ and let $j$ be the minimum rank among
$`T\setminus S`$. For every site of rank $j$ its parent indicator
is unchanged, since all genuine parents have smaller rank.
The child indicators only increase, and at least one increases
strictly. Consequently $`B_j(T)\gt B_j(S)`$. In particular cancellation
at other ranks cannot identify the two prefixes.

A list of $`6Q+1`$ entries, each a signed rank or a blank, specifies
the whole vector by addition. As these vectors distinguish all
prefixes,

```math
 s+1\ \le\ (2h+1)^{6Q+1}=:H .
```

[The Lean certificate](Cuts.lean) proves this combinatorial
inequality as `AddressReview.capacity` for arbitrary rank range
and bound on the number of nonzero summands. The root is
represented by a fixed point of the parent map, with its parent
indicator forced to zero.

## Transferring the selected histories

List $V$ in spatial order. Record the initial state, the original
symbol at each site and one bit per site marking the start.
For each site allow a table indexed by departure direction
(left or right), new state and current input letter after departure.
Fill it only for departures observed on the selected runs that
move one cell and do not already answer.

After such a departure, stop at the first landing on any listed
site, before reading that site. The landing is immediate if the
adjacent cell is listed. Otherwise the run has entered an interval
or an exterior ray of unlisted cells. Every event site on the run
is listed. Therefore a landing occurs in finite time, since the
run answers, and the intervening scans use only original symbols
and consume no bit. The only possible landings are the starting
site and the next listed site in that direction. On a ray there
is only the return option.

Record which landing occurred and its state. Entries are consistent
whenever used more than once. Indeed the first cell entered and
the current state and letter agree, the unlisted region is
unchanged, and no observation depends on time. For an unused
entry store a blank. No decision about nontermination on unobserved
excursions is involved.

Consider a second selection with the same description. Replay one
of the first selection's queries from the second preparation,
matching sites by order. At every listed scan, keep the same
control, input cursor, corresponding listed position and all
current listed symbols. Initially these agree. The local transition
and any write, consumption and verdict agree. A stationary step
keeps the correspondence. On a nonterminal move, the table entry
used in the first run is also filled in the second description.
It was witnessed on the second tape from that site with the same
departure direction, new state and exposed letter. The state and
symbols of the listed cells outside that excursion cannot affect
it, since it ends before reading its landing site. The second run
therefore makes a finite event-free excursion with the specified
return. No unlisted symbols have changed, completing the induction.

In particular the second preparation accepts this query, with
the same distinct edit count even for cells later restored.
Lengths of excursions, elapsed time and absolute initial positions
need not match.

## Counting arrays

Write $`b(x)=\lceil\log_2 x\rceil`$. Encode $s$ in unary with
a terminator. Allow $`b(Q)`$ bits for the initial state,
$`b(G)+1`$ bits per site for its symbol and start bit, and
$`6Q`$ table slots per site with $`2Q+1`$ possible values per slot.
Pad to the common length

```math
 L=\bigl(2+b(Q)+b(G)+6Q\,b(2Q+1)\bigr)H .
```

There is no rank, parent, query, address or array field. The
tree only bounded how many sites the description needs.

For each realized description pick **one** realizing selection.
All arrays admitting that description must have the same values
at its $r$ distinct addresses. Indeed the transfer forces acceptance
of each of its queries, and exactness on all query pairs rules
out a wrong row. That selection can be fixed when grouping the
whole finite array space into overlapping classes, before sampling
the random array. Each class therefore contains at most
$`2^{d(2^d-r)}`$ arrays.

The uniform independent array law and the union bound over at most
$`2^L`$ descriptions give

```math
 \Pr_A\!\left[\exists\,p\ \text{exact}:
   |\{i:E_p(i,A[i])\le e\}|\ge r\right]
 \le 2^{L-dr}.
```

There is no enumeration of infinite preparations or additional
choice of $r$ addresses. Take the assigned parameters

```math
 c=6Q+2,\qquad e=\lfloor2^{d/(2c)}\rfloor,\qquad
 r=\lceil2^{3d/4}\rceil .
```

For the fixed machine, $`h=O_M(2^{d/(2c)})`$ and hence
$`L=O_M(2^{(c-1)d/(2c)})=o(dr)`$. In particular
$`L\le dr/2`$ for all sufficiently large $d$. Outside probability
$`2^{-dr/2}`$, every exact preparation then has at most
$`r-1\lt2^{3d/4}`$ cheap positive addresses. Division by
$`2^d`$ gives the required strict inequality, also when the
unrounded threshold is an integer.
