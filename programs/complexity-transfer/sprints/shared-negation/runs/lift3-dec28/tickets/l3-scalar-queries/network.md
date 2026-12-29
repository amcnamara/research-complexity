# Sharing the changes of projection through a butterfly

**WINDOW · circuit · candidate.** The [scheduled scan](ahead.md) permits a more economical communication pattern. Couple the [linear-length encoder and positive decoder](parity.md) to the [multi-channel change of equations](bundles.md). A single deterministic positive circuit decides the same binary span test on **every** mask of the given interval at cost
```math
                        n^{7/2}2^{g+O(\sqrt u)},\qquad
                        u=\lceil\log_2(n+2)\rceil.
```
Take $`s=\lfloor\sqrt n\rfloor`$, $`p=\Theta(s)`$ a power of two as chosen for the encoder and $`\Lambda=8s`$. The point of this construction is to avoid a separate expensive change of equations for every ordered pair while retaining the $`2^{-s/2}`$ failure estimate for a common sequence. The discussion of failure is for fixing a circuit, with no random bits at use time.

## Routing one batch

Let $`H=\log_2 p`$. Use the layered binary butterfly on $p$ addresses. In layer $j$ the unique path from address $a$ to address $b$ has the first $j$ bits of $b$ followed by the remaining bits of $a$. The next edge writes one more bit of $b$. Exactly $p$ ordered pairs pass through each vertex of each layer, from $`2^j`$ possible origins and $`2^{H-j}`$ possible destinations. At most $p$ pairs use a given edge. The graph is reused at all preparations of the same sequence.

The endpoints are the scan's actual versions. A logical internal vertex has an odd number $`m_0`$ of copies, each assigned a version index in advance, with repetitions allowed. The copies read that version's current common data without reading any result of this preparation. Each logical edge uses all physical edges between copies of its tail and head, with one copy at each endpoint of the entire network. A copy holds a channel for each origin that reaches that vertex, for each of the two selected groups. The channel still denotes **the origin's own encoded position**. Send all incoming channels along both outgoing logical edges. For a prescribed incoming origin there is a unique predecessor vertex, determined by its address. At each receiving copy vote on each channel flag over the copies of this predecessor only. Use [the edge construction](bundles.md#one-physical-edge) with the actual local version's current tables to attach the flags at that copy. There is no mixing of different origins when doing this vote.

Only the last layer feeds the responses back into the input scan. Each receiving version decodes the $p$ distinct positions of the two groups at its current labels. The phase selection and the next $s$ one-permission updates are exactly [the interval schedule](ahead.md#when-to-request-a-group), with the new decoder. In particular a rank change never changes the identity of a symbol in transit during this preparation.

## Choosing the copies once

Set
```math
         B=\left\lfloor \frac{s^2}{1024p}\right\rfloor,
         \qquad M_0=p(H-1).
```
Thus $`B=\Theta(s)`$ eventually. Choose $`m_0`$ the least odd integer at least $`2(p+M_0)/B`$. This is $`O(\log p)`$ with absolute constants. There exists a choice of version indices at the $`M_0`$ internal vertices such that for **every** set $K$ of at most $`s/4`$ versions, fewer than $B$ vertices have a majority of copies in $K$.

Indeed, sample independently and uniformly with replacement for each copy. For fixed $K$ the fraction is at most $`s/(4p)\le1/64`$. A specified vertex has a majority in $K$ with probability at most $`2^{m_0}(1/64)^{m_0/2}=2^{-2m_0}`$. Events for distinct vertices are independent. Union over subsets $K$ and all choices of $B$ vertices costs at most $`2^{p+M_0-2m_0B}\lt1`$. Fix this assignment permanently. This choice depends on no input or favorable projections.

## One set of lost versions for the full scan

For a fixed input and good common sequence, let $A$ consist of the versions that fail the [mathematical version conditions](lookup.md#common-setting), including their own original routing choices. Consider every physical edge between versions outside $A$. Call a logical edge damaged if any such physical instance fails its mathematical path conditions. An edge incident to a copy in $A$ need not be evaluated for this definition. Suppose $`|A|\lt B`$ and fewer than $B$ logical edges are damaged.

For any tentative set $K$ discard the paths through an internal vertex with a majority of copies in $K$ or through a damaged logical edge. For $`|K|\le s/4`$ the number of discarded ordered pairs is at most $`2pB\le s^2/512`$, by the incidence counts. This counts all prefixes at once, since the assignment and the edge conditions are simultaneous. Let $T(K)$ be the set of destinations with at least $`s/2`$ discarded origins, using the real threshold or equivalently its ceiling. Then
```math
                 |T(K)|\le 4pB/s\le s/256 .
```
The operator $`K\mapsto A\cup T(K)`$ is monotone, since enlargement can only discard paths. The damaged edge set was fixed using $A$, prior to considering $K$. Iterate from $A$. The sets increase and stay within $`s/4`$, by the displayed bound and $`B\le s/1024`$. On the finite version set they stabilize at some $`K_*`$.

This closure step is necessary in the argument. Losing a receiver can spoil its subsequent use as a sender and as a copy inside the butterfly. Simply bounding the number of newly lost destinations at one prefix would permit accumulation over the scan. Here the **same** $`K_*`$ may be ignored throughout, without ever supplying its identity to the circuit.

## Why the surviving paths suffice

Induct on input positions on the versions outside $`K_*`$. They satisfy the good-map invariant with the interval-dependent retained data. To verify a preparation, fix a destination outside $`K_*`$ and one non-discarded path into it from an origin outside $`K_*`$. At the first vertex, that origin's channel obeys the two guarantees on its own current data. At any internal vertex along this path a strict majority of copies are outside $`K_*`$. Each such copy operates on a version with the inductive guarantee. This statement concerns the old data, prior to the current preparation.

By induction along the path, **every** such copy satisfies the channel guarantees. For a target copy outside $`K_*`$, the relevant incoming edges from every reliable predecessor copy are good because the logical edge was not damaged. At a live slot with unequal or missing source indices a silent contribution suffices. For equal indices the channel is below the target's true projection. At the true indices all those predecessor copies supply the exact flags. Voting on each flag and attaching it to the local common row therefore establishes the two guarantees. Nothing relies on the other channels being reliable. This argument also applies to the single destination copy, starting with a single origin at the first step.

There are fewer than $`s/2`$ discarded origins at this destination and at most $`s/4`$ origins in $`K_*`$. All remaining positions supply safe flags at a relied-upon receiving row and exact flags at the true state. Thus the [decoder](parity.md#two-flag-parallel-recovery) recovers the two groups with the desired guarantees. The [ordinary scan induction](ahead.md#induction-including-failed-admission) now continues on all versions outside $`K_*`$. They have a strict majority. Consequently a common sequence meeting the stated conditions returns the correct bit on either sign.

## Probability and physical size

The common sequence fails with probability at most $`5(n+1)2^{-s}`$. Given a good one, by the [version estimates](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/scan.md#good-versions-on-this-input) and [original label routing](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/labels.md#protect-the-route-between-two-labels), the defining version failures are conditionally independent with probabilities at most $`n^{-10}`$ eventually. Conditional on all version choices the physical edge estimates hold independently on edges whose endpoints are outside $A$. There are at most $`2pH m_0^2\le n`$ physical edges eventually, and $`p\le n`$. Both failure counts are tested before making the closure. By union over choices of $B$ failures the probability of lacking the common sequence guarantee is at most
```math
         5(n+1)2^{-s}+2(n^{-9})^B\le 2^{-s/2}
```
eventually, since $`B/s`$ stays bounded below by a positive constant. The simultaneous fixing by $`F=\Theta(n/s)`$ independent sequences and a positive majority [works unchanged](ahead.md#total-deterministic-cost). There is no independence assumption about circuit outputs at the communicating versions.

Each sequence pays $`pn(n/s+s)2^{g+O(\sqrt u)}`$ per input position for the long operations. At each of $`\lceil n/s\rceil`$ preparations its $`O(p(\log p)^3)`$ physical edges each cost $`ns^2 2^{g+O(\sqrt u)}`$. The per-copy votes over all names, labels and $`O(p)`$ channel flags, with up to $`m_0`$ inputs to a vote and quadratic positive vote tables, fit this bound. Initial coded bit selection, final phase shifts, complete-presence tests and decoding cost at most $`pn(n/s+p+s)2^{g+O(\sqrt u)}`$ per preparation. All the factors polynomial in $u$ are included in the exponential remainder. Including count guards and both final majorities the total is bounded by
```math
 \begin{aligned}
  &2^{g+O(\sqrt u)}\frac ns
     \left[n\,pn(n/s+s)+\frac ns\,pns^2\right]+O(n^2)\\[0pt]
  &\qquad\le 2^{g+O(\sqrt u)}(n^4/s+n^3s)+O(n^2)
     \le n^{7/2}2^{g+O(\sqrt u)} .
 \end{aligned}
```
Thus the total communication cost divided by all $`p^2`$ ordered pairs, all names, input positions and common sequences is $`2^{g+O(\sqrt u)}`$. This is amortized over structured reads. A physical edge still carries boundary data, and arbitrary isolated queries are outside this conclusion.
