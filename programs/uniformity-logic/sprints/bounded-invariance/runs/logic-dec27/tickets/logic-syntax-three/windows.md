# Three labelled positions on a single word

Use a deterministic $q$-state control on one binary word of length $m$.
All three heads start at the left marker at zero. An instruction observes
the three named symbols and simultaneously keeps or advances each head
by one, clipped at the right marker at $m+1$. It cannot test positions,
coincidences or order. Write $G(m)$ for the largest span on any word of
length $m$ at any configuration, including rejections, marker arrivals,
halts and loops. Span means the maximum position minus the minimum.

## First visits including changes of order

Suppose the attainable spans are unbounded and take a shortest instruction
path to span $`d\ge1`$ on any word. It hits $d$ exactly because span grows
by at most one. Before this hit no head is at the right marker, since the
maximum would then be fixed and the minimum nondecreasing. On the last
step, even a halt landing on the right marker can instead land on a bit.
No instruction through this arrival consulted that final symbol.
Consequently there is a bit prefix through the furthest reached position
and every extension still witnesses the hit. This argument uses all words,
including rejected ones.

Record the state, the ordered triple of **named offsets** from the
minimum and the entire closed interval of symbols. A repeated record
would let us append the suffix beyond the later maximum immediately
beyond the earlier one. From there all three read positions are translated
by the same amount. Forward motion suffices even if the heads later
exchange order. The prefix through the earlier maximum determines the
earlier history. A left marker in the interval must be recorded, so no
translated use of an absent marker occurs. The shorter witness contradicts
minimality. An absolute repeat in a deterministic execution can never
lead to a new span.

For span $j$ there are at most $6(j+1)$ offset triples, by choosing two
distinct names for the extremes, including ties, and the third offset
in $`[0,j]`$. There are at most $`2^{j+1}+2^j`$ possible intervals before
the hit. Thus the first-visit instruction count and required prefix
length are at most

```math
18q\sum_{j=0}^{d-1}(j+1)2^j\le 18q d\,2^d. \qquad (1)
```

In particular, unboundedness implies for all large $m$

```math
G(m)\ge \log_2 m-\log_2\log_2 m-\log_2(18q)-1.
```

Take the floor of the right side before the final subtraction of one
and extend the prefix to length $m$. This gives finite synchronization
under any fixed coefficient strictly below one with bounded additive
allowance. At the unit coefficient (1) has an extra factor $d$. The
second observation stream in the interior also prevents simply marking
trailer offsets by their prefixes as in the
[two-head first-visit argument](../logic-syntax/gap.md). The intervening
head may already have consulted bits ahead of that prefix, including
bits of the proposed forbidden block. Recording its location alone does
not restore the earlier independence argument.

## A close pair that may change

Suppose that at **each** configuration on every input some pair is at
distance at most a fixed $c$. Under the proposed unit cap with any fixed
allowance, the span is bounded. This uses the two-head unit theorem in
[gap.md](../logic-syntax/gap.md) as a candidate dependency. Here is the
reduction, including the issue that the pair need not stay the same over
the whole run.

Suppose arbitrarily large first hits exist. In each such prefix start
at the last visit to $`j=2c+2`$ before the hit. Thereafter the close pair
is unique and constant. Two different close pairs would give span at
most $2c$. At a change in a single step the new pair was previously
within $c+1$ and the old one within $c$, giving previous span at most
$2c+1$. Choose a single relative record at this starting span from
which arbitrarily high such continuations exist, possible by finiteness.
Fix one input prefix reaching the record through its maximum. Replay
of any of those continuations from this prefix is valid.

Compile an ordinary deterministic two-head machine for this one record.
First check the fixed prefix, advancing the physical heads to the two
desired positions, the front of the pair and the singleton. The greater
target equals the last position of the prefix, so that head can check
all the prefix bits, and the other stops at its prescribed index. The
fixed record supplies the initial finite memory. Failure rejects within
a constant span.

From then on use the first physical head for the front of the pair.
Store the two named offsets behind that front and up to $c$ preceding
symbols. Together with the current front symbol this gives both reads,
including ties. Apply the original instruction, using the singleton's
physical read as well. The maximum of the pair advances by zero or one,
determined by the old offsets and the two actual advances after clipping.
On an advance push the old front symbol into the bounded history. Update
offsets and stop if the internal distance would exceed $c$. No comparison
of the physical head positions is needed, even on other inputs on which
the singleton enters or passes the pair. The prefix and all finite
registers depend only on the chosen record, its witness and $c$.

On every matching word the post-initialization physical span is at most
the true three-head span, through all simulated moves. A stationary
simulation loop can be left as a loop. The two physical heads therefore
obey the unit bound with an enlarged additive constant. Yet on the
chosen continuations their distance is at least the original span minus
$c$ and is unbounded. This contradicts the two-head result. Hence an
unbounded unit-cap example would require both sorted adjacent gaps to
be arbitrarily large simultaneously.

## Inspection through a unary length bound

For fixed length $m$, use a graph recording the absolute maximum, three
named offsets, control and closed interval as before, now allowing the
right marker at its prescribed position. Start at the left marker.
Evaluate the exact simultaneous instruction and carry along the intersection
of the old and new intervals verbatim. If the maximum increases, expose
one new bit, or the required marker at $m+1$. There is also the case
of empty overlap when all heads advance from a tie. Both extremes are
nondecreasing. A position visible at two times remains visible throughout
the intervening times, independent of which heads are extreme. Thus every
finite graph path is consistent with one fixed word, completing unseen
bits arbitrarily. Conversely every true path projects to this graph.
A repeated absolute configuration on one word cannot subsequently first
reach acceptance.

For a per-word check discard a destination exceeding the cap before
admitting even a terminal acceptance. For promised inputs one can just
search the reachable part with no cutoff. At

```math
C=\min\{m+1,\lceil\log_2(m+2)\rceil+b\}
```

the corresponding vertex count in either version is at most

```math
6q(m+2)\sum_{j=0}^C(j+1)2^{j+1}
\le24q(m+2)(C+1)2^C,\qquad
2^C\le2^{b+1}(m+2).
```

Each vertex has at most two successors. Even linear visited-list scans
with explicit binary positions and intervals give polynomial time for
a fixed description and fixed $b$, including when summed through the
unary bound. This holds without knowing $b$ under the all-input promise,
since only reachable configurations are explored and each corresponds
to a word. This gives the bounded flagged-path test by the same flag
encoding as with two heads.

If a constant span bound is guaranteed, enumerate proposed constants
and check for a breach by finite relative reachability, offering a
choice of bit or right marker at each fresh position before EOF. Once
chosen, the right marker stays visible. The first certified bound gives
a finite graph deciding global emptiness. The length-by-length procedure
alone provides no global stopping rule.

Both earlier references and the [two-head inspection comparison](../logic-syntax/windows.md)
are in `programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/`
at `67d8475a9213b4ebd6daa32dff8320f42f3defee`.
